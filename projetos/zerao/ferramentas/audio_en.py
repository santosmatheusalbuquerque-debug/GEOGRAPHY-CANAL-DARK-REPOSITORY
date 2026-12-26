"""Mixagem do Arquivo 404: voz -16 LUFS, drone dark, SFX de eventos.json, master -14 LUFS / TP -1.5.
Uso: ferramentas\\.venv\\Scripts\\python.exe ferramentas\\audio.py
Saídas: som/voz_n.wav, som/pre.wav, som/mix.wav
"""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

P = Path(__file__).resolve().parents[1]
RAIZ = Path(__file__).resolve().parents[3]
FF = RAIZ / "ferramentas" / "bin" / "ffmpeg.exe"
FP = RAIZ / "ferramentas" / "bin" / "ffprobe.exe"
SOM = P / "som_en"; SOM.mkdir(exist_ok=True)
SR = 48000
rng = np.random.default_rng(404)


def run(args):
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stderr[-1500:]); sys.exit(1)
    return r.stderr


pal = json.loads((P / "narracoes_en" / "palavras.json").read_text(encoding="utf-8"))
DUR = pal[-1]["t1"] + 1.0


def ma(x, k):
    """média móvel centrada rápida (O(n))."""
    k = max(1, int(k))
    c = np.cumsum(np.concatenate([np.zeros(1), x]))
    h = k // 2
    i = np.arange(len(x))
    a = np.clip(i - h, 0, len(x)); b = np.clip(i + k - h, 0, len(x))
    return ((c[b] - c[a]) / np.maximum(b - a, 1)).astype(np.float32)


# 1) voz normalizada a -16 LUFS (loudnorm mede e aplica em uma passada com arquivo)
run([FF, "-y", "-i", P / "narracoes_en" / "voz.mp3", "-af",
     "loudnorm=I=-16:TP=-2:LRA=11,aresample=48000", "-ac", "1", "-ar", SR, SOM / "voz_n.wav"])

def ler(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def escrever(p, y):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())


voz = ler(SOM / "voz_n.wav")
N = int(DUR * SR)
voz = np.pad(voz[:N], (0, max(0, N - len(voz))))

# 2) drone dark — tons graves puros, sem camada de ruído contínuo
t = np.arange(N) / SR
lfo = 0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * t)               # respiração lenta
tom = (0.55 * np.sin(2 * np.pi * 36.7 * t) + 0.35 * np.sin(2 * np.pi * 55.0 * t + 0.3 * lfo)
       + 0.18 * np.sin(2 * np.pi * 73.4 * t * 1.0008) + 0.12 * np.sin(2 * np.pi * 110.0 * t * 0.9993)
       + 0.06 * np.sin(2 * np.pi * 146.8 * t * 1.0012))
tom = tom * lfo
drone = tom.astype(np.float32)  # sem camada de ruído contínuo; reduz chiado nas pausas
# envelopa: sobe no gancho, respira nos carimbos, cai no CTA
env = np.full(N, 0.85, np.float32)
env = env + 0.0
for (t0, t1, g) in [(0, 3.6, 1.35), (23.0, 24.6, 1.3), (28.6, 30.5, 1.3), (37.7, 39.5, 1.25), (42.8, 44.5, 0.8), (46.5, DUR, 0.5)]:
    a, b = int(t0 * SR), min(N, int(t1 * SR))
    env[a:b] *= g
s = int(0.35 * SR)  # suavização
env = ma(env, s)
drone *= env
drone /= np.max(np.abs(drone)) + 1e-9

# 3) SFX
def impacto(d=0.8):
    x = np.arange(int(d * SR)) / SR
    f = 55 * np.exp(-x * 6) + 32
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4.5)
    y += 0.12 * rng.standard_normal(len(x)) * np.exp(-x * 40)
    return y * 0.55


def whoosh(d=0.5):
    x = np.arange(int(d * SR)) / SR
    n = rng.standard_normal(len(x))
    # banda móvel: variação da média móvel
    k = (4 + 30 * np.sin(np.pi * x / d)).astype(int)
    y = np.zeros_like(n)
    for kk in np.unique(k):
        m = k == kk
        y[m] = ma(n, kk)[m]
    return y * np.sin(np.pi * x / d) ** 2 * 2.2


def pin():
    x = np.arange(int(0.09 * SR)) / SR
    y = np.sin(2 * np.pi * 1850 * x) * np.exp(-x * 55) + 0.4 * np.sin(2 * np.pi * 930 * x) * np.exp(-x * 35)
    return y * 0.35


def tick():
    x = np.arange(int(0.02 * SR)) / SR
    return np.sin(2 * np.pi * 1400 * x) * np.exp(-x * 260) * 0.22


G = {"impacto": (impacto, 0.9), "whoosh": (whoosh, 0.22), "pin": (pin, 0.55), "tick": (tick, 0.5)}
sfx = np.zeros(N, np.float32)
cache = {}
for nome, t0, vol in json.loads((SOM / "eventos.json").read_text(encoding="utf-8")):
    fn, base = G[nome]
    key = (nome, vol)
    if key not in cache:
        y = fn() * base * vol
        cache[key] = (y / (np.max(np.abs(y)) + 1e-9)).astype(np.float32)
    y = cache[key]
    i = int(t0 * SR)
    j = min(N, i + len(y))
    sfx[i:j] += y[: j - i]

# 4) níveis: voz 0 dBFS pico≈1 após loudnorm; drone ~-20 dB abaixo; SFX já escalados
drone *= 10 ** (-22 / 20) * 1.0  # ~3,5 dB abaixo da mix antiga; alvo de fundo >=17 dB abaixo da fala
sfx *= 10 ** (-14 / 20)
mix = voz * 0.95 + drone + sfx
pico = np.max(np.abs(mix))
if pico > 1.5:
    mix /= pico / 1.5
escrever(SOM / "pre.wav", mix)
# 5) master
run([FF, "-y", "-i", SOM / "pre.wav", "-af",
     "highpass=f=35,lowpass=f=10000,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000", "-c:a", "pcm_s16le", SOM / "mix.wav"])
err = run([FF, "-hide_banner", "-i", SOM / "mix.wav", "-af", "ebur128=peak=true", "-f", "null", "-"])
m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err); tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
print("mix.wav", round(DUR, 2), "s | I =", m[-1] if m else "?", "LUFS | TP =", tp[-1] if tp else "?", "dBFS")
