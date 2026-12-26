# -*- coding: utf-8 -*-
"""Medições do Short publicado "Farroupilha" (YouTube x9vFlFwDXDI) contra a régua das referências.

Gera em analise/quadros/: folhas de contato (1 fps, gancho 4 fps, início 10 fps), quadros inteiros
selecionados e o JSON analise/medidas.json com movimento, cortes, brilho/cor, onset gráfico,
geometria das legendas e comparação publicado × entrega local.

Uso (venv-mapa):
    & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" projetos\\farroupilha\\analise\\medir.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
PROJ = RAIZ / "projetos" / "farroupilha"
PUB = PROJ / "youtube" / "published" / "video.mp4"
LOC = PROJ / "entrega" / "farroupilha.mp4"
OUT = PROJ / "analise"
Q = OUT / "quadros"
Q.mkdir(parents=True, exist_ok=True)


def salvar(path, img, q=88):
    ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, q])
    path.write_bytes(buf.tobytes())


def ffprobe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate,sample_rate,channels,nb_frames",
                        "-of", "json", str(p)], capture_output=True, text=True)
    return json.loads(r.stdout)


def cenas(p, lo=0.18):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-an",
           "-vf", f"scale=270:-2,select='gt(scene,{lo/3:.3f})',metadata=print", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    ev, t = [], None
    for line in r.stderr.splitlines():
        if "pts_time:" in line:
            t = float(line.split("pts_time:")[1].split()[0])
        elif "lavfi.scene_score=" in line and t is not None:
            ev.append((t, float(line.split("lavfi.scene_score=")[1].split()[0])))
    out = []
    for i, (tt, s) in enumerate(ev):
        if s < lo:
            continue
        prev_s = ev[i - 1][1] if i > 0 and ev[i][0] - ev[i - 1][0] < 0.25 else 0
        next_s = ev[i + 1][1] if i + 1 < len(ev) and ev[i + 1][0] - ev[i][0] < 0.25 else 0
        if s >= prev_s and s >= next_s and (not out or tt - out[-1] > 0.12):
            out.append(round(tt, 3))
    return out


def folha(p, prefix, fps_alvo, t0, t1, cols, linhas, tile_w=216, out_dir=Q):
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    alvos, t = [], t0
    while t < t1 - 1e-6:
        alvos.append(round(t, 3))
        t += 1.0 / fps_alvo
    tiles, i, n = [], 0, 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        tt = n / fps
        while i < len(alvos) and tt >= alvos[i] - 1e-3:
            h, w = fr.shape[:2]
            th = int(round(tile_w * h / w))
            small = cv2.resize(fr, (tile_w, th), interpolation=cv2.INTER_AREA).copy()
            cv2.rectangle(small, (0, 0), (84, 24), (0, 0, 0), -1)
            cv2.putText(small, f"{alvos[i]:5.2f}s", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(small)
            i += 1
        n += 1
    cap.release()
    arqs = []
    per = cols * linhas
    for k in range(0, len(tiles), per):
        ch = tiles[k:k + per]
        th = max(x.shape[0] for x in ch)
        ch = [x if x.shape[0] == th else cv2.resize(x, (tile_w, th)) for x in ch]
        rows = (len(ch) + cols - 1) // cols
        sheet = np.zeros((rows * th, cols * tile_w, 3), np.uint8)
        for j, fr in enumerate(ch):
            r, c = divmod(j, cols)
            sheet[r * th:(r + 1) * th, c * tile_w:(c + 1) * tile_w] = fr
        fn = out_dir / f"{prefix}_folha{k // per + 1}.jpg"
        salvar(fn, sheet)
        arqs.append(fn.name)
    return arqs


def quadros_em(p, tempos, out_dir=Q, prefix="f"):
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    alvos = sorted((round(t * fps), t) for t in tempos)
    idx, i, feitos = 0, 0, []
    while idx < len(alvos):
        ok, fr = cap.read()
        if not ok:
            break
        while idx < len(alvos) and i >= alvos[idx][0]:
            fn = out_dir / f"{prefix}_{alvos[idx][1]:05.2f}.jpg"
            salvar(fn, fr, q=92)
            feitos.append(fn.name)
            idx += 1
        i += 1
    cap.release()
    return feitos


def movimento(p):
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    prev, diffs, i = None, [], 0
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
    t = (np.arange(len(d)) + 1) / fps
    peaks = []
    for j in range(len(d)):
        lo, hi = max(0, j - int(fps)), min(len(d), j + int(fps) + 1)
        med = np.median(d[lo:hi]) + 1e-3
        if d[j] > max(8.0, 6 * med):
            if not peaks or (t[j] - peaks[-1][0]) > 0.15:
                peaks.append((round(float(t[j]), 3), round(float(d[j]), 1)))
    sec = []
    for s in range(int(np.ceil(t[-1]))):
        m = (t >= s) & (t < s + 1)
        if m.any():
            sec.append(round(float(d[m].mean()), 2))
    return {"fps": fps, "n_quadros": i,
            "diff_mediana": round(float(np.median(d)), 2), "diff_p90": round(float(np.percentile(d, 90)), 2),
            "diff_max": round(float(d.max()), 2),
            "frac_parado": round(float((d < 0.15).mean()), 2), "frac_mudou": round(float((d > 0.6).mean()), 2),
            "picos": peaks, "energia_por_s": sec}


def cor_luz(p, passo=0.5):
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    n, brilho, sat, escuro, pix = 0, [], [], [], []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if n % max(1, int(round(fps * passo))) == 0:
            small = cv2.resize(fr, (108, 192), interpolation=cv2.INTER_AREA)
            hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
            brilho.append(float(hsv[..., 2].mean())); sat.append(float(hsv[..., 1].mean()))
            escuro.append(float((hsv[..., 2] < 80).mean()))
            if len(pix) < 400:
                pix.append(small.reshape(-1, 3))
        n += 1
    cap.release()
    px = np.concatenate(pix, 0).astype(np.float32)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    _, labels, centers = cv2.kmeans(px, 6, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(labels.flatten(), minlength=6)
    pal = [{"hex": "#%02x%02x%02x" % (int(centers[i][2]), int(centers[i][1]), int(centers[i][0])),
            "pct": round(100 * cnt[i] / cnt.sum(), 1)} for i in np.argsort(-cnt)]
    return {"brilho_medio": round(float(np.mean(brilho)), 1), "brilho_dp": round(float(np.std(brilho)), 1),
            "saturacao_media": round(float(np.mean(sat)), 1),
            "massa_escura_pct": round(100 * float(np.mean(escuro)), 1), "paleta_kmeans": pal}


def onset(p, dur=3.0):
    """Primeiro quadro com texto/gráfico visível: pixels amarelo/branco no topo inteiro e faixa título."""
    cap = cv2.VideoCapture(str(p))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    linhas, i = [], 0
    while i < int(round(dur * fps)):
        ok, fr = cap.read()
        if not ok:
            break
        f = cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA).astype(int)
        H, W = f.shape[:2]
        b, g, r = f[..., 0], f[..., 1], f[..., 2]
        amarelo = (r > 165) & (g > 135) & (b < 100)
        branco = (r > 200) & (g > 200) & (b > 200) & (np.abs(r - b) < 45)
        m = amarelo | branco
        topo = float(m[:int(H * 0.36)].mean() * 100)
        linhas.append({"t": round(i / fps, 3), "topo_pct": round(topo, 2),
                       "topo_px": int(m[:int(H * 0.36)].sum()),
                       "frame_mean": round(float(fr.mean()), 1)})
        i += 1
    cap.release()
    # primeiro quadro com >= 0.25% de pixels de texto no topo
    prim = next((x for x in linhas if x["topo_pct"] >= 0.25), None)
    return {"frames": linhas[:max(1, int(round(fps * 1.0)))], "primeiro_evento_grafico": prim}


def psnr_publicado_local(tempos):
    """Compara quadros no mesmo instante (publicado AV1 ~1,3 Mbps x entrega H.264 ~12 Mbps)."""
    saida = []
    capA, capB = cv2.VideoCapture(str(PUB)), cv2.VideoCapture(str(LOC))
    fps = 30.0
    for t in tempos:
        for cap in (capA, capB):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fps)))
        okA, a = capA.read(); okB, b = capB.read()
        if not (okA and okB):
            saida.append({"t": t, "erro": "sem quadro"}); continue
        h = min(a.shape[0], b.shape[0]); w = min(a.shape[1], b.shape[1])
        a2 = a[:h, :w].astype(np.float32); b2 = b[:h, :w].astype(np.float32)
        mse = float(np.mean((a2 - b2) ** 2))
        psnr = round(float(10 * np.log10(255 ** 2 / max(mse, 1e-9))), 2)
        # crop 300x300 no mapa (fora de texto) para ver grão/compressão
        y0, x0 = 760, 390
        ca, cb = a[y0:y0 + 300, x0:x0 + 300], b[y0:y0 + 300, x0:x0 + 300]
        mse_c = float(np.mean((ca.astype(np.float32) - cb.astype(np.float32)) ** 2))
        saida.append({"t": t, "psnr_global": psnr, "psnr_crop_mapa": round(float(10 * np.log10(255 ** 2 / max(mse_c, 1e-9))), 2)})
        if abs(t - 22.5) < 0.01:
            salvar(Q / "cmp_local_22.50.jpg", b, q=95)
            salvar(Q / "cmp_publicado_22.50.jpg", a, q=95)
            # recorte ampliado 3x lado a lado (mapa/cartão)
            rec = np.hstack([cb, np.full((300, 8, 3), 255, np.uint8), ca])
            rec = cv2.resize(rec, (rec.shape[1] * 2, rec.shape[0] * 2), interpolation=cv2.INTER_NEAREST)
            salvar(Q / "cmp_crop_22.50_local_vs_publicado.jpg", rec, q=95)
    capA.release(); capB.release()
    return saida


def main():
    res = {"arquivos": {"publicado": ffprobe(PUB), "local": ffprobe(LOC)}}
    dur = float(res["arquivos"]["publicado"]["format"]["duration"])
    res["duracao_publicada"] = dur

    # folhas de contato
    res["folhas"] = {
        "1fps": folha(PUB, "1fps", 1.0, 0.0, dur, 6, 5),
        "gancho_4fps": folha(PUB, "gancho4", 4.0, 0.0, 5.0, 5, 4),
        "inicio_10fps": folha(PUB, "inicio10", 10.0, 0.0, 1.0, 5, 2),
        "cta_4fps": folha(PUB, "cta4", 4.0, 42.0, dur, 5, 4),
    }
    tempos_full = [0.0, 0.05, 0.5, 1.5, 3.0, 4.5, 6.0, 7.5, 8.4, 9.5, 11.5, 13.0, 14.5, 16.0,
                   18.5, 20.0, 21.5, 23.5, 25.0, 26.5, 28.0, 29.5, 30.5, 32.5, 34.0, 36.0,
                   37.5, 38.8, 40.0, 41.5, 43.0, 44.5, 46.0, 48.5]
    res["quadros_inteiros"] = quadros_em(PUB, tempos_full, prefix="f")

    res["cenas_histerese"] = cenas(PUB)
    res["movimento"] = movimento(PUB)
    res["cor_luz"] = cor_luz(PUB)
    res["onset"] = onset(PUB, 3.0)
    res["psnr_local_vs_publicado"] = psnr_publicado_local([2.0, 6.0, 11.5, 16.0, 22.5, 29.0, 34.0, 39.0, 41.5, 46.0])

    # fala: palavras
    pal = json.loads((PROJ / "narracoes" / "palavras.json").read_text(encoding="utf-8"))
    n_pal = len(pal)
    t0v, t1v = pal[0]["t0"], pal[-1]["t1"]
    gaps = [round(pal[i + 1]["t0"] - pal[i]["t1"], 3) for i in range(n_pal - 1)]
    res["fala"] = {"n_palavras": n_pal, "inicio_s": t0v, "fim_s": round(t1v, 3),
                   "palavras_por_s": round(n_pal / (t1v - t0v), 2),
                   "palavras_por_min": round(n_pal / (t1v - t0v) * 60),
                   "gaps_gt_0_3s": [{"depois_de": pal[i]["w"], "gap": g} for i, g in enumerate(gaps) if g > 0.3],
                   "maior_gap": max(gaps) if gaps else 0,
                   "primeiras_palavras": pal[:8]}
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("ok ->", OUT / "medidas.json")
    print("duração:", dur, "| palavras:", n_pal, "| ppm:", res["fala"]["palavras_por_min"])
    print("cenas (histerese):", res["cenas_histerese"])
    mv = res["movimento"]
    print("movimento: mediana", mv["diff_mediana"], "p90", mv["diff_p90"], "max", mv["diff_max"],
          "parado", mv["frac_parado"], "mudou", mv["frac_mudou"])
    print("picos movimento:", mv["picos"])
    print("energia/s:", mv["energia_por_s"])
    print("onset:", res["onset"]["primeiro_evento_grafico"])
    print("PSNR:", res["psnr_local_vs_publicado"])


if __name__ == "__main__":
    main()
