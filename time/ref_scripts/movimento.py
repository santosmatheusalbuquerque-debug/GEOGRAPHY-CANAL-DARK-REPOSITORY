# -*- coding: utf-8 -*-
"""Movimento quadro a quadro (diff em cinza, 135x240): picos de corte, energia por segundo, cadencia."""
import json
from pathlib import Path
import numpy as np
import cv2

RAIZ = Path(__file__).resolve().parents[2]
REF = RAIZ / "referencias"
OUT = RAIZ / "time" / "ref_quadros"

VIDS = [
    ("01", "01 - Burros (Professor Bigodao).mp4"),
    ("02", "02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4"),
    ("03", "03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4"),
    ("04", "04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4"),
]

res = {}
for key, nome in VIDS:
    p = REF / nome
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    prev = None
    diffs = []
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(fr, (135, 240), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None:
            diffs.append(float(np.abs(g - prev).mean()))
        prev = g
        i += 1
    cap.release()
    d = np.array(diffs)
    t = np.arange(len(d)) / fps
    # picos: diff > 6x mediana local (janela 1 s) e > 8
    peaks = []
    for j in range(len(d)):
        lo = max(0, j - int(fps))
        hi = min(len(d), j + int(fps) + 1)
        med = np.median(d[lo:hi]) + 1e-3
        if d[j] > max(8.0, 6 * med):
            if not peaks or (t[j] - peaks[-1][0]) > 0.15:
                peaks.append((round(float(t[j]), 3), round(float(d[j]), 1)))
    # energia por segundo
    sec = []
    for s in range(int(np.ceil(t[-1]))):
        m = (t >= s) & (t < s + 1)
        if m.any():
            sec.append(round(float(d[m].mean()), 2))
    # cadencia de desenho: fração de quadros "quase parados" (diff < 0.15) e "mudou" (>0.6)
    res[key] = {"fps": fps, "n_quadros": i, "diff_mediana": round(float(np.median(d)), 2),
                "diff_p90": round(float(np.percentile(d, 90)), 2),
                "frac_parado": round(float((d < 0.15).mean()), 2),
                "frac_mudou": round(float((d > 0.6).mean()), 2),
                "picos": peaks, "energia_por_s": sec}
    print(f"== {key} fps={fps:.2f} n={i} dif_med={np.median(d):.2f} p90={np.percentile(d,90):.2f} parado={(d<0.15).mean():.2f} mudou={(d>0.6).mean():.2f}")
    print("   picos:", peaks[:60])
    print("   energia/s:", sec[:80])

(OUT / "movimento.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
