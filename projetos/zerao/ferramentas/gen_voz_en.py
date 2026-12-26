"""Narração em inglês (edge-tts) + palavras.json com tempos. Uso: gen_voz_en.py [voz] [rate]"""
import asyncio, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import edge_tts
RAIZ = Path(__file__).resolve().parents[1]
FALA = (
    "Imagine playing football in two hemispheres at the same time! "
    "Seems impossible? But it happens in Brazil. "
    "In Macapá, in Amapá, there is the Zerão Stadium. "
    "The Equator runs exactly through the middle of the pitch! "
    "That means one half of the field is in the Northern Hemisphere and the other in the Southern Hemisphere. "
    "The stadium opened in nineteen ninety and got that nickname precisely because of its location. "
    "Now tell me: which hemisphere would you score your goal in?"
)
VOZ = sys.argv[1] if len(sys.argv) > 1 else "en-US-ChristopherNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "+4%"
async def main():
    com = edge_tts.Communicate(FALA, VOZ, rate=RATE, boundary="WordBoundary")
    palavras = []
    saida = RAIZ / "narracoes_en"; saida.mkdir(exist_ok=True)
    (saida / "fala.txt").write_text(FALA, encoding="utf-8")
    with open(saida / "voz.mp3", "wb") as f:
        async for ev in com.stream():
            g = ev.get if isinstance(ev, dict) else (lambda k, d=None: getattr(ev, k, d))
            if g("type") == "audio":
                f.write(g("data"))
            elif g("type") == "WordBoundary":
                t0 = g("offset") / 1e7; dur = g("duration") / 1e7
                palavras.append(dict(w=g("text"), t0=round(t0, 3), t1=round(t0 + dur, 3)))
    (saida / "palavras.json").write_text(json.dumps(palavras, ensure_ascii=False), encoding="utf-8")
    print(len(palavras), "palavras, fim em", max(p["t1"] for p in palavras))
asyncio.run(main())
