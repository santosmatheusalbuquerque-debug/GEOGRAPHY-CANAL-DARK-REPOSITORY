from __future__ import annotations
import argparse, json, re
from pathlib import Path

REF = re.compile(r"^(w\d{5})$")
def main():
    ap=argparse.ArgumentParser(description="Valida âncoras palavra->beat do Mapa Vivo.")
    ap.add_argument("plano",type=Path)
    ap.add_argument("palavras",type=Path)
    args=ap.parse_args()
    plan=json.loads(args.plano.read_text(encoding="utf-8"))
    manifest=json.loads(args.palavras.read_text(encoding="utf-8"))
    words=manifest.get("palavras",manifest if isinstance(manifest,list) else [])
    by={w.get("id"):w for w in words if isinstance(w,dict) and w.get("id")}
    errors=[]; warnings=[]; resolved=[]
    for beat in plan.get("beats",[]):
        fala=beat.get("fala")
        if not fala: continue
        first,last=fala.get("inicio"),fala.get("fim")
        if not isinstance(first,str) or not isinstance(last,str) or not REF.match(first) or not REF.match(last):
            errors.append(f"{beat.get('id')}: início/fim de fala precisam ser IDs wNNNNN."); continue
        if first not in by or last not in by:
            errors.append(f"{beat.get('id')}: âncora não encontrada ({first}–{last})."); continue
        a,z=by[first],by[last]
        if float(a["inicio"])>float(z["fim"]):
            errors.append(f"{beat.get('id')}: ordem das âncoras invertida."); continue
        offset0=float(fala.get("offset_inicio",0))
        offset1=float(fala.get("offset_fim",0))
        t0=float(a["inicio"])+offset0
        t1=float(z["fim"])+offset1
        if t1<=t0: errors.append(f"{beat.get('id')}: intervalo calculado não positivo."); continue
        resolved.append({"beat_id":beat.get("id"),"t0":round(t0,3),"t1":round(t1,3),"inicio":first,"fim":last})
        if a.get("estimate") or z.get("estimate"):
            warnings.append(f"{beat.get('id')}: âncora toca palavra com tempo estimado do VTT.")
        if abs(t0-float(beat["t0"]))>0.35 or abs(t1-float(beat["t1"]))>0.35:
            warnings.append(f"{beat.get('id')}: tempo do beat ({beat['t0']:.2f}-{beat['t1']:.2f}) difere da âncora calculada ({t0:.2f}-{t1:.2f}).")
    if not resolved: warnings.append("Nenhum beat contém âncora de fala; este plano está no modo legado só por segundos.")
    print(f"Âncoras válidas: {len(resolved)}")
    for x in resolved: print(f"  {x['beat_id']}: {x['inicio']}–{x['fim']} -> {x['t0']:.2f}-{x['t1']:.2f}s")
    for x in warnings: print("[AVISO] "+x)
    for x in errors: print("[ERRO] "+x)
    return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
