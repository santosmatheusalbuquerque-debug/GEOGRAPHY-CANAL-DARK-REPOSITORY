# -*- coding: utf-8 -*-
r"""Preflight de projeto e QA técnico do master do Arquivo 404.

Uso na raiz do repositório:
  py -3.12 "projetos\<slug>\validar.py"
  py -3.12 "projetos\<slug>\validar.py" --video "entrega\<slug>.mp4"
  py -3.12 "projetos\<slug>\validar.py" --ffprobe "C:\\tools\\ffprobe.exe" --ffmpeg "C:\\tools\\ffmpeg.exe"
Não renderiza, altera ou publica arquivos.
"""
from __future__ import annotations
import argparse, json, math, re, shutil, subprocess, sys
from fractions import Fraction
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
ROOT = PROJECT.parents[1]
MAPA_VIVO = ROOT / "recursos" / "mapa-vivo"
if str(MAPA_VIVO) not in sys.path:
    sys.path.insert(0, str(MAPA_VIVO))
ERRORS: list[str] = []
WARNS: list[str] = []
OKS: list[str] = []

def ok(msg): OKS.append(msg)
def warn(msg): WARNS.append(msg)
def err(msg): ERRORS.append(msg)

def run(cmd):
    return subprocess.run([str(x) for x in cmd], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")

def check_files():
    for name in ("BRIEFING.md", "DADOS.json", "ROTEIRO.md", "CREDITOS.md"):
        if (PROJECT / name).is_file(): ok(f"Arquivo presente: {name}")
        else: err(f"Falta {name}")
    for name in ("audio", "quadros", "entrega"):
        if (PROJECT / name).is_dir(): ok(f"Pasta presente: {name}")
        else: warn(f"Pasta ainda não criada: {name}")

def check_plano():
    """Gate do Mapa Vivo: plano visual aprovado (anti-repetição de mapa + ganchos)."""
    plan = PROJECT / "plano_visual.json"
    if not plan.is_file():
        err("Falta plano_visual.json (Mapa Vivo) — o render exige plano aprovado.")
        return
    try:
        from mapa_vivo import auditar_plano
    except Exception as ex:
        warn(f"Mapa Vivo indisponível neste Python ({ex}); rode com o Python do venv-mapa.")
        return
    try:
        rel = auditar_plano(plan)
    except Exception as ex:
        err(f"plano_visual.json inválido: {ex}")
        return
    for a in rel.erros:
        err(f"Mapa Vivo {a.codigo}: {a.mensagem} {a.dica}".strip())
    for a in rel.alertas:
        warn(f"Mapa Vivo {a.codigo}: {a.mensagem}")
    if rel.aprovado:
        ok(f"Mapa Vivo (plano): aprovado — {len(rel.alertas)} alerta(s).")

def check_mapa_vivo_video(path: Path):
    """Auditor visual do Mapa Vivo: fundo contínuo > 5 s e fundo repetido no MP4."""
    try:
        from mapa_vivo import auditar_video
    except Exception as ex:
        warn(f"Mapa Vivo (vídeo) indisponível neste Python ({ex}); rode com o Python do venv-mapa.")
        return
    try:
        rel = auditar_video(path)
    except Exception as ex:
        warn(f"Mapa Vivo (vídeo): não foi possível auditar ({ex}).")
        return
    for a in rel.erros:
        err(f"Mapa Vivo (vídeo) {a.codigo}: {a.mensagem} {a.dica}".strip())
    for a in rel.alertas:
        warn(f"Mapa Vivo (vídeo) {a.codigo}: {a.mensagem}")
    if rel.aprovado:
        ok(f"Mapa Vivo (vídeo): aprovado — {len(rel.alertas)} alerta(s).")

def check_data():
    path = PROJECT / "DADOS.json"
    if not path.exists(): return
    try: data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as ex:
        err(f"DADOS.json não é JSON válido: {ex}"); return
    nums = data.get("numeros", [])
    ids = {}
    if not isinstance(nums, list):
        err("DADOS.json: 'numeros' precisa ser uma lista."); return
    if not nums: warn("Nenhum dado cadastrado; isso só é aceitável se o roteiro não usar números factuais.")
    for i, item in enumerate(nums):
        label = item.get("id", f"linha {i+1}")
        if label in ids: err(f"ID duplicado em numeros: {label}")
        ids[label] = item
        for key in ("valor", "unidade", "fonte", "url", "ano", "conferido"):
            if key not in item: err(f"{label}: falta campo '{key}'.")
        if not isinstance(item.get("valor"), (int, float)):
            err(f"{label}: valor precisa ser numérico.")
        if item.get("conferido") is not True:
            err(f"{label}: dado não está marcado conferido=true.")
        if not str(item.get("url", "")).startswith(("https://", "http://")):
            err(f"{label}: URL da fonte ausente ou inválida.")
        if not item.get("definicao"):
            warn(f"{label}: inclua definição/escopo para evitar ambiguidade.")
    for i, comp in enumerate(data.get("comparacoes", [])):
        label = comp.get("id", f"comparação {i+1}")
        a, b = ids.get(comp.get("lado_a")), ids.get(comp.get("lado_b"))
        if not a or not b:
            err(f"{label}: lado_a/lado_b não apontam para IDs cadastrados."); continue
        ops = {
            "divisao": lambda x,y: x/y if y else math.nan,
            "multiplicacao": lambda x,y: x*y,
            "subtracao": lambda x,y: x-y,
            "soma": lambda x,y: x+y,
        }
        op = comp.get("operacao")
        if op not in ops: err(f"{label}: operação não suportada: {op}"); continue
        calc = ops[op](float(a["valor"]), float(b["valor"]))
        claimed = comp.get("resultado")
        if not isinstance(claimed, (int,float)) or not math.isfinite(calc):
            err(f"{label}: resultado não numérico."); continue
        tol = max(0.01, abs(calc) * 0.005)
        if abs(calc-float(claimed)) > tol:
            err(f"{label}: resultado declarado {claimed} difere da conta ({calc:.6g}).")
        else: ok(f"Conta conferida: {label}")
    ok(f"DADOS.json lido: {len(nums)} dado(s), {len(data.get('comparacoes', []))} comparação(ões).")
    warn("Compare manualmente cada número do texto, da tela e da narração com DADOS.json; o script não faz OCR/transcrição.")

def check_subtitles():
    paths = list((PROJECT / "entrega").glob("*.srt")) + list((PROJECT / "youtube" / "published").glob("*.srt"))
    if not paths:
        warn("Nenhum SRT encontrado para validar.")
        return
    rx = re.compile(r"^(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})$")
    def seconds(stamp):
        h,m,s = stamp.replace(",", ".").split(":")
        return int(h)*3600 + int(m)*60 + float(s)
    for path in paths:
        blocks = re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").strip())
        previous_end = -1.0; count = 0
        for block in blocks:
            lines = [x.strip() for x in block.splitlines() if x.strip()]
            if len(lines) < 3: continue
            match = rx.match(lines[1])
            if not match:
                err(f"{path.name}: timestamp inválido no bloco {lines[0]}."); continue
            start,end = seconds(match.group(1)),seconds(match.group(2))
            if end <= start: err(f"{path.name}: fim anterior ao início no bloco {lines[0]}.")
            if start < previous_end - 0.005: err(f"{path.name}: legendas sobrepostas no bloco {lines[0]}.")
            caption = lines[2:]
            if len(caption) > 2: err(f"{path.name}: mais de 2 linhas no bloco {lines[0]}.")
            if any(len(line) > 42 for line in caption): warn(f"{path.name}: linha longa no bloco {lines[0]}; conferir no celular.")
            previous_end = end; count += 1
        if count: ok(f"SRT válido: {path.name} ({count} blocos, sem sobreposição).")
        else: err(f"{path.name}: nenhum bloco SRT válido.")

def check_video(path: Path, ffprobe: str, ffmpeg: str):
    if not path.is_file(): err(f"Vídeo não encontrado: {path}"); return
    p = run([ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    if p.returncode:
        err("ffprobe falhou: " + p.stderr[-500:]); return
    try: meta = json.loads(p.stdout)
    except Exception as ex: err(f"ffprobe retornou JSON inválido: {ex}"); return
    streams = meta.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not v: err("Master sem stream de vídeo.")
    else:
        for key, expected in (("width",1080),("height",1920)):
            if v.get(key) != expected: err(f"Vídeo: {key}={v.get(key)}, esperado {expected}.")
        if v.get("codec_name") != "h264": err(f"Codec de vídeo {v.get('codec_name')}; esperado H.264.")
        fps = v.get("avg_frame_rate", v.get("r_frame_rate", "0/1"))
        try: fpsv = float(Fraction(fps))
        except Exception: fpsv = 0
        if abs(float(fpsv)-30) > 0.01: err(f"FPS médio {fps}; esperado 30.")
        if v.get("pix_fmt") != "yuv420p": warn(f"Pixel format {v.get('pix_fmt')}; yuv420p é a opção de compatibilidade recomendada.")
        if not ERRORS: ok("Vídeo: 1080×1920, 30 fps e H.264.")
    if not a: err("Master sem áudio.")
    else:
        if a.get("codec_name") != "aac": err(f"Codec de áudio {a.get('codec_name')}; esperado AAC.")
        else: ok("Codec de áudio: AAC.")
        if int(a.get("sample_rate", 0)) != 48000: warn(f"Áudio a {a.get('sample_rate')} Hz; recomendado 48000 Hz.")
        else: ok("Áudio a 48 kHz.")
    if v and a:
        dv=float(v.get("duration", meta.get("format",{}).get("duration",0)) or 0)
        da=float(a.get("duration", dv) or dv)
        if abs(dv-da) > 0.15: err(f"Vídeo e áudio diferem {abs(dv-da):.3f}s.")
        else: ok(f"Duração sincronizada: {dv:.2f}s.")
    q=run([ffmpeg,"-hide_banner","-i",path,"-af","ebur128=peak=true","-f","null","-"])
    if q.returncode:
        warn("Não foi possível medir loudness: "+q.stderr[-350:])
    else:
        vals=re.findall(r"I:\s*(-?[\d.]+) LUFS",q.stderr)
        peaks=re.findall(r"Peak:\s*(-?[\d.]+) dBFS",q.stderr)
        if vals:
            lufs=float(vals[-1])
            if -14.5 <= lufs <= -13.5: ok(f"Loudness integrado: {lufs:.1f} LUFS.")
            elif -15.0 <= lufs <= -13.0: warn(f"Loudness {lufs:.1f} LUFS; ligeiramente fora do alvo -14 ±0,5, mas dentro da tolerância de QA ±1,0.")
            else: err(f"Loudness {lufs:.1f} LUFS; fora da tolerância de QA -14 ±1,0.")
        else: warn("Loudness integrado não foi localizado na saída do FFmpeg.")
        if peaks:
            peak=float(peaks[-1])
            if peak <= -1.0: ok(f"Pico verdadeiro reportado: {peak:.1f} dBFS.")
            else: err(f"Pico {peak:.1f} dBFS; precisa ser ≤ -1 dBTP.")
        else: warn("Pico não localizado na saída do FFmpeg.")
    check_mapa_vivo_video(path)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video", type=Path, help="caminho do master final para checagem")
    ap.add_argument("--ffprobe", default=shutil.which("ffprobe") or "ffprobe")
    ap.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or "ffmpeg")
    args=ap.parse_args()
    check_files(); check_plano(); check_data(); check_subtitles()
    if args.video:
        path=args.video if args.video.is_absolute() else PROJECT/args.video
        check_video(path,args.ffprobe,args.ffmpeg)
    print("\n=== QA Arquivo 404 ===")
    for x in OKS: print("[OK]  "+x)
    for x in WARNS: print("[AVISO] "+x)
    for x in ERRORS: print("[ERRO] "+x)
    print(f"\n{len(OKS)} OK · {len(WARNS)} aviso(s) · {len(ERRORS)} erro(s)")
    return 1 if ERRORS else 0

if __name__ == "__main__":
    raise SystemExit(main())
