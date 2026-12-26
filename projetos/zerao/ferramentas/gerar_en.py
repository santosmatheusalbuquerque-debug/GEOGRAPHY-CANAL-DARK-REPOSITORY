"""Gera render_en.py (render em inglês) e audio_en.py a partir dos originais em PT."""
from pathlib import Path
F = Path(__file__).resolve().parent
s = (F / "render.py").read_text(encoding="utf-8")
subs = [
    ('(PROJ / "narracoes" / "palavras.json")', '(PROJ / "narracoes_en" / "palavras.json")'),
    ('T_NOR = tw("Norte"); T_SUL = tw("Sul"); T_MET = tw("metade"); T_OUT = tw("outra"); T_INA = tw("inaugurado")\n'
     'T_APE = tw("apelido"); T_LOC = tw("localização"); T_APG = tw("Agora"); T_H = [w["t0"] for w in PAL if w["w"].strip(",.!?:;") == "Hemisfério"][-1]\n'
     'T_GOL = tw("gol")\n'
     'CUTS = [4.1, 6.2, 8.7, 10.9, 12.6, 16.4, 21.9, 25.0, T_APG - 0.05]',
     'T_NOR = tw("Northern"); T_SUL = tw("Southern"); T_MET = tw("half"); T_OUT = tw("other"); T_INA = tw("opened")\n'
     'T_APE = tw("nickname"); T_LOC = tw("location"); T_APG = tw("Now"); T_H = [w["t0"] for w in PAL if w["w"].strip(",.!?:;") == "Hemisphere"][-1]\n'
     'T_GOL = tw("goal")\n'
     'CUTS = [4.0, 6.1, 8.2, 10.95, 12.45, 15.95, 21.3, 23.7, T_APG - 0.05]'),
    ('"HEMISFÉRIO NORTE", fonte("anton", 40)', '"NORTHERN HEMISPHERE", fonte("anton", 40)'),
    ('"HEMISFÉRIO SUL", fonte("anton", 40)', '"SOUTHERN HEMISPHERE", fonte("anton", 40)'),
    ('"LINHA DO EQUADOR", fonte("inter", 26, 800)', '"EQUATOR LINE", fonte("inter", 26, 800)'),
    ('"JOGAR FUTEBOL EM DOIS"', '"PLAY FOOTBALL IN TWO"'),
    ('"HEMISFÉRIOS AO MESMO"', '"HEMISPHERES AT ONCE?"'),
    ('(540, 520), "TEMPO?"', '(540, 520), "TIME?"'),
    ('"PARECE IMPOSSÍVEL?"', '"SEEMS IMPOSSIBLE?"'),
    ('"ACONTECE NO BRASIL"', '"IT HAPPENS IN BRAZIL"'),
    ('"AMAPÁ · NORTE DO BRASIL"', '"AMAPÁ · NORTHERN BRAZIL"'),
    ('px, py, "ESTÁDIO ZERÃO")', 'px, py, "ZERÃO STADIUM")'),
    ('"ESTÁDIO ZERÃO", fonte("anton", 64)', '"ZERÃO STADIUM", fonte("anton", 64)'),
    ('"IMAGEM DE SATÉLITE"', '"SATELLITE IMAGE"'),
    ('"LINHA DO EQUADOR", fonte("inter", 34, 800)', '"EQUATOR LINE", fonte("inter", 34, 800)'),
    ('"HEMISFÉRIO NORTE", fonte("anton", 96)', '"NORTHERN HEMISPHERE", fonte("anton", 70)'),
    ('"HEMISFÉRIO SUL", fonte("anton", 96)', '"SOUTHERN HEMISPHERE", fonte("anton", 70)'),
    ('(T_MET - 0.1, "METADE NORTE"', '(T_MET - 0.1, "NORTHERN HALF"'),
    ('(T_OUT - 0.1, "METADE SUL"', '(T_OUT - 0.1, "SOUTHERN HALF"'),
    ('if "NORTE" in txt', 'if "NORTHERN" in txt'),
    ('"INAUGURADO EM 1990"', '"OPENED IN 1990"'),
    ('"APELIDO: ZERÃO"', '"NICKNAME: ZERÃO"'),
    ('"PORQUE ESTÁ NA LINHA DO EQUADOR"', '"BECAUSE IT\'S ON THE EQUATOR"'),
    ('"EM QUAL HEMISFÉRIO"', '"WHICH HEMISPHERE"'),
    ('"VOCÊ FARIA SEU GOL?"', '"WOULD YOU SCORE IN?"'),
    ('"NORTE", hv, t); botao(ov2, 750, 1180, "SUL"', '"NORTH", hv, t); botao(ov2, 750, 1180, "SOUTH"'),
    ('"COMENTA AQUI EMBAIXO"', '"COMMENT BELOW"'),
]
faltam = [a for a, b in subs if a not in s]
assert not faltam, faltam
for a, b in subs:
    s = s.replace(a, b)
(F / "render_en.py").write_text(s, encoding="utf-8")
a = (F / "audio.py").read_text(encoding="utf-8").replace('"narracoes"', '"narracoes_en"')
(F / "audio_en.py").write_text(a, encoding="utf-8")
print("ok")
