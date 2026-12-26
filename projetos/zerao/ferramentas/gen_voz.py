"""Narração (edge-tts, grátis) + tempos de cada palavra em palavras.json."""
import asyncio, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import edge_tts

RAIZ = Path(__file__).resolve().parents[1]
FALA = (
    "Imagine jogar futebol em dois hemisférios ao mesmo tempo! "
    "Parece impossível? Mas isso acontece no Brasil. "
    "Em Macapá, no Amapá, existe o estádio Zerão. "
    "A Linha do Equador passa exatamente pelo meio do gramado! "
    "Isso significa que uma metade do campo fica no Hemisfério Norte e a outra no Hemisfério Sul. "
    "O estádio foi inaugurado em mil novecentos e noventa e ganhou esse apelido justamente por sua localização. "
    "Agora me conta: em qual hemisfério você faria seu gol?"
)
VOZ = sys.argv[1] if len(sys.argv) > 1 else "pt-BR-AntonioNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "+12%"

async def main():
    com = edge_tts.Communicate(FALA, VOZ, rate=RATE, boundary="WordBoundary")
    palavras = []
    saida = RAIZ / "narracoes"; saida.mkdir(exist_ok=True)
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
