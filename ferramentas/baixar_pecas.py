"""Baixa as peças aprovadas para baixados/<id>/ (mostra origem, licença e tamanho em fonte.json).

    venv-colagem/Scripts/python.exe ferramentas/baixar_pecas.py
"""
import io
import json
import sys
import time
import urllib.request
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RAIZ = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "BirTawilEdicaoEducativa/1.0 (projeto de video educacional; uso local)"}
BASE = "https://upload.wikimedia.org/wikipedia/commons/"
ITENS = {
    "sat_bir_tawil": dict(
        url=BASE + "2/2e/Satellite_image_of_Bir_Tawil.jpg", arq="sat_bir_tawil.jpg",
        o="Satellite image of Bir Tawil (Landsat 8/OLI, NASA Worldview, 29/03 e 05/04/2021)",
        pagina="https://commons.wikimedia.org/wiki/File:Satellite_image_of_Bir_Tawil.jpg",
        autor="Landsat 8 / OLI (NASA Worldview)", lic="Public domain (PD-USGov-NASA)",
        credito="cortesia NASA / Landsat 8"),
    "iss_deserto": dict(
        url=BASE + "a/af/ISS-36_Egyptian_dust_plume_and_the_Red_Sea.jpg", arq="iss_deserto.jpg",
        o="ISS-36 Egyptian dust plume and the Red Sea (Expedition 36, NASA)",
        pagina="https://commons.wikimedia.org/wiki/File:ISS-36_Egyptian_dust_plume_and_the_Red_Sea.jpg",
        autor="NASA", lic="Public domain (PD-USGov-NASA)", credito="cortesia NASA"),
    "mapa_eua_1962": dict(
        url=BASE + "b/b6/Egypt-Sudan_border_map.jpg", arq="mapa_eua_1962.jpg",
        o="Egypt-Sudan border map (U.S. Department of State, 1962)",
        pagina="https://commons.wikimedia.org/wiki/File:Egypt-Sudan_border_map.jpg",
        autor="U.S. Department of State", lic="Public domain (PD-USGov-State)",
        credito="cortesia U.S. Department of State"),
    "mapa_halaib": dict(
        url=BASE + "1/12/Map_of_Halaib_Triangle-en.png", arq="mapa_halaib.png",
        o="Map of Halaib Triangle (inglês)",
        pagina="https://commons.wikimedia.org/wiki/File:Map_of_Halaib_Triangle-en.png",
        autor="NordNordWest, Sting e User:Пакк (derivado)", lic="CC BY-SA 3.0",
        credito="NordNordWest / Sting / Пакк, CC BY-SA 3.0"),
    "mapa_250k": dict(
        url=BASE + "thumb/3/3d/Bir_Tawil_250_txu-oclc-6594739-nf36-11.jpg/1280px-Bir_Tawil_250_txu-oclc-6594739-nf36-11.jpg",
        arq="mapa_250k.jpg",
        o="Bir Tawil 250 (NF 36-11), mapa topográfico 1:250.000",
        pagina="https://commons.wikimedia.org/wiki/File:Bir_Tawil_250_txu-oclc-6594739-nf36-11.jpg",
        autor="Army Map Service, Corps of Engineers, U.S. Army", lic="Public domain (EUA)",
        credito="cortesia Army Map Service / University of Texas"),
    "gebel_elba": dict(
        url=BASE + "thumb/6/6a/Gabal_Elba_Protectorate_Area_1.jpg/1280px-Gabal_Elba_Protectorate_Area_1.jpg",
        arq="gebel_elba.jpg",
        o="Gabal Elba Protectorate Area, dentro do triângulo de Hala'ib",
        pagina="https://commons.wikimedia.org/wiki/File:Gabal_Elba_Protectorate_Area_1.jpg",
        autor="Reham Abobakr", lic="CC BY-SA 4.0", credito="Reham Abobakr, CC BY-SA 4.0"),
    "bandeira_sudao_norte": dict(
        url=BASE + "thumb/d/d5/Flag_of_the_Kingdom_of_North_Sudan.svg/1280px-Flag_of_the_Kingdom_of_North_Sudan.svg.png",
        arq="bandeira_sudao_norte.png",
        o="Bandeira do Reino do Norte do Sudão (desenho vetorial, baseado em kingdomsudan.org)",
        pagina="https://commons.wikimedia.org/wiki/File:Flag_of_the_Kingdom_of_North_Sudan.svg",
        autor="Samhanin", lic="CC BY-SA 4.0", credito="Samhanin, CC BY-SA 4.0"),
    "tiara_met": dict(
        url=BASE + "3/3e/Tiara_MET_C.I.58.4.13_B.jpg", arq="tiara_met.jpg",
        o="Tiara de acetato (1870–89), Costume Institute, The Metropolitan Museum of Art (C.I.58.4.13)",
        pagina="https://commons.wikimedia.org/wiki/File:Tiara_MET_C.I.58.4.13_B.jpg",
        autor="The Metropolitan Museum of Art", lic="CC0",
        credito="cortesia The Metropolitan Museum of Art"),
    "teodolito": dict(
        url=BASE + "5/55/3foottheodoliteramsden.jpg", arq="teodolito.jpg",
        o="Teodolito Ramsden de 3 pés (1791), usado na triangulação da Grã-Bretanha",
        pagina="https://commons.wikimedia.org/wiki/File:3foottheodoliteramsden.jpg",
        autor="Foto: User:geni", lic="CC BY-SA 4.0", credito="User:geni, CC BY-SA 4.0"),
    "regua_dobravel": dict(
        url=BASE + "thumb/d/d0/Folding_rule_%28AM_1994.25-1%29.jpg/1280px-Folding_rule_%28AM_1994.25-1%29.jpg",
        arq="regua_dobravel.jpg",
        o="Régua dobrável de bambu, 2 pés (AM 1994.25-1)",
        pagina="https://commons.wikimedia.org/wiki/File:Folding_rule_(AM_1994.25-1).jpg",
        autor="Auckland War Memorial Museum", lic="CC BY 4.0",
        credito="Auckland War Memorial Museum, CC BY 4.0"),
}


def main():
    for nome, it in ITENS.items():
        d = RAIZ / "baixados" / nome
        d.mkdir(parents=True, exist_ok=True)
        dest = d / it["arq"]
        if dest.exists():
            print("ja existe:", dest.name, dest.stat().st_size)
            continue
        for tent in range(3):
            try:
                req = urllib.request.Request(it["url"], headers=UA)
                data = urllib.request.urlopen(req, timeout=90).read()
                im = Image.open(io.BytesIO(data))
                im.load()
                dest.write_bytes(data)
                (d / "fonte.json").write_text(
                    json.dumps({**it, "tamanho_bytes": len(data), "dimensoes": list(im.size)}, ensure_ascii=False, indent=1),
                    encoding="utf-8")
                print(f"OK {nome}: {dest.name} {len(data)} bytes {im.size}")
                break
            except Exception as e:  # noqa: BLE001
                print(f"  tentativa {tent + 1} falhou {nome}: {e}")
                time.sleep(4 + tent * 5)
        else:
            print("FALHOU:", nome)
        time.sleep(2)


if __name__ == "__main__":
    main()
