import json
from pathlib import Path
P = Path(__file__).resolve().parents[1]
b = P / "baixados"
linhas = ["# Créditos — Farroupilha", "", "| arquivo | o que é | origem | autor | licença |", "| --- | --- | --- | --- | --- |"]
desc = []
for d in sorted(b.iterdir()):
    f = json.loads((d / "fonte.json").read_text(encoding="utf-8"))
    linhas.append("| {} | {} | {} | {} | {} |".format(f["arquivo"], f["o"][:110], f["pagina"], f["autor"][:60], f["lic"]))
    if "CC BY" in f["lic"]:
        desc.append("{} — {}, {} (Wikimedia Commons)".format(f["o"][:60], f["autor"][:40], f["lic"]))
linhas += ["", "## Linha pronta para a descrição do vídeo", "",
           "- Imagem de satélite: Sentinel-2 cloudless by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2020), CC BY 4.0 — https://s2maps.eu",
           "- Malha de estados: IBGE (dados abertos)",
           "- Narração: voz sintética (edge-tts, pt-BR Antonio)",
           "- Fontes históricas: ver roteiro.md"] + ["- " + x for x in desc]
(P / "CREDITOS.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
status = """# Status — Farroupilha (Arquivo 404)

- [x] Roteiro (81 palavras) aprovado; gancho-pergunta
- [x] Imagens no Wikimedia Commons (domínio público; charque CC BY 2.0) — ver CREDITOS.md
- [x] Ferramentas: `ferramentas/bin/ffmpeg.exe` (cópia) e `ferramentas/.venv` (Python 3.14)
- [x] Narração: `narracoes/voz.mp3` + `palavras.json` (edge-tts pt-BR-AntonioNeural, 47,9 s) — refazer: `ferramentas\\.venv\\Scripts\\python.exe ferramentas\\gen_voz.py [voz] [rate]`
- [x] Render: `ferramentas/render.py` — canvases em `previa/canvas_A.png`/`canvas_B.png`; `--quadros t,...`; `--video` → `previa/video_mudo.mp4`
- [ ] Áudio (drone + SFX + mix −14 LUFS) → `som/mix.wav`
- [ ] Mux + verificação → `entrega/farroupilha.mp4`
"""
(P / "STATUS.md").write_text(status, encoding="utf-8")
print("\n".join(linhas))
