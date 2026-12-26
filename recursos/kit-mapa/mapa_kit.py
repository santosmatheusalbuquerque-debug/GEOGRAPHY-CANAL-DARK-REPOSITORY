# -*- coding: utf-8 -*-
"""Kit de mapas do canal — quadros 1080x1920 no estilo das referências.

O que faz:
  * fundo de satélite real (Sentinel-2 cloudless / EOX ou Esri World Imagery) em Web Mercator,
    com cache local de tiles;
  * desenho de países/estados a partir de GeoJSON (Natural Earth, IBGE) com preenchimento e
    contorno grosso, alinhados ao satélite;
  * texto com contorno e sombra (Anton, Bebas Neue, Oswald, Montserrat, Inter) e legenda
    queimada de 2 linhas;
  * supersampling 2x e downsample LANCZOS (bordas e texto limpos).

Uso rápido (CLI):
    <venv-mapa>/python recursos/kit-mapa/mapa_kit.py demo
    <venv-mapa>/python recursos/kit-mapa/mapa_kit.py demo --fonte esri --ss 2

Como biblioteca:
    from mapa_kit import Camera, carregar_geojson, pintar_satelite, desenhar_geometrias, texto, legenda, salvar
"""
from __future__ import annotations

import argparse
import io
import json
import math
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import shape

RAIZ_KIT = Path(__file__).resolve().parent
RAIZ_PROJETO = RAIZ_KIT.parent.parent
FONTES_DIR = RAIZ_PROJETO / "recursos" / "fontes"
DADOS_DIR = RAIZ_KIT / "dados"
CACHE_TILES = DADOS_DIR / "tiles_cache"
EXEMPLOS_DIR = RAIZ_KIT / "exemplos"

# ----------------------------------------------------------------------------- cores / estilo
COR_OCEANO = (14, 35, 69)          # fallback e mar das referências (azul-marinho)
COR_BRASIL = (62, 142, 78, 110)    # preenchimento verde translúcido
COR_BRASIL_CONTORNO = (255, 212, 0, 255)
COR_CHILE = (255, 107, 87, 60)
COR_CHILE_CONTORNO = (255, 107, 87, 255)
COR_BRANCO = (255, 255, 255, 255)
COR_AMARELO = (255, 212, 0, 255)
COR_PRETO = (0, 0, 0, 255)

FONTES = {
    "anton": "Anton-Regular.ttf",
    "bebas": "BebasNeue-Regular.ttf",
    "oswald": "Oswald-variable.ttf",
    "montserrat": "Montserrat-variable.ttf",
    "montserrat-italico": "Montserrat-Italic-variable.ttf",
    "inter": "Inter-variable.ttf",
}

FONTES_TILES = {
    "eox": {
        "nome": "Sentinel-2 cloudless 2020 (EOX)",
        "url": "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2020_3857/default/g/{z}/{y}/{x}.jpg",
        "credito": (
            "Imagens de satélite: Sentinel-2 cloudless 2020 (https://s2maps.eu), "
            "EOX IT Services GmbH, com dados Copernicus Sentinel modificados (CC BY 4.0)."
        ),
        "max_z": 14,
    },
    "esri": {
        "nome": "Esri World Imagery",
        "url": "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
        "credito": "Imagens de satélite: Esri World Imagery e provedores (ver termos de uso da Esri).",
        "max_z": 18,
    },
}

UA = {"User-Agent": "KitMapaEditLabs/1.0 (projeto educacional; uso local)"}

# ----------------------------------------------------------------------------- Web Mercator
R_TERRA = 6378137.0
LIMITE = 20037508.342789244
MUNDO_M = 2.0 * LIMITE

