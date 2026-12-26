# -*- coding: utf-8 -*-
"""Mapa Vivo — auditor automático de vídeo (detecta mapa/base repetido e trechos longos).

Como funciona (sem depender de áudio nem de transcript):
  1. amostra o MP4 a ~10 fps e reduz cada quadro para 54x96;
  2. mede a diferença de fundo entre amostras ignorando a faixa de legenda;
  3. picos fortes e isolados de diferença = cortes/trocas de fundo;
  4. cada trecho entre cortes tem um quadro representativo; trechos parecidos
     (histograma + correlação + erro médio) são agrupados como "mesmo fundo";
  5. reprova trecho contínuo > 5,0 s (meta 4,5 s) e fundo reaproveitado cujo
     total passa de 5,0 s (ou aparece em 3+ trechos).

Limitações honestas: é um detector visual. Corte seco/transição forte são
detectados; zoom lento e troca de texto NÃO contam como troca de fundo — de
propósito, porque o problema é justamente "o mesmo mapa com zoom". Fundos
muito parecidos por acaso (dois satélites escuros) podem cair no mesmo grupo;
use o relatório e a folha de contato para conferir.
"""
from __future__ import annotations

import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from .regras import Achado, Relatorio

W_AMOSTRA, H_AMOSTRA = 54, 96
# linhas (de cima para baixo) usadas para "fundo": ignora topo (watermark) e faixa de legenda
LINHAS_FUNDO = np.r_[6:72, 88:96]
GRID_LINHAS = 6
GRID_COLUNAS = 6


def _ler_amostras(caminho: Path, fps_amostra: float = 10.0):
    cap = cv2.VideoCapture(str(caminho))
    if not cap.isOpened():
        raise FileNotFoundError(f"não consegui abrir o vídeo: {caminho}")
    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0.0)
    if fps <= 1e-6:
        fps = 30.0
    passo = max(1, int(round(fps / fps_amostra)))
    frames, tempos = [], []
    idx, largura, altura = 0, 0, 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if idx == 0:
            altura, largura = fr.shape[:2]
        if idx % passo == 0:
            frames.append(cv2.resize(fr, (W_AMOSTRA, H_AMOSTRA), interpolation=cv2.INTER_AREA).astype(np.float32))
            tempos.append(idx / fps)
        idx += 1
    cap.release()
    if not frames:
        raise RuntimeError(f"nenhum quadro lido de {caminho}")
    dur = idx / fps
    return np.array(frames), np.array(tempos), fps, dur, (largura, altura), idx


def _celulas(fundo: np.ndarray) -> np.ndarray:
    """Média por célula (linhas x colunas) do quadro reduzido."""
    nl = len(LINHAS_FUNDO) // GRID_LINHAS
    nc = W_AMOSTRA // GRID_COLUNAS
    arr = fundo[LINHAS_FUNDO[:nl * GRID_LINHAS]]
    return arr.reshape(nl, GRID_LINHAS, nc, GRID_COLUNAS, 3).mean(axis=(1, 3, 4))


def _detectar_cortes(frames: np.ndarray, tempos: np.ndarray, limiar: float | None = None, separacao: float = 0.6):
    """Devolve (cortes [(t, diff)], limiar_usado, diffs_por_amostra)."""
    area = frames[:, LINHAS_FUNDO, :, :]
    diffs = np.abs(np.diff(area, axis=0)).mean(axis=(1, 2, 3))  # diffs[i] = frames[i+1]-frames[i]
    med = float(np.median(diffs))
    mad = float(np.median(np.abs(diffs - med))) * 1.4826
    if limiar is None:
        limiar = max(16.0, med + 10.0 * mad, med * 4.0)
    limiar = float(limiar)
    # picos locais acima do limiar
    candidatos = []
    for i in range(1, len(diffs) - 1):
        if diffs[i] >= diffs[i - 1] and diffs[i] >= diffs[i + 1] and diffs[i] > limiar:
            candidatos.append((float(diffs[i]), float(tempos[i + 1])))
    # também considera o primeiro/último diff se for muito forte (corte na borda)
    for i in (0, len(diffs) - 1):
        if 0 <= i < len(diffs) and diffs[i] > limiar:
            if not (i == 0 and diffs[0] >= diffs[1]) and not (i == len(diffs) - 1 and diffs[-1] >= diffs[-2]):
                continue
            candidatos.append((float(diffs[i]), float(tempos[i + 1])))
    # supressão de não-máximos: maior primeiro, respeitando separação mínima
    candidatos.sort(reverse=True)
    escolhidos: list[tuple[float, float]] = []
    for val, t in candidatos:
        if all(abs(t - t2) >= separacao for _, t2 in escolhidos):
            escolhidos.append((val, t))
    escolhidos.sort(key=lambda x: x[1])
    return [(t, val) for val, t in escolhidos], limiar, diffs


