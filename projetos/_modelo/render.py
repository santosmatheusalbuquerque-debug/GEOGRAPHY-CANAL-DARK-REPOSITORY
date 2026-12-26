# -*- coding: utf-8 -*-
"""Esqueleto de render de um projeto do canal (copie para projetos/<slug>/render.py).

Gera o QUADRO-CHAVE (1080x1920) no estilo das referências usando recursos/kit-mapa.
Rode com o Python do venv-mapa, a partir da raiz do projeto:
    & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" `
        "projetos\\<slug>\\render.py"

Antes de renderizar o video inteiro, mostre o quadro-chave e espere o ok (portao 4).
O render soh roda com o plano_visual.json aprovado no Mapa Vivo (recursos/mapa-vivo).
"""
from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]          # raiz do repositorio (meu canal)
PROJ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "recursos" / "kit-mapa"))
sys.path.insert(0, str(RAIZ / "recursos" / "mapa-vivo"))

from mapa_vivo import exigir_plano  # noqa: E402
from mapa_kit import (  # noqa: E402
    Camera, DADOS_DIR, carregar_geojson, pintar_satelite, desenhar_geometrias,
    procurar_feature, texto, legenda, salvar,
    COR_BRASIL, COR_BRASIL_CONTORNO, COR_BRANCO, COR_AMARELO,
)

# ----------------------------------------------------------------------------- parametros do video
W, H = 1080, 1920
TITULO_1 = "SE CADA ESTADO FOSSE"           # linha 1 (branco)
TITULO_2 = "UM PAÍS"                        # linha 2 (amarelo)
FALA_LEGENDA = "Qual seria a maior potência?"   # 2 linhas no maximo (use \n)
Y_LEGENDA = 1500
SAIDA = Path(__file__).resolve().parent / "quadros" / "quadro_chave.png"


def main() -> None:
    # GATE OBRIGATORIO: sem plano visual aprovado (e sem os beats cobrindo a narracao),
    # o render para aqui com codigo 2 antes de gerar qualquer quadro.
    exigir_plano(PROJ / "plano_visual.json", sys_exit=True)

    paises = carregar_geojson(DADOS_DIR / "paises_50m.geojson")
    ufs = carregar_geojson(DADOS_DIR / "brasil_ufs.geojson")
    brasil = procurar_feature(paises, ADMIN="Brazil")

    cam = Camera.enquadrar(-76.0, -35.0, -32.0, 7.0, W=W, H=H,
                           margens=(230, 470, 40, 40), ss=2)
    im = pintar_satelite(cam, fonte="eox", progresso=True).convert("RGBA")

    # estados: contorno branco fino + UF em destaque (exemplo: Sao Paulo em laranja)
    itens = []
    for f in ufs:
        if f["props"].get("uf") == "SP":
            itens.append({"geometry": f["geometry"], "fill": (232, 145, 43, 170),
                          "outline": (255, 255, 255, 255), "width": 8})
        else:
            itens.append({"geometry": f["geometry"], "fill": None,
                          "outline": (255, 255, 255, 95), "width": 2.5})
    desenhar_geometrias(im, cam, itens)
    if brasil:
        desenhar_geometrias(im, cam, [{"geometry": brasil["geometry"], "fill": None,
                                       "outline": COR_BRASIL_CONTORNO, "width": 12}])

    texto(im, (W / 2, 140), TITULO_1, fonte_nome="anton", tamanho=96, cor=COR_BRANCO, largura_contorno=9, ss=2)
    texto(im, (W / 2, 248), TITULO_2, fonte_nome="anton", tamanho=110, cor=COR_AMARELO, largura_contorno=9, ss=2)
    legenda(im, FALA_LEGENDA, y=Y_LEGENDA, tamanho=62, ss=2)
    texto(im, (W / 2, 1862),
          "Satélite: Sentinel-2 cloudless 2020 © EOX IT Services (CC BY 4.0) · Contornos: IBGE / Natural Earth",
          fonte_nome="inter", tamanho=20, peso=500, cor=(255, 255, 255, 215), contorno=(0, 0, 0, 170),
          largura_contorno=3, sombra=0, ss=2)

    print("ok", salvar(im, SAIDA, W=W, H=H))


if __name__ == "__main__":
    main()
