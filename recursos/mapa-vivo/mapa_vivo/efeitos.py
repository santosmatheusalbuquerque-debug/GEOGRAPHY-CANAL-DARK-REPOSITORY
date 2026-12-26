# -*- coding: utf-8 -*-
"""Mapa Vivo — efeitos visuais para mapas que mudam de forma, cor, contorno e posição.

Tudo opera em quadros RGBA 1080x1920 (ou qualquer tamanho) e é determinístico:
o mesmo `t` gera sempre o mesmo pixel. As funções de desenho aceitam uma imagem
RGBA e desenham nela; se receberem RGB, devolvem uma RGBA nova (use o retorno).

Módulos de efeito:
  * forma/moldura:  `mascara_forma`, `aplicar_moldura`, `transicao_mascara`
  * cor:            `tonalizar` (alias `colorir`), `PALETAS`
  * contorno:       `desenhar_contorno`, `ContornoAuto`, `rota`, `setas_fluxo`
  * região/foco:    `pintar_regiao`, `spotlight`
  * interação:      `slider_comparacao`, `deslizar_painel`, `mapa_deslizante`
  * marcadores:     `anel`, `radar`, `ripple`, `tooltip`, `carimbo`, `texto`,
                    `texto_escala`
"""
from __future__ import annotations

import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

FONTES_DIR = Path(__file__).resolve().parents[2] / "fontes"
_FONTES = {
    "anton": "Anton-Regular.ttf", "bebas": "BebasNeue-Regular.ttf",
    "oswald": "Oswald-variable.ttf", "montserrat": "Montserrat-variable.ttf",
    "inter": "Inter-variable.ttf",
}

AMARELO = (255, 212, 0)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (238, 72, 62)
CIANO = (86, 214, 255)
LARANJA = (255, 135, 60)

FORMAS = ("retangulo", "portal", "hexagono", "circulo", "elipse", "escudo",
          "bandeira", "papel", "losango", "faixa")

# paleta -> (escuro, claro, meio opcional)
PALETAS = {
    "noite": ((4, 9, 24), (72, 118, 190), (16, 36, 78)),
    "ambar": ((24, 10, 2), (255, 214, 128), (120, 62, 16)),
    "sepia": ((36, 24, 14), (246, 226, 188), (140, 104, 68)),
    "ciano": ((2, 16, 28), (196, 242, 255), (18, 74, 102)),
    "magenta": ((24, 4, 28), (255, 206, 242), (96, 30, 96)),
    "verde": ((4, 20, 12), (204, 246, 204), (26, 86, 50)),
    "carmim": ((28, 4, 8), (255, 204, 192), (118, 30, 28)),
    "gelo": ((10, 16, 28), (238, 246, 255), (86, 104, 130)),
    "lavanda": ((12, 8, 32), (228, 216, 255), (78, 60, 140)),
    "padrao": None,
}


# ----------------------------------------------------------------------------- utilitários
def _cor(c, alpha: int | None = None) -> tuple[int, int, int, int]:
    if isinstance(c, str):
        c = c.lstrip("#")
        c = tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    c = tuple(int(max(0, min(255, v))) for v in c)
    if len(c) == 3:
        return (c[0], c[1], c[2], 255 if alpha is None else int(alpha))
    if alpha is None:
        return c
    return (c[0], c[1], c[2], int(alpha))


def fonte(nome: str = "anton", tamanho: int = 64, peso: int | None = None) -> ImageFont.ImageFont:
    """Fonte do repositório em px finais (fallback: fonte padrão do Pillow)."""
    arq = FONTES_DIR / _FONTES.get(nome, _FONTES["anton"])
    try:
        ft = ImageFont.truetype(str(arq), int(round(tamanho)))
        if peso is not None:
            try:
                eixos = ft.get_variation_axes()
                vals = []
                for ax in eixos:
                    nm = (ax["name"].decode() if isinstance(ax["name"], bytes) else str(ax["name"])).lower()
                    vals.append(max(ax["minimum"], min(ax["maximum"], peso)) if "weight" in nm
                                else ax.get("default", 0))
                ft.set_variation_by_axes(vals)
            except Exception:
                pass
        return ft
    except Exception:
        try:
            return ImageFont.load_default(size=int(round(tamanho)))
        except Exception:
            return ImageFont.load_default()


def _rgba(im: Image.Image) -> Image.Image:
    return im if im.mode == "RGBA" else im.convert("RGBA")


def _aplicar(im: Image.Image, camada: Image.Image, pos: tuple[int, int] = (0, 0)) -> Image.Image:
    base = _rgba(im)
    if pos == (0, 0) and camada.size == base.size:
        base.alpha_composite(camada)
    else:
        base.alpha_composite(camada, dest=pos)
    return base


def _vazio(size: tuple[int, int]) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    ov = Image.new("RGBA", size, (0, 0, 0, 0))
    return ov, ImageDraw.Draw(ov)


