# Arquivo 404 — entretenimento factual com mapas

Repositório do canal **Arquivo 404**: Shorts verticais (1080×1920) de entretenimento factual — desafios, investigações, comparações, histórias, transformações e descobertas respondidas visualmente. O mapa é uma linguagem narrativa, não um fundo obrigatório. Listas progressivas de cinco itens são o formato prioritário dos próximos lotes, com microganchos por item. Brasil é âncora de identificação, não limite editorial. O Mapa Vivo bloqueia mapas repetidos/longos e exige maior densidade de ganchos. Consulte `CANAL.md` e `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`.

> **Estado:** há um Short publicado (Farroupilha v1, 26/12/2026). A produção está **pausada a pedido do usuário** (`CANAL.md`). O render2 local é uma revisão de desenvolvimento, não a versão publicada. Bir Tawil continua como rascunho antigo.

![Demo do kit de mapas — América do Sul em satélite escuro com Brasil e Chile destacados](recursos/kit-mapa/exemplos/demo_sulamerica.png)

*Saída real do kit (`recursos/kit-mapa/mapa_kit.py demo`): 1080×1920, satélite Sentinel-2
cloudless (EOX), contornos de Natural Earth, título Anton e legenda Inter.*

---

## Comece por aqui

| Você é… | Leia nesta ordem |
|---|---|
| **Agente de IA** que vai continuar o projeto | [`AGENTS.md`](AGENTS.md) → [`CANAL.md`](CANAL.md) → [`docs/00-CONTEXTO.md`](docs/00-CONTEXTO.md) → [`docs/02-METODO-VIDEO-MAPA.md`](docs/02-METODO-VIDEO-MAPA.md) |
| **Pessoa** que quer entender o canal e o estilo | [`CANAL.md`](CANAL.md) → [`docs/00-CONTEXTO.md`](docs/00-CONTEXTO.md) → [`docs/01-REFERENCIAS-E-ESTILO.md`](docs/01-REFERENCIAS-E-ESTILO.md) |
| Quem vai **instalar/rodar** | [`docs/03-AMBIENTE-E-SETUP.md`](docs/03-AMBIENTE-E-SETUP.md) → [`recursos/kit-mapa/LEIA.md`](recursos/kit-mapa/LEIA.md) |
| Quem quer **ideias de pauta** | [`docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md`](docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md) (radar, pontuação e testes); banco antigo é referência |

### Início rápido (PowerShell, na raiz do projeto)

```powershell
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')

# 1) ferramentas do sistema (se ainda não tiver): Git, Python 3.12, ffmpeg, yt-dlp, Deno
winget install Git.Git Python.Python.3.12 Gyan.FFmpeg yt-dlp.yt-dlp DenoLand.Deno

# 2) ambiente do kit de mapas (venv-mapa, fontes OFL, dados-base) — idempotente
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\instalar_kit_mapa.ps1

# 3) ambientes do plugin Edit Labs AI (opcional para os vídeos-mapa; completo para o plugin)
& ".opencode/edit-labs-ai/bin/editlabs-setup.cmd" --colagem --recorte

# 4) verificar tudo
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\verificar_ambiente.ps1

# 5) gerar o demo do kit
& "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe" "recursos\kit-mapa\mapa_kit.py" demo
```

Detalhes, incluindo TTS (`edge-tts`) e solução de problemas: [`docs/03-AMBIENTE-E-SETUP.md`](docs/03-AMBIENTE-E-SETUP.md).

---

## O que tem no repositório

