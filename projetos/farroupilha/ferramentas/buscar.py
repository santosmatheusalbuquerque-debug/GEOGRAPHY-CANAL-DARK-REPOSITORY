"""Busca candidatos no Wikimedia Commons e mostra licença/autoria (somente leitura da API)."""
import json, re, sys, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
UA = {"User-Agent": "Arquivo404/1.0 (projeto de video educacional; uso local)"}
API = "https://commons.wikimedia.org/w/api.php?"

def get(params):
    params.update(format="json")
    req = urllib.request.Request(API + urllib.parse.urlencode(params), headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=30))

def limpar(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()[:120]

TERMOS = sys.argv[1:] or [
    "Bento Gonçalves portrait", "Bandeira do Rio Grande do Sul", "Bandeira da República Juliana",
    "charque", "Revolução Farroupilha batalha", "Laguna Farrapos 1839", "República Rio-Grandense mapa",
]
for t in TERMOS:
    r = get({"action": "query", "list": "search", "srsearch": t, "srnamespace": 6, "srlimit": 8})
    print(f"\n### {t}")
    import time; time.sleep(1.5)
    titulos = [x["title"] for x in r.get("query", {}).get("search", [])]
    if not titulos:
        continue
    info = get({"action": "query", "titles": "|".join(titulos), "prop": "imageinfo",
                "iiprop": "url|size|extmetadata", "iiurlwidth": 1600})
    for p in info["query"]["pages"].values():
        ii = p.get("imageinfo", [{}])[0]
        m = ii.get("extmetadata", {})
        print(f"- {p['title']} | {ii.get('width')}x{ii.get('height')} | "
              f"{limpar(m.get('LicenseShortName', {}).get('value'))} | {limpar(m.get('Artist', {}).get('value'))}")

