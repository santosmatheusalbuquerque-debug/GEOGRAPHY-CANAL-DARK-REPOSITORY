"""Baixa fotos do Zerão (Commons) para projetos/zerao/baixados/<id>/ + fonte.json."""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RAIZ = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "Arquivo404/1.0 (projeto de video educacional; uso local)"}
API = "https://commons.wikimedia.org/w/api.php?"
ITENS = {
    "zerao2014": "File:Estádio Milton Corrêa 2014.jpg",
    "aerea": "File:MarciadoCarmo EstadioZerao Macapa AP (27100086868).jpg",
    "revital": "File:Governo do Amapá começa revitalização do Estádio Zerão (1).jpg",
    "zerao2025": "File:Estádio Zerão 2025 01.png",
}
def limpar(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
for k, titulo in ITENS.items():
    time.sleep(8)
    q = urllib.parse.urlencode({"action": "query", "titles": titulo, "prop": "imageinfo",
        "iiprop": "url|size|extmetadata", "iiurlwidth": 1600, "format": "json"})
    try:
        info = json.load(urllib.request.urlopen(urllib.request.Request(API + q, headers=UA), timeout=40))
    except Exception as e:
        print("ERRO", k, e); continue
    p = list(info["query"]["pages"].values())[0]
    if "imageinfo" not in p:
        print("NAO ENCONTRADO", k); continue
    ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
    url = ii.get("thumburl") or ii["url"]
    pasta = RAIZ / "baixados" / k; pasta.mkdir(parents=True, exist_ok=True)
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    (pasta / "img.jpg").write_bytes(data)
    fonte = dict(arquivo="img.jpg", o=limpar(m.get("ImageDescription", {}).get("value"))[:300], pagina=ii.get("descriptionurl"),
                 autor=limpar(m.get("Artist", {}).get("value")), lic=limpar(m.get("LicenseShortName", {}).get("value")),
                 data=limpar(m.get("DateTimeOriginal", {}).get("value")))
    (pasta / "fonte.json").write_text(json.dumps(fonte, ensure_ascii=False, indent=1), encoding="utf-8")
    print(k, Image.open(pasta / "img.jpg").size, "|", fonte["lic"], "|", fonte["autor"][:50], "|", fonte["pagina"])