def _suave(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


# ----------------------------------------------------------------------------- formas / molduras
def pontos_forma(size: tuple[int, int], forma: str = "hexagono", margem: int = 0,
                 seed: int = 0) -> list[tuple[float, float]]:
    """Vértices (px) de uma máscara de forma. `margem` afasta a forma da borda."""
    W, H = size
    m = max(0, int(margem))
    x0, y0, x1, y1 = m, m, W - m, H - m
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    if forma in ("retangulo", "portal"):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if forma in ("circulo", "elipse"):
        rx, ry = (w / 2.0, h / 2.0) if forma == "elipse" else (min(w, h) / 2.0, min(w, h) / 2.0)
        return [(cx + rx * math.cos(2 * math.pi * i / 72), cy + ry * math.sin(2 * math.pi * i / 72))
                for i in range(72)]
    if forma == "hexagono":
        # hexágono vertical (pontas em cima/baixo), inscrito no retângulo
        return [(cx, y0), (x1, y0 + h * 0.25), (x1, y0 + h * 0.75), (cx, y1),
                (x0, y0 + h * 0.75), (x0, y0 + h * 0.25)]
    if forma == "losango":
        return [(cx, y0), (x1, cy), (cx, y1), (x0, cy)]
    if forma == "escudo":
        pts = [(x0 + w * 0.06, y0), (x1 - w * 0.06, y0), (x1, y0 + h * 0.08), (x1, y0 + h * 0.62)]
        for i in range(1, 13):
            u = i / 12.0
            bx = (1 - u) ** 2 * (x1) + 2 * (1 - u) * u * (x1 - w * 0.14) + u * u * cx
            by = (1 - u) ** 2 * (y0 + h * 0.62) + 2 * (1 - u) * u * (y0 + h * 0.86) + u * u * y1
            pts.append((bx, by))
        for i in range(1, 13):
            u = i / 12.0
            bx = (1 - u) ** 2 * cx + 2 * (1 - u) * u * (x0 + w * 0.14) + u * u * (x0)
            by = (1 - u) ** 2 * y1 + 2 * (1 - u) * u * (y0 + h * 0.86) + u * u * (y0 + h * 0.62)
            pts.append((bx, by))
        pts += [(x0, y0 + h * 0.62), (x0, y0 + h * 0.08)]
        return pts
    if forma == "bandeira":
        pts = [(x0, y0), (x1, y0), (x1, y0 + h * 0.82)]
        passos = 24
        for i in range(passos, -1, -1):
            u = i / passos
            onda = math.sin(u * math.pi * 3.0 + 0.4) * h * 0.055
            pts.append((x0 + w * u, y0 + h * 0.80 + onda))
        return pts
    if forma == "faixa":
        return [(x0 + w * 0.16, y0), (x1, y0), (x1 - w * 0.16, y1), (x0, y1)]
    if forma == "papel":
        rnd = random.Random(seed * 9973 + 17)
        passos = 9
        jx, jy = w * 0.045, h * 0.03
        pts: list[tuple[float, float]] = []
        for i in range(passos):
            pts.append((x0 + w * i / passos + rnd.uniform(-jx, jx), y0 + rnd.uniform(-jy, jy * 0.5)))
        for i in range(passos):
            pts.append((x1 + rnd.uniform(-jx * 0.5, jx), y0 + h * i / passos + rnd.uniform(-jy, jy)))
        for i in range(passos):
            pts.append((x1 - w * i / passos + rnd.uniform(-jx, jx), y1 + rnd.uniform(-jy * 0.5, jy)))
        for i in range(passos):
            pts.append((x0 + rnd.uniform(-jx * 0.5, jx), y1 - h * i / passos + rnd.uniform(-jy, jy)))
        # recorte/clip aos limites do quadro, com folga
        pts = [(max(2.0, min(W - 2.0, px)), max(2.0, min(H - 2.0, py))) for px, py in pts]
        return pts
    raise ValueError(f"forma desconhecida: {forma!r} (use {FORMAS})")


def mascara_forma(size: tuple[int, int], forma: str = "hexagono", margem: int = 0,
                  feather: int = 0, seed: int = 0) -> Image.Image:
    """Máscara L (0–255) da forma escolhida, opcionalmente suavizada (feather em px)."""
    W, H = size
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    if forma == "portal":
        r = max(0, int(min(W, H) * 0.035))
        d.rounded_rectangle((margem, margem, W - margem, H - margem), radius=r, fill=255)
    else:
        d.polygon(pontos_forma(size, forma, margem, seed), fill=255)
    if feather and feather > 0:
        m = m.filter(ImageFilter.GaussianBlur(float(feather)))
    return m


def _contorno_forma_mask(size: tuple[int, int], forma: str, margem: int, largura: int) -> Image.Image:
    """Máscara L só do traço da moldura (para a borda da forma)."""
    W, H = size
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    if forma == "portal":
        r = max(0, int(min(W, H) * 0.035))
        d.rounded_rectangle((margem, margem, W - margem, H - margem), radius=r, outline=255, width=largura)
    else:
        pts = pontos_forma(size, forma, margem)
        d.line(pts + [pts[0]], fill=255, width=largura, joint="curve")
    return m


def aplicar_moldura(im: Image.Image, forma: str = "hexagono", fundo=(8, 12, 20),
                    margem: int = 0, feather: int = 12, cor_borda=None, largura_borda: int = 0,
                    sombra: bool = True, seed: int = 0) -> Image.Image:
    """Recorta o mapa na forma, troca o fundo e desenha borda/sombra. Devolve RGBA."""
    im = _rgba(im)
    size = im.size
    mask = mascara_forma(size, forma, margem, feather, seed)
    if isinstance(fundo, Image.Image):
        base = fundo.convert("RGBA").resize(size) if fundo.size != size else fundo.convert("RGBA").copy()
    else:
        base = Image.new("RGBA", size, _cor(fundo))
    if sombra:
        sh = Image.new("RGBA", size, (0, 0, 0, 0))
        sm = ImageChops.offset(mask, 0, 14).filter(ImageFilter.GaussianBlur(16))
        sm = sm.point(lambda v: int(v * 0.55))
        preto = Image.new("RGBA", size, (0, 0, 0, 255))
        preto.putalpha(sm)
        sh.alpha_composite(preto)
        base.alpha_composite(sh)
    recorte = im.copy()
    alfa = ImageChops.multiply(im.getchannel("A") if im.mode == "RGBA" else Image.new("L", size, 255), mask)
    recorte.putalpha(alfa)
    base.alpha_composite(recorte)
    if cor_borda is not None and largura_borda > 0:
        cm = _contorno_forma_mask(size, forma, margem, largura_borda)
        borda = Image.new("RGBA", size, _cor(cor_borda))
        borda.putalpha(cm)
        base.alpha_composite(borda)
    return base


# ----------------------------------------------------------------------------- cor
def tonalizar(im: Image.Image, paleta: str = "noite", forca: float = 0.68,
              escuro: float = 0.0, dessat: float = 0.0) -> Image.Image:
    """Aplica paleta (duotone) + escurecimento/dessaturação. Devolve RGBA."""
    rgb = im.convert("RGB")
    if paleta in (None, "", "padrao", "original"):
        out = rgb
    else:
        if paleta not in PALETAS:
            raise ValueError(f"paleta desconhecida: {paleta!r} (use {list(PALETAS)})")
        esc, cla, mid = PALETAS[paleta]
        cinza = ImageOps.grayscale(rgb)
        duo = ImageOps.colorize(cinza, black=esc, white=cla, mid=mid)
        out = Image.blend(rgb, duo, max(0.0, min(1.0, forca)))
    if dessat > 0:
        out = ImageEnhance.Color(out).enhance(max(0.0, 1.0 - dessat))
    if escuro > 0:
        out = ImageEnhance.Brightness(out).enhance(max(0.0, 1.0 - escuro))
    return out.convert("RGBA")


colorir = tonalizar


# ----------------------------------------------------------------------------- texto e marcadores
def texto(im: Image.Image, centro: tuple[float, float], txt: str, tamanho: int = 72,
          cor=BRANCO, contorno=PRETO, largura_contorno: int = 7, fonte_nome: str = "anton",
          alpha: int = 255, sombra: int = 4, anchor: str = "mm", peso: int | None = None) -> Image.Image:
    """Texto com contorno e sombra, centralizado em `centro` (px do quadro)."""
    if alpha <= 0 or not txt:
        return _rgba(im)
    camada, d = _vazio(im.size)
    ft = fonte(fonte_nome, tamanho, peso)
    x, y = float(centro[0]), float(centro[1])
    sw = int(largura_contorno)
    a = int(max(0, min(255, alpha)))
    if sombra:
        d.text((x, y + sombra), txt, font=ft, fill=(0, 0, 0, int(a * 0.55)), anchor=anchor,
               stroke_width=sw, stroke_fill=(0, 0, 0, int(a * 0.55)))
    d.text((x, y), txt, font=ft, fill=_cor(cor, a), anchor=anchor, stroke_width=sw,
           stroke_fill=_cor(contorno, a))
    return _aplicar(im, camada)


def texto_escala(im: Image.Image, centro: tuple[float, float], txt: str, tamanho: int = 84,
                 cor=BRANCO, contorno=PRETO, largura_contorno: int = 7, alpha: int = 255,
                 escala: float = 1.0, fonte_nome: str = "anton", sombra: int = 4) -> Image.Image:
    """Texto com 'pop' de escala em torno do centro (escala 1.0 = tamanho nominal)."""
    if alpha <= 0 or not txt:
        return _rgba(im)
    e = max(0.1, escala)
    camada, d = _vazio(im.size)
    ft = fonte(fonte_nome, max(8, int(round(tamanho * e))))
    x, y = float(centro[0]), float(centro[1])
    sw = max(1, int(round(largura_contorno * e)))
    a = int(max(0, min(255, alpha)))
    if sombra:
        d.text((x, y + sombra), txt, font=ft, fill=(0, 0, 0, int(a * 0.55)), anchor="mm",
               stroke_width=sw, stroke_fill=(0, 0, 0, int(a * 0.55)))
    d.text((x, y), txt, font=ft, fill=_cor(cor, a), anchor="mm", stroke_width=sw,
           stroke_fill=_cor(contorno, a))
    return _aplicar(im, camada)


def _quebrar(txt: str, ft, largura_max: int, d: ImageDraw.ImageDraw) -> list[str]:
    linhas: list[str] = []
    for par in txt.split("\n"):
        atual = ""
        for pal in par.split():
            teste = (atual + " " + pal).strip()
            if not atual or d.textlength(teste, font=ft) <= largura_max:
                atual = teste
            else:
                linhas.append(atual)
                atual = pal
        linhas.append(atual)
    return linhas


def tooltip(im: Image.Image, centro: tuple[float, float], txt: str, *, ancora: tuple[float, float] | None = None,
            tamanho: int = 34, largura_max: int = 560, cor_fundo=(16, 20, 28), alpha_fundo: int = 238,
            cor_texto=BRANCO, cor_borda=(255, 255, 255), fonte_nome: str = "inter", peso: int = 750,
            raio: int = 18, alpha: int = 255, seta: bool = True) -> Image.Image:
    """Caixa de anotação com quebra automática e seta opcional até `ancora` (ponto no mapa)."""
    if alpha <= 0 or not txt:
        return _rgba(im)
    a = max(0, min(255, int(alpha)))
    tmp, td = _vazio((8, 8))
    ft = fonte(fonte_nome, tamanho, peso)
    linhas = _quebrar(txt, ft, largura_max, td)
    caixa = td.multiline_textbbox((0, 0), "\n".join(linhas), font=ft, spacing=int(tamanho * 0.2))
    lw, lh = caixa[2] - caixa[0], caixa[3] - caixa[1]
    pad_x, pad_y = int(tamanho * 0.7), int(tamanho * 0.5)
    bw, bh = lw + pad_x * 2, lh + pad_y * 2
    x0 = int(centro[0] - bw / 2)
    y0 = int(centro[1] - bh / 2)
    camada, d = _vazio(im.size)
    if ancora is not None and seta:
        ax, ay = ancora
        # ponto da caixa mais próximo da âncora
        bx = min(max(ax, x0 + raio), x0 + bw - raio)
        by = min(max(ay, y0), y0 + bh)
        d.line((bx, by, ax, ay), fill=_cor(cor_borda, int(a * 0.95)), width=5)
        d.ellipse((ax - 9, ay - 9, ax + 9, ay + 9), fill=_cor(cor_borda, a))
    sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle((x0 + 4, y0 + 8, x0 + bw + 4, y0 + bh + 8), radius=raio,
                                             fill=(0, 0, 0, int(a * 0.45)))
    camada.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(camada)
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=raio, fill=_cor(cor_fundo, int(alpha_fundo * a / 255)),
                        outline=_cor(cor_borda, a), width=4)
    tx, ty = x0 + pad_x - caixa[0], y0 + pad_y - caixa[1]
    for i, linha in enumerate(linhas):
        d.text((tx, ty + i * tamanho * 1.2), linha, font=ft, fill=_cor(cor_texto, a))
    return _aplicar(im, camada)