# código IBGE -> (sigla, nome)
UF_POR_CODIGO = {
    "11": ("RO", "Rondônia"), "12": ("AC", "Acre"), "13": ("AM", "Amazonas"),
    "14": ("RR", "Roraima"), "15": ("PA", "Pará"), "16": ("AP", "Amapá"),
    "17": ("TO", "Tocantins"), "21": ("MA", "Maranhão"), "22": ("PI", "Piauí"),
    "23": ("CE", "Ceará"), "24": ("RN", "Rio Grande do Norte"), "25": ("PB", "Paraíba"),
    "26": ("PE", "Pernambuco"), "27": ("AL", "Alagoas"), "28": ("SE", "Sergipe"),
    "29": ("BA", "Bahia"), "31": ("MG", "Minas Gerais"), "32": ("ES", "Espírito Santo"),
    "33": ("RJ", "Rio de Janeiro"), "35": ("SP", "São Paulo"), "41": ("PR", "Paraná"),
    "42": ("SC", "Santa Catarina"), "43": ("RS", "Rio Grande do Sul"), "50": ("MS", "Mato Grosso do Sul"),
    "51": ("MT", "Mato Grosso"), "52": ("GO", "Goiás"), "53": ("DF", "Distrito Federal"),
}


def lonlat_para_merc(lon: float, lat: float) -> tuple[float, float]:
    """(lon, lat) em graus -> (x, y) em metros Web Mercator (EPSG:3857)."""
    lat = max(min(lat, 85.05112878), -85.05112878)
    x = R_TERRA * math.radians(lon)
    y = R_TERRA * math.log(math.tan(math.pi / 4.0 + math.radians(lat) / 2.0))
    return x, y


def merc_para_lonlat(x: float, y: float) -> tuple[float, float]:
    lon = math.degrees(x / R_TERRA)
    lat = math.degrees(2.0 * math.atan(math.exp(y / R_TERRA)) - math.pi / 2.0)
    return lon, lat


@dataclass
class Camera:
    """Câmera de mapa: centro em Mercator, metros por pixel final e canvas final W x H."""
    cx: float
    cy: float
    mpp: float
    W: int = 1080
    H: int = 1920
    ss: int = 2

    @property
    def Wc(self) -> int:
        return self.W * self.ss

    @property
    def Hc(self) -> int:
        return self.H * self.ss

    @property
    def mpp_ss(self) -> float:
        return self.mpp / self.ss

    def para_px_ss(self, lon: float, lat: float) -> tuple[float, float]:
        """(lon, lat) -> pixel no canvas supersampleado (W*ss x H*ss)."""
        x, y = lonlat_para_merc(lon, lat)
        px = (x - self.cx) / self.mpp_ss + self.Wc / 2.0
        py = (self.cy - y) / self.mpp_ss + self.Hc / 2.0
        return px, py

    def para_px(self, lon: float, lat: float) -> tuple[float, float]:
        """(lon, lat) -> pixel final (1080x1920)."""
        px, py = self.para_px_ss(lon, lat)
        return px / self.ss, py / self.ss

    @classmethod
    def enquadrar(cls, lon_min: float, lat_min: float, lon_max: float, lat_max: float,
                  W: int = 1080, H: int = 1920, margens: tuple[int, int, int, int] = (0, 0, 0, 0),
                  ss: int = 2) -> "Camera":
        """Enquadra a bbox no retângulo útil do canvas.

        margens = (topo, base, esquerda, direita) em pixels FINAIS.
        """
        topo, base, esq, dir_ = margens
        x0, y0 = lonlat_para_merc(lon_min, lat_min)
        x1, y1 = lonlat_para_merc(lon_max, lat_max)
        xc, yc = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        util_w = max(1.0, W - esq - dir_)
        util_h = max(1.0, H - topo - base)
        mpp = max((x1 - x0) / util_w, (y1 - y0) / util_h)
        cx_px = esq + util_w / 2.0
        cy_px = topo + util_h / 2.0
        cx = xc - (cx_px - W / 2.0) * mpp
        cy = yc + (cy_px - H / 2.0) * mpp
        return cls(cx=cx, cy=cy, mpp=mpp, W=W, H=H, ss=ss)


