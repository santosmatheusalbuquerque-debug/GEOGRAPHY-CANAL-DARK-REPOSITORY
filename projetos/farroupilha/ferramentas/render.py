# -*- coding: utf-8 -*-
"""Render do Short "Farroupilha" — mapa satélite escuro + contornos, carimbos, cartões, legendas.
Uso:
  python render.py --quadros 1.0,12.0,22.0,39.0      (PNG de conferência em previa/)
  python render.py --video                            (previa/video_mudo.mp4, 30 fps)
"""
import argparse, json, math, random, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "recursos" / "kit-mapa"))
from mapa_kit import Camera, pintar_satelite, carregar_geojson, DADOS_DIR, lonlat_para_merc  # noqa: E402
sys.path.insert(0, str(RAIZ / "recursos" / "mapa-vivo"))
from mapa_vivo import exigir_plano  # noqa: E402

W, H, FPS = 1080, 1920, 30
FONTES_DIR = RAIZ / "recursos" / "fontes"
FIM_VOZ = json.loads((PROJ / "narracoes" / "palavras.json").read_text(encoding="utf-8"))
DUR = max(p["t1"] for p in FIM_VOZ) + 1.0
FRAMES = int(DUR * FPS)

# ------------------------------------------------------------------ cores
AMARELO = (255, 212, 0); VERMELHO = (214, 40, 48); BRANCO = (255, 255, 255)
RS_FILL = (255, 190, 30); REP_FILL = (190, 28, 38); SC_FILL = (70, 160, 90)

_fonts = {}
def fonte(nome, tam, peso=400):
    k = (nome, tam, peso)
    if k not in _fonts:
        arq = {"anton": "Anton-Regular.ttf", "bebas": "BebasNeue-Regular.ttf", "oswald": "Oswald-variable.ttf",
               "montserrat": "Montserrat-variable.ttf", "inter": "Inter-variable.ttf"}[nome]
        f = ImageFont.truetype(str(FONTES_DIR / arq), tam)
        if nome in ("oswald", "montserrat", "inter"):
            try: f.set_variation_by_axes([peso])
            except Exception: pass
        _fonts[k] = f
    return _fonts[k]

