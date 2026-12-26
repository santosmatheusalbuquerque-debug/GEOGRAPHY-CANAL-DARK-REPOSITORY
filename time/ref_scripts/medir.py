# -*- coding: utf-8 -*-
"""Mede as referencias locais: corte (ffmpeg scene), folhas de contato, paleta, brilho, movimento."""
import json, os, subprocess, sys
from pathlib import Path

import numpy as np
import cv2

RAIZ = Path(__file__).resolve().parents[2]
REF = RAIZ / "referencias"
OUT = RAIZ / "time" / "ref_quadros"
OUT.mkdir(parents=True, exist_ok=True)

VIDS = [
    ("01", "01 - Burros (Professor Bigodao).mp4"),
    ("02", "02 - O Pais Que Nao Existe - Transnistria (Codigo Fronteira).mp4"),
    ("03", "03 - E se o Brasil saisse navegando (Por Tras da Coisa).mp4"),
    ("04", "04 - Countries that Expanded Over Time (Austro-Canadian_Editz).mp4"),
]


def ffprobe_dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def cenas(p, thr=0.30):
    """Cortes por scene score do ffmpeg (select + metadata)."""
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-an",
           "-vf", f"scale=270:-2,select='gt(scene,{thr})',metadata=print", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    ts = []
    for line in r.stderr.splitlines():
        if "pts_time:" in line:
            ts.append(round(float(line.split("pts_time:")[1].split()[0]), 3))
    return ts


def cenas_histerese(p, lo=0.18, hi=0.45):
    """Duas passadas: candidatos em lo, confirma se vizinhos nao tem score maior (evita contar 2x a mesma transicao)."""
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-an",
           "-vf", f"scale=270:-2,select='gt(scene,{lo/3:.3f})',metadata=print", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    ev = []
    t = None
    for line in r.stderr.splitlines():
        if "pts_time:" in line:
            t = float(line.split("pts_time:")[1].split()[0])
        elif "lavfi.scene_score=" in line and t is not None:
            s = float(line.split("lavfi.scene_score=")[1].split()[0])
            ev.append((t, s))
    # picos: locais com score >= lo e maior vizinho
    out = []
    for i, (tt, s) in enumerate(ev):
        if s < lo:
            continue
        prev_s = ev[i - 1][1] if i > 0 and ev[i][0] - ev[i - 1][0] < 0.25 else 0
        next_s = ev[i + 1][1] if i + 1 < len(ev) and ev[i + 1][0] - ev[i][0] < 0.25 else 0
        if s >= prev_s and s >= next_s:
            out.append(round(tt, 3))
    # dedup em janela de 120 ms
    ded = []
    for tt in out:
        if not ded or tt - ded[-1] > 0.12:
            ded.append(tt)
    return ded


def grade(p, fps_out=1.0, cols=6, tile_w=216, prefix="", t0=None, t1=None):
    """Folha de contato com carimbo de tempo em cada quadro."""
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    dur = ffprobe_dur(p)
    tiles = []
    if t0 is None:
        t0, t1 = 0.0, dur
    times = []
    t = t0
    while t < t1 - 1e-6:
        times.append(t)
        t += 1.0 / fps_out
    for tt in times:
        cap.set(cv2.CAP_PROP_POS_MSEC, tt * 1000.0)
        ok, fr = cap.read()
        if not ok:
            continue
        h, w = fr.shape[:2]
        th = int(round(tile_w * h / w))
        fr = cv2.resize(fr, (tile_w, th), interpolation=cv2.INTER_AREA)
        cv2.rectangle(fr, (0, 0), (74, 22), (0, 0, 0), -1)
        cv2.putText(fr, f"{tt:5.1f}s", (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(fr)
    cap.release()
    if not tiles:
        return []
    th = tiles[0].shape[0]
    per = cols * 5  # 5 linhas por folha
    files = []
    for s in range(0, len(tiles), per):
        chunk = tiles[s:s + per]
        rows = (len(chunk) + cols - 1) // cols
        sheet = np.zeros((rows * th, cols * tile_w, 3), np.uint8)
        for i, fr in enumerate(chunk):
            r, c = divmod(i, cols)
            sheet[r * th:(r + 1) * th, c * tile_w:(c + 1) * tile_w] = fr
        fn = OUT / f"{prefix}_folha{s//per + 1}.jpg"
        cv2.imwrite(str(fn), sheet, [cv2.IMWRITE_JPEG_QUALITY, 85])
        files.append(str(fn))
    return files


def cor_e_luz(p, step=0.5):
    """Brilho, saturacao e cor dominante por amostra. Devolve agregados e paleta k-means."""
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = 0
    bright, sat = [], []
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
            "saturacao_media": round(float(np.mean(sat)), 1), "paleta_kmeans": pal}


def main():
    res = {}
    for key, nome in VIDS:
        p = REF / nome
        dur = ffprobe_dur(p)
        c30 = cenas(p, 0.30)
        ch = cenas_histerese(p, 0.18)
        res[key] = {"arquivo": nome, "duracao": round(dur, 2), "cortes_0.30": c30, "cortes_histerese": ch}
        print(key, "dur", round(dur, 2), "| cortes 0.30:", len(c30), "| histerese:", len(ch))
        print("  0.30:", c30)
        print("  hist:", ch)
    (OUT / "cortes.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