# ----------------------------------------------------------------------------- tiles
def _baixar_tile(fonte: str, z: int, x: int, y: int, timeout: int = 30) -> Image.Image | None:
    """Baixa (ou lê do cache) um tile 256x256. Retorna None se não existir."""
    cfg = FONTES_TILES[fonte]
    n = 2 ** z
    x %= n
    if y < 0 or y >= n:
        return None
    arq = CACHE_TILES / fonte / str(z) / f"{x}_{y}.jpg"
    if arq.exists() and arq.stat().st_size > 100:
        try:
            return Image.open(arq).convert("RGB")
        except Exception:
            pass
    url = cfg["url"].format(z=z, x=x, y=y)
    for tentativa in range(3):
        try:
            r = requests.get(url, headers=UA, timeout=timeout)
            if r.status_code == 200 and len(r.content) > 100 and "image" in r.headers.get("content-type", ""):
                arq.parent.mkdir(parents=True, exist_ok=True)
                arq.write_bytes(r.content)
                return Image.open(io.BytesIO(r.content)).convert("RGB")
            if r.status_code in (404, 204):
                return None
        except Exception:
            time.sleep(0.6 * (tentativa + 1))
    return None


def _zoom_tiles_para(cam: Camera, fonte: str) -> int:
    """Menor zoom de tile cuja resolução nativa é <= mpp do canvas supersampleado."""
    z = math.ceil(math.log2((MUNDO_M / 256.0) / cam.mpp_ss))
    return int(max(0, min(z, FONTES_TILES[fonte]["max_z"])))


def pintar_satelite(cam: Camera, fonte: str = "eox", fundo: tuple[int, int, int] = COR_OCEANO,
                    workers: int = 8, progresso: bool = False) -> Image.Image:
    """Retorna imagem RGB (W*ss x H*ss) com os tiles de satélite posicionados pela câmera."""
    if fonte not in FONTES_TILES:
        raise ValueError(f"fonte desconhecida: {fonte!r} (use {list(FONTES_TILES)})")
    z = _zoom_tiles_para(cam, fonte)
    n = 2 ** z
    native_mpp = MUNDO_M / (256.0 * n)          # metros Mercator por pixel do tile
    k = native_mpp / cam.mpp_ss                  # pixels do canvas SS por pixel do tile
    world_px = 256.0 * n
    cx_w = (cam.cx + LIMITE) / MUNDO_M * world_px
    cy_w = (LIMITE - cam.cy) / MUNDO_M * world_px
    x_min = cx_w - (cam.Wc / 2.0) / k
    x_max = cx_w + (cam.Wc / 2.0) / k
    y_min = cy_w - (cam.Hc / 2.0) / k
    y_max = cy_w + (cam.Hc / 2.0) / k
    tx0, tx1 = int(math.floor(x_min / 256.0)), int(math.floor(x_max / 256.0))
    ty0, ty1 = max(0, int(math.floor(y_min / 256.0))), min(n - 1, int(math.floor(y_max / 256.0)))
    tarefas = [(tx % n, ty) for ty in range(ty0, ty1 + 1) for tx in range(tx0, tx1 + 1)]
    if progresso:
        print(f"[tiles] fonte={fonte} z={z} k={k:.3f} tiles={len(tarefas)}", file=sys.stderr)
    canvas = Image.new("RGB", (cam.Wc, cam.Hc), fundo)
    tam = max(1, int(math.ceil(256.0 * k))) + 1
    with ThreadPoolExecutor(max_workers=workers) as ex:
        tiles = list(ex.map(lambda t: _baixar_tile(fonte, z, t[0], t[1]), tarefas))
    for (tx, ty), tile in zip(tarefas, tiles):
        if tile is None:
            continue
        px = int(round((tx * 256.0 - cx_w) * k + cam.Wc / 2.0))
        py = int(round((ty * 256.0 - cy_w) * k + cam.Hc / 2.0))
        tile = tile.resize((tam, tam), Image.Resampling.LANCZOS) if tam != 256 else tile
        canvas.paste(tile, (px, py))
    return canvas


