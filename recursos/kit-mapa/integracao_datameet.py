# -*- coding: utf-8 -*-
"""Importador opcional de camadas DataMeet para GeoJSON.

Uso: python integracao_datameet.py listar|baixar|validar DATASET
Requer GDAL/ogr2ogr para converter Shapefile. Nada baixa automaticamente.
"""
from __future__ import annotations
import argparse, hashlib, json, shutil, subprocess, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dados" / "externos" / "datameet"
BASE = "https://raw.githubusercontent.com/datameet/maps/master/"
DATASETS = {
 "india-districts-2011": {
  "label": "Distritos da Índia — Census 2011",
  "files": ["Districts/Census_2011/2011_Dist.shp","Districts/Census_2011/2011_Dist.shx","Districts/Census_2011/2011_Dist.dbf","Districts/Census_2011/2011_Dist.prj","Districts/Census_2011/2011_Dist.sbn","Districts/Census_2011/2011_Dist.sbx"],
  "shp": "2011_Dist.shp", "out": "india_districts_census_2011.geojson",
  "source": "https://github.com/datameet/maps/tree/master/Districts/Census_2011",
  "license": "CC BY 2.5 India", "license_url": "http://creativecommons.org/licenses/by/2.5/in/",
  "notes": "Dados derivados de GeoCommons/Bhuvan, PC 2014 e Administrative Atlas of India/Census 2011; tratar como camada histórica, não fronteira atual."
 },
 "india-states-admin2": {
  "label": "Estados/territórios da Índia — Admin2",
  "files": ["States/Admin2.shp","States/Admin2.shx","States/Admin2.dbf","States/Admin2.prj","States/Admin2.cpg"],
  "shp": "Admin2.shp", "out": "india_states_admin2.geojson",
  "source": "https://github.com/datameet/maps/tree/master/States",
  "license": "CC BY 4.0 (licença geral do repo, salvo indicação específica)",
  "license_url": "https://creativecommons.org/licenses/by/4.0/",
  "notes": "Conferir atributos, codificação, escala e adequação do recorte antes de publicação."
 }
}

def sha(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
 return h.hexdigest()

def validar(slug):
 item=DATASETS[slug]; path=DATA/slug/item["out"]
 obj=json.loads(path.read_text(encoding="utf-8"))
 if obj.get("type")!="FeatureCollection" or not isinstance(obj.get("features"),list) or not obj["features"]:
  raise ValueError("GeoJSON precisa ser FeatureCollection não vazia.")
 tipos={f.get("geometry",{}).get("type") for f in obj["features"] if f.get("geometry")}
 if not tipos: raise ValueError("Nenhuma geometria válida.")
 print(f"OK: {len(obj['features'])} features; {', '.join(sorted(tipos))}")
 print("A validade estrutural não garante topologia nem correção dos atributos.")
 return path

def baixar(slug, force=False):
 item=DATASETS[slug]; folder=DATA/slug; folder.mkdir(parents=True,exist_ok=True)
 out=folder/item["out"]
 if out.exists() and not force:
  print(f"Já existe: {out} (use --forcar para substituir)"); return out
 for rel in item["files"]:
  target=folder/Path(rel).name
  if force or not target.exists():
   req=urllib.request.Request(BASE+rel,headers={"User-Agent":"Arquivo404-MapKit/1.0"})
   print("Baixando",rel)
   with urllib.request.urlopen(req,timeout=120) as r,target.open("wb") as w: shutil.copyfileobj(r,w)
 ogr=shutil.which("ogr2ogr")
 if not ogr: raise RuntimeError("GDAL/ogr2ogr ausente no PATH; instale GDAL e reabra o PowerShell.")
 cmd=[ogr,"-f","GeoJSON","-t_srs","EPSG:4326",str(out),str(folder/item["shp"])]
 p=subprocess.run(cmd,capture_output=True,text=True,encoding="utf-8",errors="replace")
 if p.returncode: raise RuntimeError(p.stderr[-3000:])
 validar(slug)
 manifest={"dataset":slug,"nome":item["label"],"source":item["source"],"license":item["license"],"license_url":item["license_url"],"acessado":date.today().isoformat(),"arquivo":out.name,"sha256":{f.name:sha(f) for f in folder.iterdir() if f.is_file()},"notes":item["notes"]}
 (folder/"fontes.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 return out

def main():
 ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest="cmd",required=True)
 sub.add_parser("listar")
 p=sub.add_parser("baixar"); p.add_argument("dataset",choices=DATASETS); p.add_argument("--forcar",action="store_true")
 p=sub.add_parser("validar"); p.add_argument("dataset",choices=DATASETS)
 a=ap.parse_args()
 if a.cmd=="listar":
  for k,v in DATASETS.items(): print(f"{k}: {v['label']} — {v['license']} — {v['source']}")
 elif a.cmd=="baixar": baixar(a.dataset,a.forcar)
 else: validar(a.dataset)
 return 0

if __name__=="__main__": raise SystemExit(main())