```
meu canal/
├── AGENTS.md                  instruções para agentes de IA (entrada do OpenCode)
├── CANAL.md                   ficha do canal: posicionamento, tom, voz de referência e status
├── README.md                  este arquivo
├── CREDITOS-E-LICENCAS.md     quem é dono de quê; créditos e licenças obrigatórias
├── docs/
│   ├── 00-CONTEXTO.md         contexto completo, estado atual, Farroupilha publicado e pendências
│   ├── 01-REFERENCIAS-E-ESTILO.md   leis das refs, paletas, fontes, régua de qualidade, som
│   ├── 02-METODO-VIDEO-MAPA.md      método técnico do dado ao upload
│   ├── 03-AMBIENTE-E-SETUP.md       instalação, venvs, plugin, kit, TTS
│   ├── 04-ESTRATEGIA-EDITORIAL-E-MAPAS.md motores editoriais, mapas e interatividade
│   ├── 05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md radar, score e experimento
│   ├── 06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md fluxo G0–G8, áudio, dados e QA
│   └── 07-INTEGRACAO-DATAMEET-E-EDITOR.md integração seletiva de geodados e práticas de edição/revisão
├── scripts/
│   ├── instalar_kit_mapa.ps1  cria venv-mapa, baixa fontes e dados-base do kit
│   └── verificar_ambiente.ps1 checa ferramentas, venvs, kit, rede e conteúdo
├── recursos/
│   ├── fontes/                Anton, Bebas Neue, Oswald, Montserrat, Inter (+ licenças OFL)
│   ├── kit-mapa/              motor de mapas, dados-base, importador opcional DataMeet e licenças
│   └── mapa-vivo/             gate anti-repetição, efeitos, auditor de MP4, tokens de fala e testes
├── projetos/
│   ├── README.md              convenção de projetos (um vídeo = uma pasta)
│   └── _modelo/               BRIEFING, DADOS, ROTEIRO, CREDITOS, render.py, audio.py, validar.py
├── referencias/
│   ├── youtube/outro-mapa/    4 Shorts de geografia analisados (ANALISE.md, IDEIAS.md, mídia)
│   ├── 01..04 - *.mp4         2º conjunto de 4 refs usados na régua de qualidade
│   ├── legendas/              VTTs do vídeo "E se o Brasil saísse navegando"
│   └── _intermediarios/       downloads brutos (duplicata; ignorada pelo git)
├── time/
│   ├── REGUA_REFERENCIA.md    medições de ritmo, texto, cor, cortes e som + 11 regras
│   ├── ref_quadros/           folhas de contato e JSONs medidos
│   └── ref_scripts/           scripts de medição
├── narracoes/                 rascunho Bir Tawil: texto + 3 vozes (mp3/vtt) e tempos
├── baixados/                  10 peças do Bir Tawil + fonte.json (autor, licença, página)
├── ferramentas/               baixar_pecas.py (baixa as peças do Bir Tawil com créditos)
├── fotos/ · pecas/ · previa/ · entrega/ · som/   pastas de trabalho (criadas vazias)
├── .opencode/                 skills Edit Labs AI + opencode.json + 11 subagentes portados
├── .gitignore · .gitattributes
```

### O que já está pronto

- **Identidade do canal** (`CANAL.md`): Arquivo 404, entretenimento factual com mapas como linguagem visual, tom curioso/provocativo, voz Antonio (pt-BR) como referência e watermark `@arquivo404` (provisório).
- **Referências analisadas**:
  - 4 Shorts de geografia (Outro Mapa, O Mundo Contou, Zrekun, PapakixzCountryballs) — 163,8 MB
    de mídia, 207 quadros, transcrições e fichas em `referencias/youtube/outro-mapa/ANALISE.md`;
    banco de 20 ideias + 3 pilotos em `IDEIAS.md`.
  - 4 Shorts medidos quadro a quadro (Burros, Transnístria, E se o Brasil saísse navegando,
    Countries that Expanded) — `time/REGUA_REFERENCIA.md`.
- **Kit de mapas** (`recursos/kit-mapa/`): câmera Web Mercator, satélite por tiles da EOX/Esri com
  cache, desenho de GeoJSON (Natural Earth + 27 UFs do IBGE), texto com contorno, legenda
  queimada, supersampling 2×, demo em 1080×1920. Dados-base e fontes OFL já no repo.
