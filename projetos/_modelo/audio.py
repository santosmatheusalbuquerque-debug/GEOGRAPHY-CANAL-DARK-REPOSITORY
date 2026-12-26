# -*- coding: utf-8 -*-
"""Mix genérico do Arquivo 404. Copiar para a raiz de projetos/<slug>/audio.py.

Entradas:
  audio/narracao.mp3
  audio/eventos.json  -> [["impacto", 0.05, 1.0], ["whoosh", 2.5, 0.8], ...]
Saídas:
  audio/voz_n.wav, audio/pre.wav, audio/mix.wav

Requer numpy e FFmpeg/ffprobe em ferramentas/bin ou no PATH.
"""
from __future__ import annotations
import json, re, shutil, subprocess, sys, wave
from pathlib import Path
import numpy as np

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
AUDIO = P / "audio"
VOICE_IN = AUDIO / "narracao.mp3"
EVENTS = AUDIO / "eventos.json"
FF = ROOT / "ferramentas" / "bin" / "ffmpeg.exe"
FP = ROOT / "ferramentas" / "bin" / "ffprobe.exe"
if not FF.exists(): FF = Path(shutil.which("ffmpeg") or "ffmpeg")
if not FP.exists(): FP = Path(shutil.which("ffprobe") or "ffprobe")
SR = 48000
rng = np.random.default_rng(404)

def run(args):
    p = subprocess.run([str(x) for x in args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode:
        raise RuntimeError(p.stderr[-2500:])
    return p.stderr

def read_mono(path):
    with wave.open(str(path), "rb") as w:
        channels, width, rate, frames = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
        if width != 2: raise ValueError("WAV intermediário precisa ser PCM 16-bit.")
        x = np.frombuffer(w.readframes(frames), dtype=np.int16).astype(np.float32) / 32768
        if channels > 1: x = x.reshape(-1, channels).mean(axis=1)
        if rate != SR: raise ValueError(f"Taxa inesperada: {rate}; esperado {SR}.")
        return x

def write_stereo(path, x):
    x = np.asarray(x, dtype=np.float32)
    if x.ndim == 1: x = np.column_stack([x, x])
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

def moving_average(x, k):
    k = max(1, int(k)); c = np.cumsum(np.concatenate([np.zeros(1), x]))
    h = k // 2; i = np.arange(len(x))
    a = np.clip(i-h, 0, len(x)); b = np.clip(i+k-h, 0, len(x))
    return ((c[b]-c[a])/np.maximum(b-a,1)).astype(np.float32)

def impact(d=0.55):
    t=np.arange(int(d*SR))/SR; f=55*np.exp(-t*6)+32
    y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5)
    noise=moving_average(rng.standard_normal(len(t)).astype(np.float32), 45)
    return (y+0.08*noise*np.exp(-t*35))*0.6

def whoosh(d=0.42):
    t=np.arange(int(d*SR))/SR
    n=moving_average(rng.standard_normal(len(t)).astype(np.float32), 45)
    return n*np.sin(np.pi*t/d)**2*2.0

def pin():
    t=np.arange(int(0.10*SR))/SR
    return (np.sin(2*np.pi*1850*t)*np.exp(-t*55)+0.35*np.sin(2*np.pi*930*t)*np.exp(-t*35))*0.35

def tick():
    t=np.arange(int(0.025*SR))/SR
    return np.sin(2*np.pi*1400*t)*np.exp(-t*220)*0.18

SFX={"impacto":(impact,0.9),"whoosh":(whoosh,0.22),"pin":(pin,0.5),"tick":(tick,0.4)}

def main():
    AUDIO.mkdir(exist_ok=True)
    if not VOICE_IN.is_file(): raise FileNotFoundError(f"Falta {VOICE_IN}")
    if not EVENTS.is_file(): raise FileNotFoundError(f"Falta {EVENTS}")
    events=json.loads(EVENTS.read_text(encoding="utf-8"))
    if sum(1 for e in events if e[0]=="tick")>10:
        raise ValueError("Mais de 10 ticks; reduzir ou substituir por som contínuo.")
    for e in events:
        if len(e)!=3 or e[0] not in SFX or float(e[1])<0 or not 0<=float(e[2])<=1.5:
            raise ValueError(f"Evento inválido: {e}")
    duration_text=run([FP,"-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",VOICE_IN]).strip()
    duration=float(duration_text)+0.45
    n=int(duration*SR)
    run([FF,"-y","-i",VOICE_IN,"-af","loudnorm=I=-16:TP=-2:LRA=11,aresample=48000","-ac","1","-ar",SR,AUDIO/"voz_n.wav"])
    voice=read_mono(AUDIO/"voz_n.wav")[:n]
    voice=np.pad(voice,(0,max(0,n-len(voice))))
    t=np.arange(n,dtype=np.float32)/SR
    # Drone tonal apenas: sem ruído branco contínuo. Pequena diferença L/R cria largura discreta.
    lfo=0.78+0.22*np.sin(2*np.pi*0.055*t)
    left=(0.55*np.sin(2*np.pi*36.7*t)+0.28*np.sin(2*np.pi*55*t+0.2)+0.12*np.sin(2*np.pi*73.4*t))*lfo
    right=(0.55*np.sin(2*np.pi*36.9*t+0.03)+0.28*np.sin(2*np.pi*55.2*t+0.2)+0.12*np.sin(2*np.pi*73.2*t))*lfo
    env=np.full(n,0.72,np.float32)
    env[:min(n,int(3.5*SR))]*=1.15
    env[int(42*SR):]*=0.7
    env=moving_average(env,int(0.35*SR))
    drone=np.column_stack([left,right])*env[:,None]*(10**(-22/20))*0.85
    sfx=np.zeros((n,2),np.float32); cache={}
    for name, at, vol in events:
        fn,base=SFX[name]; key=(name,float(vol))
        if key not in cache:
            y=fn()*base*float(vol); cache[key]=y/(np.max(np.abs(y))+1e-9)
        y=cache[key]; i=int(float(at)*SR); j=min(n,i+len(y))
        if j>i: sfx[i:j,0]+=y[:j-i]; sfx[i:j,1]+=y[:j-i]
    mix=voice[:,None]*0.95+drone+sfx*(10**(-14/20))
    peak=float(np.max(np.abs(mix)))
    if peak>1.4: mix*=1.4/peak
    write_stereo(AUDIO/"pre.wav",mix)
    run([FF,"-y","-i",AUDIO/"pre.wav","-af","highpass=f=35,lowpass=f=10000,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000","-c:a","pcm_s16le",AUDIO/"mix.wav"])
    result=run([FF,"-hide_banner","-i",AUDIO/"mix.wav","-af","ebur128=peak=true","-f","null","-"])
    loud=re.findall(r"I:\s*(-?[\d.]+) LUFS",result)
    peak=re.findall(r"Peak:\s*(-?[\d.]+) dBFS",result)
    print(f"mix.wav | {duration:.2f}s | I={loud[-1] if loud else '?'} LUFS | TP={peak[-1] if peak else '?'} dBFS")

if __name__=="__main__":
    try: main()
    except Exception as e:
        print(f"ERRO: {e}",file=sys.stderr); raise SystemExit(1)