# ----------------------------------------------------------------------------- GeoJSON
def carregar_geojson(caminho: str | Path) -> list[dict]:
    """Lê um GeoJSON (FeatureCollection) e devolve a lista de features com geometria shapely."""
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    feats = []
    for f in dados.get("features", []):
        try:
            g = shape(f["geometry"])
        except Exception:
            continue
        if g.is_empty:
            continue
        props = dict(f.get("properties") or {})
        # enriquece UFs do IBGE (codarea -> uf, nome)
        cod = str(props.get("codarea", ""))
        if cod in UF_POR_CODIGO and "uf" not in props:
            props["uf"], props["nome"] = UF_POR_CODIGO[cod]
        feats.append({"geometry": g, "props": props})
    return feats


def _poligonos(geom):
    """Itera polígonos (exterior + holes) de Polygon/MultiPolygon/GeometryCollection."""
    if geom is None or geom.is_empty:
        return
    gt = geom.geom_type
    if gt == "Polygon":
        yield geom
    elif gt == "MultiPolygon":
        for p in geom.geoms:
            yield p
    elif gt == "GeometryCollection":
        for g in geom.geoms:
            yield from _poligonos(g)


def _coords_px(cam: Camera, coords) -> list[tuple[float, float]]:
    return [cam.para_px_ss(lon, lat) for lon, lat in coords]


def desenhar_geometrias(im: Image.Image, cam: Camera, itens: list[dict]):
    """Desenha várias geometrias numa única camada RGBA e compõe sobre `im`.

    Cada item: {"geometry": shapely_geom, "fill": (r,g,b,a) | None, "outline": (r,g,b,a) | None,
                "width": largura_do_contorno_em_px_finais (padrão 8)}
    """
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for it in itens:
        geom = it["geometry"]
        fill = it.get("fill")
        outline = it.get("outline")
        w = max(1, int(round(it.get("width", 8) * cam.ss)))
        for poly in _poligonos(geom):
            ext = _coords_px(cam, poly.exterior.coords)
            if len(ext) < 3:
                continue
            if fill:
                d.polygon(ext, fill=fill)
                # furos (raro em países/estados): pinta com a cor do fundo não é possível aqui;
                # ignoramos furos pequenos.
            if outline:
                d.line(ext + [ext[0]], fill=outline, width=w, joint="curve")
                # fecha o contorno com bolinhas nas pontas para cantos mais limpos
                r = w / 2.0
                if r >= 1.5:
                    for px, py in (ext[0], ext[-1]):
                        d.ellipse([px - r, py - r, px + r, py + r], fill=outline)
    if im.mode == "RGBA":
        im.alpha_composite(overlay)
    else:
        im.paste(overlay, (0, 0), overlay)


# ----------------------------------------------------------------------------- texto
def fonte(nome: str, tamanho_px: float, peso: int = 700, ss: int = 1) -> ImageFont.FreeTypeFont:
    """Carrega uma fonte de recursos/fontes com tamanho em px finais (x ss) e peso variável."""
    if nome not in FONTES:
        raise ValueError(f"fonte desconhecida: {nome!r} (use {list(FONTES)})")
    arq = FONTES_DIR / FONTES[nome]
    if not arq.exists():
        raise FileNotFoundError(f"fonte ausente: {arq} (rode scripts/instalar_kit_mapa.ps1)")
    ft = ImageFont.truetype(str(arq), int(round(tamanho_px * ss)))
    try:
        axes = ft.get_variation_axes()
    except Exception:
        axes = None
    if axes:
        vals = []
        for ax in axes:
            nm = ax["name"].decode() if isinstance(ax["name"], bytes) else str(ax["name"])
            nml = nm.lower()
            if "weight" in nml:
                vals.append(int(max(ax["minimum"], min(ax["maximum"], peso))))
            elif "optical" in nml and tamanho_px >= 40:
                vals.append(ax["maximum"])
            else:
                vals.append(ax.get("default", 0))
        try:
            ft.set_variation_by_axes(vals)
        except Exception:
            pass
    return ft