def carimbo(im: Image.Image, centro: tuple[float, float], txt: str, *, cor=(214, 48, 48),
            rot: float = -6.0, tam: int = 60, alpha: int = 255, fonte_nome: str = "anton",
            fundo=(255, 255, 255), alpha_fundo: int = 235, contorno: bool = True) -> Image.Image:
    """Carimbo inclinado (estilo etiqueta de arquivo) centralizado em `centro`."""
    if alpha <= 0 or not txt:
        return _rgba(im)
    ft = fonte(fonte_nome, tam)
    tmp = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    bb = td.textbbox((0, 0), txt, font=ft)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = int(tam * 0.42), int(tam * 0.22)
    bw, bh = tw + pad_x * 2, th + pad_y * 2 + 6
    selo = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    sd = ImageDraw.Draw(selo)
    sd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=int(tam * 0.14), fill=_cor(fundo, alpha_fundo),
                         outline=_cor(cor, 255), width=max(4, tam // 10))
    sd.text(((bw - tw) / 2 - bb[0], (bh - th) / 2 - bb[1] - 1), txt, font=ft, fill=_cor(cor, 255))
    selo = selo.rotate(rot, resample=Image.Resampling.BICUBIC, expand=True)
    if alpha < 255:
        al = selo.getchannel("A").point(lambda v: int(v * alpha / 255))
        selo.putalpha(al)
    camada, _ = _vazio(im.size)
    px, py = int(centro[0] - selo.width / 2), int(centro[1] - selo.height / 2)
    camada.alpha_composite(selo, dest=(max(0, px), max(0, py)))
    return _aplicar(im, camada)


def anel(im: Image.Image, centro: tuple[float, float], raio: float, cor=AMARELO, largura: int = 6,
         inicio: float = 0.0, fim: float = 360.0, alpha: int = 255,
         preenchimento=None) -> Image.Image:
    """Anel ou arco (graus; 0 = topo, sentido horário)."""
    camada, d = _vazio(im.size)
    cx, cy = centro
    caixa = (cx - raio, cy - raio, cx + raio, cy + raio)
    if preenchimento is not None:
        d.ellipse(caixa, fill=_cor(preenchimento, alpha))
    if abs((fim - inicio) % 360) < 1e-6 or abs(fim - inicio) >= 360:
        d.ellipse(caixa, outline=_cor(cor, alpha), width=largura)
    else:
        d.arc(caixa, inicio - 90.0, fim - 90.0, fill=_cor(cor, alpha), width=largura)
    return _aplicar(im, camada)


def radar(im: Image.Image, centro: tuple[float, float], t: float, *, cor=AMARELO,
          r0: float = 24.0, r1: float = 110.0, vel: float = 1.3, a_max: int = 220,
          n: int = 2, largura: int = 6) -> Image.Image:
    """Anéis concêntricos pulsantes (alvo/radar) determinísticos em t."""
    camada, d = _vazio(im.size)
    cx, cy = centro
    for k in range(n):
        p = (t * vel + k / n) % 1.0
        r = r0 + (r1 - r0) * p
        a = int(a_max * (1.0 - p) ** 1.4)
        if a <= 2:
            continue
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=_cor(cor, a), width=largura)
    rp = max(5.0, r0 * 0.28)
    d.ellipse((cx - rp, cy - rp, cx + rp, cy + rp), fill=_cor(cor, min(255, a_max + 20)),
              outline=_cor(PRETO, 180), width=2)
    return _aplicar(im, camada)


