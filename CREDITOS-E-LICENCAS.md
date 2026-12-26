# Créditos e licenças

Este arquivo diz **quem é dono do quê** neste repositório, o que é obrigatório creditar e o que
precisa ser conferido antes de publicar um vídeo ou o próprio repositório. Em caso de dúvida,
prevaleça a licença original de cada obra (links abaixo).

---

## 1. Conteúdo próprio do canal (docs, código e kit)

- **Textos, análises, método, modelo de projeto, scripts e kit de mapas** criados para este
  projeto (`docs/`, `scripts/`, `recursos/kit-mapa/`, `projetos/_modelo/`, `ferramentas/`):
  produzidos para o canal **Arquivo 404**. O dono do canal é quem decide a licença; **ainda não há
  arquivo `LICENSE`** na raiz. Se quiser abrir o código, adicione uma licença explícita (MIT,
  Apache-2.0 etc.) — até lá, não presuma que terceiros podem reutilizar.
- **Rascunhos** (`narracoes/`, `baixados/`, `CANAL.md`): idem. Veja abaixo as licenças das peças
  de terceiros usadas no rascunho.

---

## 2. Imagens de satélite e dados geográficos

| Fonte | Uso no projeto | Licença / obrigação |
|---|---|---|
| **Sentinel-2 cloudless 2020** (`https://s2maps.eu`, tiles `tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2020_3857/...`) | fundo padrão do kit de mapas | **CC BY 4.0** — o crédito é obrigatório. Texto recomendado (também em `mapa_kit.FONTES_TILES["eox"]["credito"]`): *"Imagens de satélite: Sentinel-2 cloudless 2020 (https://s2maps.eu), EOX IT Services GmbH, com dados Copernicus Sentinel modificados (CC BY 4.0)."* Inclua a licença linkando https://creativecommons.org/licenses/by/4.0/ e, se possível, indique que alterações foram feitas (recortes, sobreposição de contornos, ajustes de cor). |
| **Esri World Imagery** (`server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/...`) | alternativa de satélite de alta resolução (`fonte="esri"`) | Uso sujeito aos termos da Esri; para uso comercial, conferir os termos vigentes e exigências de atribuição. Não é a fonte padrão do kit. |
| **Natural Earth** (`ne_50m_admin_0_countries.geojson`, via `nvkelso/natural-earth-vector`) | contornos de países (`recursos/kit-mapa/dados/paises_50m.geojson`) | Domínio público. Crédito de cortesia: "Contornos: Natural Earth." |
| **IBGE — API de Malhas v3** (`/api/v3/malhas/paises/BR?...intrarregiao=UF`) | 27 UFs do Brasil (`recursos/kit-mapa/dados/brasil_ufs.geojson`, enriquecido com `uf`/`nome`) | Dados abertos do IBGE; citar "Malhas estaduais: IBGE" e o ano de acesso (ver `recursos/kit-mapa/dados/fontes.json`). |
| **IBGE (áreas, população, PIB, Censo 2022/estimativas)** e **Banco Mundial/ONU** | números dos vídeos | Citar fonte, ano e URL na descrição e no `DADOS.json` do projeto. Dados abertos/citacão. |
| Outros GeoJSON (Natural Earth 10m/admin-1, rios, relevo…) | se baixados para um projeto | Registre URL, licença e crédito no `CREDITOS.md` do projeto. |

> O padrão do canal (herdado da referência Outro Mapa) é publicar a **lista de dados e créditos
> na descrição** de cada vídeo.

---

## 3. Fontes tipográficas (`recursos/fontes/`, SIL Open Font License 1.1)

| Família | Arquivos | Licença |
|---|---|---|
| Anton | `Anton-Regular.ttf` | `Anton-OFL.txt` |
| Bebas Neue | `BebasNeue-Regular.ttf` | `BebasNeue-OFL.txt` |
| Oswald | `Oswald-variable.ttf` | `Oswald-OFL.txt` |
| Montserrat | `Montserrat-variable.ttf`, `Montserrat-Italic-variable.ttf` | `Montserrat-OFL.txt` |
| Inter | `Inter-variable.ttf` | `Inter-OFL.txt` |

As licenças OFL completas estão na mesma pasta. As fontes podem ser usadas (inclusive
comercialmente) e redistribuídas com a licença, mas não vendidas por si.

---

## 4. Referências de vídeo (estudo/análise)