- **Sistema editorial e de temas** (`docs/04` e `docs/05`): motores variados, linguagens cartográficas, radar de pesquisa, score e protocolo de testes.
- **Pipeline de produção e QA** (`docs/06` + `projetos/_modelo/`): briefing, dados rastreáveis, roteiro, mix genérico, quadro-chave e validador técnico.
- **Mapa Vivo v1.2.0** (`recursos/mapa-vivo/`): gate anti-repetição, biblioteca de efeitos, auditor de MP4, parser VTT/SRT para IDs de palavra estáveis e validador opcional de âncoras beat↔fala.
- **Fontes externas** (`recursos/kit-mapa/`): importador opcional DataMeet Shapefile→GeoJSON (GDAL/ogr2ogr) e registro de licenças por dataset; os dados padrão IBGE/Natural Earth não são substituídos.
- **Primeiro Short publicado:** Farroupilha v1; análise e correções locais em `projetos/farroupilha/`. A revisão v2 não foi renderizada após as últimas mudanças.
- **Rascunho antigo Bir Tawil:** texto, narração em 3 vozes (Antonio escolhida, 38,2 s), VTT e 10 peças históricas com licença registrada.

### O que ainda falta / está pendente

- Link da referência de estilo do GitHub que o usuário vai indicar (`CANAL.md`).
- Produção de vídeo **pausada** — retomar só com pedido do usuário.
- `BRIEFING.md`, `DADOS.json`, `ROTEIRO.md`, quadro-chave e render do Bir Tawil (ver `docs/00` §5).
- Trilha sonora definitiva (banco livre ou própria).
- Publicação no GitHub (este repo ainda não tem `.git` nem remoto).

---

## O canal em 30 segundos

- **Uma pergunta forte, uma recompensa real:** desafio, mistério, comparação, história, rota ou transformação.
- **Mapa com função narrativa:** escolher entre atlas, satélite, relevo, clima, densidade, cartograma, fluxo, globo, mapa histórico e outras linguagens conforme a pauta.
- **Brasil como ponte, não fronteira:** alternar Brasil, mundo, ciência, cultura, história e temas da internet.
- **Interação planejada:** pause/localize, adivinhe, A/B, encontre o intruso ou escolha o próximo episódio.
- **Fatos rastreáveis:** cada número e coordenada com definição, fonte, ano e precisão; licenças registradas.
- **Saída:** 1080×1920, 30 fps, legendas legíveis, alvo de −14 LUFS e true peak ≤ −1 dBTP; duração definida pela história.
- **Gates:** pauta → pesquisa/dados → roteiro → voz → quadro-chave aprovado → render → QA técnico/humano → autorização de publicação → aprendizado.

A estratégia está em [`docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`](docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md), a descoberta e avaliação de temas em [`docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md`](docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md), e o pipeline completo em [`docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`](docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md).

---

## Para agentes de IA

1. Leia [`AGENTS.md`](AGENTS.md) (regras operacionais e comandos).
2. Leia [`docs/00-CONTEXTO.md`](docs/00-CONTEXTO.md) (estado, decisões, pendências, rascunho).
3. Respeite a pausa: **não produza vídeo** enquanto o usuário não pedir para retomar.
4. Quando pedir, siga `docs/02-METODO-VIDEO-MAPA.md`, copie `projetos/_modelo/` para
   `projetos/<slug>/` e cumpra os portões. Não invente números nem créditos.
5. As skills do Edit Labs AI estão em `.opencode/edit-labs-ai/skills/` (registradas em
   `.opencode/opencode.json`); os subagentes têm IDs `edit-labs-ai:*` (ver `AGENTS.md`).

---

## Créditos e licenças (resumo)

