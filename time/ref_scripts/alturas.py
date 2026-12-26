# -*- coding: utf-8 -*-
"""Alturas de texto (px em 1080 de largura) por cor: 03 titulo amarelo (topo), 04 subtitulo vermelho/verde."""
import numpy as np
import cv2
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REF = RAIZ / "referencias"
OUT = RAIZ / "time" / "ref_quadros"


def runs_de(mask, lim):
    rows = mask.sum(1)
    out, s = [], None
    for i, v in enumerate(rows):
        if v >= lim and s is None:
            s = i
        elif v < lim and s is not None:
            if i - s >= 6:
                out.append((s, i))
            s = None
    if s is not None and len(rows) - s >= 6:
        out.append((s, len(rows)))
    return out


def medir(nome, t, y0, y1, cor):
    cap = cv2.VideoCapture(str(REF / nome))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, fr = cap.read()
    cap.release()
    h, w = fr.shape[:2]
    esc = 1080.0 / w
    b, g, r = [fr[..., i].astype(int) for i in range(3)]
    if cor == "amarelo":
        m = (r > 180) & (g > 150) & (b < 90)
    elif cor == "branco":
        m = (r > 215) & (g > 215) & (b > 215)
    elif cor == "vermelho":
        m = (r > 150) & (g < 90) & (b < 90)
    elif cor == "verde":
        m = (g > 120) & (r < 120) & (b < 120)
    m = m[int(h * y0):int(h * y1)]
    rr = runs_de(m, 0.012 * w)
    print(nome[:2], f"t={t}", cor, "linhas px(1080):", [round((a[1] - a[0]) * esc, 1) for a in rr],
          "y_frac:", [round(y0 + a[0] / h, 3) for a in rr])


medir("03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4", 0.5, 0.0, 0.25, "amarelo")
medir("03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4", 29.0, 0.78, 0.95, "amarelo")
medir("03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4", 1.3, 0.55, 0.75, "amarelo")
medir("04 - Countries that Expanded over Time (Austro-Canadian_Editz).mp4".replace("over", "Over"), 18.0, 0.05, 0.22, "verde")
medir("04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4", 6.3, 0.05, 0.22, "vermelho")
medir("04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4", 6.0, 0.0, 0.22, "branco")
medir("02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4", 18.0, 0.02, 0.2, "branco")
medir("02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4", 7.0, 0.03, 0.15, "branco")
medir("01 - Burros (Professor Bigodao).mp4", 4.0, 0.80, 1.0, "amarelo")
