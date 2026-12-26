"""Gera a narração (edge-tts, grátis) e salva os tempos de cada palavra em palavras.json."""
import asyncio, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import edge_tts

RAIZ = Path(__file__).resolve().parents[1]
FALA = (
    "Sabia que o Rio Grande do Sul quase virou um país? "
    "Durante quase dez anos, existiu uma república que queria deixar o Brasil. "
    "Em mil oitocentos e trinta e cinco, os impostos sobre o charque esgotaram o Rio Grande. "
    "Setembro: os farroupilhas tomam Porto Alegre. "
    "Em mil oitocentos e trinta e seis, no Seival, vencem o Império — e Bento Gonçalves é aclamado presidente da República Rio-Grandense. "
    "Em mil oitocentos e trinta e nove, chegam a Santa Catarina: a República Juliana, que dura quatro meses. "
    "Guerra longa, república dividida. "
    "Em mil oitocentos e quarenta e cinco, em Ponche Verde, a paz: anistia, e o charque de fora passa a pagar vinte e cinco por cento. "
    "Você teria ficado com a República? Curte e acompanha o Arquivo quatro zero quatro."
)
VOZ = sys.argv[1] if len(sys.argv) > 1 else "pt-BR-AntonioNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "+8%"

async def main():
    com = edge_tts.Communicate(FALA, VOZ, rate=RATE, boundary="WordBoundary")
    palavras, buf = [], ""
    saida = RAIZ / "narracoes"; saida.mkdir(exist_ok=True)
    (saida / "fala.txt").write_text(FALA, encoding="utf-8")
    with open(saida / "voz.mp3", "wb") as f:
        async for ev in com.stream():
            g = ev.get if isinstance(ev, dict) else (lambda k, d=None: getattr(ev, k, d))
            if g("type") == "audio":
                f.write(g("data"))
            elif g("type") == "WordBoundary":
                t0 = g("offset") / 1e7; dur = g("duration") / 1e7
                txt = g("text"); palavras.append(dict(w=txt, t0=round(t0, 3), t1=round(t0 + dur, 3)))
    (saida / "palavras.json").write_text(json.dumps(palavras, ensure_ascii=False), encoding="utf-8")
    fim = max((p["t1"] for p in palavras), default=-1)
    print(f"{len(palavras)} palavras, fim em {fim:.2f}s -> {saida/'voz.mp3'}")

asyncio.run(main())



