# -*- coding: utf-8 -*-
"""Medições extras do Farroupilha: fala/legendas (geometria e ritmo) e níveis de áudio por stem.

Roda com o Python do venv-mapa (tem Pillow e numpy). Não depende de vídeo.
Uso: venv-mapa\\Scripts\\python.exe projetos\\farroupilha\\analise\\medir_extra.py
"""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
PROJ = RAIZ / "projetos" / "farroupilha"
AN = PROJ / "analise"
SOM = PROJ / "som"
FONTES = RAIZ / "recursos" / "fontes"
AN.mkdir(exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

res = {}

# ------------------------------------------------------------------ fala
pal = json.loads((PROJ / "narracoes" / "palavras.json").read_text(encoding="utf-8"))
n = len(pal)
t0, t1 = pal[0]["t0"], pal[-1]["t1"]
dur_fala = t1 - t0
gaps = [pal[i + 1]["t0"] - pal[i]["t1"] for i in range(n - 1)]

# frases (pelas pausas > 0.3 s)
frases, cur = [], [pal[0]]
for i in range(1, n):
    if pal[i]["t0"] - pal[i - 1]["t1"] > 0.30:
        frases.append(cur); cur = []
    cur.append(pal[i])
frases.append(cur)
res["fala"] = {
    "n_palavras": n, "inicio": t0, "fim": round(t1, 3), "duracao_fala_s": round(dur_fala, 3),
    "ppm": round(n / dur_fala * 60),
    "frases": [
        {"t0": f[0]["t0"], "t1": f[-1]["t1"], "s": round(f[-1]["t1"] - f[0]["t0"], 2),
         "palavras": len(f), "ppm": round(len(f) / (f[-1]["t1"] - f[0]["t0"]) * 60),
         "texto": " ".join(w["w"] for w in f)}
        for f in frases
    ],
    "pausas": [{"t": round(pal[i + 1]["t0"], 2), "s": round(g, 2)} for i, g in enumerate(gaps) if g > 0.30],
    "maior_pausa": round(max(gaps), 3),
}

# ------------------------------------------------------------------ legendas (mesma lógica do render.py)
def chunks2(palavras):
    out, cur = [], []
    for i, w in enumerate(palavras):
        tok = w["w"]
        cur.append(dict(w=tok, t0=w["t0"], t1=w["t1"]))
        gap = (palavras[i + 1]["t0"] - w["t1"]) if i + 1 < len(palavras) else 9
        if len(cur) >= 3 or tok[-1] in ".,:;?!" or gap > 0.22:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def fonte(nome, tam, peso=400):
    arq = {"anton": "Anton-Regular.ttf", "bebas": "BebasNeue-Regular.ttf", "oswald": "Oswald-variable.ttf",
           "montserrat": "Montserrat-variable.ttf", "inter": "Inter-variable.ttf"}[nome]
    f = ImageFont.truetype(str(FONTES / arq), tam)
    if nome in ("oswald", "montserrat", "inter"):
        try:
            f.set_variation_by_axes([peso])
        except Exception:
            pass
    return f


def altura_cap(nome, tam, peso=400):
    f = fonte(nome, tam, peso)
    bb = f.getbbox("H")
    bb2 = f.getbbox("ÁÇÃ")
    return {"fonte": nome, "tam": tam, "peso": peso, "cap_H": bb[3] - bb[1],
            "caixa_alta_com_acento": bb2[3] - bb2[1], "bbox_acento": bb2}


ch = chunks2(pal)
inter60 = fonte("inter", 60, 800)
linhas = []
for c in ch:
    ws = [x["w"].upper() for x in c]
    largs = [ImageDraw.Draw(Image.new("RGB", (10, 10))).textlength(w, font=inter60) for w in ws]
    tot = sum(largs) + 26 * (len(ws) - 1)
    linhas.append({"t0": c[0]["t0"], "t1": c[-1]["t1"], "palavras": ws, "largura_px": int(round(tot)),
                   "x0": int(round(540 - tot / 2)), "x1": int(round(540 + tot / 2)),
                   "estoura_margem_960": bool(540 + tot / 2 > 960 or 540 - tot / 2 < 80)})
visiveis = [l for l in linhas if (l["t1"] - l["t0"]) > 0]
res["legendas"] = {
    "n_blocos": len(linhas),
    "largura_max_px": max(l["largura_px"] for l in linhas),
    "blocos_estourando_margem": [l for l in linhas if l["estoura_margem_960"]],
    "duracao_mediana_bloco": round(float(np.median([l["t1"] - l["t0"] for l in visiveis])), 2),
    "duracao_min_bloco": round(float(min(l["t1"] - l["t0"] for l in visiveis)), 2),
    "duracao_max_bloco": round(float(max(l["t1"] - l["t0"] for l in visiveis)), 2),
    "blocos": [f"{l['t0']:5.2f}-{l['t1']:5.2f}  {' '.join(l['palavras'])}  ({l['largura_px']}px)" for l in linhas],
    "vazios_entre_blocos_s": [round(linhas[i + 1]["t0"] - linhas[i]["t1"], 2) for i in range(len(linhas) - 1)
                               if linhas[i + 1]["t0"] - linhas[i]["t1"] > 0.05],
}
res["tamanhos"] = {
    "legenda_inter_60_800": altura_cap("inter", 60, 800),
    "titulo_gancho_anton_84": altura_cap("anton", 84),
    "titulo_gancho_pais_anton_120": altura_cap("anton", 120),
    "titulo_bloco_anton_70": altura_cap("anton", 70),
    "texto_apoio_anton_50": altura_cap("anton", 50),
    "carimbo_anton_52_64": [altura_cap("anton", 52), altura_cap("anton", 56), altura_cap("anton", 64)],
    "cta_anton_96": altura_cap("anton", 96),
    "watermark_anton_40": altura_cap("anton", 40),
}

# ------------------------------------------------------------------ áudio (stems)
def ler_wav(p):
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        return x, w.getframerate(), w.getnchannels()


def salvar_wav(p, y, sr=48000):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())


