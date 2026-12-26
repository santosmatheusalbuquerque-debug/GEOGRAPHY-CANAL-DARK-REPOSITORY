# Kit de mapas (`recursos/kit-mapa`)

> Para o gate de anti-repetição (mapa/base ≤ 5 s, troca real de look, ganchos múltiplos), efeitos de
> variação (molduras, paletas, contorno animado, slider, painel deslizante, transição por máscara) e
> auditor de vídeo, veja `recursos/mapa-vivo/LEIA.md`. O kit desenha o mapa; o Mapa Vivo impõe as
> regras e o gate obrigatório do `plano_visual.json`.

Motor de render de quadros 1080×1920 no estilo das referências (satélite escuro + contornos
grossos + texto com contorno + legenda queimada). Foi feito para ser usado por qualquer agente:
um quadro = uma chamada de função; o vídeo é a sequência de quadros.

## Arquivos

| Arquivo | O que é |
|---|---|
| `mapa_kit.py` | Biblioteca + CLI (`demo`): câmera Web Mercator, fundo de satélite por tiles (EOX/Esri, com cache), desenho de GeoJSON, texto com contorno, legenda e salvamento. |
| `baixar_dados.py` | Baixa `dados/paises_50m.geojson` (Natural Earth) e `dados/brasil_ufs.geojson` (IBGE, 27 UFs com `uf`/`nome`). |
| `dados/` | Dados-base em cache (vão no repositório: ~3,3 MB). `dados/tiles_cache/` é cache de tiles (não vai no git). |
| `exemplos/demo_sulamerica.png` | Saída do `demo`: prova visual do estilo (Brasil verde/amarelo, Chile vermelho, título Anton, legenda Inter). |
| `requirements.txt` | Dependências do `venv-mapa` (Python 3.12). |

## Setup (uma vez)

Na raiz do projeto, no PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\instalar_kit_mapa.ps1
```

O script cria `%USERPROFILE%\.local\share\edit-labs-ai\venv-mapa`, instala as dependências,
baixa as fontes OFL que faltarem em `recursos/fontes/` e roda `baixar_dados.py`.

Para rodar algo na mão:

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py recursos\kit-mapa\mapa_kit.py demo
& $py recursos\kit-mapa\baixar_dados.py --forcar
```

## Como usar em um projeto

Copie o exemplo de `projetos/_modelo/` e escreva um `render.py` que importa o kit. Esqueleto:

```python
import sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]          # raiz do projeto (meu canal)
sys.path.insert(0, str(RAIZ / "recursos" / "kit-mapa"))
from mapa_kit import (Camera, carregar_geojson, pintar_satelite, desenhar_geometrias,
                      texto, legenda, salvar, procurar_feature, DADOS_DIR,
                      COR_BRASIL, COR_BRASIL_CONTORNO, COR_BRANCO, COR_AMARELO)

paises = carregar_geojson(DADOS_DIR / "paises_50m.geojson")
ufs = carregar_geojson(DADOS_DIR / "brasil_ufs.geojson")

cam = Camera.enquadrar(-84.0, -57.0, -32.0, 12.0, W=1080, H=1920,
                       margens=(230, 470, 40, 40), ss=2)
im = pintar_satelite(cam, fonte="eox", progresso=True).convert("RGBA")
brasil = procurar_feature(paises, ADMIN="Brazil")
desenhar_geometrias(im, cam, [{"geometry": brasil["geometry"], "fill": COR_BRASIL,
                               "outline": COR_BRASIL_CONTORNO, "width": 13}])
texto(im, (540, 140), "TÍTULO AQUI", tamanho=96, cor=COR_BRANCO)
legenda(im, "Legenda da narração.", y=1500)
salvar(im, "projetos/meu-video/quadros/q0000.png")
```

## API resumida (`mapa_kit.py`)

- **`Camera.enquadrar(lon_min, lat_min, lon_max, lat_max, W=1080, H=1920, margens=(topo, base, esq, dir), ss=2)`** —
  enquadra uma bbox (graus) no retângulo útil; `margens` em px finais (use topo ≥ 230 e
  base ≥ 420 para não colidir com a UI do Shorts).
  - `cam.para_px(lon, lat)` → (x, y) final; `cam.para_px_ss(lon, lat)` → (x, y) supersampleado.
  - Para dar zoom/pan em animação, construa novas câmeras mudando `cx`, `cy` e `mpp`
    (interpole entre duas câmeras em coordenadas Mercator; `mpp` interpola em escala
    logarítmica para zoom suave).
