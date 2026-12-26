# -*- coding: utf-8 -*-
"""Folhas de contato (leitura sequencial, sem seek) com carimbo de tempo. Escreve via imencode (caminho unicode)."""
from pathlib import Path
import numpy as np
import cv2

RAIZ = Path(__file__).resolve().parents[2]
REF = RAIZ / "referencias"
OUT = RAIZ / "time" / "ref_quadros"
OUT.mkdir(parents=True, exist_ok=True)


def salvar(path, img, q=85):
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, q])
    path.write_bytes(buf.tobytes())


def folhas(p, specs, cols=6, linhas=5, tile_w=216):
    """specs: lista de dict(prefix, fps, t0, t1). Devolve dict prefix -> [arquivos]."""
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    ntot = cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0
    dur = ntot / fps if fps else 0
    for s in specs:
        s["t0"] = float(s.get("t0", 0.0))
        s["t1"] = min(float(s.get("t1", 1e9)), dur)
        s["alvos"] = []
        t = s["t0"]
        while t < s["t1"] - 1e-6:
            s["alvos"].append(round(t, 3))
            t += 1.0 / s["fps"]
        s["i"] = 0
        s["tiles"] = []
    n = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        tt = n / fps
        for s in specs:
            while s["i"] < len(s["alvos"]) and tt >= s["alvos"][s["i"]] - 1e-3:
                alvo = s["alvos"][s["i"]]
                h, w = fr.shape[:2]
                th = int(round(tile_w * h / w))
                small = cv2.resize(fr, (tile_w, th), interpolation=cv2.INTER_AREA).copy()
                cv2.rectangle(small, (0, 0), (80, 24), (0, 0, 0), -1)
                cv2.putText(small, f"{alvo:5.2f}s", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
                s["tiles"].append(small)
                s["i"] += 1
        n += 1
    cap.release()
    saida = {}
    for s in specs:
        tiles = s["tiles"]
        saida[s["prefix"]] = []
        if not tiles:
            continue
        th = max(x.shape[0] for x in tiles)
        tiles = [cv2.resize(x, (tile_w, th)) if x.shape[0] != th else x for x in tiles]
        per = cols * linhas
        for k in range(0, len(tiles), per):
            ch = tiles[k:k + per]
            rows = (len(ch) + cols - 1) // cols
            sheet = np.zeros((rows * th, cols * tile_w, 3), np.uint8)
            for i, fr in enumerate(ch):
                r, c = divmod(i, cols)
                sheet[r * th:(r + 1) * th, c * tile_w:(c + 1) * tile_w] = fr
            fn = OUT / f"{s['prefix']}_folha{k // per + 1}.jpg"
            salvar(fn, sheet)
            saida[s["prefix"]].append(fn.name)
        print(s["prefix"], len(tiles), saida[s["prefix"]], flush=True)
    return saida


if __name__ == "__main__":
    import sys
    V = [
        ("01", "01 - Burros (Professor Bigodao).mp4", 1.0),
        ("02", "02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4", 1.0),
        ("03", "03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4", 1.0),
        ("04", "04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4", 2.0),
    ]
    so = sys.argv[1:] or None
    for key, nome, fps in V:
        if so and key not in so:
            continue
        specs = [dict(prefix=key, fps=fps, t0=0.0, t1=1e9),
                 dict(prefix=key + "_gancho", fps=4.0, t0=0.0, t1=3.0)]
        folhas(REF / nome, specs)
