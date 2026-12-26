# -*- coding: utf-8 -*-
"""Render do Short "Zerão" — reutiliza os helpers do template (tpl_render.py) e define
cenários, câmera e batidas próprias. Uso: --quadros t,...  |  --video
"""
import argparse, json, math, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tpl_render as tp
from tpl_render import (RAIZ, PROJ, W, H, FPS, fonte, texto_rgba, texto_escala, cartao, carimbo, pin,
                        alvo, tooltip, clique, estilizar, cam_px, mix, smooth, prog, ease_out, BRANCO,
                        AMARELO, VERMELHO, Camera, pintar_satelite, lonlat_para_merc, mpp_de,
                        carregar, desenhar_uf)

tp.OUT = PROJ / "previa2"; tp.OUT.mkdir(exist_ok=True)
OUT = tp.OUT
PAL = json.loads((PROJ / "narracoes" / "palavras.json").read_text(encoding="utf-8"))
DUR = max(p["t1"] for p in PAL) + 1.0
FRAMES = int(DUR * FPS)
tp.PAL = PAL; tp.CHUNKS = tp.chunks2(PAL)
AP = next(f for f in tp.UFS if f["props"].get("uf") == "AP")
tp.RS = AP                                  # o contorno-base do mapa político vira o Amapá
tp.PECAS = {n: carregar(n) for n in ["aerea", "revital", "zerao2014", "zerao2025"]}

ZER = (-51.0795, 0.0009)          # Estádio Zerão (Wikipédia: 0°0′13″N 51°5′19″W)
MAC = (-51.066, 0.034)            # centro de Macapá

# ------------------------------------------------------------------ canvases
SAT_CFG = {"MAC": ((-51.07, 0.0, 70), "eox"), "ZERAO": ((-51.0795, 0.0009, 1.6), "esri")}
SAT = {}
def sat(nome):
    if nome in SAT: return SAT[nome]
    (lon_c, lat_c, larg), fonte_t = SAT_CFG[nome]
    x, y = lonlat_para_merc(lon_c, lat_c)
    cam = Camera(cx=x, cy=y, mpp=mpp_de(larg), W=1500, H=int(1500 * H / W) + 200, ss=1)
    arq = OUT / f"sat_{nome}.png"
    if arq.exists():
        im = Image.open(arq).convert("RGB")
    else:
        t0 = time.time(); im = pintar_satelite(cam, fonte=fonte_t, progresso=True); im.save(arq)
        print(f"sat {nome} {im.size} em {time.time() - t0:.0f}s", flush=True)
    SAT[nome] = (im, cam); return SAT[nome]

CARTOS = {}
def carto_canvas(nome):
    if nome not in CARTOS:
        cfg = {"C_BR": (-53.0, -14.0, 5200), "C_AP": (-52.0, 0.8, 1700)}[nome]
        lon_c, lat_c, larg = cfg
        x, y = lonlat_para_merc(lon_c, lat_c)
        CARTOS[nome] = (tp.carto(nome, *cfg), Camera(cx=x, cy=y, mpp=mpp_de(larg), W=1500,
                                                      H=int(1500 * H / W) + 200, ss=1))
    return CARTOS[nome]