def _caracteristicas(frame: np.ndarray):
    """features de fundo de um quadro amostrado (BGR float 54x96)."""
    pixels = frame[LINHAS_FUNDO, :, :].astype(np.float32)
    small = cv2.resize(pixels, (32, 40), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).ravel()
    gray = (gray - gray.mean()) / (gray.std() + 1e-6)
    hsv = cv2.cvtColor(small.astype(np.uint8), cv2.COLOR_BGR2HSV)
    h1 = cv2.calcHist([hsv], [0, 1], None, [12, 8], [0, 180, 0, 256]).ravel()
    h1 = h1 / (h1.sum() + 1e-9)
    h2 = cv2.calcHist([hsv], [1, 2], None, [8, 8], [0, 256, 0, 256]).ravel()
    h2 = h2 / (h2.sum() + 1e-9)
    return {"small": small, "gray": gray, "h1": h1, "h2": h2}


def _similaridade(a: dict, b: dict) -> tuple[bool, float, float, float]:
    mae = float(np.abs(a["small"] - b["small"]).mean())
    corr = float(np.dot(a["gray"], b["gray"]) / len(a["gray"]))
    h1 = float(np.sum(np.sqrt(a["h1"] * b["h1"])))
    h2 = float(np.sum(np.sqrt(a["h2"] * b["h2"])))
    parecido = (h1 >= 0.78 and h2 >= 0.72 and mae <= 42.0 and corr >= 0.25)
    return parecido, mae, corr, min(h1, h2)


def _agrupar(infos: list[dict]) -> None:
    """Union-find simples: marca info['grupo'] (0 = sem repetição)."""
    n = len(infos)
    pai = list(range(n))

    def achar(x: int) -> int:
        while pai[x] != x:
            pai[x] = pai[pai[x]]
            x = pai[x]
        return x

    for i in range(n):
        for j in range(i + 1, n):
            parecido, *_ = _similaridade(infos[i]["feat"], infos[j]["feat"])
            if parecido:
                ri, rj = achar(i), achar(j)
                if ri != rj:
                    pai[rj] = ri
    raizes: dict[int, list[int]] = {}
    for i in range(n):
        raizes.setdefault(achar(i), []).append(i)
    grupo = 0
    for membros in sorted(raizes.values(), key=lambda m: m[0]):
        if len(membros) >= 2:
            grupo += 1
            for i in membros:
                infos[i]["grupo"] = grupo


def _salvar_folha(caminho: Path, itens: list[dict], cols: int = 4) -> Path:
    """Folha de contato dos quadros representativos (PIL — nunca cv2.imwrite em caminho com acento)."""
    if not itens:
        return caminho
    tw, th, bar = 216, 384, 42
    linhas = int(math.ceil(len(itens) / cols))
    folha = np.zeros((linhas * (th + bar), cols * tw, 3), dtype=np.uint8)
    for k, it in enumerate(itens):
        r, c = divmod(k, cols)
        img = cv2.resize(it["frame_bgr"], (tw, th), interpolation=cv2.INTER_AREA)
        y0 = r * (th + bar)
        x0 = c * tw
        folha[y0:y0 + th, x0:x0 + tw] = img
        rot = f"t={it['ini']:.1f}-{it['fim']:.1f}s" + (f"  grupo {it['grupo']}" if it["grupo"] else "")
        cv2.putText(folha, rot, (x0 + 6, y0 + th + 28), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                    (255, 255, 255), 1, cv2.LINE_AA)
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    rgb = cv2.cvtColor(folha, cv2.COLOR_BGR2RGB)
    Image.fromarray(rgb).save(caminho, quality=88)
    return caminho


