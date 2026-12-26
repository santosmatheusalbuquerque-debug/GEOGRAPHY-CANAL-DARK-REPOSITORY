# -*- coding: utf-8 -*-
"""Checagem rápida por ffmpeg (independente do OpenCV): cenas, brilho/cor, onset do título
e conteúdo da legenda automática do YouTube (VTT) x texto narrado.

Grava analise/medidas_video_extra.json. Usada na ANÁLISE-YOUTUBE.md (duração ~40 s).
Uso:
  & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" `
      projetos\\farroupilha\\analise\\medir_video_extra.py
"""
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
PROJ = RAIZ / "projetos" / "farroupilha"
AN = PROJ / "analise"
PUB = PROJ / "youtube" / "published" / "video.mp4"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def cenas(p, limiar=0.10):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-an", "-vf",
                        f"scale=270:-2,select='gt(scene,{limiar})',metadata=print", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    ev, t = [], None
    for line in r.stderr.splitlines():
        if "pts_time:" in line:
            t = float(line.split("pts_time:")[1].split()[0])
        elif "lavfi.scene_score=" in line and t is not None:
            ev.append((round(t, 2), round(float(line.split("lavfi.scene_score=")[1].split()[0]), 3)))
    return ev


def cor(p):
    W, H = 108, 192
    proc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(p), "-an", "-vf",
                             f"fps=2,scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)
    frames = []
    while True:
        b = proc.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        frames.append(np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32))
    proc.wait()
    brilho, sat, escuro = [], [], []
    for f in frames:
        mx = f.max(axis=2); mn = f.min(axis=2)
        brilho.append(float((mx / 255.0).mean() * 255))
        sat.append(float(np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0).mean() * 100))
        escuro.append(float((mx < 80).mean() * 100))
    px = np.concatenate([f.reshape(-1, 3) for f in frames[::3]], 0)
    _, labels, centers = cv2.kmeans(px, 6, None, (3, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(labels.flatten(), minlength=6)
    pal = [{"hex": "#%02x%02x%02x" % (int(centers[i][2]), int(centers[i][1]), int(centers[i][0])),
            "pct": round(100 * float(cnt[i] / cnt.sum()), 1)} for i in np.argsort(-cnt)]
    return {"brilho_medio": round(float(np.mean(brilho)), 1), "brilho_dp": round(float(np.std(brilho)), 1),
            "saturacao_media": round(float(np.mean(sat)), 1), "massa_escura_pct": round(float(np.mean(escuro)), 1),
            "paleta_kmeans": pal,
            "brilho_por_s": [round(float(np.mean(brilho[i * 2:(i + 1) * 2])), 1) for i in range(len(brilho) // 2)]}


def onset(p):
    """% de pixels de texto (amarelo/branco) na faixa superior (36% da altura) nos primeiros 1,5 s."""
    W, H = 270, 480
    proc = subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(p), "-an", "-frames:v", "45",
                             "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)
    ev, i = [], 0
    while True:
        b = proc.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(int)
        r, g, bl = f[..., 0], f[..., 1], f[..., 2]
        m = ((r > 165) & (g > 135) & (bl < 100)) | ((r > 200) & (g > 200) & (bl > 200) & (np.abs(r - bl) < 45))
        ev.append((round(i / 30, 3), round(float(m[:int(H * 0.36)].mean() * 100), 2)))
        i += 1
    proc.wait()
    return {"primeiro_titulo": next((t for t, v in ev if v >= 5.0), None),
            "primeiro_grafismo_qualquer": next((t for t, v in ev if v >= 0.25), None),
            "serie": ev[:16]}


def vtt(p):
    """Extrai cue timings e texto da legenda automática do YouTube."""
    cues = []
    for line in Path(p).read_text(encoding="utf-8").splitlines():
        if "-->" in line:
            cues.append(line.strip())
    texto = " ".join(c for c in Path(p).read_text(encoding="utf-8").splitlines()
                     if c.strip() and "-->" not in c and not c.startswith(("WEBVTT", "Kind:", "Language:")) and not c.strip().isdigit())
    return {"n_cues": len(cues), "primeiro": cues[0] if cues else None, "ultimo": cues[-1] if cues else None, "texto": texto}


def main():
    res = {"cenas_score_0.10": cenas(PUB), "cor": cor(PUB), "onset": onset(PUB),
           "vtt_youtube": vtt(PROJ / "youtube" / "published" / "video.pt.vtt")}
    (AN / "medidas_video_extra.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("cenas:", res["cenas_score_0.10"])
    print("cor:", {k: res["cor"][k] for k in ("brilho_medio", "brilho_dp", "saturacao_media", "massa_escura_pct")})
    print("onset:", res["onset"]["primeiro_titulo"], res["onset"]["primeiro_grafismo_qualquer"])
    print("vtt: cues", res["vtt_youtube"]["n_cues"], "| 1º:", res["vtt_youtube"]["primeiro"], "| último:", res["vtt_youtube"]["ultimo"])


if __name__ == "__main__":
    main()