# ------------------------------------------------------------------ campo desenhado
def campo_png():
    arq = OUT / "campo.png"
    if arq.exists(): return Image.open(arq).convert("RGB")
    S = 2; im = Image.new("RGB", (W * S, H * S), (28, 32, 38)); d = ImageDraw.Draw(im)
    fx0, fx1, fy0 = 140 * S, (W - 140) * S, 345 * S
    m = (fx1 - fx0) / 68.0; fy1 = fy0 + 105 * m
    faixas = 14
    for i in range(faixas):
        c = (52, 142, 72) if i % 2 == 0 else (45, 131, 65)
        d.rectangle((fx0, fy0 + (fy1 - fy0) * i / faixas, fx1, fy0 + (fy1 - fy0) * (i + 1) / faixas), fill=c)
    L = 4 * S; b = BRANCO + (255,)
    d.rectangle((fx0, fy0, fx1, fy1), outline=b, width=L)
    my = (fy0 + fy1) / 2; cx = (fx0 + fx1) / 2
    d.line((fx0, my, fx1, my), fill=b, width=L)
    r = 9.15 * m
    d.ellipse((cx - r, my - r, cx + r, my + r), outline=b, width=L)
    d.ellipse((cx - 5 * S, my - 5 * S, cx + 5 * S, my + 5 * S), fill=b)
    for topo in (True, False):
        base = fy0 if topo else fy1; sinal = 1 if topo else -1
        pa_w, pa_h = 40.3 * m, 16.5 * m; pg_w, pg_h = 18.3 * m, 5.5 * m
        yb = base + sinal * pa_h
        d.rectangle((cx - pa_w / 2, min(base, yb), cx + pa_w / 2, max(base, yb)), outline=b, width=L)
        yg = base + sinal * pg_h
        d.rectangle((cx - pg_w / 2, min(base, yg), cx + pg_w / 2, max(base, yg)), outline=b, width=L)
        gy = base + sinal * 2.44 * m
        d.rectangle((cx - 3.66 * m, min(base, gy), cx + 3.66 * m, max(base, gy)), outline=b, width=L + S)
        arco = 9.15 * m
        d.arc((cx - arco, yb - arco, cx + arco, yb + arco), 90 if topo else 270, 270 if topo else 90, fill=b, width=L)
    im.save(arq)
    return im.convert("RGB")

CAMPO = None
def campo_geom(t, zoom0, zoom1):
    k = (zoom0 + (zoom1 - zoom0) * smooth(t / DUR))      # fator de zoom do quadro
    cw, ch = int(W * 1.25 / k), int(H * 1.25 / k)
    x0 = (CAMPO.width - cw) // 2 + int(18 * math.sin(t * 0.7)); y0 = (CAMPO.height - ch) // 2 + int(12 * math.cos(t * 0.6))
    return k, cw, ch, x0, y0

def campo(t, zoom0, zoom1):
    global CAMPO
    if CAMPO is None: CAMPO = campo_png()
    k, cw, ch, x0, y0 = campo_geom(t, zoom0, zoom1)
    im = CAMPO.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.BICUBIC)
    arr = estilizar(im, None, escuro=0.98, dessat=0.0)
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

def campo_pp(t, zoom0, zoom1, xl, yl):
    """px lógicos do campo (1080x1920) -> px do quadro."""
    k, cw, ch, x0, y0 = campo_geom(t, zoom0, zoom1)
    return ((xl * 2 - x0) / k, (yl * 2 - y0) / k)

# ------------------------------------------------------------------ Linha do Equador sobre mapa
def equador(ov, cam, t, t0, desenho=0.8, cor=AMARELO):
    if t < t0: return
    x_l, y_eq = cam_px(cam, -180, 0); x_r, _ = cam_px(cam, 180, 0)
    if y_eq < 60 or y_eq > H - 60: return
    p = ease_out(prog(t, t0, desenho)); x_fim = x_l + (x_r - x_l) * p
    d = ImageDraw.Draw(ov)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.line((x_l, y_eq, x_fim, y_eq), fill=cor + (90,), width=16)
    gl = gl.filter(ImageFilter.GaussianBlur(10)); ov.alpha_composite(gl)
    marcha = t * 70; x = x_l
    while x < x_fim:
        if ((x - x_l + marcha) % 34) < 22:
            d.line((x, y_eq, min(x + 22, x_fim), y_eq), fill=cor + (255,), width=6)
        x += 22
    if p > 0.6:
        a = int(255 * prog(t, t0 + desenho * 0.6, 0.25))
        texto_rgba(ov, (200, y_eq - 70), "HEMISFÉRIO NORTE", fonte("anton", 40), BRANCO, lc=5, alpha=a)
        texto_rgba(ov, (200, y_eq + 70), "HEMISFÉRIO SUL", fonte("anton", 40), BRANCO, lc=5, alpha=a)
        texto_rgba(ov, (200, y_eq + 26), "LINHA DO EQUADOR", fonte("inter", 26, 800), AMARELO, lc=4, alpha=a, sombra=2)