def ripple(im: Image.Image, centro: tuple[float, float], t: float, t0: float = 0.0, *, cor=AMARELO,
           r0: float = 14.0, r1: float = 96.0, dur: float = 1.1, n: int = 3, largura: int = 6,
           a_max: int = 220) -> Image.Image:
    """Ondas de choque curtas disparadas em t0 (para clique, impacto, chegada)."""
    dt = t - t0
    if dt < 0 or dt > dur:
        return _rgba(im)
    camada, d = _vazio(im.size)
    cx, cy = centro
    for k in range(n):
        p = dt / dur - k * 0.18
        if not (0.0 <= p <= 1.0):
            continue
        r = r0 + (r1 - r0) * p
        a = int(a_max * (1.0 - p) ** 1.2)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=_cor(cor, a), width=largura)
    return _aplicar(im, camada)


# ----------------------------------------------------------------------------- contornos e rotas
def _densificar(pontos: list[tuple[float, float]], fechado: bool, passo: float) -> list[tuple[float, float]]:
    if len(pontos) < 2:
        return list(pontos)
    seq = list(pontos) + ([pontos[0]] if fechado else [])
    saida = [seq[0]]
    acc = 0.0
    for (x0, y0), (x1, y1) in zip(seq, seq[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        if seg <= 1e-9:
            continue
        d = passo - acc
        while d < seg:
            u = d / seg
            saida.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
            d += passo
        acc = seg - (d - passo)
        if acc >= passo - 1e-9:
            acc = acc % passo
    if math.hypot(saida[-1][0] - seq[-1][0], saida[-1][1] - seq[-1][1]) > 1e-6:
        saida.append(seq[-1])
    return saida


def _traco(d: ImageDraw.ImageDraw, pts: list[tuple[float, float]], cor, largura: int,
           progresso: float, tracejado: float, marcha: float, fechado: bool) -> tuple[float, float] | None:
    """Desenha polilinha (progressiva e/ou tracejada). Devolve a ponta (x,y) se houver."""
    if len(pts) < 2 or progresso <= 0:
        return None
    passo = max(3.0, min(10.0, largura * 0.75))
    seq = list(pts) + ([pts[0]] if fechado else [])
    denso = _densificar(seq, False, passo)
    n = max(2, int(round(len(denso) * min(1.0, progresso))))
    usado = denso[:n]
    r = largura / 2.0
    if tracejado <= 0:
        d.line(usado, fill=cor, width=largura, joint="curve")
        for px, py in (usado[0], usado[-1]):
            d.ellipse((px - r, py - r, px + r, py + r), fill=cor)
    else:
        periodo = float(tracejado)
        tam_on = periodo * 0.62
        dist = 0.0
        for (x0, y0), (x1, y1) in zip(usado, usado[1:]):
            seg = math.hypot(x1 - x0, y1 - y0)
            if seg <= 1e-9:
                continue
            fase = (dist + marcha) % periodo
            if fase < tam_on:
                d.line((x0, y0, x1, y1), fill=cor, width=largura)
                d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), fill=cor)
            dist += seg
    return usado[-1]


