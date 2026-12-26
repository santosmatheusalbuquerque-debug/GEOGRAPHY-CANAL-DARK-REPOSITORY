"""Baixa imagens aprovadas do Commons para projetos/farroupilha/baixados/<id>/ + fonte.json."""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RAIZ = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "Arquivo404/1.0 (projeto de video educacional; uso local)"}
API = "https://commons.wikimedia.org/w/api.php?"
ITENS = {
    "bento": "File:Retrato de Bento Gonçalves da Silva (Museu de História Júlio de Castilhos).jpg",
    "bandeira_rs": "File:Bandeira do Rio Grande do Sul.svg",
    "bandeira_juliana": sys.argv[1] if len(sys.argv)>1 else "File:Bandeira da República Juliana.svg",
    "charque": "File:Charque.jpg",
    "garibaldi": "File:Giuseppe Garibaldi (1866).jpg",
}
def limpar(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
for k, titulo in [(k,v) for k,v in ITENS.items() if k not in ("charque","garibaldi")]:
    time.sleep(8)
    q = urllib.parse.urlencode({"action": "query", "titles": titulo, "prop": "imageinfo",
        "iiprop": "url|size|extmetadata", "iiurlwidth": 1400, "format": "json"})
    try:
        info = json.load(urllib.request.urlopen(urllib.request.Request(API + q, headers=UA), timeout=40))
    except Exception as e:
        print("ERRO", k, e); continue
    p = list(info["query"]["pages"].values())[0]
    if "imageinfo" not in p:
        print("NAO ENCONTRADO", k, titulo); continue
    ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
    url = ii.get("thumburl") or ii["url"]
    ext = ".png" if url.lower().endswith(".png") else ".jpg"
    pasta = RAIZ / "baixados" / k; pasta.mkdir(parents=True, exist_ok=True)
    arq = k + ext
    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    (pasta / arq).write_bytes(data)
    fonte = dict(arquivo=arq, o=limpar(m.get("ImageDescription", {}).get("value")),
                 pagina=ii.get("descriptionurl"), autor=limpar(m.get("Artist", {}).get("value")),
                 lic=limpar(m.get("LicenseShortName", {}).get("value")),
                 data=limpar(m.get("DateTimeOriginal", {}).get("value")), bytes=len(data))
    (pasta / "fonte.json").write_text(json.dumps(fonte, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{k}: {Image.open(pasta / arq).size} | {fonte['lic']} | {fonte['autor'][:60]}")