def texto(im: Image.Image, xy_final: tuple[float, float], txt: str, *, fonte_nome: str = "anton",
          tamanho: int = 80, peso: int = 700, cor=COR_BRANCO, contorno=COR_PRETO,
          largura_contorno: int = 8, ancora: str = "mm", sombra: int = 5, ss: int = 2):
    """Desenha texto com contorno e sombra. xy_final em pixels finais (1080x1920)."""
    ft = fonte(fonte_nome, tamanho, peso, ss)
    d = ImageDraw.Draw(im)
    x, y = xy_final[0] * ss, xy_final[1] * ss
    sw = int(round(largura_contorno * ss))
    if sombra:
        d.text((x, y + sombra * ss), txt, font=ft, fill=(0, 0, 0, 150), anchor=ancora,
               stroke_width=sw, stroke_fill=(0, 0, 0, 150))
    d.text((x, y), txt, font=ft, fill=cor, anchor=ancora, stroke_width=sw, stroke_fill=contorno)
    return d.textbbox((x, y), txt, font=ft, anchor=ancora, stroke_width=sw)


def legenda(im: Image.Image, linhas: str | list[str], *, y: int = 1500, tamanho: int = 60,
            peso: int = 750, fonte_nome: str = "inter", cor=COR_BRANCO, contorno=COR_PRETO,
            largura_contorno: int = 7, ss: int = 2, entrelinha: float = 1.16) -> int:
    """Legenda queimada centralizada (2 linhas no máximo). y = centro da 1a linha (px finais)."""
    if isinstance(linhas, str):
        linhas = linhas.split("\n")
    ft = fonte(fonte_nome, tamanho, peso, ss)
    d = ImageDraw.Draw(im)
    sw = int(round(largura_contorno * ss))
    x = im.size[0] / 2.0
    passo = tamanho * entrelinha * ss
    y0 = y * ss
    for i, linha in enumerate(linhas):
        yy = y0 + i * passo
        d.text((x + 0, yy + 4 * ss), linha, font=ft, fill=(0, 0, 0, 140), anchor="mm",
               stroke_width=sw, stroke_fill=(0, 0, 0, 140))
        d.text((x, yy), linha, font=ft, fill=cor, anchor="mm", stroke_width=sw, stroke_fill=contorno)
    return int(round(y + (len(linhas) - 1) * tamanho * entrelinha + tamanho * 0.7))


