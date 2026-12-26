# -*- coding: utf-8 -*-
"""Autoteste do Mapa Vivo (regras, efeitos e CLI). Rode com o Python do venv-mapa:

    & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" `
        "recursos\\mapa-vivo\\testes.py"
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
if str(AQUI) not in sys.path:
    sys.path.insert(0, str(AQUI))

from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402

import mapa_vivo as mv  # noqa: E402
from mapa_vivo import efeitos as ef  # noqa: E402

EXEMPLO = AQUI / "exemplo_plano.json"
ZERAO = RAIZ / "projetos" / "zerao" / "auditoria" / "plano_visual_atual.json"


def _codigos(rel) -> set[str]:
    return {a.codigo for a in rel.erros}


def teste_planos():
    rel = mv.auditar_plano(EXEMPLO)
    assert rel.aprovado, rel.texto()
    assert not rel.alertas, [a.linha() for a in rel.alertas]
    assert rel.metricas["maior_trecho_continuo_s"] <= 5.0

    relz = mv.auditar_plano(ZERAO)
    assert not relz.aprovado
    cod = _codigos(relz)
    for esperado in ("E_MAPA_LONGO", "E_VISUAL_REPETIDO", "E_TROCA_FRACA", "E_SEM_GRUPO", "E_GANCHO_LACUNA"):
        assert esperado in cod, (esperado, cod)
    assert relz.metricas["maior_trecho_continuo_s"] == 8.7
    print(f"ok planos: exemplo aprovado; zerao reprovado com {len(relz.erros)} erros")


def _bom() -> dict:
    return json.loads(EXEMPLO.read_text(encoding="utf-8"))


def teste_variacoes():
    # mesmo canvas emendado por 6 s
    d = _bom(); d["beats"][1]["base"] = d["beats"][0]["base"]
    assert "E_MAPA_LONGO" in _codigos(mv.auditar_plano(d))

    # primeiro gancho tarde
    d = _bom(); d["ganchos"][0]["t"] = 0.6
    assert "E_GANCHO_INICIAL" in _codigos(mv.auditar_plano(d))

    # buraco de 5 s sem gancho
    d = _bom()
    d["ganchos"] = [g for g in d["ganchos"] if not (3.0 <= g["t"] <= 6.1)]
    cod = _codigos(mv.auditar_plano(d))
    assert "E_GANCHO_LACUNA" in cod, cod

    # limite novo: intervalo de 3,3 s já reprova (máximo 3,2 s)
    d = _bom(); d["ganchos"][1]["t"] = 3.3
    assert "E_GANCHO_LACUNA" in _codigos(mv.auditar_plano(d))

    # densidade abaixo de 3 ganchos por 10 s reprova
    d = _bom(); d["ganchos"] = d["ganchos"][:8] + [d["ganchos"][-1]]
    assert "E_POUCOS_GANCHOS" in _codigos(mv.auditar_plano(d))

    # menos de 5 tipos diferentes reprova
    d = _bom()
    for g in d["ganchos"]:
        if g["tipo"] not in ("payoff", "cta"):
            g["tipo"] = "pergunta"
    assert "E_POUCOS_TIPOS_GANCHO" in _codigos(mv.auditar_plano(d))

    # interação fora do vocabulário e beat sem interação
    d = _bom(); d["beats"][0]["interacoes"] = ["voar"]
    cod = _codigos(mv.auditar_plano(d))
    assert "E_INTERACAO_DESCONHECIDA" in cod and "E_BEAT_SEM_INTERACAO" in cod

    # três beats seguidos da mesma linguagem
    d = _bom()
    for i in (1, 2, 3):
        d["beats"][i]["linguagem"] = "satelite"
    assert "E_LINGUAGEM_SEGUIDA" in _codigos(mv.auditar_plano(d))

    # sem payoff e sem promessa
    d = _bom(); d["payoff"] = None; d["promessa"] = ""
    cod = _codigos(mv.auditar_plano(d))
    assert "E_SEM_PAYOFF" in cod and "E_SEM_PROMESSA" in cod

    # CTA ausente
    d = _bom(); d["ganchos"] = [g for g in d["ganchos"] if g["tipo"] != "cta"]
    assert "E_SEM_CTA" in _codigos(mv.auditar_plano(d))

    # look repetido (base+forma+paleta iguais em beats diferentes)
    d = _bom(); d["beats"][8]["base"], d["beats"][8]["forma"], d["beats"][8]["paleta"] = (
        d["beats"][0]["base"], d["beats"][0]["forma"], d["beats"][0]["paleta"])
    assert "E_VISUAL_REPETIDO" in _codigos(mv.auditar_plano(d))

    # base usada 3x sem callback -> erro; com a 3ª aparição como callback no terço final -> passa
    d = _bom(); d["beats"][3]["base"] = d["beats"][0]["base"]   # b04 vira a 2ª aparição do brasil_politico
    cod = _codigos(mv.auditar_plano(d))
    assert "E_BASE_REPETIDA" in cod, cod
    d["beats"][8]["callback"] = True                            # b09 é a 3ª aparição, aos 25,4 s (terço final)
    assert mv.auditar_plano(d).aprovado, mv.auditar_plano(d).texto()

    # exigir_plano levanta exceção e não deixa passar
    try:
        mv.exigir_plano(ZERAO, imprime=False)
        raise AssertionError("deveria ter levantado MapaRejeitadoError")
    except mv.MapaRejeitadoError as e:
        assert not e.relatorio.aprovado
    print("ok variações de regras")


def _imagem_teste(W=270, H=480):
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    arr[..., 0] = np.linspace(0, 255, W, dtype=np.uint8)[None, :]
    arr[..., 1] = np.linspace(0, 255, H, dtype=np.uint8)[:, None]
    arr[..., 2] = 90
    return Image.fromarray(arr).convert("RGBA")


def teste_efeitos():
    W, H = 270, 480
    base = _imagem_teste(W, H)
    orig = np.asarray(base.convert("RGB")).copy()

    # tonalização muda a cor e mantém tamanho/modo
    for pal in ("noite", "ambar", "ciano"):
        t = ef.tonalizar(base, pal, forca=0.8)
        assert t.size == (W, H) and t.mode == "RGBA"
        assert not np.array_equal(np.asarray(t.convert("RGB")), orig)

    # todas as formas geram máscara com área útil e borda coerente
    for forma in ef.FORMAS:
        m = ef.mascara_forma((W, H), forma, margem=12, feather=3, seed=1)
        arr = np.asarray(m)
        assert arr.shape == (H, W) and (arr > 128).mean() > 0.25, forma
        mol = ef.aplicar_moldura(base, forma, fundo=(5, 5, 5), margem=12, feather=3,
                                 cor_borda=(255, 212, 0), largura_borda=6, seed=1)
        assert mol.size == (W, H) and mol.mode == "RGBA"

    # contorno progressivo: progresso 0 não desenha; 0.5 difere de 1.0; determinístico
    pts = [(40, 60), (220, 60), (240, 200), (150, 400), (40, 260)]
    c0 = ef.desenhar_contorno(base.copy(), pts, ef.AMARELO, progresso=0.0)
    c5 = ef.desenhar_contorno(base.copy(), pts, ef.AMARELO, progresso=0.5, tracejado=18, marcha=5)
    c5b = ef.desenhar_contorno(base.copy(), pts, ef.AMARELO, progresso=0.5, tracejado=18, marcha=5)
    cf = ef.desenhar_contorno(base.copy(), pts, ef.AMARELO, progresso=1.0)
    assert np.array_equal(np.asarray(c0), np.asarray(base))
    assert np.array_equal(np.asarray(c5), np.asarray(c5b))
    assert not np.array_equal(np.asarray(c5.convert("RGB")), np.asarray(cf.convert("RGB")))

    # radar determinístico (mesmo t = mesmo pixel)
    r1 = ef.radar(base.copy(), (135, 180), 0.33)
    r2 = ef.radar(base.copy(), (135, 180), 0.33)
    assert np.array_equal(np.asarray(r1), np.asarray(r2))
    assert not np.array_equal(np.asarray(r1.convert("RGB")), orig)

    # slider: pos = frente entre A (esquerda) e B (direita); 0 = B puro; 1 = A puro; meio mistura
    a = ef.tonalizar(base, "noite", 0.9)
    b = ef.tonalizar(base, "ambar", 0.9)
    s0 = ef.slider_comparacao(a, b, 0.0, divisor=False)
    s1 = ef.slider_comparacao(a, b, 1.0, divisor=False)
    sm = ef.slider_comparacao(a, b, 0.5, divisor=True)
    assert np.array_equal(np.asarray(s0), np.asarray(b))
    assert np.array_equal(np.asarray(s1), np.asarray(a))
    assert not np.array_equal(np.asarray(sm), np.asarray(a))

    # transições por máscara: p=0 devolve A, p=1 devolve B
    for tipo in ("wipe", "wipe_baixo", "diagonal", "circulo", "hexagono", "losango"):
        assert np.array_equal(np.asarray(ef.transicao_mascara(a, b, 0.0, tipo=tipo)), np.asarray(a)), tipo
        assert np.array_equal(np.asarray(ef.transicao_mascara(a, b, 1.0, tipo=tipo)), np.asarray(b)), tipo
        mid = ef.transicao_mascara(a, b, 0.5, tipo=tipo)
        assert not np.array_equal(np.asarray(mid), np.asarray(a)) and not np.array_equal(np.asarray(mid), np.asarray(b)), tipo

    # painel deslizante: progresso 0 = base; 1 = painel encaixado
    painel = b.copy()
    p0 = ef.deslizar_painel(a.copy(), painel, 0.0)
    p1 = ef.deslizar_painel(a.copy(), painel, 1.0, sombra=False)
    assert np.array_equal(np.asarray(p0), np.asarray(a))
    assert np.array_equal(np.asarray(p1), np.asarray(b))

    # mapa deslizante recorta e devolve o tamanho pedido
    janela = ef.mapa_deslizante(ef._rgba(base.resize((540, 960))), (W, H), (270, 480), zoom=1.4)
    assert janela.size == (W, H)

    # spotlight e tooltip/carimbo/texto
    sp = ef.spotlight(base.copy(), (135, 240), 100, forca=0.8)
    arr_sp = np.asarray(sp.convert("RGB")).astype(np.float32)
    assert arr_sp[:20, :20].mean() < orig[:20, :20].mean()
    for fn in (lambda im: ef.tooltip(im, (135, 120), "TESTE DE TOOLTIP", ancora=(135, 240), tamanho=18),
               lambda im: ef.carimbo(im, (135, 300), "CARIMBO", tam=28),
               lambda im: ef.texto(im, (135, 80), "TEXTO", tamanho=34),
               lambda im: ef.texto_escala(im, (135, 80), "TEXTO", tamanho=34, escala=0.8),
               lambda im: ef.ripple(im, (135, 240), 0.1, t0=0.0),
               lambda im: ef.anel(im, (135, 240), 60)):
        out = fn(base.copy())
        assert out.size == (W, H) and out.mode == "RGBA"
        assert not np.array_equal(np.asarray(out.convert("RGB")), orig)

    # ponto na polilinha e setas/fluxo
    x, y, ang = ef.ponto_na_polilinha([(0, 0), (100, 0), (100, 100)], 0.75)
    assert abs(x - 100) < 1e-6 and abs(y - 50) < 1e-6
    rt = ef.rota(base.copy(), [(40, 400), (100, 300), (200, 150)], progresso=0.6)
    sf = ef.setas_fluxo(base.copy(), [(40, 400), (100, 300), (200, 150)], t=0.4, n=4)
    assert rt.size == (W, H) and sf.size == (W, H)
    assert not np.array_equal(np.asarray(rt.convert("RGB")), orig)
    print("ok efeitos: paletas, 10 formas, contorno, radar, slider, 6 transições, painel, spotlight, textos, rota")


def teste_cli():
    py = sys.executable
    r = subprocess.run([py, str(AQUI / "auditar.py"), "plano", str(EXEMPLO), "--gate"],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr
    r = subprocess.run([py, str(AQUI / "auditar.py"), "plano", str(ZERAO), "--gate"],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 1, r.stdout + r.stderr
    print("ok cli: --gate devolve 0 no exemplo aprovado e 1 no zerao reprovado")


if __name__ == "__main__":
    teste_planos()
    teste_variacoes()
    teste_efeitos()
    teste_cli()
    print("TUDO OK — Mapa Vivo v" + mv.__version__)