# ------------------------------------------------------------------ utilidades
def smooth(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

def ease_out(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3

def ease_in(x):
    x = min(1.0, max(0.0, x)); return x ** 3

def prog(t, t0, d):
    return min(1.0, max(0.0, (t - t0) / d))

def texto_rgba(img, xy, txt, font, fill, contorno=(0, 0, 0), lc=6, alpha=255, ancora="mm", sombra=4):
    d = ImageDraw.Draw(img)
    x, y = xy
    a = int(alpha)
    if a <= 0: return
    if sombra:
        d.text((x, y + sombra), txt, font=font, fill=(0, 0, 0, int(a * 0.6)), anchor=ancora,
               stroke_width=lc, stroke_fill=(0, 0, 0, int(a * 0.6)))
    d.text((x, y), txt, font=font, fill=fill[:3] + (a,), anchor=ancora, stroke_width=lc,
           stroke_fill=contorno + (a,))

def texto_escala(img, xy, txt, font, fill, lc, alpha, escala):
    """Texto desenhado com escala (pop)."""
    if escala <= 0.01 or alpha <= 0:
        return
    bb = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textbbox((0, 0), txt, font=font, anchor="mm", stroke_width=lc)
    w, h = bb[2] - bb[0] + 8, bb[3] - bb[1] + 8
    cam = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(cam).text((w / 2, h / 2), txt, font=font, fill=fill + (255,), anchor="mm", stroke_width=lc,
                             stroke_fill=(0, 0, 0, 255))
    if escala != 1.0:
        cam = cam.resize((max(1, int(w * escala)), max(1, int(h * escala))), Image.Resampling.BICUBIC)
    if alpha < 255:
        a = cam.getchannel("A").point(lambda v: int(v * alpha / 255)); cam.putalpha(a)
    img.alpha_composite(cam, (int(xy[0] - cam.width / 2), int(xy[1] - cam.height / 2)))

# ------------------------------------------------------------------ câmera
def mpp_de(larg_km):
    return larg_km * 1000.0 / W

# (tempo, lon, lat, largura_km)
CHAVES = [
    (0.0, -52.5, -18.0, 5400), (3.6, -52.6, -22.5, 4200), (8.3, -52.8, -28.6, 2600),
    (8.5, -52.6, -29.9, 1750), (13.4, -53.4, -30.4, 1450), (17.0, -51.6, -30.1, 1100),
    (19.0, -53.0, -30.2, 1350), (25.2, -52.4, -29.6, 1350), (27.6, -50.3, -28.3, 1250),
    (31.9, -50.6, -28.9, 1450), (34.0, -51.6, -29.0, 1650), (36.8, -53.6, -30.4, 1500),
    (42.7, -54.5, -30.6, 1200), (43.0, -54.0, -26.0, 3000), (44.5, -53.5, -21.0, 5000), (DUR, -53.0, -20.5, 5300),
]
CORTES_NIVEL = [8.4, 42.85]           # troca de canvas (flash)

def camera(t):
    for (t0, a0, b0, w0), (t1, a1, b1, w1) in zip(CHAVES, CHAVES[1:]):
        if t <= t1:
            s = smooth((t - t0) / max(1e-6, t1 - t0))
            lon = a0 + (a1 - a0) * s; lat = b0 + (b1 - b0) * s
            w = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * s)
            return lon, lat, w
    return CHAVES[-1][1:]

# ------------------------------------------------------------------ canvas do mundo
def construir_canvas(nome, lon_c, lat_c, larg_km, larg_px):
    mpp = mpp_de(larg_km)
    x, y = lonlat_para_merc(lon_c, lat_c)
    alt_px = int(larg_px * H / W) + 200
    cam = Camera(cx=x, cy=y, mpp=mpp, W=larg_px, H=alt_px, ss=1)
    arq = PROJ / "previa" / f"canvas_{nome}.png"
    if arq.exists():
        return Image.open(arq).convert("RGB"), cam
    t0 = time.time()
    im = pintar_satelite(cam, fonte="eox", progresso=True)
    arq.parent.mkdir(parents=True, exist_ok=True)
    im.save(arq)
    print(f"canvas {nome} {im.size} em {time.time() - t0:.0f}s")
    return im, cam

print("montando canvases...", flush=True)
CANVAS = {"A": construir_canvas("A", -53.5, -21.5, 5800, 1500),
          "B": construir_canvas("B", -51.8, -28.9, 2300, 1500)}
UFS = carregar_geojson(DADOS_DIR / "brasil_ufs.geojson")
RS = next(f for f in UFS if f["props"].get("uf") == "RS")
SC = next(f for f in UFS if f["props"].get("uf") == "SC")

# ------------------------------------------------------------------ vinheta / grão
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
VINHETA = np.clip(1.0 - 0.55 * np.clip(r - 0.45, 0, None) ** 1.4, 0.35, 1.0)[..., None]
rng = np.random.default_rng(7)
GRAOS = [rng.normal(0, 5.5, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]

def grau(frame, escuro=0.66, dessat=0.20):
    arr = np.asarray(frame).astype(np.float32)
    lum = arr.mean(axis=2, keepdims=True)
    arr = arr * (1 - dessat) + lum * dessat
    arr = arr * escuro
    arr[..., 2] *= 1.10                     # sombras frias
    arr *= VINHETA
    g = GRAOS[random.randrange(6)]
    g = np.repeat(np.repeat(g, 2, axis=0), 2, axis=1)
    arr += g[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")

# ------------------------------------------------------------------ peças (cartões)
def carregar(nome):
    pasta = PROJ / "baixados" / nome
    arqs = [p for p in pasta.iterdir() if p.suffix.lower() in (".jpg", ".png")]
    return Image.open(arqs[0]).convert("RGB")

PECAS = {n: carregar(n) for n in ["bento", "piratini", "cavalaria", "laguna", "charque",
                                   "bandeira_rs", "bandeira_juliana", "garibaldi"]}

def cartao(img, t, t0, t1, cx, cy, larg, rot=0.0, escuro=0.85, kb=1.06):
    if t < t0 or t > t1: return
    p = prog(t, t0, t1 - t0)
    a = min(prog(t, t0, 0.18), 1 - prog(t, t1 - 0.15, 0.15))
    s = kb and (1.0 + (kb - 1.0) * p)
    w = int(larg * (0.85 + 0.15 * ease_out(prog(t, t0, 0.25))))
    h = int(w * img.height / img.width)
    im = ImageEnhance.Brightness(img).enhance(escuro)
    im = ImageEnhance.Color(im).enhance(0.85)
    if s > 1:
        cw, ch = int(im.width / s), int(im.height / s)
        im = im.crop(((im.width - cw) // 2, (im.height - ch) // 2, (im.width + cw) // 2, (im.height + ch) // 2))
    im = im.resize((w, h), Image.Resampling.LANCZOS)
    borda = 12
    box = Image.new("RGBA", (w + 2 * borda + 30, h + 2 * borda + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(box)
    d.rectangle((15, 15, w + 2 * borda + 15, h + 2 * borda + 15), fill=(0, 0, 0, 120))
    d.rectangle((0, 0, w + 2 * borda, h + 2 * borda), fill=(240, 236, 225, 255))
    box.paste(im, (borda, borda))
    if rot:
        box = box.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    if a < 1:
        al = box.getchannel("A").point(lambda v: int(v * a)); box.putalpha(al)
    return box, (int(cx - box.width / 2), int(cy - box.height / 2))

# ------------------------------------------------------------------ carimbos
def carimbo(t, t0, txt, cx, cy, cor=VERMELHO, rot=-7, tam=58):
    if t < t0: return
    dt = t - t0
    f = fonte("anton", tam)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    bb = d0.textbbox((0, 0), txt, font=f, stroke_width=2)
    w, h = bb[2] - bb[0] + 56, bb[3] - bb[1] + 36
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((4, 4, w - 5, h - 5), radius=8, outline=BRANCO + (255,), width=5)
    sd.rounded_rectangle((13, 13, w - 14, h - 14), radius=5, fill=cor + (235,))
    sd.text((w / 2, h / 2 + 2), txt, font=f, fill=BRANCO + (255,), anchor="mm")
    st = st.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    s = 1.6 - 0.6 * ease_out(prog(t, 0, 0.22))
    if s > 1.02:
        st = st.resize((int(st.width * s), int(st.height * s)), Image.Resampling.BICUBIC)
    a = int(255 * prog(t, 0, 0.06))
    if dt < 0.15:
        cx += random.uniform(-4, 4); cy += random.uniform(-3, 3)
    al = st.getchannel("A").point(lambda v: int(v * a / 255)); st.putalpha(al)
    return st, (int(cx - st.width / 2), int(cy - st.height / 2))

def pin(t, t0, cx, cy, txt):
    if t < t0: return None
    p = prog(t, t0, 0.3)
    queda = (1 - ease_in(p))
    y = cy - 260 * queda - (18 * math.sin(prog(t, t0 + 0.3, 0.25) * math.pi) if 0.3 < t - t0 < 0.55 else 0)
    cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(cam)
    d.ellipse((cx - 120, cy - 14, cx + 120, cy + 34), fill=(0, 0, 0, 90))   # sombra
    pt = (cx, y)
    d.polygon([(cx, y), (cx - 26, y - 70), (cx + 26, y - 70)], fill=VERMELHO + (255,))
    d.ellipse((cx - 34, y - 118, cx + 34, y - 50), fill=VERMELHO + (255,), outline=BRANCO + (255,), width=5)
    d.ellipse((cx - 13, y - 97, cx + 13, y - 71), fill=BRANCO + (255,))
    texto_rgba(cam, (cx, y - 150), txt, fonte("anton", 50), BRANCO, lc=5)
    return cam, (0, 0)

# ------------------------------------------------------------------ legenda (chunks)
def chunks(palavras):
    out, cur = [], []
    for w in palavras:
        tok = w["w"]
        cur.append(dict(w=tok, t0=w["t0"], t1=w["t1"]))
        if len(cur) >= 3 or tok[-1] in ".,:;?!":
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def chunks2(palavras):
    out, cur = [], []
    for i, w in enumerate(palavras):
        tok = w["w"]
        cur.append(dict(w=tok, t0=w["t0"], t1=w["t1"]))
        gap = (palavras[i + 1]["t0"] - w["t1"]) if i + 1 < len(palavras) else 9
        if len(cur) >= 3 or tok[-1] in ".,:;?!" or gap > 0.22:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

CHUNKS = chunks2(FIM_VOZ)

def legenda(img, t):
    for ch in CHUNKS:
        if ch[0]["t0"] - 0.05 <= t <= ch[-1]["t1"] + 0.12:
            f = fonte("inter", 60, 800)
            words = [c["w"].upper() for c in ch]
            largs = [ImageDraw.Draw(img).textlength(w_, font=f) for w_ in words]
            esp = 26; tot = sum(largs) + esp * (len(words) - 1)
            x = W / 2 - tot / 2; y = 1450
            atual = next((i for i, c in enumerate(ch) if c["t0"] <= t), len(ch) - 1)
            d = ImageDraw.Draw(img)
            for i, (w_, l) in enumerate(zip(words, largs)):
                cor = AMARELO if i == atual else BRANCO
                d.text((x, y + 4), w_, font=f, fill=(0, 0, 0, 160), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0, 160))
                d.text((x, y), w_, font=f, fill=cor + (255,), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0, 255))
                x += l + esp
            return

# ------------------------------------------------------------------ cores das UFs por tempo
def cor_rs(t):
    # amarelo -> vermelho (17.6-19.2) -> volta amarelo (35.2-36.8)
    if t < 17.6: return RS_FILL, AMARELO
    if t < 19.2:
        k = smooth((t - 17.6) / 1.6); return mix(RS_FILL, REP_FILL, k), mix(AMARELO, (255, 90, 80), k)
    if t < 35.2: return REP_FILL, (255, 90, 80)
    k = smooth((t - 35.2) / 1.6); return mix(REP_FILL, RS_FILL, k), mix((255, 90, 80), AMARELO, k)

def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

def desenhar_uf(ov, cam, geom, fill, outline, largura=11):
    d = ImageDraw.Draw(ov)
    polys = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
    for poly in polys:
        pts = [cam_px(cam, lon, lat) for lon, lat in poly.exterior.coords]
        d.polygon(pts, fill=fill + (105,))
        d.line(pts + [pts[0]], fill=outline + (255,), width=largura, joint="curve")

def cam_px(cam, lon, lat):
    x, y = lonlat_para_merc(lon, lat)
    return ((x - cam["cx"]) / cam["mpp"] + W / 2, (cam["cy"] - y) / cam["mpp"] + H / 2)

# ------------------------------------------------------------------ quadro
def quadro(t):
    lon, lat, wkm = camera(t)
    nivel = "A" if t < CORTES_NIVEL[0] or t >= CORTES_NIVEL[1] else "B"
    canvas, camw = CANVAS[nivel]
    cx, cy = lonlat_para_merc(lon, lat)
    cam = dict(cx=cx, cy=cy, mpp=mpp_de(wkm))
    k = cam["mpp"] / camw.mpp
    x0 = (cx - camw.cx) / camw.mpp + camw.W / 2 - W * k / 2
    y0 = (camw.cy - cy) / camw.mpp + camw.H / 2 - H * k / 2
    x0 = min(max(0, x0), canvas.width - W * k); y0 = min(max(0, y0), canvas.height - H * k)
    base = canvas.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + W * k, y0 + H * k))

    escuro = 0.62
    if 31.9 < t < 34.9:   # guerra: papel carvão
        kk = min(prog(t, 31.9, 0.5), 1 - prog(t, 34.4, 0.5)); escuro = 0.62 - 0.32 * kk
    fr = grau(base, escuro=escuro).convert("RGBA")

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f_rs, o_rs = cor_rs(t)
    desenhar_uf(ov, cam, RS["geometry"], f_rs, o_rs)
    if t > 26.9:
        ksc = smooth((t - 26.9) / 0.8) * (1 - smooth((t - 32.6) / 0.8))
        if ksc > 0:
            desenhar_uf(ov, cam, SC["geometry"], mix((200, 200, 200), SC_FILL, ksc), mix((200, 200, 200), (240, 240, 240), ksc))
    fr.alpha_composite(ov)

    # ---------------- elementos por beat
    el = []
    # gancho 0–3.5
    if t < 3.6:
        a = min(1, prog(t, 0, 0.12)) * (1 - prog(t, 3.35, 0.25))
        s = 0.75 + 0.25 * ease_out(prog(t, 0, 0.3))
        cam_t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        texto_escala(cam_t, (540, 330), "SABIA QUE O RIO GRANDE", fonte("anton", 84), BRANCO, 6, int(255 * a), s)
        texto_escala(cam_t, (540, 430), "DO SUL QUASE", fonte("anton", 84), BRANCO, 6, int(255 * a), s)
        texto_escala(cam_t, (540, 560), "VIROU UM PAÍS?", fonte("anton", 120), AMARELO, 8, int(255 * a), s * 1.04)
        fr.alpha_composite(cam_t)
        c = cartao(PECAS["bandeira_rs"], t, 0.9, 3.5, 800, 1080, 360, rot=6)
        if c: el.append(c)
    # república + anos 1835–1845
    if 3.6 < t < 8.45:
        a = min(prog(t, 3.7, 0.3), 1 - prog(t, 8.1, 0.3))
        texto_rgba(fr, (540, 330), "REPÚBLICA RIO-GRANDENSE", fonte("anton", 70), BRANCO, lc=6, alpha=255 * a)
        a2 = min(prog(t, 4.4, 0.25), 1 - prog(t, 8.1, 0.3))
        texto_rgba(fr, (540, 430), "1835 — 1845", fonte("anton", 64), AMARELO, lc=5, alpha=255 * a2)
    # charque
    if 9.9 < t < 13.45:
        c = cartao(PECAS["charque"], t, 9.9, 13.4, 540, 760, 680, rot=-3)
        if c: el.append(c)
        if t > 11.0:
            st = carimbo(t, 11.15, "IMPOSTO +25%", 540, 1230, tam=56)
            if st: el.append(st)
    # Porto Alegre
    if 13.45 < t < 17.0:
        px, py = cam_px(cam, -51.23, -30.03)
        p = pin(t, 13.45, px, py, "20 SET 1835")
        if p: el.append(p)
    # Seival / república / Bento
    if 17.6 < t < 25.3:
        px, py = cam_px(cam, -53.47, -30.49)
        if t < 19.6:
            p = pin(t, 17.6, px, py, "1836 · SEIVAL")
            if p: el.append(p)
        c = cartao(PECAS["piratini"], t, 18.9, 21.2, 540, 600, 620, rot=2, escuro=0.75)
        if c: el.append(c)
        c = cartao(PECAS["bento"], t, 21.0, 25.2, 820, 1060, 330, rot=4, escuro=0.8)
        if c: el.append(c)
        st = carimbo(t, 23.1, "REPÚBLICA RIO-GRANDENSE", 540, 560, tam=52)
        if st: el.append(st)
    # Juliana
    if 27.0 < t < 31.95:
        c = cartao(PECAS["bandeira_juliana"], t, 28.55, 30.1, 270, 680, 380, rot=-5, kb=1.02)
        if c: el.append(c)
        c = cartao(PECAS["laguna"], t, 29.85, 31.9, 730, 860, 520, rot=3)
        if c: el.append(c)
        st = carimbo(t, 28.65, "REPÚBLICA JULIANA", 540, 1160, tam=56)
        if st: el.append(st)
        st = carimbo(t, 30.35, "4 MESES", 540, 1270, cor=(40, 40, 44), tam=60)
        if st: el.append(st)
    # guerra
    if 31.95 < t < 35.0:
        c = cartao(PECAS["cavalaria"], t, 32.0, 34.9, 540, 720, 800, rot=-2, escuro=0.55)
        if c: el.append(c)
        a = min(prog(t, 32.2, 0.3), 1 - prog(t, 34.6, 0.3))
        texto_rgba(fr, (540, 1225), "QUASE 10 ANOS DE GUERRA", fonte("anton", 66), BRANCO, lc=6, alpha=255 * a)
    # Ponche Verde
    if 35.0 < t < 42.85:
        if t > 38.4:
            st = carimbo(t, 38.45, "ANISTIA", 540, 1230, tam=64)
            if st: el.append(st)
        if t > 37.75:
            st = carimbo(t, 37.8, "PAZ · 1845", 540, 1080, cor=(40, 40, 44), tam=56)
            if st: el.append(st)
        if t > 40.8:
            v = 25 * ease_out(prog(t, 40.85, 1.9))
            a = prog(t, 40.8, 0.15)
            texto_rgba(fr, (540, 380), "CHARQUE DE FORA", fonte("anton", 60), BRANCO, lc=6, alpha=255 * a)
            texto_rgba(fr, (540, 480), f"{v:.0f}%", fonte("anton", 170), AMARELO, lc=9, alpha=255 * a)
    # CTA
    if t >= 42.85:
        a = prog(t, 43.0, 0.3)
        s = 0.8 + 0.2 * ease_out(prog(t, 43.0, 0.35))
        cam_t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        texto_escala(cam_t, (540, 360), "VOCÊ TERIA FICADO", fonte("anton", 96), BRANCO, 7, int(255 * a), s)
        texto_escala(cam_t, (540, 480), "COM A REPÚBLICA?", fonte("anton", 96), AMARELO, 7, int(255 * a), s)
        fr.alpha_composite(cam_t)
        a3 = prog(t, 45.3, 0.4)
        texto_rgba(fr, (540, 1120), "CURTE · ACOMPANHA", fonte("anton", 58), BRANCO, lc=6, alpha=255 * a3)
        texto_rgba(fr, (540, 1200), "@ARQUIVO404", fonte("anton", 58), AMARELO, lc=6, alpha=255 * a3)
    for img, pos in el:
        fr.alpha_composite(img, pos)
    # marca d'água fixa
    texto_rgba(fr, (150, 120), "@ARQUIVO404", fonte("anton", 40), (255, 255, 255), lc=4, alpha=200, sombra=2)
    # legenda (até o CTA)
    if t < 42.85:
        legenda(fr, t)
    # flash nas trocas
    for tc in CORTES_NIVEL:
        d = abs(t - tc)
        if d < 0.42:
            k = 1 - d / 0.42
            fr = fr.filter(ImageFilter.GaussianBlur(22 * k))
            fr = Image.blend(fr, Image.new("RGBA", (W, H), (255, 255, 255, 255)), min(0.94, k))
    return fr.convert("RGB")

# ------------------------------------------------------------------ eventos de som
def eventos_som():
    ev = []
    for t, txt in [(0.05, 1.0)]: ev.append(("impacto", t, txt))
    ev.append(("whoosh", 3.5, 0.8)); ev.append(("whoosh", 8.15, 1.0))
    ev += [("impacto", 11.15, 0.8), ("pin", 13.5, 1.0), ("pin", 17.65, 0.9), ("whoosh", 18.7, 0.8),
           ("impacto", 23.1, 0.9), ("whoosh", 26.8, 0.7), ("impacto", 28.65, 0.9), ("impacto", 30.35, 0.8),
           ("impacto", 31.95, 1.0), ("whoosh", 34.9, 0.7), ("impacto", 37.8, 0.8), ("impacto", 38.45, 0.9)]
    for i in range(25):
        ev.append(("tick", 40.85 + i * 0.076, 0.35))
    ev.append(("impacto", 42.85, 0.8))
    return ev

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--quadros"); ap.add_argument("--video", action="store_true")
    a = ap.parse_args()
    exigir_plano(PROJ / "plano_visual.json", sys_exit=True)
    (PROJ / "previa").mkdir(exist_ok=True)
    (PROJ / "som").mkdir(exist_ok=True)
    (PROJ / "som" / "eventos.json").write_text(json.dumps(eventos_som()), encoding="utf-8")
    if a.quadros:
        for ts in a.quadros.split(","):
            t = float(ts); t0 = time.time()
            quadro(t).save(PROJ / "previa" / f"q_{t:05.2f}.jpg", quality=90)
            print(f"quadro {t} em {time.time() - t0:.1f}s")
    if a.video:
        ff = RAIZ / "ferramentas" / "bin" / "ffmpeg.exe"
        out = PROJ / "previa" / "video_mudo.mp4"
        p = subprocess.Popen([str(ff), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                              "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
        t0 = time.time()
        for i in range(FRAMES):
            p.stdin.write(quadro(i / FPS).tobytes())
            if i % 150 == 0: print(f"frame {i}/{FRAMES} ({time.time() - t0:.0f}s)", flush=True)
        p.stdin.close(); p.wait()
        print("video pronto:", out)