def desenhar_contorno(im: Image.Image, pontos: list[tuple[float, float]], cor=AMARELO, *,
                      largura: int = 6, progresso: float = 1.0, fechado: bool = True,
                      tracejado: float = 0.0, marcha: float = 0.0, brilho: bool = True,
                      alpha: int = 255, fracao_traco: float = 0.62) -> Image.Image:
    """Contorno progressivo e/ou 'formiga' (tracejado animado por `marcha`)."""
    if alpha <= 0 or not pontos:
        return _rgba(im)
    c = _cor(cor, alpha)
    camada, _ = _vazio(im.size)
    if brilho:
        gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        _traco(gd, [(float(x), float(y)) for x, y in pontos], _cor(cor, int(alpha * 0.45)),
               max(2, int(largura * 3.2)), progresso, tracejado, marcha, fechado)
        camada.alpha_composite(gl.filter(ImageFilter.GaussianBlur(max(2, largura * 1.6))))
    d = ImageDraw.Draw(camada)
    if fechado and progresso >= 1.0 - 1e-6 and len(pontos) > 2 and tracejado > 0:
        # fecha o contorno tracejado de forma contínua
        pass
    _traco(d, [(float(x), float(y)) for x, y in pontos], c, largura, max(0.0, min(1.0, progresso)),
           tracejado, marcha, fechado)
    return _aplicar(im, camada)


def _poligonos(geom):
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


def poligonos_px(cam, geom) -> list[list[tuple[float, float]]]:
    """Coordenadas (lon,lat) de uma geometria shapely -> lista de polígonos em px finais."""
    saida = []
    for poly in _poligonos(geom):
        pts = [cam.para_px(lon, lat) for lon, lat in poly.exterior.coords]
        if len(pts) >= 3:
            saida.append(pts)
    return saida


def maior_poligono_px(cam, geom) -> list[tuple[float, float]]:
    """Polígono de maior área em px (bom para contorno progressivo de países/UFs)."""
    polys = poligonos_px(cam, geom)
    if not polys:
        return []

    def area(pts):
        s = 0.0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            s += x0 * y1 - x1 * y0
        return abs(s) / 2.0

    return max(polys, key=area)


def desenhar_contorno_geom(im: Image.Image, cam, geom, cor=AMARELO, **kw) -> Image.Image:
    """Igual a `desenhar_contorno`, mas a partir de uma geometria shapely + Camera do kit."""
    pts = maior_poligono_px(cam, geom)
    return desenhar_contorno(im, pts, cor, **kw)


