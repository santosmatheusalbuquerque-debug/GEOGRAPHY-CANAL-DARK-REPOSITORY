# -*- coding: utf-8 -*-
"""Exemplo do Mapa Vivo: valida o plano exemplo e desenha uma folha de efeitos.

Uso (na raiz do repositório, com o Python do venv-mapa):
    & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" `
        "recursos\\mapa-vivo\\exemplo.py"
    ... exemplo.py --so-plano        # só roda o gate no exemplo_plano.json
    ... exemplo.py --saida outra.jpg # escolhe a folha de saída

A folha usa dados abertos do IBGE/Natural Earth já presentes em recursos/kit-mapa/dados
e NÃO baixa tiles: é uma prova offline dos efeitos (forma, paleta, contorno, slider,
spotlight, painel deslizante e transição por máscara).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
for p in (str(AQUI), str(RAIZ / "recursos" / "kit-mapa")):
    if p not in sys.path:
        sys.path.insert(0, p)

from PIL import Image, ImageDraw  # noqa: E402

from mapa_vivo import (  # noqa: E402
    AMARELO, BRANCO, CIANO, aplicar_moldura, tonalizar, texto, tooltip, radar, spotlight,
    poligonos_px, pintar_regiao, slider_comparacao, deslizar_painel,
    mapa_deslizante, transicao_mascara, fonte, carimbo,
)
from mapa_kit import Camera, DADOS_DIR, carregar_geojson  # noqa: E402

W, H = 1080, 1920


def _mapa_ufs(W: int = W, H: int = H) -> tuple[Image.Image, Camera, dict]:
    """Mapa político do Brasil desenhado com IBGE (offline), com grade de fundo."""
    ufs = carregar_geojson(DADOS_DIR / "brasil_ufs.geojson")
    cam = Camera.enquadrar(-74.5, -34.0, -33.0, 6.0, W=W, H=H, margens=(0, 0, 0, 0), ss=1)
    im = Image.new("RGBA", (W, H), (8, 15, 30, 255))
    d = ImageDraw.Draw(im)
    for x in range(0, W, 90):
        d.line((x, 0, x, H), fill=(255, 255, 255, 12), width=2)
    for y in range(0, H, 90):
        d.line((0, y, W, y), fill=(255, 255, 255, 12), width=2)
    for f in ufs:
        uf = f["props"].get("uf")
        for poly in poligonos_px(cam, f["geometry"]):
            base_fill = (26, 48, 86, 255) if uf != "AP" else (34, 86, 104, 255)
            d.polygon(poly, fill=base_fill)
            d.line(poly + [poly[0]], fill=(134, 182, 236, 210), width=3, joint="curve")
            if uf == "AP":
                d.line(poly + [poly[0]], fill=AMARELO + (255,), width=7, joint="curve")
    ap = next(f for f in ufs if f["props"].get("uf") == "AP")
    return im, cam, {"ufs": ufs, "ap": ap["geometry"], "macapa": cam.para_px(-51.066, 0.034)}


def folha_efeitos(saida: Path) -> Path:
    base, cam, info = _mapa_ufs()
    ap, mac = info["ap"], info["macapa"]
    tiles: list[tuple[str, Image.Image]] = []

    # 1 — máscara hexágono + paleta noite + contorno animado + radar
    t1 = tonalizar(base, "noite", forca=0.72, escuro=0.22)
    t1 = aplicar_moldura(t1, "hexagono", fundo=(4, 8, 16), margem=64, feather=10,
                         cor_borda=AMARELO, largura_borda=9, sombra=True)
    t1 = pintar_regiao(t1, cam, ap, cor=AMARELO, alpha=110, contorno=AMARELO,
                       largura_contorno=6, progresso=0.9, tracejado=30, marcha=18)
    t1 = radar(t1, mac, 0.35, cor=AMARELO, r0=26, r1=140)
    t1 = texto(t1, (540, 300), "HEXÁGONO · NOITE", tamanho=74, cor=BRANCO)
    t1 = texto(t1, (540, 392), "contorno animado + radar", tamanho=40, cor=AMARELO, fonte_nome="inter")
    tiles.append(("1 · hexágono · noite · contorno · radar", t1))

    # 2 — escudo + paleta âmbar + spotlight + tooltip
    t2 = tonalizar(base, "ambar", forca=0.78, escuro=0.18)
    t2 = aplicar_moldura(t2, "escudo", fundo=(22, 11, 4), margem=70, feather=10,
                         cor_borda=(255, 220, 150), largura_borda=9, sombra=True)
    t2 = spotlight(t2, mac, 470, forca=0.68, suavidade=0.42)
    t2 = radar(t2, mac, 0.1, cor=AMARELO, r0=24, r1=120, n=2)
    t2 = tooltip(t2, (590, 760), "MACAPÁ · AMAPÁ\nonde fica o Zerão", ancora=mac, tamanho=36,
                 cor_fundo=(24, 12, 4), cor_texto=BRANCO, cor_borda=(255, 220, 150))
    t2 = texto(t2, (540, 250), "ESCUDO · ÂMBAR", tamanho=72)
    t2 = texto(t2, (540, 342), "spotlight + radar + tooltip", tamanho=40, cor=AMARELO, fonte_nome="inter")
    tiles.append(("2 · escudo · âmbar · spotlight · tooltip", t2))

    # 3 — slider de comparação entre duas paletas
    a = tonalizar(base, "noite", forca=0.75, escuro=0.24)
    b = tonalizar(base, "ambar", forca=0.8, escuro=0.16)
    t3 = slider_comparacao(a, b, pos=0.52, eixo="x", cor=AMARELO, largura=10, raio=42)
    t3 = texto(t3, (250, 290), "NOITE", tamanho=66)
    t3 = texto(t3, (840, 290), "ÂMBAR", tamanho=66, cor=AMARELO)
    t3 = texto(t3, (540, 1760), "slider de comparação: arraste para ver o outro look", tamanho=36,
               cor=BRANCO, fonte_nome="inter")
    tiles.append(("3 · slider de comparação (noite × âmbar)", t3))

    # 4 — foco: destaque + spotlight + rota + carimbo (quadro final em 1080x1920)
    t4 = tonalizar(base, "noite", forca=0.6, escuro=0.2)
    t4 = spotlight(t4, mac, 520, forca=0.55, suavidade=0.45)
    t4 = pintar_regiao(t4, cam, ap, cor=CIANO, alpha=130, contorno=CIANO, largura_contorno=8,
                       progresso=0.8, tracejado=28, marcha=14)
    t4 = radar(t4, mac, 0.45, cor=AMARELO, r0=28, r1=150)
    t4 = tooltip(t4, (630, 705), "MACAPÁ\n0° de latitude", ancora=mac, tamanho=40,
                 cor_fundo=(8, 16, 32), cor_borda=AMARELO)
    t4 = carimbo(t4, (340, 1620), "DESTAQUE + FOCO", cor=(214, 48, 48), rot=-5, tam=56)
    t4 = texto(t4, (540, 240), "DESTAQUE DE REGIÃO", tamanho=72)
    t4 = texto(t4, (540, 336), "spotlight + radar + tooltip + carimbo", tamanho=40, cor=AMARELO, fonte_nome="inter")
    quad_path = AQUI / "exemplos" / "demo_quadro.jpg"
    quad_path.parent.mkdir(parents=True, exist_ok=True)
    t4.convert("RGB").save(quad_path, quality=90)
    tiles.append(("4 · destaque · spotlight · radar · tooltip", t4))

    # 5 — painel deslizante com mapa_deslizante (zoom/crop) e máscara portal
    fundo = tonalizar(base, "ambar", forca=0.7, escuro=0.25)
    zoom = mapa_deslizante(base, (W, H), (540, 1100), zoom=1.55, rotacao=-2.0)
    zoom = tonalizar(zoom, "ciano", forca=0.7, escuro=0.15)
    zoom = aplicar_moldura(zoom, "portal", fundo=(4, 10, 18), margem=120, feather=8,
                           cor_borda=AMARELO, largura_borda=8, sombra=True)
    painel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    painel.alpha_composite(zoom, dest=(0, 0))
    t5 = deslizar_painel(fundo, painel, progresso=0.68, direcao="esquerda")
    t5 = texto(t5, (540, 250), "PAINEL DESLIZANTE", tamanho=70)
    t5 = texto(t5, (540, 342), "mapa_deslizante + deslizar_painel", tamanho=40, cor=AMARELO, fonte_nome="inter")
    tiles.append(("5 · painel deslizante + mapa_deslizante", t5))

    # 6 — transição por máscara (círculo) entre dois looks
    antes = aplicar_moldura(tonalizar(base, "noite", forca=0.75, escuro=0.22), "hexagono",
                            fundo=(4, 8, 16), margem=64, feather=10, cor_borda=AMARELO, largura_borda=9)
    depois = aplicar_moldura(tonalizar(base, "ambar", forca=0.8, escuro=0.16), "escudo",
                             fundo=(22, 11, 4), margem=70, feather=10, cor_borda=(255, 220, 150),
                             largura_borda=9)
    t6 = transicao_mascara(antes, depois, 0.56, tipo="circulo", origem=(540, 900), suavidade=34)
    t6 = texto(t6, (540, 250), "TRANSIÇÃO POR MÁSCARA", tamanho=64)
    t6 = texto(t6, (540, 342), "hexágono noite → escudo âmbar pelo círculo", tamanho=38, cor=AMARELO, fonte_nome="inter")
    tiles.append(("6 · transição por máscara (círculo)", t6))

    # folha 2x3
    cols, tw, th, bar = 3, 360, 640, 46
    rows = (len(tiles) + cols - 1) // cols
    folha = Image.new("RGB", (cols * tw, rows * (th + bar)), (10, 12, 16))
    d = ImageDraw.Draw(folha)
    ft = fonte("inter", 14, peso=650)
    for k, (rotulo, img) in enumerate(tiles):
        r, c = divmod(k, cols)
        x0, y0 = c * tw, r * (th + bar)
        folha.paste(img.convert("RGB").resize((tw, th), Image.Resampling.LANCZOS), (x0, y0))
        d.text((x0 + 10, y0 + th + 14), rotulo, font=ft, fill=(240, 240, 240))
    saida = Path(saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida, quality=90)
    return saida


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Exemplo do Mapa Vivo")
    ap.add_argument("--plano", default=str(AQUI / "exemplo_plano.json"))
    ap.add_argument("--so-plano", action="store_true")
    ap.add_argument("--saida", default=str(AQUI / "exemplos" / "demo_efeitos.jpg"))
    args = ap.parse_args(argv)

    from mapa_vivo import exigir_plano
    rel = exigir_plano(args.plano, imprime="resumo")
    if not rel.aprovado:  # exigir_plano já teria levantado exceção
        return 1
    if args.so_plano:
        return 0
    caminho = folha_efeitos(Path(args.saida))
    print(f"folha de efeitos: {caminho}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