def bola(ov, cx, cy, r=30):
    d = ImageDraw.Draw(ov)
    d.ellipse((cx - r - 4, cy + r * 0.55, cx + r + 4, cy + r * 0.95), fill=(0, 0, 0, 110))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=BRANCO + (255,), outline=(20, 20, 20, 255), width=3)
    d.polygon([(cx, cy - 14), (cx + 13, cy - 4), (cx + 8, cy + 12), (cx - 8, cy + 12), (cx - 13, cy - 4)], fill=(25, 25, 25, 255))

def botao(ov, cx, cy, txt, destaque, t):
    w, h = 330, 110
    box = Image.new("RGBA", (w, h), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    fill = (255, 200, 40, 255) if destaque else (18, 22, 28, 235)
    bd.rounded_rectangle((0, 0, w - 1, h - 1), radius=26, fill=fill, outline=BRANCO + (255,), width=4)
    bd.text((w / 2, h / 2 + 2), txt, font=fonte("anton", 64), fill=((20, 20, 20, 255) if destaque else BRANCO + (255,)), anchor="mm")
    ov.alpha_composite(box, (int(cx - w / 2), int(cy - h / 2)))

# ------------------------------------------------------------------ linha do tempo
T = {w["w"].strip(",.!?:;"): w for w in PAL}
def tw(*cands):
    for c in cands:
        if c in T: return T[c]["t0"]
    return 1.0
T_NOR = tw("Norte"); T_SUL = tw("Sul"); T_MET = tw("metade"); T_OUT = tw("outra"); T_INA = tw("inaugurado")
T_APE = tw("apelido"); T_LOC = tw("localização"); T_APG = tw("Agora"); T_H = [w["t0"] for w in PAL if w["w"].strip(",.!?:;") == "Hemisfério"][-1]
T_GOL = tw("gol")
CUTS = [4.1, 6.2, 8.7, 10.9, 12.6, 16.4, 21.9, 25.0, T_APG - 0.05]
SEG = [  # (t0, t1, canvas, [(tempo, lon, lat, largura_km)], estilo)
    (0.0, CUTS[0], "C_BR", [(0.0, -53.0, -16.0, 5200), (4.1, -52.0, -4.0, 4300)], None),
    (CUTS[0], CUTS[1], "C_BR", [(4.1, -52.0, -4.0, 4300), (6.2, -52.0, -2.0, 3900)], None),
    (CUTS[1], CUTS[2], "C_BR", [(6.2, -53.5, -6.0, 4200), (8.7, -52.2, -1.0, 3300)], None),
    (CUTS[2], CUTS[3], "C_AP", [(8.7, -52.6, 0.6, 1700), (10.9, -51.4, 0.05, 520)], None),
    (CUTS[3], CUTS[4], "MAC", [(10.9, -51.3, -0.05, 90), (12.6, -51.09, 0.0, 36)], "frio"),
    (CUTS[4], CUTS[5], "ZERAO", [(12.6, -51.0793, 0.0022, 1.25), (16.4, -51.0795, 0.0004, 0.62)], "frio"),
    (CUTS[5], CUTS[6], "CAMPO", [(16.4, 0, 0, 1), (21.9, 0, 0, 1)], None),
    (CUTS[6], CUTS[7], "ZERAO", [(21.9, -51.0793, 0.003, 1.3), (25.0, -51.0795, 0.0006, 0.95)], "frio"),
    (CUTS[7], CUTS[8], "MAC", [(25.0, -51.08, 0.01, 40), (T_APG, -51.05, 0.03, 26)], "frio"),
    (CUTS[8], DUR, "CAMPO", [(T_APG, 0, 0, 1), (DUR, 0, 0, 1)], None),
]
PUNCH = {0.0: 0.08, CUTS[2]: 0.05, CUTS[3]: 0.06, CUTS[4]: 0.06, CUTS[5]: 0.06, CUTS[6]: 0.05,
         T_INA: 0.06, CUTS[8]: 0.07}

def estado(t):
    seg = next((s for s in SEG if t <= s[1]), SEG[-1])
    t0, t1, nome, chaves, est = seg
    for (ta, a0, b0, w0), (tb, a1, b1, w1) in zip(chaves, chaves[1:]):
        if t <= tb:
            s = smooth((t - ta) / max(1e-6, tb - ta)); break
    else:
        a0, b0, w0 = chaves[-1][1:]; a1, b1, w1 = a0, b0, w0; s = 0
    lon = a0 + (a1 - a0) * s; lat = b0 + (b1 - b0) * s
    w = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * s)
    if nome != "CAMPO":
        w *= 1 + 0.02 * math.sin(t * 1.1) + 0.01 * math.sin(t * 2.7)
        lon += 0.3 * math.sin(t * 0.5) * w / 1000
    for tp_, amp in PUNCH.items():
        dt = t - tp_
        if 0 <= dt < 0.6:
            w *= 1 - amp * math.exp(-dt / 0.16)
    return nome, lon, lat, w, (tp.ESTILOS[est] if isinstance(est, str) else est), t0

