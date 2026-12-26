"""Busca arquivos no Commons (uma chamada por termo) e lista título, licença, autor e tamanho."""
import json, re, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
UA = {"User-Agent": "Arquivo404/1.0 (projeto de video educacional; uso local)"}
API = "https://commons.wikimedia.org/w/api.php?"
def limpar(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
termos = sys.argv[1:] or ["Estádio Zerão", "Zerão Macapá", "Estadio Milton Correa"]
vistos = set()
for termo in termos:
    time.sleep(8)
    q = urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": termo, "gsrnamespace": 6,
        "gsrlimit": 12, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "format": "json"})
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(API + q, headers=UA), timeout=40))
    except Exception as e:
        print("ERRO", termo, e); continue
    print("===", termo)
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        if "imageinfo" not in p: continue
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        t = p["title"]
        if t in vistos: continue
        vistos.add(t)
        print(f"{t} | {ii.get('width')}x{ii.get('height')} | {limpar(m.get('LicenseShortName', {}).get('value'))} | "
              f"{limpar(m.get('Artist', {}).get('value'))[:50]} | {limpar(m.get('DateTimeOriginal', {}).get('value'))[:10]}")
