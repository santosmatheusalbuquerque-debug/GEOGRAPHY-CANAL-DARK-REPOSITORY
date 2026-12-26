# -*- coding: utf-8 -*-
"""Primeiro evento grafico nos 3 s: conta pixels de texto (amarelo/branco) em faixas, quadro a quadro."""
import json
from pathlib import Path
import numpy as np
import cv2

RAIZ = Path(__file__).resolve().parents[2]
REF = RAIZ / "referencias"
OUT = RAIZ / "time" / "ref_quadros"

V = [
    ("01", "01 - Burros (Professor Bigodao).mp4"),
    ("02", "02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4"),
    ("03", "03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4"),
    ("04", "04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4"),
]

res = {}
for key, nome in V:
    p = REF / nome
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = int(round(3.0 * fps))
    linhas = []
    for i in range(n):
        ok, fr = cap.read()
        if not ok:
            break
        h, w = fr.shape[:2]
        f = cv2.resize(fr, (270, int(round(270 * h / w))), interpolation=cv2.INTER_AREA).astype(int)
        H, W = f.shape[:2]
        b, g, r = f[..., 0], f[..., 1], f[..., 2]
        amarelo = (r > 165) & (g > 135) & (b < 100)
        branco = (r > 200) & (g > 200) & (b > 200) & (np.abs(r - b) < 45)
        vermelho = (r > 150) & (g < 85) & (b < 85)
        m = amarelo | branco
        topo = m[:int(H * 0.30)].mean() * 100
        fundo = m[int(H * 0.68):].mean() * 100
        ver = vermelho[int(H * 0.06):int(H * 0.30)].mean() * 100
        linhas.append((round(i / fps, 2), round(float(topo), 2), round(float(fundo), 2), round(float(ver), 2)))
    cap.release()
    res[key] = linhas
    # imprime so as transicoes: quadro em que o valor dobra em relacao ao anterior e >= 0.4
    print("==", key, "fps", fps)
    for j in range(1, len(linhas)):
        t, va, vb, vc = linhas[j]
        _, pa, pb, pc = linhas[j - 1]
        ev = []
        if va > 0.4 and va > pa * 1.8 + 0.1: ev.append(f"topo {pa}->{va}")
        if vb > 0.4 and vb > pb * 1.8 + 0.1: ev.append(f"fundo {pb}->{vb}")
        if vc > 0.3 and vc > pc * 1.8 + 0.1: ev.append(f"vermelho {pc}->{vc}")
        if ev:
            print("  ", t, "; ".join(ev))
    print("  amostra:", linhas[:6], "...", linhas[-3:])

(OUT / "onset.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