def lufs(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, errors="replace")
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    lra = re.findall(r"LRA:\s+(-?[\d.]+) LU", r.stderr)
    return {"I": float(i[-1]) if i else None, "TP": float(tp[-1]) if tp else None, "LRA": float(lra[-1]) if lra else None}


def rms_db(x):
    return float(20 * np.log10(max(1e-9, float(np.sqrt(np.mean(x.astype(np.float64) ** 2))))))


voz, sr, _ = ler_wav(SOM / "voz_n.wav")
pre, sr2, _ = ler_wav(SOM / "pre.wav")
N = min(len(pre), len(voz))
voz_a = np.zeros(N, np.float32); voz_a[:min(N, len(voz))] = voz[:min(N, len(voz))]
resid = pre[:N] - 0.95 * voz_a           # = drone + SFX (como em audio.py)
bg = AN / "_tmp_bg_drone_sfx.wav"
salvar_wav(bg, resid, sr)
a = {"voz_n": lufs(SOM / "voz_n.wav"), "pre": lufs(SOM / "pre.wav"), "mix": lufs(SOM / "mix.wav"),
     "fundo_drone_mais_sfx": lufs(bg),
     "rms_voz_db": round(rms_db(voz_a - 0.0 * voz_a), 2), "rms_fundo_db": round(rms_db(resid), 2)}
a["diferenca_rms_fundo_vs_voz_db"] = round(a["rms_fundo_db"] - a["rms_voz_db"], 1)
# sem voz (pausas > 0,30 s): fundo isolado
mask = np.ones(N, bool)
for w in pal:
    i0, i1 = int(w["t0"] * sr), int((w["t1"] + 0.08) * sr)
    mask[max(0, i0):min(N, i1)] = False
if mask.sum() > sr * 0.2:
    a["rms_fundo_nas_pausas_db"] = round(rms_db(resid[mask]), 2)
    a["rms_voz_ativa_db"] = round(rms_db(voz_a[~mask]), 2)
    a["s_pausas_reais"] = round(float(mask.sum() / sr), 2)
# último 0,6 s (cauda)
tail = int(0.6 * sr)
a["rms_ultimos_0_6s_pre_db"] = round(rms_db(pre[-tail:]), 2)
a["rms_ultimos_0_1s_pre_db"] = round(rms_db(pre[-int(0.1 * sr):]), 2)
bg.unlink(missing_ok=True)
res["audio_stems"] = a

# ------------------------------------------------------------------ picos de áudio: eventos SFX (do eventos.json)
ev = json.loads((SOM / "eventos.json").read_text(encoding="utf-8"))
res["eventos_som"] = {"n_total": len(ev), "tipos": {k: sum(1 for e in ev if e[0] == k) for k in sorted(set(e[0] for e in ev))},
                      "fora_do_ticks": [(e[0], e[1], e[2]) for e in ev if e[0] != "tick"]}

(AN / "medidas_extra.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: res[k] for k in ("fala", "audio_stems", "eventos_som")}, ensure_ascii=False, indent=1))
print("legendas: n=", len(linhas), "largura_max=", res["legendas"]["largura_max_px"],
      "mediana_s=", res["legendas"]["duracao_mediana_bloco"], "min=", res["legendas"]["duracao_min_bloco"],
      "max=", res["legendas"]["duracao_max_bloco"])
print("estouros:", res["legendas"]["blocos_estourando_margem"])
print("tamanhos:", json.dumps(res["tamanhos"], ensure_ascii=False))
print("blocos:")
for l in res["legendas"]["blocos"]:
    print("  ", l)
