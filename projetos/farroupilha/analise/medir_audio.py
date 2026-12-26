# -*- coding: utf-8 -*-
"""Mede o áudio do Short publicado (v1) contra a remixagem local (v2 do áudio).

Compara:
  - loudness (EBU R128: integrado, LRA, pico) do publicado x entrega/audio_novo x som/mix.wav
  - chiado: energia acima de 300 Hz nas pausas da fala (o drone antigo tinha ruído branco)
  - nível do fundo em relação à voz (dB) e canais (conteúdo mono x estéreo)
  - picos dos SFX no fundo isolado (resíduo = pré-mix - voz)

Saída: analise/medidas_audio.json. Requer ffmpeg/ffprobe no PATH e venv-mapa.
Uso:
  & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" `
      projetos\\farroupilha\\analise\\medir_audio.py
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
PROJ = RAIZ / "projetos" / "farroupilha"
AN = PROJ / "analise"
PUB = PROJ / "youtube" / "published" / "video.mp4"
NOVO = PROJ / "entrega" / "farroupilha_audio_novo.mp4"
MIX = PROJ / "som" / "mix.wav"
SR = 48000
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def rodar(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def ebur(p):
    r = rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"])
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    lra = re.findall(r"LRA:\s+(-?[\d.]+) LU", r.stderr)
    return {"I_LUFS": float(i[-1]) if i else None, "TP_dBFS": float(tp[-1]) if tp else None,
            "LRA_LU": float(lra[-1]) if lra else None}


def extrair_wav(p, destino):
    rodar(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(p), "-vn",
           "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(destino)])
    with wave.open(str(destino)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return x


def db(x):
    return round(float(20 * np.log10(max(1e-9, np.sqrt(np.mean(x.astype(np.float64) ** 2))))), 1)


def pausas_e_fala(x, palavras):
    n = len(x)
    mask = np.ones(n, bool)
    for w in palavras:
        mask[max(0, int((w["t0"] - 0.05) * SR)):min(n, int((w["t1"] + 0.10) * SR))] = False
    g = 0.25 * SR
    seg = [x[i:i + int(g)] for i in range(0, n - int(g), int(g)) if mask[i:i + int(g)].mean() > 0.95]
    pausas = np.concatenate(seg) if seg else np.zeros(1, np.float32)
    return pausas, x[~mask]


def bandas(v):
    X = np.abs(np.fft.rfft(v)) ** 2
    f = np.fft.rfftfreq(len(v), 1 / SR)
    tot = float(X.sum()) + 1e-20
    out = {}
    for lo, hi in [(0, 300), (300, 1000), (1000, 4000), (4000, 12000), (12000, 24000)]:
        out[f"{lo}-{hi}Hz"] = round(100 * float(X[(f >= lo) & (f < hi)].sum()) / tot, 1)
    out[">300Hz"] = round(100 * float(X[f >= 300].sum()) / tot, 1)
    out[">1kHz"] = round(100 * float(X[f >= 1000].sum()) / tot, 1)
    return out


def canais(p):
    """Diferença entre L e R: se o conteúdo é mono, sobra só ruído de codificação."""
    r = rodar(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-vn",
               "-af", "pan=mono|c0=0.5*c0-0.5*c1,volumedetect", "-f", "null", "-"])
    mv = re.findall(r"max_volume:\s+(-?[\d.]+) dB", r.stderr)
    mean = re.findall(r"mean_volume:\s+(-?[\d.]+) dB", r.stderr)
    return {"L_menos_R_max_dB": float(mv[-1]) if mv else None,
            "L_menos_R_mean_dB": float(mean[-1]) if mean else None,
            "obs": "se <= -35 dB, o conteúdo é mono (dois canais iguais)"}


def main():
    res = {"loudness": {}}
    for nome, arq in [("publicado_v1", PUB), ("entrega_audio_novo", NOVO), ("som_mix_wav", MIX)]:
        res["loudness"][nome] = ebur(arq)
    res["canais_publicado"] = canais(PUB)
    res["canais_armazenados"] = rodar(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                                       "stream=channels,channel_layout,sample_rate,bit_rate,codec_name",
                                       "-of", "default=nw=1", str(PUB)]).stdout.strip().splitlines()

    palavras = json.loads((PROJ / "narracoes" / "palavras.json").read_text(encoding="utf-8"))
    tmp = Path(tempfile.mkdtemp(prefix="f404_audio_"))
    try:
        for nome, arq in [("publicado_v1", PUB), ("entrega_audio_novo", NOVO)]:
            x = extrair_wav(arq, tmp / f"{nome}.wav")
            pausas, fala = pausas_e_fala(x, palavras)
            d = {"duracao_s": round(len(x) / SR, 2), "pausas_analisadas_s": round(len(pausas) / SR, 2),
                 "rms_pausas_dB": db(pausas), "rms_fala_dB": db(fala),
                 "fundo_vs_fala_dB": round(db(pausas) - db(fala), 1),
                 "bandas_pausas_pct": bandas(pausas), "bandas_fala_pct": bandas(fala),
                 "cauda_1s_rms_dB": db(x[-SR:]), "cauda_0_3s_rms_dB": db(x[-int(0.3 * SR):])}
            res.setdefault("pausas", {})[nome] = d
        # assinatura de correlação entre publicado e entrega antiga? (não necessário: vide PSNR/áudio)
    finally:
        for f in tmp.glob("*"):
            f.unlink(missing_ok=True)
        tmp.rmdir()

    # eventos SFX (do eventos.json)
    ev = json.loads((PROJ / "som" / "eventos.json").read_text(encoding="utf-8"))
    res["eventos_sfx"] = {"total": len(ev), "fora_ticks": [(e[0], e[1], e[2]) for e in ev if e[0] != "tick"],
                          "ticks": [e[1] for e in ev if e[0] == "tick"]}
    # pausas da fala
    gaps = [round(palavras[i + 1]["t0"] - palavras[i]["t1"], 2) for i in range(len(palavras) - 1)]
    res["pausas_fala_s"] = sorted([g for g in gaps if g > 0.3], reverse=True)

    (AN / "medidas_audio.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