class ContornoAuto:
    """Contorno progressivo + pulsante de uma geometria, com API de quadro.

    Exemplo:
        contorno = ContornoAuto(geom_ap, cor=AMARELO, duracao=1.2, tracejado=26)
        contorno.desenhar(frame, cam, t)          # desenha progresso e marcha em t
    """

    def __init__(self, geom, *, cor=AMARELO, largura: int = 6, duracao: float = 1.1,
                 atraso: float = 0.0, tracejado: float = 26.0, fechado: bool = True,
                 brilho: bool = True, alpha: int = 255, velocidade_marcha: float = 70.0):
        self.geom = geom
        self.cor = cor
        self.largura = largura
        self.duracao = max(0.05, duracao)
        self.atraso = atraso
        self.tracejado = tracejado
        self.fechado = fechado
        self.brilho = brilho
        self.alpha = alpha
        self.velocidade_marcha = velocidade_marcha

    def progresso(self, t: float) -> float:
        p = max(0.0, min(1.0, (t - self.atraso) / self.duracao))
        return 1.0 - (1.0 - p) ** 3

    def desenhar(self, im: Image.Image, cam, t: float, cor=None, alpha: int | None = None) -> Image.Image:
        if t < self.atraso:
            return _rgba(im)
        pts = maior_poligono_px(cam, self.geom)
        return desenhar_contorno(im, pts, self.cor if cor is None else cor, largura=self.largura,
                                 progresso=self.progresso(t), fechado=self.fechado,
                                 tracejado=self.tracejado, marcha=t * self.velocidade_marcha,
                                 brilho=self.brilho, alpha=self.alpha if alpha is None else alpha)


def ponto_na_polilinha(pontos: list[tuple[float, float]], frac: float) -> tuple[float, float, float]:
    """(x, y, ângulo em radianos) do ponto a `frac` (0..1) do comprimento da polilinha."""
    if not pontos:
        return (0.0, 0.0, 0.0)
    seq = list(pontos)
    comp = [0.0]
    for (x0, y0), (x1, y1) in zip(seq, seq[1:]):
        comp.append(comp[-1] + math.hypot(x1 - x0, y1 - y0))
    total = comp[-1]
    if total <= 1e-9 or len(seq) < 2:
        return (seq[0][0], seq[0][1], 0.0)
    alvo = max(0.0, min(1.0, frac)) * total
    for i in range(1, len(seq)):
        if comp[i] >= alvo or i == len(seq) - 1:
            seg = comp[i] - comp[i - 1]
            u = 0.0 if seg <= 1e-9 else (alvo - comp[i - 1]) / seg
            x0, y0 = seq[i - 1]
            x1, y1 = seq[i]
            return (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, math.atan2(y1 - y0, x1 - x0))
    return (seq[-1][0], seq[-1][1], 0.0)


