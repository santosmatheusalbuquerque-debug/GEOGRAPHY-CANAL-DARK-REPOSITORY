from __future__ import annotations
import re
from pathlib import Path

_RX = re.compile(r"(\d{2}:\d{2}:\d{2})[,.](\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2})[,.](\d{3})")
_TAGS = re.compile(r"<[^>]+>")
_WORDS = re.compile(r"[^\W_]+(?:['’][^\W_]+)*|\d+(?:[.,]\d+)*", re.UNICODE)

def _seconds(hms: str, millis: str) -> float:
    h, m, s = (int(x) for x in hms.split(":"))
    return h*3600 + m*60 + s + int(millis)/1000.0

def parse_vtt(path: str | Path) -> list[dict]:
    """Parseia VTT/SRT e cria IDs w00001...; tempos de palavra estimados em cues multi-palavra."""
    raw = Path(path).read_text(encoding="utf-8-sig")
    lines = raw.replace("\r\n","\n").replace("\r","\n").splitlines()
    cues=[]; i=0
    while i < len(lines):
        m=_RX.search(lines[i])
        if not m:
            i+=1; continue
        start=_seconds(m.group(1),m.group(2)); end=_seconds(m.group(3),m.group(4))
        i+=1; body=[]
        while i<len(lines) and lines[i].strip():
            body.append(lines[i].strip()); i+=1
        text=_TAGS.sub("", " ".join(body)).replace("&nbsp;"," ").replace("&amp;","&")
        words=[x.group(0) for x in _WORDS.finditer(text)]
        if end>start and words: cues.append((start,end,words))
    if not cues: raise ValueError(f"Nenhum cue com timestamp/texto reconhecido em {path}")
    out=[]
    for start,end,words in cues:
        duration=end-start; n=len(words)
        for j,word in enumerate(words):
            out.append({"id":f"w{len(out)+1:05d}","texto":word,
                "inicio":start+duration*j/n,"fim":start+duration*(j+1)/n,"estimate":n>1})
    return out
