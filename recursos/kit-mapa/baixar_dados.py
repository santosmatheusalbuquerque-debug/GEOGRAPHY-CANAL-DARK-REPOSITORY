# -*- coding: utf-8 -*-
"""Baixa os dados-base do kit de mapas para recursos/kit-mapa/dados/.

    <venv-mapa>/python recursos/kit-mapa/baixar_dados.py [--forcar]

Arquivos gerados:
  dados/paises_50m.geojson   países do mundo (Natural Earth 1:50m, domínio público)
  dados/brasil_ufs.geojson   27 UFs do Brasil (API de Malhas do IBGE, dados abertos)
  dados/fontes.json          origem, data de acesso e licença de cada arquivo
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

import requests

RAIZ_KIT = Path(__file__).resolve().parent
DADOS_DIR = RAIZ_KIT / "dados"
UA = {"User-Agent": "KitMapaEditLabs/1.0 (projeto educacional; uso local)"}

URL_PAISES = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/"
              "geojson/ne_50m_admin_0_countries.geojson")
URL_UF_IBGE = ("https://servicodados.ibge.gov.br/api/v3/malhas/paises/BR"
               "?formato=application/vnd.geo+json&qualidade=intermediaria&intrarregiao=UF")

UF_POR_CODIGO = {
    "11": ("RO", "Rondônia"), "12": ("AC", "Acre"), "13": ("AM", "Amazonas"),
    "14": ("RR", "Roraima"), "15": ("PA", "Pará"), "16": ("AP", "Amapá"),
    "17": ("TO", "Tocantins"), "21": ("MA", "Maranhão"), "22": ("PI", "Piauí"),
    "23": ("CE", "Ceará"), "24": ("RN", "Rio Grande do Norte"), "25": ("PB", "Paraíba"),
    "26": ("PE", "Pernambuco"), "27": ("AL", "Alagoas"), "28": ("SE", "Sergipe"),
    "29": ("BA", "Bahia"), "31": ("MG", "Minas Gerais"), "32": ("ES", "Espírito Santo"),
    "33": ("RJ", "Rio de Janeiro"), "35": ("SP", "São Paulo"), "41": ("PR", "Paraná"),
    "42": ("SC", "Santa Catarina"), "43": ("RS", "Rio Grande do Sul"), "50": ("MS", "Mato Grosso do Sul"),
    "51": ("MT", "Mato Grosso"), "52": ("GO", "Goiás"), "53": ("DF", "Distrito Federal"),
}


def _baixar(url: str, destino: Path, timeout: int = 120) -> bytes:
    r = requests.get(url, headers=UA, timeout=timeout)
    r.raise_for_status()
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(r.content)
    return r.content


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Baixa os dados-base do kit de mapas")
    ap.add_argument("--forcar", action="store_true", help="baixa de novo mesmo se o arquivo existir")
    args = ap.parse_args(argv)
    DADOS_DIR.mkdir(parents=True, exist_ok=True)
    fontes = {}
    arq_fontes = DADOS_DIR / "fontes.json"
    if arq_fontes.exists():
        try:
            fontes = json.loads(arq_fontes.read_text(encoding="utf-8"))
        except Exception:
            fontes = {}
    hoje = date.today().isoformat()

    # 1) países (Natural Earth 50m)
    destino = DADOS_DIR / "paises_50m.geojson"
    if args.forcar or not destino.exists() or destino.stat().st_size < 100_000:
        print("baixando países (Natural Earth 50m)...")
        conteudo = _baixar(URL_PAISES, destino)
        fontes["paises_50m.geojson"] = {
            "url": URL_PAISES, "acessado": hoje, "licenca": "Domínio público (Natural Earth)",
            "fonte": "Natural Earth 1:50m Admin 0 Countries (nvkelso/natural-earth-vector)",
        }
    dados = json.loads(destino.read_text(encoding="utf-8"))
    print(f"paises_50m.geojson: {len(dados.get('features', []))} países ({destino.stat().st_size/1e6:.1f} MB)")

    # 2) UFs do Brasil (IBGE)
    destino_uf = DADOS_DIR / "brasil_ufs.geojson"
    if args.forcar or not destino_uf.exists() or destino_uf.stat().st_size < 50_000:
        print("baixando UFs do Brasil (IBGE)...")
        _baixar(URL_UF_IBGE, destino_uf)
        dados_uf = json.loads(destino_uf.read_text(encoding="utf-8"))
        for f in dados_uf.get("features", []):
            props = f.setdefault("properties", {})
            cod = str(props.get("codarea", ""))
            if cod in UF_POR_CODIGO:
                props["uf"], props["nome"] = UF_POR_CODIGO[cod]
        destino_uf.write_text(json.dumps(dados_uf, ensure_ascii=False), encoding="utf-8")
        fontes["brasil_ufs.geojson"] = {
            "url": URL_UF_IBGE, "acessado": hoje, "licenca": "Dados abertos (IBGE)",
            "fonte": "IBGE — API de Malhas v3, qualidade intermediária, intrarregião UF",
        }
    dados_uf = json.loads(destino_uf.read_text(encoding="utf-8"))
    print(f"brasil_ufs.geojson: {len(dados_uf.get('features', []))} UFs ({destino_uf.stat().st_size/1e3:.0f} KB)")

    arq_fontes.write_text(json.dumps(fontes, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"fontes.json atualizado em {arq_fontes}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
