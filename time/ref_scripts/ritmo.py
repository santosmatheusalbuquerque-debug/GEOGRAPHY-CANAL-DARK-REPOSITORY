# -*- coding: utf-8 -*-
import json, statistics as st
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "time" / "ref_quadros"
mov = json.loads((OUT / "movimento.json").read_text(encoding="utf-8"))
cor = json.loads((OUT / "cortes.json").read_text(encoding="utf-8"))

# 04: cortes pelos picos de diff (o ffmpeg scene perde cortes de 1 quadro em 60 fps)
picos04 = [t for t, v in mov["04"]["picos"] if v >= 19.0]
print("04 picos>=19:", picos04)

def stats(dur, cortes, nome):
    marcos = [0.0] + list(cortes) + [dur]
    planos = [round(marcos[i + 1] - marcos[i], 2) for i in range(len(marcos) - 1)]
    print(f"{nome}: cortes={len(cortes)} ({len(cortes) / dur * 10:.1f}/10s) planos={len(planos)} "
          f"media={st.mean(planos):.2f}s mediana={st.median(planos):.2f}s min={min(planos)} max={max(planos)}")
    print("   planos:", planos)

stats(cor["03"]["duracao"], cor["03"]["cortes_0.30"], "03 (score>=0.30)")
stats(cor["03"]["duracao"], cor["03"]["cortes_histerese"], "03 (sensivel)")
stats(cor["04"]["duracao"], picos04, "04 (diff)")
stats(cor["04"]["duracao"], cor["04"]["cortes_histerese"], "04 (ffmpeg histerese)")

# 02 e 01: sem corte duro; listar picos de movimento (eventos de troca de grafico/salto)
for k in ("01", "02"):
    p = mov[k]["picos"]
    print(k, "sem corte duro | picos de movimento:", len(p), f"({len(p) / mov[k]['n_quadros'] * mov[k]['fps'] * 10:.1f}/10s)", p)
    e = mov[k]["energia_por_s"]
    print("   energia/s media", round(st.mean(e), 2), "mediana", round(st.median(e), 2), "min", min(e), "max", max(e))
