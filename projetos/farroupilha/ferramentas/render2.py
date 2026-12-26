# -*- coding: utf-8 -*-
"""Render v2 do Short "Farroupilha" — cenários variados (político blueprint + satélites locais),
cores por fase (ouro/sangue/frio), câmera viva (punch-in, shake, deriva), rotas animadas,
alvos pulsantes, radar, setas do charque e tooltips.
Uso:
  python render2.py --quadros 1.0,12.0,22.0,39.0      (JPG em previa2/)
  python render2.py --video                            (previa2/video_mudo.mp4)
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
PAL = json.loads((PROJ / "narracoes" / "palavras.json").read_text(encoding="utf-8"))
DUR = max(p["t1"] for p in PAL) + 1.0
FRAMES = int(DUR * FPS)
OUT = PROJ / "previa2"; OUT.mkdir(exist_ok=True)

# ------------------------------------------------------------------ cores
AMARELO = (255, 212, 0); VERMELHO = (214, 40, 48); BRANCO = (255, 255, 255); CIANO = (90, 200, 230)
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
def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

def texto_rgba(img, xy, txt, font, fill, contorno=(0, 0, 0), lc=6, alpha=255, ancora="mm", sombra=4):
    d = ImageDraw.Draw(img); x, y = xy; a = int(alpha)
    if a <= 0: return
    if sombra:
        d.text((x, y + sombra), txt, font=font, fill=(0, 0, 0, int(a * 0.6)), anchor=ancora,
               stroke_width=lc, stroke_fill=(0, 0, 0, int(a * 0.6)))
    d.text((x, y), txt, font=font, fill=fill[:3] + (a,), anchor=ancora, stroke_width=lc, stroke_fill=contorno + (a,))

def texto_escala(img, xy, txt, font, fill, lc, alpha, escala):
    if escala <= 0.01 or alpha <= 0: return
    bb = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textbbox((0, 0), txt, font=font, anchor="mm", stroke_width=lc)
    w, h = bb[2] - bb[0] + 8, bb[3] - bb[1] + 8
    cam = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(cam).text((w / 2, h / 2), txt, font=font, fill=fill + (255,), anchor="mm", stroke_width=lc,
                             stroke_fill=(0, 0, 0, 255))
    if escala != 1.0:
        cam = cam.resize((max(1, int(w * escala)), max(1, int(h * escala))), Image.Resampling.BICUBIC)
    if alpha < 255:
        cam.putalpha(cam.getchannel("A").point(lambda v: int(v * alpha / 255)))
    img.alpha_composite(cam, (int(xy[0] - cam.width / 2), int(xy[1] - cam.height / 2)))

def mpp_de(larg_km): return larg_km * 1000.0 / W

def cam_px(cam, lon, lat):
    if not isinstance(cam, dict): return cam.para_px_ss(lon, lat)
    x, y = lonlat_para_merc(lon, lat)
    return ((x - cam["cx"]) / cam["mpp"] + W / 2, (cam["cy"] - y) / cam["mpp"] + H / 2)

# ------------------------------------------------------------------ canvas de satélite (cache)
SAT_CFG = {  # nome: (lon, lat, largura_km do canvas)
    "A": (-53.5, -21.5, 5800), "B": (-51.8, -28.9, 2300), "URU": (-55.4, -30.6, 800),
    "POA": (-51.45, -30.0, 700), "SEIVAL": (-53.745, -31.454, 720), "LAGUNA": (-48.95, -28.4, 820),
    # PV usa o Obelisco da Paz como marco cartográfico da região histórica; não representa o campo exato da assinatura.
    "PV": (-54.8748, -31.2479, 900),
}
SAT = {}
def sat(nome):
    if nome in SAT: return SAT[nome]
    lon_c, lat_c, larg = SAT_CFG[nome]
    mpp = mpp_de(larg); x, y = lonlat_para_merc(lon_c, lat_c)
    alt = int(1500 * H / W) + 200
    cam = Camera(cx=x, cy=y, mpp=mpp, W=1500, H=alt, ss=1)
    arq = OUT / f"sat_{nome}.png"
    if arq.exists():
        im = Image.open(arq).convert("RGB")
    else:
        t0 = time.time(); im = pintar_satelite(cam, fonte="eox", progresso=True); im.save(arq)
        print(f"sat {nome} {im.size} em {time.time() - t0:.0f}s", flush=True)
    SAT[nome] = (im, cam); return SAT[nome]

# ------------------------------------------------------------------ canvas político "blueprint"
def carto(nome, lon_c, lat_c, larg_km):
    arq = OUT / f"carto_{nome}.png"
    if arq.exists(): return Image.open(arq).convert("RGB")
    t0 = time.time(); SS = 2
    mpp = mpp_de(larg_km); x, y = lonlat_para_merc(lon_c, lat_c)
    cw, ch = 1500 * SS, (int(1500 * H / W) + 200) * SS
    cam = Camera(cx=x, cy=y, mpp=mpp, W=cw // SS, H=ch // SS, ss=SS)
    # oceano: gradiente radial
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    r = np.sqrt(((xx - cw / 2) / cw) ** 2 + ((yy - ch / 2) / ch) ** 2)
    k = np.clip(r * 1.9, 0, 1)[..., None]
    oceano = (np.array([13, 32, 52]) * (1 - k) + np.array([5, 12, 22]) * k).astype(np.uint8)
    im = Image.fromarray(np.dstack([oceano, np.full((ch, cw, 1), 255, np.uint8)])[0] if False else oceano, "RGB").convert("RGBA")
    ov = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # graticule
    passo = 2 if larg_km > 1500 else 1
    lat_top = lat_c + 0.12 * larg_km / 111 * H / W * 1.2; lat_bot = lat_c - 0.12 * larg_km / 111 * H / W * 1.2
    lon_l = lon_c - 0.06 * larg_km / 111; lon_r = lon_c + 0.06 * larg_km / 111
    for la in range(int(math.floor(lat_bot / passo)) * passo, int(math.ceil(lat_top / passo)) * passo + 1, passo):
        _, py = cam_px(cam, lon_c, la)
        d.line([(0, py), (cw, py)], fill=(80, 150, 190, 46), width=2)
        d.text((12 * SS, py - 4 * SS), f"{abs(la)}°{'S' if la < 0 else 'N'}", font=fonte("inter", 20 * SS, 600), fill=(110, 170, 200, 150))
    for lo in range(int(math.floor(lon_l / passo)) * passo, int(math.ceil(lon_r / passo)) * passo + 1, passo):
        px, _ = cam_px(cam, lo, lat_c)
        d.line([(px, 0), (px, ch)], fill=(80, 150, 190, 46), width=2)
        d.text((px + 8 * SS, ch - 60 * SS), f"{abs(lo)}°{'O' if lo < 0 else 'L'}", font=fonte("inter", 20 * SS, 600), fill=(110, 170, 200, 150))
    def desenhar(geom, fill, outline, larg):
        polys = geom.geoms if geom.geom_type in ("MultiPolygon",) else ([geom] if geom.geom_type == "Polygon" else list(geom.geoms))
        for poly in polys:
            pts = [cam_px(cam, lo, la) for lo, la in poly.exterior.coords]
            if len(pts) < 3: continue
            if fill: d.polygon(pts, fill=fill)
            d.line(pts + [pts[0]], fill=outline, width=int(larg * SS), joint="curve")
    for f in PAISES:
        desenhar(f["geometry"], (20, 27, 37, 255), (110, 150, 180, 150), 1.6)
    br = next(f for f in PAISES if f["props"].get("ADMIN") == "Brazil")
    desenhar(br["geometry"], (30, 41, 57, 255), (175, 215, 240, 235), 2.8)
    for f in UFS:
        desenhar(f["geometry"], None, (95, 135, 170, 200), 1.0)
    # RS contorno-base brilhante (a cor pulsa por quadro)
    desenhar(RS["geometry"], (255, 190, 30, 26), (255, 200, 40, 120), 2.2)
    im.alpha_composite(ov)
    im = im.convert("RGB").resize((1500, ch // SS), Image.Resampling.LANCZOS)
    im.save(arq); print(f"carto {nome} em {time.time() - t0:.1f}s", flush=True)
    return im

PAISES = carregar_geojson(DADOS_DIR / "paises_50m.geojson")
UFS = carregar_geojson(DADOS_DIR / "brasil_ufs.geojson")
RS = next(f for f in UFS if f["props"].get("uf") == "RS")
SC = next(f for f in UFS if f["props"].get("uf") == "SC")
URU = next(f for f in PAISES if f["props"].get("ADMIN") == "Uruguay")

CARTOS = {}
def carto_canvas(nome):
    if nome not in CARTOS:
        cfg = {"C_A": (-53.5, -21.5, 5800), "C_B": (-51.8, -28.9, 2300)}[nome]
        lon_c, lat_c, larg = cfg
        x, y = lonlat_para_merc(lon_c, lat_c)
        CARTOS[nome] = (carto(nome, *cfg), Camera(cx=x, cy=y, mpp=mpp_de(larg), W=1500,
                                                   H=int(1500 * H / W) + 200, ss=1))
    return CARTOS[nome]

# ------------------------------------------------------------------ vinheta / grão
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
VINHETA = np.clip(1.0 - 0.55 * np.clip(r - 0.45, 0, None) ** 1.4, 0.35, 1.0)[..., None]
rng = np.random.default_rng(7)
GRAOS = [rng.normal(0, 5.0, (H // 2, W // 2)).astype(np.float32) for _ in range(8)]
SCANS = None
LUT_X = np.arange(256, dtype=np.float32)

ESTILOS = {  # (sombra, luz, gama)
    "normal": None,
    "ouro": (np.array([14, 8, 3], np.float32), np.array([255, 205, 110], np.float32), 1.05),
    "sangue": (np.array([18, 2, 4], np.float32), np.array([255, 120, 105], np.float32), 1.1),
    "sangue_forte": (np.array([26, 0, 2], np.float32), np.array([255, 150, 130], np.float32), 0.85),
    "frio": (np.array([2, 10, 18], np.float32), np.array([150, 215, 220], np.float32), 1.0),
}

def estilizar(frame, est, escuro=0.66, dessat=0.2):
    arr = np.asarray(frame).astype(np.float32)
    if est is None:
        lum = arr.mean(axis=2, keepdims=True)
        arr = arr * (1 - dessat) + lum * dessat
        arr = arr * escuro
        arr[..., 2] *= 1.10
    else:
        c0, c1, g = est
        lum = (arr[..., 0] * 0.299 + arr[..., 1] * 0.587 + arr[..., 2] * 0.114) / 255.0
        if g != 1.0: lum = lum ** g
        arr = c0 + (c1 - c0) * lum[..., None]
    arr *= VINHETA
    g_ = GRAOS[0]  # grão estático: evita cintilação aleatória quadro a quadro
    arr += np.repeat(np.repeat(g_, 2, axis=0), 2, axis=1)[..., None]
    return np.clip(arr, 0, 255)

def juntar_estilo(a, b, k):
    if a is None and b is None: return None
    if a is None: a = ("normal",)
    if b is None: b = ("normal",)
    if a[0] == "normal" or b[0] == "normal": return None if k < 0.5 else None
    return (mix(a[1], b[1], k), mix(a[2], b[2], k), a[3] + (b[3] - a[3]) * k)

# ------------------------------------------------------------------ linha do tempo
# (t0, t1, canvas, [(tempo, lon, lat, largura_km)], estilo)
SEG = [
    (0.0, 3.5, "C_A", [(0.0, -53.5, -16.5, 5600), (2.3, -52.6, -19.5, 4200), (3.5, -52.0, -28.6, 2100)], "normal"),
    (3.5, 8.35, "C_B", [(3.5, -52.3, -28.6, 2100), (8.35, -52.9, -29.9, 1650)], "normal"),
    (8.35, 13.45, "URU", [(8.35, -55.6, -30.6, 760), (13.45, -54.4, -30.7, 620)], "ouro"),
    (13.45, 17.6, "POA", [(13.45, -51.7, -29.9, 640), (17.6, -51.2, -30.02, 230)], "normal"),
    (17.6, 21.0, "SEIVAL", [(17.6, -53.745, -31.454, 640), (21.0, -53.72, -31.43, 470)], "ouro"),
    (21.0, 27.1, "B", [(21.0, -53.2, -30.4, 1250), (25.2, -52.6, -29.6, 1300), (27.1, -50.9, -28.6, 1200)], "sangue"),
    (27.1, 30.3, "LAGUNA", [(27.1, -49.6, -28.9, 780), (30.3, -48.85, -28.45, 330)], "ouro"),
    (30.3, 31.95, "LAGUNA", [(30.3, -48.85, -28.45, 330), (31.95, -49.1, -28.7, 560)], "ouro"),
    (31.95, 34.9, "B", [(31.95, -51.0, -29.3, 1450), (34.9, -52.4, -29.9, 1300)], "sangue_forte"),
    (34.9, 37.6, "PV", [(34.9, -54.8748, -31.2479, 820), (37.6, -54.86, -31.24, 520)], "frio"),
    (37.6, 42.85, "B", [(37.6, -53.8, -30.5, 1450), (42.85, -54.0, -28.6, 1950)], "frio"),
    (42.85, DUR, "C_A", [(42.85, -52.8, -25.0, 3400), (44.6, -53.6, -19.5, 5200), (DUR, -53.2, -17.0, 6000)], "normal"),
]
CORTES = {}  # cortes secos; flashes brancos foram removidos por estourarem a luminância e distraírem.
PUNCH = {0.0: 0.10, 11.15: 0.045, 13.5: 0.05, 17.65: 0.05, 23.1: 0.06, 28.65: 0.06, 31.95: 0.08, 37.8: 0.05, 42.85: 0.06}

def estado(t):
    seg = next(s for s in SEG if t <= s[1]) if t < DUR else SEG[-1]
    t0, t1, nome, chaves, est = seg
    for (ta, a0, b0, w0), (tb, a1, b1, w1) in zip(chaves, chaves[1:]):
        if t <= tb:
            s = smooth((t - ta) / max(1e-6, tb - ta)); break
    else:
        a0, b0, w0 = chaves[-1][1:]; a1, b1, w1 = a0, b0, w0; s = 0
    lon = a0 + (a1 - a0) * s; lat = b0 + (b1 - b0) * s
    w = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * s)
    # deriva viva
    w *= 1 + 0.018 * math.sin(t * 0.9) + 0.010 * math.sin(t * 2.3 + 1.0)
    lon += 0.25 * math.sin(t * 0.5) * w / 1000
    lat += 0.35 * math.cos(t * 0.42) * w / 1000
    # punch-in
    for tp, amp in PUNCH.items():
        dt = t - tp
        if 0 <= dt < 0.6:
            w *= 1 - amp * math.exp(-dt / 0.16)
    # shake na guerra
    shx = shy = 0
    for tp in (31.95, 32.9, 33.8, 37.8, 38.45):
        dt = t - tp
        if 0 <= dt < 0.35:
            a = 14 * (1 - dt / 0.35)
            shx += a * math.sin(dt * 90); shy += a * math.cos(dt * 77)
    # estilo suavizado nas bordas
    ei = SEG.index(seg)
    e = ESTILOS[est]
    if ei > 0 and t - t0 < 0.35:
        e = juntar_estilo(ESTILOS[SEG[ei - 1][4]], e, 0.5 + 0.5 * prog(t, t0, 0.35)) or e
    return nome, lon, lat, w, e, shx, shy, t0

# ------------------------------------------------------------------ peças (cartões)
def carregar(nome):
    pasta = PROJ / "baixados" / nome
    arqs = [p for p in pasta.iterdir() if p.suffix.lower() in (".jpg", ".png")]
    return Image.open(arqs[0]).convert("RGB")

PECAS = {n: carregar(n) for n in ["bento", "piratini", "cavalaria", "laguna", "charque",
                                   "bandeira_rs", "bandeira_juliana"]}

def cartao(img, t, t0, t1, cx, cy, larg, rot=0.0, escuro=0.85, kb=1.06):
    if t < t0 or t > t1: return None
    p = prog(t, t0, t1 - t0)
    a = min(prog(t, t0, 0.18), 1 - prog(t, t1 - 0.15, 0.15))
    s = kb and (1.0 + (kb - 1.0) * p)
    w = int(larg * (0.85 + 0.15 * ease_out(prog(t, t0, 0.25))))
    h = int(w * img.height / img.width)
    im = ImageEnhance.Color(ImageEnhance.Brightness(img).enhance(escuro)).enhance(0.85)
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
    if rot: box = box.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    if a < 1: box.putalpha(box.getchannel("A").point(lambda v: int(v * a)))
    return box, (int(cx - box.width / 2), int(cy - box.height / 2))

def carimbo(t, t0, txt, cx, cy, cor=VERMELHO, rot=-7, tam=58):
    if t < t0: return None
    dt = t - t0
    f = fonte("anton", tam)
    bb = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textbbox((0, 0), txt, font=f, stroke_width=2)
    w, h = bb[2] - bb[0] + 56, bb[3] - bb[1] + 36
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((4, 4, w - 5, h - 5), radius=8, outline=BRANCO + (255,), width=5)
    sd.rounded_rectangle((13, 13, w - 14, h - 14), radius=5, fill=cor + (235,))
    sd.text((w / 2, h / 2 + 2), txt, font=f, fill=BRANCO + (255,), anchor="mm")
    st = st.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    s = 1.6 - 0.6 * ease_out(prog(t, 0, 0.22))
    if s > 1.02: st = st.resize((int(st.width * s), int(st.height * s)), Image.Resampling.BICUBIC)
    if dt < 0.15: cx += 2.0 * math.sin(dt * 80); cy += 1.5 * math.cos(dt * 70)  # impacto determinístico, sem jitter aleatório
    st.putalpha(st.getchannel("A").point(lambda v: int(v * 255 * prog(t, 0, 0.06) / 255)))
    return st, (int(cx - st.width / 2), int(cy - st.height / 2))

def pin(t, t0, cx, cy, txt):
    if t < t0: return None
    y = cy - 260 * (1 - ease_in(prog(t, t0, 0.3))) - (18 * math.sin(prog(t, t0 + 0.3, 0.25) * math.pi) if 0.3 < t - t0 < 0.55 else 0)
    cam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cam)
    d.ellipse((cx - 120, cy - 14, cx + 120, cy + 34), fill=(0, 0, 0, 90))
    d.polygon([(cx, y), (cx - 26, y - 70), (cx + 26, y - 70)], fill=VERMELHO + (255,))
    d.ellipse((cx - 34, y - 118, cx + 34, y - 50), fill=VERMELHO + (255,), outline=BRANCO + (255,), width=5)
    d.ellipse((cx - 13, y - 97, cx + 13, y - 71), fill=BRANCO + (255,))
    texto_rgba(cam, (cx, y - 150), txt, fonte("anton", 50), BRANCO, lc=5)
    return cam, (0, 0)

# ------------------------------------------------------------------ overlays "interativos"
def alvo(ov, cx, cy, t, cor=AMARELO, r0=26, r1=120, n=3, vel=1.25, a_max=255):
    d = ImageDraw.Draw(ov)
    for k in range(n):
        ph = (t * vel + k / n) % 1.0
        rr = r0 + (r1 - r0) * ph; a = int(a_max * (1 - ph) ** 1.3)
        if a <= 0: continue
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=cor + (a,), width=max(2, int(7 * (1 - ph)) + 2))
    a = int(a_max * (0.75 + 0.25 * math.sin(t * 8)))
    d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=cor + (a,), outline=BRANCO + (a,), width=3)
    for (dx, dy) in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        d.line([(cx + dx * 20, cy + dy * 20), (cx + dx * 34, cy + dy * 34)], fill=BRANCO + (int(a * 0.9),), width=3)

def radar(ov, cx, cy, t, cor=(255, 90, 80), raio=300, t0=0):
    if t < t0: return
    tam = 2 * raio
    im = Image.new("RGBA", (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ang = (t * 2.4) % 360
    for j in range(18):
        aa = math.radians(ang - j * 1.6)
        d.line([(raio, raio), (raio + raio * math.cos(aa), raio + raio * math.sin(aa))],
               fill=cor + (int(90 * (1 - j / 18)),), width=4)
    d.ellipse((8, 8, tam - 8, tam - 8), outline=cor + (120,), width=3)
    d.ellipse((raio * 0.55, raio * 0.55, tam - raio * 0.55, tam - raio * 0.55), outline=cor + (80,), width=2)
    a = prog(t, t0, 0.3)
    im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    ov.alpha_composite(im, (int(cx - raio), int(cy - raio)))

def amostra_rota(pts, passo=6.0):
    """pontos amostrados ao longo da polilinha + comprimento."""
    out = []; L = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg_l = math.hypot(x1 - x0, y1 - y0); n = max(1, int(seg_l / passo))
        for i in range(n):
            u = i / n; out.append(((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u), L + seg_l * u))
        L += seg_l
    out.append((pts[-1], L))
    return out, L

def rota(ov, cam, pts_ll, t, t0, desenho, cor, larg=9, dash=(18, 14), ponto=False, ponto_d=1.2, t_fim=None):
    """linha tracejada que se desenha (formigas) + ponto viajante."""
    if t < t0: return
    pts = [cam_px(cam, lo, la) for lo, la in pts_ll]
    amostras, L = amostra_rota(pts)
    desenha_ate = L * ease_out(prog(t, t0, desenho))
    marcha = t * 90
    d = ImageDraw.Draw(ov)
    ciclo = dash[0] + dash[1]
    rr = larg / 2
    # sombra
    for (px, py), s in amostras:
        if s <= desenha_ate and ((s + marcha) % ciclo) < dash[0]:
            d.ellipse((px - rr - 2, py - rr - 2, px + rr + 2, py + rr + 2), fill=(0, 0, 0, 120))
    for (px, py), s in amostras:
        if s <= desenha_ate and ((s + marcha) % ciclo) < dash[0]:
            d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=cor + (255,))
    if ponto and t > t0 + desenho:
        tf = t_fim or (t0 + desenho + ponto_d)
        u = ease_out(prog(t, t0 + desenho, ponto_d))
        p = min(amostras, key=lambda a: abs(a[1] - L * u))[0]
        halo = 26 + 6 * math.sin(t * 10)
        d.ellipse((p[0] - halo, p[1] - halo, p[0] + halo, p[1] + halo), fill=cor + (70,))
        d.ellipse((p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13), fill=BRANCO + (255,), outline=cor + (255,), width=5)

def setas(ov, a_ll, b_ll, cam, t, t0, cor=(255, 200, 60), n=3, vel=0.42, larg=11):
    """setas que viajam de a até b (comércio/fluxo)."""
    if t < t0: return
    ax, ay = cam_px(cam, *a_ll); bx, by = cam_px(cam, *b_ll)
    ang = math.atan2(by - ay, bx - ax)
    d = ImageDraw.Draw(ov)
    # trilha pontilhada fixa
    for i in range(40):
        u = i / 40; px, py = ax + (bx - ax) * u, ay + (by - ay) * u
        d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=cor + (90,))
    for k in range(n):
        u = (t * vel + k / n) % 1.0
        a = min(1, prog(u, 0, 0.12), 1 - prog(u, 0.88, 0.12))
        if a <= 0: continue
        px, py = ax + (bx - ax) * u, ay + (by - ay) * u
        c, s_ = math.cos(ang), math.sin(ang)
        P = [(px + c * 30, py + s_ * 30), (px - c * 22 - s_ * 18, py - s_ * 22 + c * 18),
             (px - c * 22 + s_ * 18, py - s_ * 22 - c * 18)]
        d.polygon(P, fill=cor + (int(255 * a),), outline=BRANCO + (int(200 * a),))
        d.line([(P[0][0] - c * 30, P[0][1] - s_ * 30), (px, py)], fill=cor + (int(170 * a),), width=larg)

def tooltip(ov, cx, cy, txt, t, t0, cor=(20, 24, 30), tx=None, ty=None):
    if t < t0: return
    p = ease_out(prog(t, t0, 0.22)); a = int(255 * p)
    f = fonte("inter", 34, 700)
    tw = ImageDraw.Draw(ov).textlength(txt, font=f)
    w, h = int(tw + 40), 64
    tx = tx if tx is not None else cx + 110
    ty = ty if ty is not None else cy - 170
    d = ImageDraw.Draw(ov)
    d.line([(cx, cy), (tx + w / 2 - 20 if tx > cx else tx - w / 2 + 20, ty)], fill=BRANCO + (int(a * 0.8),), width=3)
    s = 0.8 + 0.2 * p
    box = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    bd.rounded_rectangle((0, 0, w + 8, h + 8), radius=14, fill=cor + (int(235 * p),), outline=BRANCO + (int(220 * p),), width=3)
    bd.text((w / 2 + 4, h / 2 + 4), txt, font=f, fill=BRANCO + (a,), anchor="mm")
    # cursor piscando
    if (t * 2.2) % 1 < 0.55:
        bd.rectangle((w - 18, 16, w - 10, h - 16), fill=AMARELO + (a,))
    if s < 0.99: box = box.resize((max(1, int(box.width * s)), max(1, int(box.height * s))), Image.Resampling.BICUBIC)
    ov.alpha_composite(box, (int(tx - box.width / 2), int(ty - box.height / 2)))

def clique(ov, cx, cy, t, t0):
    if t < t0 or t > t0 + 0.7: return
    p = prog(t, t0, 0.7)
    rr = 30 + 160 * ease_out(p); a = int(255 * (1 - p))
    d = ImageDraw.Draw(ov)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=BRANCO + (a,), width=max(2, int(10 * (1 - p))))

def scanlines(arr, t):
    if SCANS is None:
        s = np.ones((H, 1, 1), np.float32)
        s[::6] = 0.82
        globals()["SCANS"] = s
    y_lin = int((t * 600) % H)
    m = np.ones((H, 1, 1), np.float32); m[y_lin:y_lin + 60] = 1.25
    return arr * SCANS * m

# ------------------------------------------------------------------ UFs
def cor_rs(t):
    if t < 17.6: return RS_FILL, AMARELO
    if t < 19.2: k = smooth((t - 17.6) / 1.6); return mix(RS_FILL, REP_FILL, k), mix(AMARELO, (255, 90, 80), k)
    if t < 35.2: return REP_FILL, (255, 90, 80)
    k = smooth((t - 35.2) / 1.6); return mix(REP_FILL, RS_FILL, k), mix((255, 90, 80), AMARELO, k)

def desenhar_uf(ov, cam, geom, fill, outline, largura=11, fa=105):
    d = ImageDraw.Draw(ov)
    polys = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
    for poly in polys:
        pts = [cam_px(cam, lo, la) for lo, la in poly.exterior.coords]
        d.polygon(pts, fill=fill + (fa,))
        d.line(pts + [pts[0]], fill=outline + (255,), width=largura, joint="curve")

def varredura_rs(cam, t, centro_ll):
    """máscara radial da UF a partir do ponto (efeito de preenchimento)."""
    if t < 17.8: return 1.0
    if t > 19.4: return 1.0
    p = ease_out(prog(t, 17.8, 1.6))
    cx, cy = cam_px(cam, *centro_ll)
    polys = RS["geometry"].geoms if RS["geometry"].geom_type == "MultiPolygon" else [RS["geometry"]]
    pts = [cam_px(cam, lo, la) for lo, la in list(polys)[0].exterior.coords]
    rmax = max(math.hypot(x - cx, y - cy) for x, y in pts[::3])
    return p, (cx, cy, rmax)

# ------------------------------------------------------------------ legenda
def chunks2(palavras):
    out, cur = [], []
    for i, w in enumerate(palavras):
        tok = w["w"]; cur.append(dict(w=tok, t0=w["t0"], t1=w["t1"]))
        gap = (palavras[i + 1]["t0"] - w["t1"]) if i + 1 < len(palavras) else 9
        if len(cur) >= 3 or tok[-1] in ".,:;?!" or gap > 0.22:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out
CHUNKS = chunks2(PAL)

def legenda(img, t):
    for ch in CHUNKS:
        if ch[0]["t0"] - 0.05 <= t <= ch[-1]["t1"] + 0.12:
            f = fonte("inter", 60, 800)
            words = [c["w"].upper() for c in ch]
            d0 = ImageDraw.Draw(img)
            largs = [d0.textlength(w_, font=f) for w_ in words]
            esp = 26; tot = sum(largs) + esp * (len(words) - 1)
            x = W / 2 - tot / 2; y = 1450
            atual = next((i for i, c in enumerate(ch) if c["t0"] <= t), len(ch) - 1)
            for i, (w_, l) in enumerate(zip(words, largs)):
                cor = AMARELO if i == atual else BRANCO
                d0.text((x, y + 4), w_, font=f, fill=(0, 0, 0, 160), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0, 160))
                d0.text((x, y), w_, font=f, fill=cor + (255,), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0, 255))
                x += l + esp
            return

# ------------------------------------------------------------------ quadro
def quadro(t):
    nome, lon, lat, wkm, est, shx, shy, t0seg = estado(t)
    canvas, camw = sat(nome) if not nome.startswith("C_") else carto_canvas(nome)
    cx, cy = lonlat_para_merc(lon, lat)
    cam = dict(cx=cx, cy=cy, mpp=mpp_de(wkm))
    k = min(cam["mpp"] / camw.mpp, min(canvas.width / W, canvas.height / H))
    x0 = (cx - camw.cx) / camw.mpp + camw.W / 2 - W * k / 2 - shx * k
    y0 = (camw.cy - cy) / camw.mpp + camw.H / 2 - H * k / 2 - shy * k
    x0 = min(max(0, x0), canvas.width - W * k); y0 = min(max(0, y0), canvas.height - H * k)
    base = canvas.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + W * k, y0 + H * k))
    arr = estilizar(base, est)
    if 31.95 <= t < 34.9:
        arr = scanlines(arr, t)
    fr = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    # ---------------- UFs + destaques
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f_rs, o_rs = cor_rs(t)
    larg_rs = 11
    if 31.95 < t < 34.9: larg_rs = 14 + int(4 * math.sin(t * 14))   # pulso na guerra
    fa = 105
    if nome.startswith("C_"):
        fa = 70 if t < 3.5 else 60
    desenhar_uf(ov, cam, RS["geometry"], f_rs, o_rs, largura=larg_rs, fa=fa)
    # varredura do vermelho a partir de Seival
    sw = varredura_rs(cam, t, (-53.745, -31.454))
    if isinstance(sw, tuple):
        p, (vx, vy, rmax) = sw
        if p < 1:
            mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).ellipse((vx - rmax * p, vy - rmax * p, vx + rmax * p, vy + rmax * p), fill=255)
            mask = mask.filter(ImageFilter.GaussianBlur(30))
            red = Image.new("RGBA", (W, H), REP_FILL + (0,))
            redm = Image.new("RGBA", (W, H), REP_FILL + (95,))
            rsalpha = ov.getchannel("A")
            pol = RS["geometry"].geoms if RS["geometry"].geom_type == "MultiPolygon" else [RS["geometry"]]
            rsmask = Image.new("L", (W, H), 0)
            ImageDraw.Draw(rsmask).polygon([cam_px(cam, lo, la) for lo, la in list(pol)[0].exterior.coords], fill=255)
            comb = Image.fromarray(np.minimum(np.asarray(mask), np.asarray(rsmask)))
            red.putalpha(comb.point(lambda v: int(v * 0.42)))
            fr.alpha_composite(red)
    if 26.9 < t < 35.0:
        ksc = smooth((t - 26.9) / 0.8) * (1 - smooth((t - 34.7) / 0.3))
        if ksc > 0:
            desenhar_uf(ov, cam, SC["geometry"], mix((170, 190, 200), SC_FILL, ksc), mix((220, 220, 220), (240, 240, 240), ksc), fa=int(95 * ksc))
    fr.alpha_composite(ov)
    ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    el = []

    # ================= beat por beat
    # --- GANCHO: mapa político do Brasil, zoom para o RS
    if t < 3.6:
        px, py = cam_px(cam, -53.1, -30.2)
        alvo(ov2, px, py, t, cor=AMARELO, r0=30, r1=200, vel=1.1)
        a = min(1, prog(t, 0, 0.12)) * (1 - prog(t, 3.35, 0.25))
        s = 0.75 + 0.25 * ease_out(prog(t, 0, 0.3))
        texto_escala(ov2, (540, 300), "O RIO GRANDE DO SUL", fonte("anton", 82), BRANCO, 6, int(255 * a), s)
        texto_escala(ov2, (540, 410), "QUASE VIROU UM PAÍS", fonte("anton", 104), AMARELO, 8, int(255 * a), s * 1.02)
        texto_escala(ov2, (540, 550), "MAS NEM TODOS QUERIAM A SEPARAÇÃO", fonte("inter", 38, 800), BRANCO, 5, int(255 * a), s)
        c = cartao(PECAS["bandeira_rs"], t, 0.9, 3.45, 800, 1060, 340, rot=6)
        if c: el.append(c)
        tooltip(ov2, px, py, "Rio Grande do Sul · 1835", t, 1.6)
    # --- REVOLUÇÃO FARROUPILHA 1835–1845 (político Sul)
    if 3.5 < t < 8.45:
        a = min(prog(t, 3.7, 0.3), 1 - prog(t, 8.1, 0.3))
        texto_rgba(ov2, (540, 300), "REVOLUÇÃO FARROUPILHA", fonte("anton", 70), BRANCO, lc=6, alpha=255 * a)
        a2 = min(prog(t, 4.4, 0.25), 1 - prog(t, 8.1, 0.3))
        texto_rgba(ov2, (540, 400), "1835 — 1845", fonte("anton", 64), AMARELO, lc=5, alpha=255 * a2)
        px, py = cam_px(cam, -53.1, -30.2)
        alvo(ov2, px, py, t, cor=(255, 90, 80), r0=30, r1=150, vel=1.4, a_max=int(200 * a2))
        tx, ty = cam_px(cam, -55.6, -30.9)
        tooltip(ov2, tx, ty, "Uruguai: o charque mais barato", t, 5.6, tx=tx + 40, ty=ty + 140)
        tx, ty = cam_px(cam, -50.3, -28.4)
        tooltip(ov2, tx, ty, "Santa Catarina", t, 6.6, tx=tx + 60, ty=ty + 120)
    # --- CHARQUE (satélite da fronteira com o Uruguai, grade ouro)
    if 8.35 < t < 13.5:
        a = prog(t, 8.6, 0.3) * (1 - prog(t, 13.2, 0.3))
        texto_rgba(ov2, (540, 300), "A DISPUTA DO CHARQUE", fonte("anton", 62), (255, 225, 150), lc=6, alpha=255 * a)
        setas(ov2, (-56.2, -31.2), (-52.9, -30.4), cam, t, 8.6, cor=(255, 200, 60), n=3)
        setas(ov2, (-57.2, -31.8), (-53.6, -31.3), cam, t, 9.1, cor=(255, 200, 60), n=3)
        tx, ty = cam_px(cam, -56.0, -30.9)
        tooltip(ov2, tx, ty, "CHARQUE DE FORA", t, 9.0, tx=tx + 30, ty=ty - 60, cor=(70, 40, 10))
        c = cartao(PECAS["charque"], t, 10.6, 13.4, 700, 760, 480, rot=-3)
        if c: el.append(c)
        a2 = prog(t, 10.9, 0.25) * (1 - prog(t, 13.2, 0.25))
        texto_rgba(ov2, (540, 1090), "CARGA TRIBUTÁRIA CITADA EM 1835", fonte("inter", 34, 800), BRANCO, lc=4, alpha=255 * a2)
        texto_rgba(ov2, (285, 1170), "CHARQUE GAÚCHO", fonte("anton", 42), BRANCO, lc=4, alpha=255 * a2)
        texto_rgba(ov2, (285, 1250), "+25% NO PREÇO", fonte("anton", 58), AMARELO, lc=5, alpha=255 * a2)
        texto_rgba(ov2, (800, 1170), "CHARQUE ORIENTAL", fonte("anton", 42), BRANCO, lc=4, alpha=255 * a2)
        texto_rgba(ov2, (800, 1250), "4% TRIBUTADO", fonte("anton", 58), CIANO, lc=5, alpha=255 * a2)
    # --- PORTO ALEGRE (satélite local, radar)
    if 13.45 < t < 17.6:
        px, py = cam_px(cam, -51.23, -30.03)
        radar(ov2, px, py, t, cor=(255, 90, 80), raio=330, t0=13.6)
        clique(ov2, px, py, t, 13.85)
        # tropas convergindo (campanha -> capital)
        for j, (lo, la) in enumerate([(-52.4, -30.6), (-51.9, -30.9), (-52.1, -29.5)]):
            setas(ov2, (lo, la), (-51.26, -30.04), cam, t, 14.4 + j * 0.15, cor=(255, 80, 70), n=2, vel=0.55, larg=7)
        p = pin(t, 13.45, px, py, "20 SET 1835")
        if p: el.append(p)
        a = prog(t, 15.6, 0.3) * (1 - prog(t, 17.3, 0.3))
        texto_rgba(ov2, (540, 330), "PORTO ALEGRE", fonte("anton", 64), BRANCO, lc=6, alpha=255 * a)
    # --- SEIVAL (satélite local, ouro)
    if 17.6 < t < 21.05:
        px, py = cam_px(cam, -53.745, -31.454)
        clique(ov2, px, py, t, 17.95)
        p = pin(t, 17.6, px, py, "SEIVAL · CANDIOTA")
        if p: el.append(p)
        c = cartao(PECAS["piratini"], t, 18.9, 21.05, 540, 560, 600, rot=2, escuro=0.8)
        if c: el.append(c)
        a = prog(t, 19.4, 0.25) * (1 - prog(t, 20.8, 0.25))
        texto_rgba(ov2, (540, 1120), "ANTÔNIO DE SOUZA NETTO", fonte("anton", 48), BRANCO, lc=5, alpha=255 * a)
        texto_rgba(ov2, (540, 1230), "11 SET 1836 · REPÚBLICA PROCLAMADA", fonte("inter", 34, 800), AMARELO, lc=4, alpha=255 * a)
    # --- BENTO / presidente (satélite Sul, sangue) + rotas
    if 21.0 < t < 27.15:
        c = cartao(PECAS["bento"], t, 21.0, 25.2, 280, 820, 300, rot=4, escuro=0.8)
        if c: el.append(c)
        st = carimbo(t, 23.1, "PRESIDÊNCIA · 1836", 540, 560, tam=52)
        if st: el.append(st)
        ab = prog(t, 21.6, 0.3) * (1 - prog(t, 26.7, 0.3))
        ImageDraw.Draw(ov2).rounded_rectangle((90, 1110, 990, 1360), radius=30, fill=(5, 14, 25, int(225 * ab)), outline=(255, 212, 0, int(140 * ab)), width=3)
        texto_rgba(ov2, (540, 1190), "BENTO · ESCOLHIDO, MAS PRESO", fonte("anton", 52), BRANCO, lc=5, alpha=255 * ab)
        texto_rgba(ov2, (540, 1280), "JOSÉ GOMES JARDIM ASSUMIU", fonte("anton", 43), AMARELO, lc=5, alpha=255 * ab)
        # rota RS -> Santa Catarina (pela serra e pelo litoral)
        if t > 25.2:
            rota(ov2, cam, [(-53.745, -31.454), (-52.0, -29.3), (-50.9, -28.75), (-50.0, -28.5), (-48.78, -28.48)],
                 t, 25.3, 1.1, (255, 120, 60), ponto=True, ponto_d=0.5)
            px, py = cam_px(cam, -48.78, -28.48)
            alvo(ov2, px, py, t, cor=(255, 120, 60), r0=20, r1=90, vel=1.6, a_max=int(255 * prog(t, 26.4, 0.3)))
            a = prog(t, 25.9, 0.3) * (1 - prog(t, 27.0, 0.15))
            texto_rgba(ov2, (540, 330), "RUMO A SANTA CATARINA", fonte("anton", 64), BRANCO, lc=6, alpha=255 * a)
            texto_rgba(ov2, (540, 430), "CONEXÃO GEOGRÁFICA · ESQUEMA", fonte("inter", 30, 800), BRANCO, lc=4, alpha=255 * a)
    # --- LAGUNA / REPÚBLICA JULIANA
    if 27.1 < t < 31.95:
        px, py = cam_px(cam, -48.78, -28.48)
        clique(ov2, px, py, t, 27.5)
        alvo(ov2, px, py, t, cor=(120, 220, 120), r0=24, r1=110, vel=1.3, a_max=int(255 * (1 - prog(t, 29.6, 0.4))))
        radar(ov2, px, py, t, cor=(120, 220, 120), raio=300, t0=27.6)
        c = cartao(PECAS["laguna"], t, 29.85, 31.9, 280, 790, 380, rot=3)
        if c: el.append(c)
        st = carimbo(t, 28.65, "1839 · REPÚBLICA JULIANA", 540, 1120, tam=56)
        if st: el.append(st)
        st = carimbo(t, 30.35, "QUASE 4 MESES", 540, 1235, cor=(40, 40, 44), tam=60)
        if st: el.append(st)
    # --- GUERRA
    if 31.95 < t < 35.0:
        px, py = cam_px(cam, -53.6, -30.3)
        radar(ov2, px, py, t, cor=(255, 70, 60), raio=420, t0=31.95)
        c = cartao(PECAS["cavalaria"], t, 32.0, 34.9, 270, 740, 430, rot=-2, escuro=0.6)
        if c: el.append(c)
        a = min(prog(t, 32.2, 0.3), 1 - prog(t, 34.6, 0.3))
        texto_rgba(ov2, (700, 340), "RIO-GRANDENSE", fonte("anton", 54), BRANCO, lc=5, alpha=255 * a)
        texto_rgba(ov2, (700, 420), "+ JULIANA", fonte("anton", 62), CIANO, lc=5, alpha=255 * a)
        texto_rgba(ov2, (700, 1210), "GUERRA ATÉ 1845", fonte("anton", 66), BRANCO, lc=6, alpha=255 * a)
    # --- PONCHE VERDE (satélite local, grade fria)
    if 34.9 < t < 37.7:
        px, py = cam_px(cam, -54.8748, -31.2479)
        clique(ov2, px, py, t, 35.25)
        p = pin(t, 34.95, px, py, "OBELISCO DA PAZ")
        if p: el.append(p)
    # --- PAZ
    if 37.6 < t < 42.85:
        if t > 37.75:
            paz_a = prog(t, 37.75, 0.3) * (1 - prog(t, 42.4, 0.3))
            ImageDraw.Draw(ov2).rounded_rectangle((90, 980, 990, 1370), radius=30, fill=(5, 14, 25, int(215 * paz_a)), outline=(255, 212, 0, int(135 * paz_a)), width=3)
            st = carimbo(t, 37.8, "CONVÊNIO · 28 FEV 1845", 540, 1050, cor=(40, 40, 44), tam=48)
            if st: el.append(st)
            paz_txt = 255 * paz_a
            texto_rgba(ov2, (540, 1160), "DECRETO DE ANISTIA · 18 DEZ 1844", fonte("inter", 31, 800), BRANCO, lc=4, alpha=paz_txt)
            texto_rgba(ov2, (540, 1235), "PRISIONEIROS LIVRES · CONVÊNIO", fonte("inter", 31, 800), BRANCO, lc=4, alpha=paz_txt)
            texto_rgba(ov2, (540, 1310), "PAZ ANUNCIADA · 1 MAR 1845", fonte("inter", 31, 800), AMARELO, lc=4, alpha=paz_txt)
        px, py = cam_px(cam, -54.8748, -31.2479)
        alvo(ov2, px, py, t, cor=(150, 220, 230), r0=20, r1=90, vel=1.1, a_max=int(220 * prog(t, 38.4, 0.3) * (1 - prog(t, 40.4, 0.3))))
        # A conclusão é a paz e a anistia; não repetir a taxa do charque como se fosse cláusula do tratado.
    # --- CTA (político Brasil)
    if t >= 42.85:
        ImageDraw.Draw(ov2).rounded_rectangle((90, 1010, 990, 1320), radius=34, fill=(5, 14, 25, 225), outline=(255, 212, 0, 150), width=3)
        a = prog(t, 43.0, 0.3)
        s = 0.8 + 0.2 * ease_out(prog(t, 43.0, 0.35))
        texto_escala(ov2, (540, 330), "VOCÊ TERIA FICADO", fonte("anton", 96), BRANCO, 7, int(255 * a), s)
        texto_escala(ov2, (540, 450), "COM A REPÚBLICA?", fonte("anton", 96), AMARELO, 7, int(255 * a), s)
        px, py = cam_px(cam, -53.1, -30.2)
        alvo(ov2, px, py, t, cor=AMARELO, r0=24, r1=120, vel=1.0, a_max=int(255 * prog(t, 43.4, 0.3)))
        a3 = prog(t, 45.3, 0.4)
        texto_rgba(ov2, (540, 1120), "CURTE · ACOMPANHA", fonte("anton", 58), BRANCO, lc=6, alpha=255 * a3)
        texto_rgba(ov2, (540, 1200), "@ARQUIVO404", fonte("anton", 58), AMARELO, lc=6, alpha=255 * a3)

    fr.alpha_composite(ov2)
    for img, pos in el:
        fr.alpha_composite(img, pos)
    texto_rgba(fr, (150, 120), "@ARQUIVO404", fonte("anton", 40), (255, 255, 255), lc=4, alpha=200, sombra=2)
    if t < 42.85:
        legenda(fr, t)
    return fr.convert("RGB")

# ------------------------------------------------------------------ eventos de som
def eventos_som():
    ev = [("impacto", 0.05, 1.0), ("whoosh", 3.4, 1.0), ("whoosh", 8.25, 1.0), ("impacto", 11.15, 0.8),
          ("whoosh", 13.35, 1.0), ("pin", 13.5, 1.0), ("impacto", 14.0, 0.4), ("whoosh", 17.5, 0.9),
          ("pin", 17.65, 0.9), ("impacto", 23.1, 0.9), ("whoosh", 27.0, 0.9), ("pin", 27.5, 0.5),
          ("impacto", 28.65, 0.9), ("impacto", 30.35, 0.8), ("impacto", 31.95, 1.0), ("whoosh", 34.8, 0.9),
          ("pin", 35.0, 0.8), ("impacto", 37.8, 0.8), ("impacto", 38.45, 0.9)]
    for i in range(8):
        ev.append(("tick", 40.85 + i * 0.22, 0.35))
    ev.append(("impacto", 42.85, 0.8))
    return ev

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--quadros"); ap.add_argument("--video", action="store_true")
    a = ap.parse_args()
    exigir_plano(PROJ / "plano_visual.json", sys_exit=True)
    (PROJ / "som").mkdir(exist_ok=True)
    (PROJ / "som" / "eventos.json").write_text(json.dumps(eventos_som()), encoding="utf-8")
    if a.quadros:
        for ts in a.quadros.split(","):
            t = float(ts); t0 = time.time()
            quadro(t).save(OUT / f"q_{t:05.2f}.jpg", quality=90)
            print(f"quadro {t} em {time.time() - t0:.1f}s", flush=True)
    if a.video:
        ff = RAIZ / "ferramentas" / "bin" / "ffmpeg.exe"
        out = OUT / "video_mudo.mp4"
        p = subprocess.Popen([str(ff), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                              "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
        t0 = time.time()
        for i in range(FRAMES):
            p.stdin.write(quadro(i / FPS).tobytes())
            if i % 150 == 0: print(f"frame {i}/{FRAMES} ({time.time() - t0:.0f}s)", flush=True)
        p.stdin.close(); p.wait()
        print("video pronto:", out)