# ------------------------------------------------------------------ quadro
def quadro(t):
    nome, lon, lat, wkm, est, t0seg = estado(t)
    if nome == "CAMPO":
        z0, z1 = (1.0, 1.10) if t < T_APG else (1.05, 1.02)
        fr = campo(t, z0, z1); cam = None
    else:
        canvas, camw = sat(nome) if not nome.startswith("C_") else carto_canvas(nome)
        cx, cy = lonlat_para_merc(lon, lat)
        cam = dict(cx=cx, cy=cy, mpp=mpp_de(wkm))
        k = min(cam["mpp"] / camw.mpp, min(canvas.width / W, canvas.height / H))
        x0 = (cx - camw.cx) / camw.mpp + camw.W / 2 - W * k / 2
        y0 = (camw.cy - cy) / camw.mpp + camw.H / 2 - H * k / 2
        x0 = min(max(0, x0), canvas.width - W * k); y0 = min(max(0, y0), canvas.height - H * k)
        base = canvas.resize((W, H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + W * k, y0 + H * k))
        escuro = 0.9 if nome.startswith("C_") else 0.72
        fr = Image.fromarray(estilizar(base, est, escuro=escuro).astype(np.uint8), "RGB").convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if t >= CUTS[2]:
            kf = smooth((t - CUTS[1] - 0.8) / 0.6) * (1 - smooth((t - CUTS[3] - 0.2) / 0.4))
            if kf > 0:
                desenhar_uf(ov, cam, AP["geometry"], mix((200, 200, 200), AMARELO, kf),
                            mix((220, 220, 220), (255, 230, 120), kf), fa=int(70 * kf))
        if nome in ("MAC", "ZERAO"):
            equador(ov, cam, t, CUTS[3] + 0.15)
        fr.alpha_composite(ov)

    ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    el = []
    # S1 gancho
    if t < CUTS[0] + 0.3:
        a = min(1, prog(t, 0, 0.12)) * (1 - prog(t, CUTS[0] - 0.2, 0.3))
        s = 0.75 + 0.25 * ease_out(prog(t, 0, 0.3))
        texto_escala(ov2, (540, 300), "JOGAR FUTEBOL EM DOIS", fonte("anton", 80), BRANCO, 6, int(255 * a), s)
        texto_escala(ov2, (540, 400), "HEMISFÉRIOS AO MESMO", fonte("anton", 80), BRANCO, 6, int(255 * a), s)
        texto_escala(ov2, (540, 520), "TEMPO?", fonte("anton", 120), AMARELO, 8, int(255 * a), s * 1.04)
    # S2 parece impossível
    if CUTS[0] - 0.2 < t < CUTS[1] + 0.2:
        a = min(prog(t, CUTS[0] - 0.1, 0.15), 1 - prog(t, CUTS[1] - 0.1, 0.25))
        s = 0.85 + 0.3 * ease_out(prog(t, CUTS[0] - 0.1, 0.25))
        texto_escala(ov2, (540, 380), "PARECE IMPOSSÍVEL?", fonte("anton", 100), BRANCO, 7, int(255 * a), s)
    # S3 acontece no Brasil
    if CUTS[1] - 0.1 < t < CUTS[3]:
        a = min(prog(t, CUTS[1], 0.25), 1 - prog(t, CUTS[2] + 1.4, 0.3))
        texto_rgba(ov2, (540, 300), "ACONTECE NO BRASIL", fonte("anton", 70), BRANCO, lc=6, alpha=255 * a)
        px, py = cam_px(cam, MAC[0], MAC[1])
        alvo(ov2, px, py, t, cor=AMARELO, r0=20, r1=110, vel=1.3, a_max=int(255 * prog(t, CUTS[2] - 0.1, 0.3) * a))
    # S4 Amapá + Macapá
    if CUTS[2] < t < CUTS[3] + 0.25:
        px, py = cam_px(cam, MAC[0], MAC[1])
        clique(ov2, px, py, t, CUTS[2] + 0.5)
        p = pin(t, CUTS[2] + 0.4, px, py, "MACAPÁ")
        if p: el.append(p)
        tooltip(ov2, px, py, "AMAPÁ · NORTE DO BRASIL", t, CUTS[2] + 0.6, tx=px + 40, ty=py + 230)
    # S5 satélite Macapá + foto aérea
    if CUTS[3] < t < CUTS[4] and nome == "ZERAO":
        px, py = cam_px(cam, ZER[0], ZER[1])
        clique(ov2, px, py, t, CUTS[3] + 0.2)
        p = pin(t, CUTS[3] + 0.1, px, py, "ESTÁDIO ZERÃO")
        if p: el.append(p)
        c = cartao(tp.PECAS["aerea"], t, CUTS[3] + 0.6, CUTS[4] - 0.15, 540, 1120, 760, rot=-2, kb=1.05)
        if c: el.append(c)
    # S6 satélite do estádio (Esri) com a Linha do Equador
    if CUTS[4] < t < CUTS[5] + 0.25 and nome == "ZERAO":
        px, py = cam_px(cam, ZER[0], ZER[1])
        alvo(ov2, px, py, t, cor=AMARELO, r0=22, r1=120, vel=1.2)
        a = prog(t, CUTS[4] + 0.2, 0.3) * (1 - prog(t, CUTS[5] - 0.3, 0.3))
        texto_rgba(ov2, (540, 1230), "ESTÁDIO ZERÃO", fonte("anton", 64), BRANCO, lc=6, alpha=255 * a)
        texto_rgba(ov2, (540, 1320), "IMAGEM DE SATÉLITE", fonte("inter", 30, 700), (230, 230, 230), lc=4, alpha=220 * a, sombra=2)
    # S7 campo: Linha do Equador no meio do gramado
    if CUTS[5] < t < CUTS[6]:
        z0, z1 = 1.0, 1.10
        xl, yl = campo_pp(t, z0, z1, 110, 960); xr, _ = campo_pp(t, z0, z1, 970, 960)
        d = ImageDraw.Draw(ov2)
        p = ease_out(prog(t, CUTS[5] + 0.2, 0.7)); xf = xl + (xr - xl) * p
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
        gd.line((xl, yl, xf, yl), fill=AMARELO + (120,), width=22)
        ov2.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)))
        x = xl; marcha = t * 70
        while x < xf:
            if ((x - xl + marcha) % 34) < 22: d.line((x, yl, min(x + 22, xf), yl), fill=AMARELO + (255,), width=8)
            x += 22
        a = prog(t, CUTS[5] + 0.6, 0.3) * (1 - prog(t, CUTS[6] - 0.25, 0.25))
        texto_rgba(ov2, (xl + 300, yl - 62), "LINHA DO EQUADOR", fonte("inter", 34, 800), AMARELO, lc=5, alpha=a, sombra=2)
        aN = prog(t, T_NOR - 0.1, 0.25) * (1 - prog(t, CUTS[6] - 0.25, 0.25))
        aS = prog(t, T_SUL - 0.1, 0.25) * (1 - prog(t, CUTS[6] - 0.25, 0.25))
        yN = campo_pp(t, z0, z1, 540, 560)[1]; yS = campo_pp(t, z0, z1, 540, 1360)[1]
        if aN > 0:
            texto_escala(ov2, (540, yN), "HEMISFÉRIO NORTE", fonte("anton", 96), BRANCO, 8, int(255 * aN),
                         0.8 + 0.2 * ease_out(prog(t, T_NOR - 0.1, 0.25)))
        if aS > 0:
            texto_escala(ov2, (540, yS), "HEMISFÉRIO SUL", fonte("anton", 96), BRANCO, 8, int(255 * aS),
                         0.8 + 0.2 * ease_out(prog(t, T_SUL - 0.1, 0.25)))
        for t0c, txt, cor in [(T_MET - 0.1, "METADE NORTE", (255, 130, 60)), (T_OUT - 0.1, "METADE SUL", (90, 190, 255))]:
            st = carimbo(t, t0c, txt, 540, yl - 210 if "NORTE" in txt else yl + 210, cor=cor, tam=50)
            if st and t < t0c + 1.9: el.append(st)
        u = prog(t, CUTS[5] + 0.9, CUTS[6] - CUTS[5] - 0.6)
        bola(ov2, xl + (xr - xl) * (0.15 + 0.7 * u), yl - 34)
    # S7–S8 fotos: inauguração e apelido
    if CUTS[6] < t < CUTS[8] + 0.2 and nome in ('ZERAO', 'MAC'):
        px, py = cam_px(cam, ZER[0], ZER[1])
        alvo(ov2, px, py, t, cor=AMARELO, r0=18, r1=80, vel=1.1, a_max=int(200 * (1 - prog(t, CUTS[7] - 0.2, 0.3))))
        c = cartao(tp.PECAS["zerao2025"], t, CUTS[6] + 0.15, CUTS[7] + 0.1, 540, 640, 780, rot=2, kb=1.05)
        if c: el.append(c)
        c = cartao(tp.PECAS["revital"], t, CUTS[7] + 0.05, CUTS[8] + 0.1, 540, 640, 800, rot=-2, kb=1.05)
        if c: el.append(c)
        st = carimbo(t, T_INA - 0.05, "INAUGURADO EM 1990", 540, 1120, tam=56)
        if st: el.append(st)
        st = carimbo(t, T_APE - 0.05, "APELIDO: ZERÃO", 540, 1235, cor=(30, 30, 36), tam=56)
        if st: el.append(st)
        a = prog(t, T_LOC - 0.1, 0.3)
        texto_rgba(ov2, (540, 1320), "PORQUE ESTÁ NA LINHA DO EQUADOR", fonte("inter", 31, 800), (235, 235, 235), lc=4, alpha=230 * a, sombra=2)
    # S9 CTA: pergunta + votação
    if t >= CUTS[8] - 0.1:
        a = prog(t, T_APG, 0.3)
        s = 0.8 + 0.2 * ease_out(prog(t, T_APG, 0.35))
        texto_escala(ov2, (540, 300), "EM QUAL HEMISFÉRIO", fonte("anton", 92), BRANCO, 7, int(255 * a), s)
        texto_escala(ov2, (540, 410), "VOCÊ FARIA SEU GOL?", fonte("anton", 92), AMARELO, 7, int(255 * a), s)
        hv = (t - T_H) % 1.1 < 0.55
        botao(ov2, 330, 1180, "NORTE", hv, t); botao(ov2, 750, 1180, "SUL", not hv, t)
        a3 = prog(t, T_GOL - 0.1, 0.3)
        texto_rgba(ov2, (540, 1330), "COMENTA AQUI EMBAIXO", fonte("anton", 54), BRANCO, lc=6, alpha=255 * a3)
        texto_rgba(ov2, (540, 1400), "@ARQUIVO404", fonte("anton", 54), AMARELO, lc=6, alpha=255 * a3)

    fr.alpha_composite(ov2)
    for img, pos in el:
        fr.alpha_composite(img, pos)
    texto_rgba(fr, (150, 120), "@ARQUIVO404", fonte("anton", 40), BRANCO, lc=4, alpha=200, sombra=2)
    if t < CUTS[8] - 0.15:
        tp.legenda(fr, t)
    for tc in CUTS:
        d_ = abs(t - tc)
        if d_ < 0.22:                       # transição: só desfoque rápido, sem flash branco
            fr = fr.filter(ImageFilter.GaussianBlur(14 * (1 - d_ / 0.22)))
    return fr.convert("RGB")