def salvar(im: Image.Image, caminho: str | Path, W: int = 1080, H: int = 1920, qualidade: int = 95) -> Path:
    """Reduz o canvas supersampleado para W x H (LANCZOS) e salva PNG ou JPG."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    final = im.convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    if caminho.suffix.lower() in (".jpg", ".jpeg"):
        final.save(caminho, quality=qualidade)
    else:
        final.save(caminho)
    return caminho


# ----------------------------------------------------------------------------- demo
def procurar_feature(feats: list[dict], **campos) -> dict | None:
    """Acha a 1a feature cujos props batem com todos os campos (case-insensitive)."""
    for f in feats:
        ok = True
        for k, v in campos.items():
            atual = f["props"].get(k)
            if atual is None or str(atual).strip().lower() != str(v).strip().lower():
                ok = False
                break
        if ok:
            return f
    return None


def _baixar_dados_se_faltar():
    if not (DADOS_DIR / "paises_50m.geojson").exists() or not (DADOS_DIR / "brasil_ufs.geojson").exists():
        import baixar_dados
        baixar_dados.main([])


def render_demo(saida: str | Path | None = None, fonte_tiles: str = "eox", ss: int = 2,
                W: int = 1080, H: int = 1920) -> Path:
    """Quadro de demonstração do kit (América do Sul, Brasil em verde/amarelo, Chile em vermelho)."""
    _baixar_dados_se_faltar()
    paises = carregar_geojson(DADOS_DIR / "paises_50m.geojson")
    cam = Camera.enquadrar(-84.0, -57.0, -32.0, 12.0, W=W, H=H,
                           margens=(230, 470, 40, 40), ss=ss)
    base = pintar_satelite(cam, fonte=fonte_tiles, progresso=True).convert("RGBA")

    # países: contorno branco discreto (contexto)
    itens_contexto = [{"geometry": f["geometry"], "fill": None,
                       "outline": (255, 255, 255, 70), "width": 2.5} for f in paises]
    desenhar_geometrias(base, cam, itens_contexto)

    chile = procurar_feature(paises, ADMIN="Chile")
    brasil = procurar_feature(paises, ADMIN="Brazil")
    if chile is None or brasil is None:
        nomes = [f["props"].get("ADMIN") for f in paises][:8]
        raise RuntimeError(f"não achei Brasil/Chile no GeoJSON (props ADMIN? amostra: {nomes})")
    desenhar_geometrias(base, cam, [
        {"geometry": chile["geometry"], "fill": COR_CHILE, "outline": COR_CHILE_CONTORNO, "width": 9},
        {"geometry": brasil["geometry"], "fill": COR_BRASIL, "outline": COR_BRASIL_CONTORNO, "width": 13},
    ])

    # textos de exemplo (estilo das referências: título Anton com contorno, legenda Inter)
    texto(base, (W / 2, 64), "DEMO DO KIT DE MAPAS", fonte_nome="inter", tamanho=30, peso=700,
          cor=(255, 255, 255, 220), contorno=(0, 0, 0, 180), largura_contorno=4, sombra=0, ss=ss)
    texto(base, (W / 2, 140), "SE O BRASIL FOSSE", fonte_nome="anton", tamanho=98,
          cor=COR_BRANCO, largura_contorno=9, ss=ss)
    texto(base, (W / 2, 248), "FININHO COMO O CHILE", fonte_nome="anton", tamanho=92,
          cor=COR_AMARELO, largura_contorno=9, ss=ss)

    legenda(base, "O Chile é essa tripa aqui.", y=1500, tamanho=62, peso=750, ss=ss)
    texto(base, (W / 2, 1586), "4.270 km de comprimento  ·  177 km de largura média",
          fonte_nome="inter", tamanho=36, peso=650, cor=COR_AMARELO, largura_contorno=5,
          sombra=2, ss=ss)
    texto(base, (W / 2, 1862),
          "Satélite: Sentinel-2 cloudless 2020 © EOX IT Services (CC BY 4.0)  ·  Dados: IBGE / Natural Earth",
          fonte_nome="inter", tamanho=20, peso=500, cor=(255, 255, 255, 215),
          contorno=(0, 0, 0, 170), largura_contorno=3, sombra=0, ss=ss)

    destino = Path(saida) if saida else (EXEMPLOS_DIR / "demo_sulamerica.png")
    return salvar(base, destino, W=W, H=H)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Kit de mapas — render de quadros 1080x1920")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("demo", help="gera o quadro de demonstração")
    d.add_argument("--fonte", default="eox", choices=list(FONTES_TILES))
    d.add_argument("--ss", type=int, default=2, help="supersampling (2 = padrão; 1 = rápido)")
    d.add_argument("--saida", default=None)
    args = ap.parse_args(argv)
    if args.cmd == "demo":
        caminho = render_demo(saida=args.saida, fonte_tiles=args.fonte, ss=args.ss)
        print(f"ok {caminho}")


if __name__ == "__main__":
    main()
