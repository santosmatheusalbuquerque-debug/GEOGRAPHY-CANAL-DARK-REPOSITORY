# -*- coding: utf-8 -*-
"""Extrai quadros (1 fps), folhas de contato e transcricoes dos Shorts de referencia.

Uso (a partir da raiz do projeto, com um Python que tenha OpenCV e Pillow — venv-mapa ou venv-corte):
    & "$env:USERPROFILE\\.local\\share\\edit-labs-ai\\venv-mapa\\Scripts\\python.exe" `
        "referencias\\youtube\\outro-mapa\\_analise\\extrair_quadros.py"
"""
import cv2, numpy as np, os, re, json, glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = str(Path(__file__).resolve().parents[1])   # referencias/youtube/outro-mapa
IDS = ["9w-Stz0gyyI", "2EcywthNRsE", "I1Ut4DOyVmk", "VRgWXeYjcT4"]
# rotulo das folhas de contato: Inter do proprio projeto (recursos/fontes), com fallback para Arial
_FONTE = Path(__file__).resolve().parents[4] / "recursos" / "fontes" / "Inter-variable.ttf"
if not _FONTE.exists():
    _FONTE = Path(r"C:\Windows\Fonts\arialbd.ttf")
FONT = ImageFont.truetype(str(_FONTE), 26)

def fmt(t):
    m = int(t // 60); s = t - 60 * m
    return f"{m}:{s:04.1f}"

def vtt_to_text(path):
    raw = open(path, encoding="utf-8", errors="replace").read().replace("\r\n", "\n")
    blocks = re.split(r"\n\s*\n", raw)
    events = []
    for b in blocks:
        lines = [l for l in b.split("\n") if l.strip() != ""]
        if not lines or lines[0].startswith("WEBVTT") or lines[0].startswith("Kind:") or lines[0].startswith("Language:"):
            continue
        ti = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if ti is None:
            continue
        m = re.search(r"(\d+):(\d+):([\d\.]+)\s+-->\s+(\d+):(\d+):([\d\.]+)", lines[ti])
        if not m:
            continue
        st = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        txt = " ".join(lines[ti + 1:])
        txt = re.sub(r"<[^>]+>", "", txt)
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt:
            events.append((st, txt))
    out = []
    for st, txt in events:
        if out and txt == out[-1][1]:
            continue
        if out and txt.startswith(out[-1][1]) and len(out[-1][1]) >= 8:
            txt = txt[len(out[-1][1]):].strip()
            if not txt:
                continue
        out.append((st, txt))
    return out

def main():
    for vid in IDS:
        d = os.path.join(BASE, vid)
        mp4 = os.path.join(d, vid + ".mp4")
        fdir = os.path.join(d, "frames")
        os.makedirs(fdir, exist_ok=True)
        # limpa quadros antigos
        for f in glob.glob(os.path.join(fdir, "*.jpg")):
            os.remove(f)
        cap = cv2.VideoCapture(mp4)
        fps = cap.get(cv2.CAP_PROP_FPS)
        n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        dur = n / fps if fps else 0
        times = [float(s) for s in range(0, int(np.ceil(dur)))]
        frames = []
        for t in times:
            idx = min(int(round(t * fps)), max(n - 1, 0))
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ok, fr = cap.read()
            if not ok:
                continue
            p = os.path.join(fdir, f"t{int(round(t)):03d}.jpg")
            rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
            Image.fromarray(rgb).save(p, quality=90)
            frames.append((t, rgb))
        # tambem ultimo quadro
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(n - 1, 0)); ok, fr = cap.read()
        if ok:
            Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).save(
                os.path.join(fdir, "last.jpg"), quality=90)
        cap.release()
        # folhas de contato: 12 quadros (12 s) por folha, 6 col x 2 lin, tile 360 px de largura
        tw = 360; th = int(round(tw * h / w)); lab = 34
        cols, rows, per = 6, 2, 12
        for s in range(0, len(frames), per):
            chunk = frames[s:s + per]
            sheet = Image.new("RGB", (cols * tw, rows * (th + lab)), (15, 15, 15))
            dr = ImageDraw.Draw(sheet)
            for i, (t, arr) in enumerate(chunk):
                im = Image.fromarray(arr).resize((tw, th), Image.LANCZOS)
                x = (i % cols) * tw; y = (i // cols) * (th + lab)
                dr.rectangle([x, y, x + tw, y + lab], fill=(15, 15, 15))
                dr.text((x + 8, y + 3), f"t={fmt(t)}", font=FONT, fill=(255, 230, 80))
                sheet.paste(im, (x, y + lab))
                dr.rectangle([x, y + lab, x + tw - 1, y + th + lab - 1], outline=(60, 60, 60))
            sp = os.path.join(d, f"sheet_{s // per + 1:02d}.jpg")
            sheet.save(sp, quality=88)
        # transcricao: prefere legenda manual pt-BR; senao pt/pt-orig
        cands = [os.path.join(d, vid + ".pt-BR.vtt"), os.path.join(d, vid + ".pt.vtt"),
                 os.path.join(d, vid + ".pt-orig.vtt")]
        cands += glob.glob(os.path.join(d, "*.pt-orig.vtt"))
        vtt = next((c for c in cands if os.path.exists(c) and os.path.getsize(c) > 500), None)
        if vtt is None:
            cands2 = glob.glob(os.path.join(d, "*.vtt"))
            vtt = cands2[0] if cands2 else None
        if vtt:
            ev = vtt_to_text(vtt)
            with open(os.path.join(d, "transcricao.txt"), "w", encoding="utf-8") as f:
                for st, txt in ev:
                    f.write(f"[{int(st // 60)}:{st % 60:05.2f}] {txt}\n")
            words = sum(len(t.split()) for _, t in ev)
            print(f"{vid}: {len(frames)} quadros, {(len(frames) + per - 1) // per} folhas | VTT={os.path.basename(vtt)} | {len(ev)} blocos, {words} palavras, {words / dur * 60:.0f} ppm")
        else:
            print(f"{vid}: {len(frames)} quadros | SEM VTT")

if __name__ == "__main__":
    main()