Estes vídeos foram baixados apenas para **estudo, análise técnica e medição de estilo**. Os
direitos autorais são dos respectivos canais; não há autorização explícita de redistribuição. Se
o repositório for público, avalie removê-los do versionamento (ou mantê-lo privado).

### Conjunto A — geografia (`referencias/youtube/outro-mapa/`)

| Ref | Canal | Título | Link |
|---|---|---|---|
| 1 | Outro Mapa (@OutroMapa) | "Até onde o Brasil iria se fosse fininho como o Chile?" | https://www.youtube.com/shorts/9w-Stz0gyyI |
| 2 | O Mundo Contou (@omundocontou) | "Qual foi o NOME DE BEBÊ mais registrado em CADA ESTADO do Brasil em 2025?" | https://www.youtube.com/shorts/2EcywthNRsE |
| 3 | Zrekun (@zrekun) | "Por Que o Chile Virou um Meme?" | https://www.youtube.com/shorts/I1Ut4DOyVmk |
| 4 | PapakixzCountryballs | "Chile Tenta Dominar o Brasil e é Dominado! (Pt.02)" | https://www.youtube.com/shorts/VRgWXeYjcT4 |

Inclui mp4, `info.json`, legendas VTT baixadas do YouTube, transcrições derivadas, quadros
extraídos e folhas de contato. Uso interno de referência.

### Conjunto B — régua de qualidade (`referencias/01..04*.mp4`, `time/`)

| Ref | Canal / título | ID do YouTube |
|---|---|---|
| 01 | Burros — Professor Bigodão | `KmMU4bCcQWE` |
| 02 | O País Que Não Existe (Transnístria) — Código Fronteira | `fUVtLrY6ueI` |
| 03 | E se o Brasil saísse navegando — Por Trás da Coisa | `KTKCcaVKNYI` |
| 04 | Countries that Expanded Over Time — Austro-Canadian Editz | `GgHueF3d8C0` |

`referencias/legendas/` traz apenas VTTs do vídeo `KTKCcaVKNYI`; `time/ref_scripts/` e
`time/ref_quadros/` são medições nossas. `referencias/_intermediarios/` contém downloads brutos
duplicados (ignorado pelo git).

---

## 5. Peças do rascunho Bir Tawil (`baixados/`)

Baixadas por `ferramentas/baixar_pecas.py` do Wikimedia Commons. Cada pasta tem `fonte.json` com
autor, licença, crédito, página, tamanho e dimensões. **Obrigações:**

| id | Obra | Autor / origem | Licença | Crédito (e obrigação) |
|---|---|---|---|---|
| `sat_bir_tawil` | Satellite image of Bir Tawil (Landsat 8/OLI, NASA Worldview, 2021) | NASA / Landsat 8 | Domínio público (PD-USGov-NASA) | "Cortesia NASA / Landsat 8" |
| `iss_deserto` | ISS-36 Egyptian dust plume and the Red Sea | NASA | Domínio público (PD-USGov-NASA) | "Cortesia NASA" |
| `mapa_eua_1962` | Egypt–Sudan border map (U.S. Dept. of State, 1962) | U.S. Department of State | Domínio público (PD-USGov-State) | "Cortesia U.S. Department of State" |
| `mapa_halaib` | Map of Halaib Triangle (em inglês) | NordNordWest, Sting e User:Пакк (derivado) | **CC BY-SA 3.0** | crédito aos autores + link da licença + indicar alterações; obra derivada mantém CC BY-SA 3.0 |
| `mapa_250k` | Bir Tawil 250 (NF 36-11), topográfico 1:250.000 | Army Map Service, Corps of Engineers, U.S. Army | Domínio público (EUA) | "Cortesia Army Map Service / University of Texas" |
| `gebel_elba` | Gabal Elba Protectorate Area | Reham Abobakr | **CC BY-SA 4.0** | crédito + link da licença + indicar alterações; derivado em CC BY-SA 4.0 |
| `bandeira_sudao_norte` | Bandeira do Reino do Norte do Sudão (baseada em kingdomsudan.org) | Samhanin | **CC BY-SA 4.0** | crédito + link da licença + indicar alterações; derivado em CC BY-SA 4.0 |
| `tiara_met` | Tiara de acetato (1870–89), Costume Institute, The Met (C.I.58.4.13) | The Metropolitan Museum of Art | **CC0** | sem obrigação; crédito de cortesia "Cortesia The Metropolitan Museum of Art" |
| `teodolito` | Teodolito Ramsden de 3 pés (1791) | Foto: User:geni | **CC BY-SA 4.0** | crédito + link da licença + indicar alterações; derivado em CC BY-SA 4.0 |
| `regua_dobravel` | Régua dobrável de bambu, 2 pés (AM 1994.25-1) | Auckland War Memorial Museum | **CC BY 4.0** | crédito + link da licença + indicar alterações |