def _cabeca_seta(d: ImageDraw.ImageDraw, x: float, y: float, ang: float, tam: float, cor, largura: int):
    ponta = (x + math.cos(ang) * tam, y + math.sin(ang) * tam)
    esq = (x + math.cos(ang + 2.5) * tam, y + math.sin(ang + 2.5) * tam)
    dir_ = (x + math.cos(ang - 2.5) * tam, y + math.sin(ang - 2.5) * tam)
    d.polygon([ponta, esq, dir_], fill=cor)
    d.line([esq, ponta, dir_], fill=cor, width=max(2, largura // 2), joint="curve")


def rota(im: Image.Image, pontos: list[tuple[float, float]], cor=AMARELO, *, progresso: float = 1.0,
         largura: int = 8, seta: bool = True, tracejado: float = 0.0, brilho: bool = True,
         marcha: float = 0.0, alpha: int = 255) -> Image.Image:
    """Rota progressiva com ponta de seta (não fecha o traçado)."""
    if alpha <= 0 or len(pontos) < 2 or progresso <= 0:
        return _rgba(im)
    base = desenhar_contorno(im, pontos, cor, largura=largura, progresso=progresso, fechado=False,
                             tracejado=tracejado, marcha=marcha, brilho=brilho, alpha=alpha)
    if seta:
        camada, d = _vazio(im.size)
        p = max(0.0, min(1.0, progresso))
        x, y, ang = ponto_na_polilinha(pontos, p)
        _cabeca_seta(d, x, y, ang, tam=max(18.0, largura * 2.8), cor=_cor(cor, alpha), largura=largura)
        base = _aplicar(base, camada)
    return base


def setas_fluxo(im: Image.Image, pontos: list[tuple[float, float]], cor=AMARELO, *, t: float = 0.0,
                n: int = 5, velocidade: float = 0.35, tamanho: float = 20.0, largura: int = 6,
                alpha: int = 255, linha_fundo: int = 70) -> Image.Image:
    """Chevrons em movimento ao longo de uma polilinha (fluxo/rota viva)."""
    if alpha <= 0 or len(pontos) < 2:
        return _rgba(im)
    base = desenhar_contorno(im, pontos, cor, largura=max(3, largura - 2), progresso=1.0, fechado=False,
                             brilho=False, alpha=min(alpha, linha_fundo))
    camada, d = _vazio(im.size)
    for k in range(n):
        frac = (t * velocidade + k / max(1, n)) % 1.0
        x, y, ang = ponto_na_polilinha(pontos, frac)
        cos_a, sin_a = math.cos(ang), math.sin(ang)
        for sinal in (-1, 1):
            a2 = ang + math.pi + sinal * 0.62
            d.line((x, y, x + math.cos(a2) * tamanho, y + math.sin(a2) * tamanho),
                   fill=_cor(cor, alpha), width=largura)
    return _aplicar(base, camada)


# ----------------------------------------------------------------------------- região e foco
def pintar_regiao(im: Image.Image, cam, geom, *, cor=AMARELO, alpha: int = 110,
                  contorno=AMARELO, largura_contorno: int = 6, progresso: float = 1.0,
                  preenchimento: bool = True, fechado: bool = True, tracejado: float = 0.0,
                  marcha: float = 0.0) -> Image.Image:
    """Destaca uma região (UF/país): preenchimento translúcido + contorno progressivo."""
    if alpha <= 0 and contorno is None:
        return _rgba(im)
    polys = poligonos_px(cam, geom)
    base = _rgba(im)
    if preenchimento and progresso > 0:
        a = int(alpha * min(1.0, progresso / 0.3))
        if a > 0:
            camada, d = _vazio(im.size)
            for pts in polys:
                d.polygon(pts, fill=_cor(cor, a))
            base = _aplicar(base, camada)
    if contorno is not None and progresso > 0:
        for pts in polys:
            base = desenhar_contorno(base, pts, contorno, largura=largura_contorno, progresso=progresso,
                                     fechado=fechado, tracejado=tracejado, marcha=marcha)
    return base


def spotlight(im: Image.Image, centro: tuple[float, float], raio: float, *, forca: float = 0.65,
              suavidade: float = 0.35, cor_foco=None) -> Image.Image:
    """Escurece o entorno do círculo de raio `raio` (luz sobre o ponto explicado)."""
    base = _rgba(im)
    arr = np.asarray(base.convert("RGB"), dtype=np.float32)
    H, W = arr.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.sqrt((xx - centro[0]) ** 2 + (yy - centro[1]) ** 2)
    r0 = raio * (1.0 - suavidade)
    r1 = raio * (1.0 + suavidade)
    dentro = np.clip((r1 - dist) / max(1e-6, r1 - r0), 0.0, 1.0)
    dentro = dentro * dentro * (3 - 2 * dentro)
    fator = 1.0 - forca * (1.0 - dentro)
    arr = arr * fator[..., None]
    if cor_foco is not None:
        cf = np.array(_cor(cor_foco)[:3], dtype=np.float32)
        w = (1.0 - dentro) * 0.25
        arr = arr * (1 - w[..., None]) + cf * w[..., None]
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    out = Image.fromarray(arr).convert("RGBA")
    if out.size == base.size:
        out.putalpha(base.getchannel("A"))
    return out


# ----------------------------------------------------------------------------- interação / câmera
def slider_comparacao(im_a: Image.Image, im_b: Image.Image, pos: float = 0.5, *, eixo: str = "x",
                      divisor: bool = True, cor=AMARELO, largura: int = 8, raio: int = 34,
                      alpha: int = 255) -> Image.Image:
    """Composição A|B controlada por `pos` (0..1): o 'antes' e o 'depois' na mesma tela."""
    a, b = _rgba(im_a), _rgba(im_b)
    if a.size != b.size:
        b = b.resize(a.size, Image.Resampling.LANCZOS)
    W, H = a.size
    p = max(0.0, min(1.0, pos))
    out = a.copy()
    if eixo == "x":
        xc = int(round(W * p))
        if xc < W:
            faixa = b.crop((xc, 0, W, H))
            out.alpha_composite(faixa, dest=(xc, 0))
        if divisor and alpha > 0:
            camada, d = _vazio((W, H))
            c = _cor(cor, alpha)
            d.line((xc, 0, xc, H), fill=_cor(PRETO, int(alpha * 0.6)), width=largura + 6)
            d.line((xc, 0, xc, H), fill=c, width=largura)
            cy = H // 2
            d.ellipse((xc - raio, cy - raio, xc + raio, cy + raio), fill=c, outline=_cor(PRETO, alpha), width=4)
            aw, ah = raio * 0.38, raio * 0.42
            d.polygon([(xc - aw * 1.5, cy), (xc - aw * 0.3, cy - ah), (xc - aw * 0.3, cy + ah)], fill=_cor(PRETO, alpha))
            d.polygon([(xc + aw * 1.5, cy), (xc + aw * 0.3, cy - ah), (xc + aw * 0.3, cy + ah)], fill=_cor(PRETO, alpha))
            out.alpha_composite(camada)
    else:
        yc = int(round(H * p))
        if yc < H:
            faixa = b.crop((0, yc, W, H))
            out.alpha_composite(faixa, dest=(0, yc))
        if divisor and alpha > 0:
            camada, d = _vazio((W, H))
            c = _cor(cor, alpha)
            d.line((0, yc, W, yc), fill=_cor(PRETO, int(alpha * 0.6)), width=largura + 6)
            d.line((0, yc, W, yc), fill=c, width=largura)
            cx = W // 2
            d.ellipse((cx - raio, yc - raio, cx + raio, yc + raio), fill=c, outline=_cor(PRETO, alpha), width=4)
            aw, ah = raio * 0.42, raio * 0.38
            d.polygon([(cx, yc - ah * 1.5), (cx - aw, yc - ah * 0.3), (cx + aw, yc - ah * 0.3)], fill=_cor(PRETO, alpha))
            d.polygon([(cx, yc + ah * 1.5), (cx - aw, yc + ah * 0.3), (cx + aw, yc + ah * 0.3)], fill=_cor(PRETO, alpha))
            out.alpha_composite(camada)
    return out


def deslizar_painel(im_base: Image.Image, painel: Image.Image, progresso: float = 0.5, *,
                    direcao: str = "esquerda", sombra: bool = True, fundo_painel=(10, 14, 22)) -> Image.Image:
    """Painel/camada que entra deslizando sobre a base. progresso 0 = fora, 1 = encaixado.

    `direcao` indica de onde o painel entra: 'esquerda', 'direita', 'cima', 'baixo'.
    `painel` deve ter o mesmo tamanho do quadro; pixels transparentes deixam a base aparecer.
    """
    base = _rgba(im_base)
    pn = _rgba(painel)
    if pn.size != base.size:
        pn = pn.resize(base.size, Image.Resampling.LANCZOS)
    W, H = base.size
    p = max(0.0, min(1.0, progresso))
    off = {
        "esquerda": (-int(round((1 - p) * W)), 0),
        "direita": (int(round((1 - p) * W)), 0),
        "cima": (0, -int(round((1 - p) * H))),
        "baixo": (0, int(round((1 - p) * H))),
    }.get(direcao, (-int(round((1 - p) * W)), 0))
    if p <= 0:
        return base
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    if sombra:
        sm = pn.getchannel("A").filter(ImageFilter.GaussianBlur(18))
        sh = Image.new("RGBA", base.size, (0, 0, 0, 255))
        sh.putalpha(sm.point(lambda v: int(v * 0.5)))
        camada.alpha_composite(sh, dest=(off[0] + (10 if off[0] <= 0 else -10),
                                         off[1] + (10 if off[1] <= 0 else -10)))
    camada.alpha_composite(pn, dest=off)
    base.alpha_composite(camada)
    return base


def mapa_deslizante(im_fonte: Image.Image, tamanho: tuple[int, int], centro: tuple[float, float],
                    zoom: float = 1.0, rotacao: float = 0.0) -> Image.Image:
    """Recorta uma 'janela' que desliza sobre um mapa maior (pan/zoom/rotação).

    centro em px da imagem-fonte; zoom 1.0 = a janela tem `tamanho` px na fonte.
    """
    W, H = tamanho
    z = max(0.05, float(zoom))
    vw, vh = W / z, H / z
    x0 = centro[0] - vw / 2.0
    y0 = centro[1] - vh / 2.0
    out = im_fonte.convert("RGBA").resize((W, H), Image.Resampling.LANCZOS, box=(x0, y0, x0 + vw, y0 + vh))
    if abs(rotacao) > 1e-6:
        out = out.rotate(rotacao, resample=Image.Resampling.BICUBIC, expand=False)
    return out


# ----------------------------------------------------------------------------- transições por máscara
def transicao_mascara(im_a: Image.Image, im_b: Image.Image, progresso: float, *, tipo: str = "circulo",
                      origem: tuple[float, float] | None = None, suavidade: float = 24.0,
                      cor_borda=None, largura_borda: int = 0) -> Image.Image:
    """Transição A -> B por máscara (sem blur/flash): wipe, wipe_baixo, diagonal, circulo, hexagono, losango."""
    a, b = _rgba(im_a), _rgba(im_b)
    if b.size != a.size:
        b = b.resize(a.size, Image.Resampling.LANCZOS)
    W, H = a.size
    p = max(0.0, min(1.0, progresso))
    if p <= 0:
        return a
    if p >= 1:
        return b
    ox, oy = origem if origem is not None else (W / 2.0, H / 2.0)
    if tipo in ("wipe", "wipe_baixo", "diagonal"):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        if tipo == "wipe":
            campo = xx / max(1, W - 1)
        elif tipo == "wipe_baixo":
            campo = 1.0 - yy / max(1, H - 1)
        else:
            campo = (xx / max(1, W - 1) + (1.0 - yy / max(1, H - 1))) / 2.0
        borda = max(1e-4, suavidade / max(W, H))
        mask_arr = np.clip((p * (1.0 + 2 * borda) - campo) / borda + 0.5, 0.0, 1.0)
        mask = Image.fromarray((mask_arr * 255).astype(np.uint8))
    elif tipo in ("circulo", "hexagono", "losango"):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx, dy = xx - ox, yy - oy
        if tipo == "circulo":
            dist = np.sqrt(dx * dx + dy * dy)
        elif tipo == "losango":
            dist = np.abs(dx) + np.abs(dy)
        else:
            # distância hexagonal (norma L∞ combinada) para a máscara crescer em hexágono
            dist = np.maximum(np.abs(dx), 0.5 * np.abs(dx) + 0.8660254 * np.abs(dy))
        maxdist = float(dist.max()) + 1.0
        borda = max(1.0, suavidade)
        mask_arr = np.clip((p * (maxdist + borda) - dist) / borda, 0.0, 1.0)
        mask = Image.fromarray((mask_arr * 255).astype(np.uint8))
    else:
        raise ValueError("tipo de transição desconhecido (use wipe, wipe_baixo, diagonal, circulo, hexagono, losango)")
    out = Image.composite(b, a, mask)
    if cor_borda is not None and largura_borda > 0:
        # borda acompanha a frente da máscara
        m2 = mask.filter(ImageFilter.GaussianBlur(max(1, largura_borda // 2)))
        # realce simples: diferença entre máscara dilatada e máscara
        try:
            dil = m2.filter(ImageFilter.MaxFilter(largura_borda * 2 + 1))
            frente = ImageChops.subtract(dil, m2)
            borda_img = Image.new("RGBA", (W, H), _cor(cor_borda))
            borda_img.putalpha(frente)
            out.alpha_composite(borda_img)
        except Exception:
            pass
    return out


__all__ = [
    "AMARELO", "BRANCO", "PRETO", "VERMELHO", "CIANO", "LARANJA", "FORMAS", "PALETAS",
    "fonte", "pontos_forma", "mascara_forma", "aplicar_moldura", "tonalizar", "colorir",
    "texto", "texto_escala", "tooltip", "carimbo", "anel", "radar", "ripple",
    "desenhar_contorno", "desenhar_contorno_geom", "ContornoAuto", "poligonos_px",
    "maior_poligono_px", "ponto_na_polilinha", "rota", "setas_fluxo", "pintar_regiao",
    "spotlight", "slider_comparacao", "deslizar_painel", "mapa_deslizante",
    "transicao_mascara",
]