def auditar_video(caminho_video: str | Path, *, fps_amostra: float = 10.0, max_continuo: float = 5.0,
                  meta_continuo: float = 4.5, limiar_corte: float | None = None,
                  folha: str | Path | None = None) -> Relatorio:
    """Audita um MP4 e devolve Relatorio (tipo 'video')."""
    caminho = Path(caminho_video)
    frames, tempos, fps, dur, (largura, altura), n_quadros = _ler_amostras(caminho, fps_amostra)
    cortes, limiar, diffs = _detectar_cortes(frames, tempos, limiar_corte)
    marcos = [0.0] + [t for t, _ in cortes] + [dur]
    erros: list[Achado] = []
    alertas: list[Achado] = []
    infos: list[Achado] = []
    trechos: list[dict] = []
    for i, (a, b) in enumerate(zip(marcos, marcos[1:])):
        if b - a <= 1e-3:
            continue
        tm = (a + b) / 2.0
        k = int(np.argmin(np.abs(tempos - tm)))
        trechos.append({"idx": len(trechos), "ini": round(float(a), 2), "fim": round(float(b), 2),
                        "dur": round(float(b - a), 2), "rep_t": round(float(tempos[k]), 2),
                        "k": k, "grupo": 0, "feat": _caracteristicas(frames[k])})
    # trecho contínuo
    for tr in trechos:
        if tr["dur"] > max_continuo + 1e-4:
            erros.append(Achado("V_MAPA_LONGO", "ERRO",
                                f"fundo contínuo por {tr['dur']:.2f} s ({tr['ini']:.2f}-{tr['fim']:.2f} s), "
                                f"sem corte/troca de mapa (limite {max_continuo:.1f} s).",
                                tr["ini"], tr["fim"],
                                "quebre com nova base, forma, paleta ou mapa antes de 5 s."))
        elif tr["dur"] > meta_continuo + 1e-4:
            alertas.append(Achado("A_MAPA_LONGO", "ALERTA",
                                  f"fundo contínuo por {tr['dur']:.2f} s ({tr['ini']:.2f}-{tr['fim']:.2f} s); "
                                  f"meta {meta_continuo:.1f} s.", tr["ini"], tr["fim"]))
    # repetição do mesmo fundo
    _agrupar(trechos)
    grupos: dict[int, list[dict]] = {}
    for tr in trechos:
        if tr["grupo"]:
            grupos.setdefault(tr["grupo"], []).append(tr)
    for g, membros in grupos.items():
        total = sum(x["dur"] for x in membros)
        ini = membros[0]["ini"]
        fim = membros[-1]["fim"]
        onde = ", ".join(f"{x['ini']:.1f}-{x['fim']:.1f}" for x in membros)
        msg = f"mesmo fundo reaparece em {len(membros)} trechos (total {total:.2f} s): {onde}."
        if len(membros) >= 3 or total > max_continuo + 1e-4:
            erros.append(Achado("V_FUNDO_REPETIDO", "ERRO", msg, ini, fim,
                                "troque o canvas/base ou mude forma+paleta+cor para o mesmo lugar não parecer o mesmo mapa."))
        else:
            alertas.append(Achado("A_FUNDO_REPETIDO", "ALERTA", msg, ini, fim,
                                  "o plano permite 2 voltas, mas troque forma/paleta; 3+ só callback final."))
    # ritmo de cortes
    dens = len(cortes) / dur * 10.0 if dur > 0 else 0.0
    if dur >= 12.0 and dens < 2.0:
        alertas.append(Achado("A_POUCOS_CORTES", "ALERTA",
                              f"{len(cortes)} trocas de fundo em {dur:.1f} s ({dens:.1f} por 10 s; meta >= 2,0).",
                              dica="conteúdo novo a cada 2-5 s; troque o fundo, não só o zoom."))
    if not cortes:
        infos.append(Achado("I_SEM_CORTES", "INFO", "nenhuma troca de fundo detectada (vídeo de um fundo só?)."))
    # folha de contato
    if folha:
        itens = []
        for tr in trechos:
            it = dict(tr)
            it["frame_bgr"] = frames[tr["k"]].astype(np.uint8)
            itens.append(it)
        _salvar_folha(Path(folha), itens)
    # métricas
    duracoes = [x["dur"] for x in trechos]
    maior = max(trechos, key=lambda x: x["dur"]) if trechos else {"dur": 0.0, "ini": 0.0, "fim": 0.0}
    metricas = {
        "duracao_s": round(dur, 2), "fps": round(fps, 2), "quadros": n_quadros,
        "resolucao": f"{largura}x{altura}", "amostras": int(len(frames)),
        "cortes": len(cortes), "cortes_por_10s": round(dens, 2),
        "trechos": len(trechos), "trecho_mais_longo_s": round(float(maior["dur"]), 2),
        "grupos_de_fundo_repetido": len(grupos),
        "limiar_corte": round(limiar, 2),
        "maior_trecho": {"ini": maior["ini"], "fim": maior["fim"]},
        "trechos_detalhe": [{"ini": x["ini"], "fim": x["fim"], "dur": x["dur"], "grupo": x["grupo"]}
                            for x in trechos],
    }
    return Relatorio("video", caminho.name, len(erros) == 0, dur, erros, alertas, infos, metricas)


__all__ = ["auditar_video"]