Páginas de origem em `baixados/<id>/fonte.json` (campo `pagina`). Se o vídeo usar as peças
CC BY-SA, o próprio vídeo/derivados podem atrair a obrigação de compartilhar sob a mesma licença
(CC BY-SA) — avalie com o usuário; uma alternativa é substituir por peças em domínio público/CC0
ou gerar arte própria.

---

## 6. Plugin Edit Labs AI (`.opencode/edit-labs-ai/`)

- **Origem:** projeto de terceiros **Edit Labs AI** (`paullabs/edit-labs-ai`), versão 2.2.0 do
  manifesto `.claude-plugin/plugin.json`, instalado como plugin do Claude Code e **copiado para
  este repositório** para uso com OpenCode + Windows. Esta cópia foi **modificada** (caminhos
  relativos, 11 subagentes portados em `.opencode/agents/`, atalhos `.cmd` via Git Bash, ajuste em
  `skills/corte-viral/verificar.py`).
- **Licença:** não foi encontrado arquivo de licença do projeto na cópia vendorizada (só licenças
  de assets específicos, como `skills/corte-viral/models/LICENSE-YuNet.txt` e
  `skills/motion-vox/fontes/LICENSE-PermanentMarker.txt`). O README do plugin informa que os
  assets internos são OFL/Apache, papel/pranchas em domínio público e modelos 3D CC0/CC BY/CC BY-SA
  (com `CREDITOS.md`/`LEIA.md` por pasta). **Antes de tornar o repositório público, confirme a
  licença do plugin com o autor/upstream.** Isso não afeta o uso local para produzir vídeos.
- **Skills e subagentes:** `REGRAS.md`, `skills/*/SKILL.md`, `referencias/` (banco de texto do
  plugin) e os 11 agentes em `.opencode/agents/` são cópias/adaptações do plugin para este
  projeto; os IDs `edit-labs-ai:*` seguem os nomes originais.

---

## 7. Ferramentas e bibliotecas de software (não redistribuídas)

Não estão no repositório; são instaladas nas máquinas via `winget`/`pip`. Consulte as licenças de
cada projeto ao redistribuir ou usar comercialmente: Python, Git, ffmpeg (build Gyan.FFmpeg),
yt-dlp, Deno, edge-tts, numpy, Pillow, OpenCV, shapely, geopandas, pyproj, mercantile, matplotlib,
requests, rembg (com `u2net`), faster-whisper, OpenCode/Claude Code.

- **edge-tts:** usa o serviço de TTS da Microsoft por um cliente não oficial; o áudio gerado
  (`narracoes/*.mp3`) e o uso comercial das vozes sintéticas merecem verificação com os termos
  da Microsoft. Para um canal monetizado, prefira voz própria ou TTS com licença comercial
  explícita; registre a decisão no `CREDITOS.md` do projeto.
- **Música e efeitos:** ainda não há trilha escolhida. Use apenas banco livre/próprio e registre
  título, autor, URL e licença em `CREDITOS.md` e na descrição. Nunca use música de artista sem
  licença.

---

## 8. Checklist antes de publicar um vídeo

- [ ] Crédito EOX completo (se usou satélite Sentinel-2 cloudless) e link da licença CC BY 4.0.
- [ ] Natural Earth/IBGE creditados; todo número com fonte, ano e URL na descrição.
- [ ] Cada imagem/foto/peça de terceiros no `CREDITOS.md` com autor, licença e URL; obrigações de
      CC BY / CC BY-SA cumpridas (crédito, link da licença, indicação de alterações, mesma licença
      para derivados quando for o caso).
- [ ] Voz/trilha/efeitos com licença adequada (ver §§6–7).
- [ ] Nenhum vídeo/quadro de referência de terceiros foi usado dentro do vídeo (só estudo).
- [ ] Antes de tornar o **repositório** público: decidir sobre a mídia das referências (§4) e
      confirmar a licença do plugin (§6).