- **Imagens de satélite:** Sentinel-2 cloudless 2020 (https://s2maps.eu), EOX IT Services GmbH,
  com dados Copernicus Sentinel modificados — **CC BY 4.0**; crédito obrigatório na descrição.
  Esri World Imagery é alternativa sujeita aos termos da Esri.
- **Contornos:** Natural Earth (domínio público); malhas estaduais do Brasil: IBGE (dados
  abertos); demais dados: citar fonte e ano.
- **Fontes:** Anton, Bebas Neue, Oswald, Montserrat e Inter — SIL OFL (licenças em
  `recursos/fontes/`).
- **Peças do Bir Tawil:** Wikimedia Commons / NASA / The Met etc., com licenças variadas
  (PD, CC0, CC BY, CC BY-SA) registradas em `baixados/<id>/fonte.json` — ver `CREDITOS-E-LICENCAS.md`.
- **Plugin Edit Labs AI:** projeto de terceiros (`paullabs/edit-labs-ai`), copiado e adaptado em
  `.opencode/edit-labs-ai/`; não há arquivo de licença próprio no pacote — consulte o autor antes
  de redistribuir publicamente.
- **Vídeos de referência** em `referencias/`: pertencem aos canais originais (Outro Mapa, O Mundo
  Contou, Zrekun, PapakixzCountryballs, Professor Bigodão, Código Fronteira, Por Trás da Coisa,
  Austro-Canadian Editz) e estão aqui **só para estudo**. Se o repositório for público, avalie
  removê-los do git (veja abaixo) para não redistribuir conteúdo de terceiros.
- **Nossa licença** (código/docs próprios): ainda não definida pelo dono do canal.

Detalhes completos em [`CREDITOS-E-LICENCAS.md`](CREDITOS-E-LICENCAS.md).

---

## Publicar no GitHub (primeira vez)

O repositório ainda **não** foi inicializado (não existe `.git`). Para publicar:

1. Crie no GitHub um repositório **vazio** (sem README, sem `.gitignore`, sem licença), por
   exemplo `arquivo-404`.
2. Na raiz deste projeto, no PowerShell:

```powershell
git init
git add .
git status                      # confira que nao entrou cache/temp/segredo
git commit -m "Arquivo 404: kit de mapas, referencias, metodo e rascunho Bir Tawil"
git branch -M main
git remote add origin https://github.com/<SEU-USUARIO>/arquivo-404.git
git push -u origin main
```

Também dá para usar o GitHub Desktop: *Add local repository* → *Publish repository*.

**Observações sobre o tamanho e conteúdo:**

- O repo tem ~**425 MB** versionados (mídias de referência + plugin + kit). **Nenhum arquivo
  passa de 100 MB** (o maior tem 60,7 MB), então o push é aceito pelo GitHub sem Git LFS; apenas
  é um envio inicial demorado. Os 107,6 MB de `referencias/_intermediarios/` ficam de fora pelo
  `.gitignore` (são duplicatas temporárias), assim como `__pycache__/` e o cache de tiles.
- Quer um repositório **público leve e sem conteúdo de terceiros**? Antes do `git add`, decida
  com o usuário o que remover do rastreamento (ex.: `git rm -r --cached referencias/_intermediarios`
  já está ignorado; ou excluir/ignorar também os `.mp4`/frames das referências, já que as análises
  e a régua continuam em texto). **Não remova** seu kit, fontes, dados e docs.
- Antes de tornar público, confira a ressalva do plugin Edit Labs AI em `CREDITOS-E-LICENCAS.md`
  e os créditos obrigatórios (EOX CC BY 4.0).


## Direção editorial v2

O Arquivo 404 agora trabalha com oito motores editoriais e uma biblioteca de linguagens cartográficas. Não limitar pautas a rankings, números ou Brasil: usar o país como âncora de identificação e alternar quiz, investigação, comparação, what-if, rotas, história, mapas no tempo e escolhas do público. O mapa deve atuar como interface da história — pista, tabuleiro, escala, rota ou transformação — e não como fundo decorativo.

- **Ficha-mestra:** [`CANAL.md`](CANAL.md)
- **Estratégia editorial, banco ampliado de pautas, mecânicas interativas, métricas e bateria de testes:** [`docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`](docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md)
- **Banco anterior preservado:** [`referencias/youtube/outro-mapa/IDEIAS.md`](referencias/youtube/outro-mapa/IDEIAS.md)

A nova direção está documentada, mas ainda não validada por métricas próprias. Produção segue pausada até novo pedido.