- **`pintar_satelite(cam, fonte="eox"|"esri", fundo=COR_OCEANO, progresso=False)`** → `PIL.Image` RGB
  em `W*ss × H*ss`. Tiles ficam em `dados/tiles_cache/` (1ª vez baixa; depois ~5–10 s).
  - EOX `s2cloudless-2020_3857` (CC BY 4.0, crédito obrigatório) — visual das referências.
  - Esri World Imagery (mais perto/resolução; conferir termos para uso comercial).
- **`carregar_geojson(caminho)`** → lista de `{"geometry": shapely, "props": dict}`.
  Para UFs do IBGE, `props` ganha `uf` (ex.: `"SP"`) e `nome` (ex.: `"São Paulo"`).
- **`procurar_feature(feats, **campos)`** — acha a feature por propriedade (ex.: `ADMIN="Brazil"`,
  `uf="SP"`).
- **`desenhar_geometrias(im, cam, [{"geometry": g, "fill": (r,g,b,a)|None,
  "outline": (r,g,b,a)|None, "width": px_finais}])`** — desenha preenchimento + contorno grosso
  (alfa permitido). Várias geometrias na mesma chamada = uma única camada (mais rápido).
- **`texto(im, (x, y), "TXT", fonte_nome="anton", tamanho=80, peso=700, cor=..., contorno=...,
  largura_contorno=8, ancora="mm", sombra=5)`** — texto com contorno e sombra;
  `fonte_nome` ∈ `anton`, `bebas`, `oswald`, `montserrat`, `montserrat-italico`, `inter`;
  `peso` só vale para as variáveis (Oswald 200–700; Montserrat/Inter 100–900).
- **`legenda(im, "linha 1\nlinha 2", y=1500, tamanho=62)`** — legenda centralizada, branca com
  contorno preto, 2 linhas; `y` = centro da 1ª linha em px finais.
- **`salvar(im, caminho, W=1080, H=1920)`** — reduz para 1080×1920 (LANCZOS) e salva.
- Cores padrão: `COR_OCEANO (14,35,69)`, `COR_BRASIL`, `COR_BRASIL_CONTORNO (255,212,0)`,
  `COR_CHILE`, `COR_CHILE_CONTORNO (255,107,87)`, `COR_BRANCO`, `COR_AMARELO`, `COR_PRETO`.

## Coisas para saber

- **Sempre salve quadros com PIL, nunca `cv2.imwrite`**: neste projeto o caminho tem acento
  ("Padrão") e o `cv2.imwrite` falha em silêncio no Windows. `mapa_kit.salvar` usa PIL.
- **Supersampling `ss=2`**: renderiza em 2160×3840 e reduz para 1080×1920. Bordas e texto ficam
  limpos; o custo (~5–9 s por quadro com cache) é aceitável para quadros-chave. Para animação
  longa, prefira `ss=1` nos quadros intermediários ou renderize só as camadas que mudam.
- **Tiles**: a 1ª execução do demo baixou 322 tiles (~100 s, 1,1 MB). Use `fontes="eox"` para o
  visual das referências. O cache não deve ir para o git.
- **Projeção**: Web Mercator distorce áreas perto dos polos; para Brasil/América do Sul o erro
  visual é irrelevante. Para números de área, use sempre km² oficiais, nunca o pixel.
- **Créditos**: EOX Sentinel-2 cloudless = CC BY 4.0 (texto em `FONTES_TILES["eox"]["credito"]`);
  Natural Earth = domínio público; IBGE = dados abertos. Coloque a linha de crédito na descrição
  do vídeo e, se quiser, uma linha pequena no rodapé do quadro.
- **Fontes**: `recursos/fontes/` (Anton, Bebas Neue, Oswald, Montserrat, Inter — SIL OFL; licenças
  no mesmo diretório).
- **Dados de Brasil**: para mapas por estado use `dados/brasil_ufs.geojson` (IBGE, oficial);
  para o mundo use `dados/paises_50m.geojson` (Natural Earth).
