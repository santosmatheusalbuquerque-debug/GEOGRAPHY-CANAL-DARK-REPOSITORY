# -*- coding: utf-8 -*-
"""Mapa Vivo — biblioteca anti-repetição de mapas + ganchos múltiplos do Arquivo 404.

Dois blocos:
  * regras/gate: `Plano`, `Beat`, `Gancho`, `Regras`, `auditar_plano`, `exigir_plano`
    (reprova o render antes de gerar vídeo quando alguma regra dura é ferida);
  * efeitos: `tonalizar`, `aplicar_moldura`, `mascara_forma`, `ContornoAuto`,
    `pintar_regiao`, `slider_comparacao`, `spotlight`, `transicao_mascara` etc.
A auditoria de vídeo pronto fica em `mapa_vivo.video.auditar_video` e na CLI `auditar.py`.
"""
from .regras import (  # noqa: F401
    Achado, Beat, Gancho, Payoff, Plano, Regras, Relatorio, MapaRejeitadoError,
    auditar_plano, exigir_plano, GRUPO_CONTORNO, GRUPO_DESLIZANTE, GRUPO_DESTAQUE,
    GRUPOS, GRUPO_ROTULO, INTERACOES_VALIDAS, INTERACOES_EXTRAS, TIPOS_GANCHO,
    TIPOS_ABERTURA,
)
from .efeitos import (  # noqa: F401
    AMARELO, BRANCO, PRETO, VERMELHO, CIANO, LARANJA, FORMAS, PALETAS,
    fonte, pontos_forma, mascara_forma, aplicar_moldura, tonalizar, colorir,
    texto, texto_escala, tooltip, carimbo, anel, radar, ripple,
    desenhar_contorno, desenhar_contorno_geom, ContornoAuto, poligonos_px,
    maior_poligono_px, ponto_na_polilinha, rota, setas_fluxo, pintar_regiao,
    spotlight, slider_comparacao, deslizar_painel, mapa_deslizante,
    transicao_mascara,
)
from .video import auditar_video  # noqa: F401
from .palavras import parse_vtt  # noqa: F401

__version__ = "1.2.0"
