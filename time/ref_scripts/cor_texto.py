# -*- coding: utf-8 -*-
"""Cor/luz (k-means, brilho, saturacao) e altura de texto (px normalizado para 1080 de largura)."""
import json
from pathlib import Path
import numpy as np
import cv2

RAIZ = Path(__file__).resolve().parents[2]
REF = RAIZ / "referencias"
OUT = RAIZ / "time" / "ref_quadros"

VIDS = [
    ("01", "01 - Burros (Professor Bigodao).mp4", [4.0, 14.0, 50.0], 0.60, 0.95),
    ("02", "02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4", [7.0, 18.0, 45.0], 0.60, 0.95),
    ("03", "03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4", [29.0, 13.0, 0.5], 0.75, 0.98),
    ("04", "04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4", [6.0, 6.3, 1.5], 0.0, 0.30),
]


def cor_e_luz(p, step=0.5):
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = 0
    bright, sat, dark = [], [], []
    pixels = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if n % max(1, int(round(fps * step))) == 0:
            small = cv2.resize(fr, (108, 192), interpolation=cv2.INTER_AREA)
            hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
            bright.append(float(hsv[..., 2].mean()))
            sat.append(float(hsv[..., 1].mean()))
            dark.append(float((hsv[..., 2] < 80).mean()))
            if len(pixels) < 400:
                pixels.append(small.reshape(-1, 3))
        n += 1
    cap.release()
    pix = np.concatenate(pixels, 0).astype(np.float32)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    k = 6
    _, labels, centers = cv2.kmeans(pix, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(labels.flatten(), minlength=k)
    pal = []
    for i in np.argsort(-cnt):
        b, g, r = centers[i]
        pal.append({"hex": "#%02x%02x%02x" % (int(r), int(g), int(b)), "pct": round(100 * cnt[i] / cnt.sum(), 1)})
    return {"brilho_medio": round(float(np.mean(bright)), 1), "brilho_dp": round(float(np.std(bright)), 1),
            "saturacao_media": round(float(np.mean(sat)), 1),
            "massa_escura_pct": round(100 * float(np.mean(dark)), 1), "paleta_kmeans": pal}


def linhas_texto(p, t, y0, y1):
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fps)))
    ok, fr = cap.read()
    cap.release()
    if not ok:
        return None
    h, w = fr.shape[:2]
    esc = 1080.0 / w
    b, g, r = fr[..., 0].astype(int), fr[..., 1].astype(int), fr[..., 2].astype(int)
    amarelo = (r > 165) & (g > 135) & (b < 100)
    branco = (r > 200) & (g > 200) & (b > 200) & (np.abs(r - b) < 45)
    mask = (amarelo | branco)[int(h * y0):int(h * y1)]
    rows = mask.sum(1)
    lim = 0.012 * w
    runs, start = [], None
    for i, v in enumerate(rows):
        if v >= lim and start is None:
            start = i
        elif v < lim and start is not None:
            if i - start >= 6:
                runs.append((start, i))
            start = None
    if start is not None and len(rows) - start >= 6:
        runs.append((start, len(rows)))
    alturas = [round((a[1] - a[0]) * esc, 1) for a in runs]
    return {"t": t, "alturas_px_em_1080": alturas, "topo_y_frac": [round(y0 + a[0] / (h * (y1 - y0)), 3) for a in runs]}


res = {}
for key, nome, ts, y0, y1 in VIDS:
    p = REF / nome
    d = cor_e_luz(p)
    d["texto"] = [linhas_texto(p, t, y0, y1) for t in ts]
    res[key] = d
    print(key, json.dumps(d, ensure_ascii=False))

(OUT / "cor_texto.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