# ------------------------------------------------------------------ som
def eventos_som():
    ev = [("impacto", 0.05, 0.9)]
    for tc in CUTS[:-1]:
        ev.append(("whoosh", max(0.0, tc - 0.15), 0.75))
    for tpin in [CUTS[2] + 0.4, CUTS[3] + 0.1]:
        ev.append(("pin", tpin, 0.8))
    for timp in [T_NOR - 0.1, T_SUL - 0.1, T_OUT - 0.1, T_APE - 0.05, CUTS[8] - 0.05]:
        ev.append(("impacto", timp, 0.6))
    ev.append(("tick", T_GOL - 0.1, 0.4))
    return ev

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--quadros"); ap.add_argument("--video", action="store_true"); ap.add_argument("--faixa"); ap.add_argument("--saida"); ap.add_argument("--jpgs")
    a = ap.parse_args()
    # GATE DO MAPA VIVO: nenhum quadro/video sai sem projetos/zerao/plano_visual.json aprovado.
    # A linha do tempo entregue (auditoria/plano_visual_atual.json) reprova no gate;
    # a proposta em auditoria/plano_visual_proposto.json so deve virar plano_visual.json
    # quando este render realmente desenhar os beats/linguagens dela.
    _mv = str(RAIZ / "recursos" / "mapa-vivo")
    if _mv not in sys.path: sys.path.insert(0, _mv)
    from mapa_vivo import exigir_plano
    exigir_plano(PROJ / "plano_visual.json", sys_exit=True)
    (PROJ / "som").mkdir(exist_ok=True)
    (PROJ / "som" / "eventos.json").write_text(json.dumps(eventos_som()), encoding="utf-8")
    if a.quadros:
        for ts in a.quadros.split(","):
            t = float(ts); t0 = time.time()
            quadro(t).save(OUT / f"q_{t:05.2f}.jpg", quality=90)
            print(f"quadro {t} em {time.time() - t0:.1f}s", flush=True)
    if a.jpgs:
        from pathlib import Path as _P; import os as _o; fd = _P(_o.environ.get("ZERAO_FRAMES", str(OUT / "frames"))); fd.mkdir(parents=True, exist_ok=True)
        fa = [int(x) for x in a.jpgs.split(",")]
        for i in range(*fa):
            fp = fd / f"f_{i:04d}.jpg"
            if fp.exists(): continue
            quadro(i / FPS).convert("RGB").save(fp, quality=95)
        print("jpgs ok", fa)
    if a.video:
        ff = RAIZ / "ferramentas" / "bin" / "ffmpeg.exe"
        out = OUT / (a.saida or "video_mudo.mp4")
        p = subprocess.Popen([str(ff), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                              "-threads", "1", "-x264-params", "threads=1", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
        t0 = time.time()
        fa = [int(x) for x in a.faixa.split(",")] if a.faixa else [0, FRAMES]
        for i in range(*fa):
            p.stdin.write(quadro(i / FPS).tobytes())
            if i % 50 == 0: __import__("gc").collect()
            if i % 150 == 0: print(f"frame {i}/{FRAMES} ({time.time() - t0:.0f}s)", flush=True)
        p.stdin.close(); p.wait()
        print("video pronto:", out)
