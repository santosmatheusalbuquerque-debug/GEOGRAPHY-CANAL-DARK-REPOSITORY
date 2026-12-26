# Arquivo 404 — instruções para agentes de IA

Você está no repositório do canal **Arquivo 404**: Shorts verticais (1080×1920) de entretenimento factual com mapas como linguagem visual — desafios, investigações, comparações, histórias e transformações. **Listas progressivas de cinco itens são o formato prioritário dos próximos lotes**, com microgancho por item. Brasil é âncora, não limite; o tom é curioso e provocativo, com modo dark/documental quando a pauta pedir. Consulte `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`. Fale com o usuário em **pt-BR**. O ambiente é **Windows + PowerShell + OpenCode**; o caminho do projeto tem espaços e acento (`Projeto Padrão\meu canal`), então **sempre use aspas** nos caminhos.

## Leia primeiro (nesta ordem)

1. [`CANAL.md`](CANAL.md) — identidade, posicionamento, tom e status (produção **pausada**).
2. [`docs/00-CONTEXTO.md`](docs/00-CONTEXTO.md) — estado atual, decisões e projetos publicados/rascunhos.
3. [`docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`](docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md) — motores editoriais e linguagens cartográficas.
4. [`docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md`](docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md) — pesquisa, descoberta, score e testes.
5. [`docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`](docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md) — pipeline, gates e QA. Obrigatório antes de produzir.
6. [`docs/01-REFERENCIAS-E-ESTILO.md`](docs/01-REFERENCIAS-E-ESTILO.md) e [`docs/02-METODO-VIDEO-MAPA.md`](docs/02-METODO-VIDEO-MAPA.md) — régua visual e método técnico.
7. [`docs/03-AMBIENTE-E-SETUP.md`](docs/03-AMBIENTE-E-SETUP.md) e [`CREDITOS-E-LICENCAS.md`](CREDITOS-E-LICENCAS.md) — setup, licenças e créditos.

## Regra de pausa (importante)

- A produção de vídeo está **pausada a pedido do usuário** (`CANAL.md`). **Não** inicie, renderize
  nem "adiante" vídeo enquanto o usuário não pedir para retomar.
- Há uma pendência do usuário: o link de uma referência de estilo do GitHub (`CANAL.md`). Não
  invente esse link.
- O repositório foi organizado para subir ao GitHub (docs, `.gitignore`, `.gitattributes`), mas
  **não foi inicializado como git** nem enviado a lugar nenhum. Não faça `git init`/commit/push
  sem o usuário pedir.

## O canal em resumo

- **Nome:** Arquivo 404 · **nicho:** entretenimento factual com mapas como linguagem visual · **foco:**
  perguntas, desafios, investigação, comparação, história e transformação · **tom:** curioso e provocativo; modo dark/documental quando a pauta pedir. Brasil é âncora, não limite.
- **Voz oficial:** Antonio (pt-BR masculina, `edge-tts`); amostra em
  `narracoes/bir-tawil-ptbr-antonio.mp3`.
- **Watermark:** `@arquivo404` (provisório — confirmar).
- **Saída:** 1080×1920, 30 fps, legendas queimadas em 2 linhas (52–66 px, ~75–80 % da altura),
  mix **−14 LUFS**, true peak **≤ −1 dBTP**, 28–70 s conforme o motor da pauta.
- **Playbook herdado das 4 refs de geografia** (Outro Mapa, O Mundo Contou, Zrekun,
  PapakixzCountryballs): ver `referencias/youtube/outro-mapa/ANALISE.md` e `IDEIAS.md`; 2º conjunto
  medido em `time/REGUA_REFERENCIA.md`.
- **1º Short publicado:** Farroupilha v1 (`projetos/farroupilha/entrega/farroupilha.mp4`). O roteiro corrigido, dados, análise e render2 local estão separados; ver `projetos/farroupilha/`. **Não confundir render2 com o vídeo publicado.**
- **Rascunho antigo:** Bir Tawil — "o país que ninguém quer" — continua em `narracoes/` e `baixados/`, sem produção iniciada.

## Mapa do repositório

| Caminho | O que é |
|---|---|
| `CANAL.md` | ficha do canal (identidade, voz, status) |
| `docs/` | contexto (00), estilo (01), método (02), ambiente (03), estratégia (04), pautas/testes (05), pipeline/QA (06) |
| `referencias/youtube/outro-mapa/` | 4 Shorts de geografia + `ANALISE.md` + `IDEIAS.md` + extração de quadros |
| `referencias/01..04 - *.mp4`, `referencias/legendas/` | 2º conjunto de refs (régua) |
| `time/` | `REGUA_REFERENCIA.md`, folhas `ref_quadros/`, scripts `ref_scripts/` |
| `recursos/kit-mapa/` | motor `mapa_kit.py`, `baixar_dados.py`, dados-base e importador opcional DataMeet Shapefile→GeoJSON com registro de licenças |
| `recursos/mapa-vivo/` | gate anti-repetição + ganchos, efeitos, auditor de MP4, parser VTT/SRT para IDs de palavra e validador opcional de âncoras; `LEIA.md` |
| `recursos/fontes/` | fontes OFL + licenças (Anton, Bebas Neue, Oswald, Montserrat, Inter) |
| `recursos/kit-mapa/dados/` | `paises_50m.geojson` (Natural Earth) e `brasil_ufs.geojson` (IBGE) versionados; `tiles_cache/` é cache ignorado |
| `projetos/` | um vídeo = `projetos/<slug>/`; modelo em `projetos/_modelo/`; status em `projetos/README.md` |
| `narracoes/`, `baixados/`, `ferramentas/` | rascunho Bir Tawil (texto, vozes, peças, `baixar_pecas.py`) |
| `scripts/` | `instalar_kit_mapa.ps1`, `verificar_ambiente.ps1` |
| `.opencode/edit-labs-ai/` | plugin Edit Labs AI v2.2.0 vendorizado (skills, motor, referências, `bin/` com `.cmd`) |
| `.opencode/agents/` | 11 subagentes portados (`edit-labs-ai-*.md`) |
| `.opencode/opencode.json` | registra as skills para o OpenCode |
| `fotos/`, `pecas/`, `previa/`, `entrega/`, `som/` | pastas de trabalho (vazias) |

## Ambiente e comandos (PowerShell)

Atualize o PATH ao abrir a sessão e force UTF-8:

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:PYTHONUTF8 = '1'
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
```

- Ferramentas: `py -3.12`, `ffmpeg`/`ffprobe` 9.1, `yt-dlp`, `deno`, `git`, Git Bash, `edge-tts`
  7.4.2. **Prefira `py -3.12`**: nesta máquina `python` pode apontar para 3.14 (o kit fixa numpy
  2.0.2, incompatível com 3.13+).
- **Kit de mapas:** rode com o Python do `venv-mapa`:
  ```powershell
  $py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
  & $py "recursos\kit-mapa\mapa_kit.py" demo
  & $py "projetos\<slug>\render.py"
  ```
  Se o venv não existir: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\instalar_kit_mapa.ps1`
  (cria `venv-mapa`, baixa fontes OFL que faltarem e os dados-base). API em
  `recursos/kit-mapa/LEIA.md`.
- **Mapa Vivo (obrigatório antes de renderizar e no QA):**
  ```powershell
  & $py "recursos\mapa-vivo\auditar.py" plano "projetos\<slug>\plano_visual.json" --gate
  & $py "recursos\mapa-vivo\auditar.py" video "projetos\<slug>\entrega\<slug>.mp4" --folha "saida\folha.jpg" --gate
  & $py "recursos\mapa-vivo\testes.py"
  ```
  O `render.py` chama `exigir_plano` e para (código 2) se o plano reprovar. Esquema, regras e efeitos
  em `recursos/mapa-vivo/LEIA.md`.
- **Verificação geral:** `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\verificar_ambiente.ps1`.
- **Plugin Edit Labs AI:** os lançadores ficam em `.opencode/edit-labs-ai/bin/` (`.cmd` para
  Windows). Chame pelo caminho completo entre aspas; eles usam o **Git Bash**
  (`C:\Program Files\Git\bin\bash.exe`):
  ```powershell
  & ".opencode/edit-labs-ai/bin/editlabs-verificar.cmd"
  & ".opencode/edit-labs-ai/bin/clpy.cmd" ".opencode/edit-labs-ai/skills/colagem-camadas/exemplos/teste_rapido.py"
  ```
  Setup dos venvs do plugin (se faltar): `& ".opencode/edit-labs-ai/bin/editlabs-setup.cmd" --colagem --recorte`
  (saída esperada do verificar: "Edit Labs AI: tudo pronto."). Opcionalmente a pasta `bin` está/no
  PATH do usuário; se o projeto for movido, readicione.
- Comandos do plugin (`.cmd` em `bin/`): `editlabs-setup`, `editlabs-verificar`,
  `editlabs-baixar`, `editlabs-assets`, `vch`, `cvpy`, `cv-*`, `mvpy`, `mv-novo-projeto`, `clpy`,
  `di`. Os exemplos nas skills usam os nomes sem `.cmd`; no PowerShell use os `.cmd`.
- O ambiente externo (fora do repo) está em `%USERPROFILE%\.local\share\edit-labs-ai\`
  (`venv-corte`, `venv-motion`, `venv-colagem`, `venv-mapa`); detalhes e recriação em
  `docs/03-AMBIENTE-E-SETUP.md`.

## Skills e subagentes do plugin (Edit Labs AI)

- Skills registradas: `.opencode/opencode.json` → `./.opencode/edit-labs-ai/skills`. Porta de
  entrada: skill `edit-labs-ai`; regras comuns em `.opencode/edit-labs-ai/REGRAS.md`.
- Estilos do plugin: `corte-viral`, `motion-vox`, `colagem-camadas`, `colagem-historia`,
  `explicador-vox`, `motion-arquivo`, `decupagem-inteligente`, `time-motion`, `edit-labs-ai`.
- **Para os vídeos-mapa do canal, o caminho principal é o kit + `docs/02-METODO-VIDEO-MAPA.md`.**
  As skills entram como apoio (som/efeitos sintetizados, revisão, assets, colagem se pedido).
  As regras do plugin continuam valendo: poucas perguntas, **um quadro-chave aprovado antes do
  vídeo inteiro**, legenda por último.
- Subagentes (`.opencode/agents/`, IDs `edit-labs-ai:*`):
  `context-mapper`, `clip-hunter`, `clip-builder`, `clip-deduplicator`, `edit-director`,
  `di-diretor`, `di-revisor-leigo`, `tm-referencias`, `tm-diretor-motion`, `tm-cacador-insets`,
  `tm-som`.
- **Nunca converta os lançadores bash de `bin/` para CRLF** (quebram com `bash\r`); os
  `.gitattributes` do repo preservam LF neles e CRLF nos `.cmd`.

## Como produzir um vídeo (somente quando o usuário mandar)

Siga `docs/02-METODO-VIDEO-MAPA.md`. Resumo dos portões:

1. **Pauta/briefing** — copie `projetos/_modelo/` para `projetos/<slug>/` e preencha `BRIEFING.md`.
2. **G1 Dados** — `DADOS.json` com todo número, fonte, URL, ano e `conferido: true`. Nunca
   invente números.
3. **G2 Roteiro** — `ROTEIRO.md` em batidas (fala literal + imagem + número); aprovação do usuário.
4. **G3 Voz** — gere/grave a narração (`edge-tts` voz Antonio ou gravação) e extraia os tempos reais
   do VTT; a voz define o tempo.
5. **Plano visual (Mapa Vivo)** — preencha `projetos/<slug>/plano_visual.json` com os beats
   (tempos reais, `base`, `linguagem`, `forma`, `paleta`, `interacoes`), `ganchos`, `promessa` e
   `payoff`; rode `auditar.py plano ... --gate` até **0 erros**. Regras duras: mapa/base contínuo
   ≤ 5,0 s, mesma base ≤ 2× (3ª só callback final), look único, ≥ 2 eixos mudados por beat,
   contorno + deslizante + destaque, gancho inicial ≤ 0,2 s, lacuna ≤ 3,2 s (meta 2,8 s),
   ≥ 3 ganchos/10 s, ≥ 5 tipos, CTA no fim. Listas de cinco itens são prioritárias; cada item precisa de microgancho de entrada e saída. O render chama `exigir_plano` e **aborta sem plano aprovado**.
6. **G4 Quadro-chave** — 1 quadro 1080×1920 no estilo final com `recursos/kit-mapa` (+ efeitos de
   `recursos/mapa-vivo`); **mostre ao usuário e espere o OK** antes de renderizar o vídeo inteiro.
7. **Render/montagem** — quadros 30 fps, trilha 15–18 dB abaixo da voz, legendas `.ass` por
   último, mix −14 LUFS / TP ≤ −1 dBTP.
8. **G6 Conferência** — assistir com som, conferir números, créditos em `CREDITOS.md` e descrição;
   rodar `validar.py` e `auditar.py video` (folha de contato) — sem fundo contínuo > 5 s nem fundo
   repetido; atualizar `projetos/README.md` e `CANAL.md`/`docs/00-CONTEXTO.md` se algo mudar.

## Regras de ouro

- **Dados:** todo número no `DADOS.json` com fonte, URL e ano; escreva números por extenso no texto
  do TTS. Fonte oficial primeiro (IBGE, Banco Mundial/ONU, Natural Earth, órgãos oficiais).
- **Créditos:** EOX Sentinel-2 cloudless = **CC BY 4.0, crédito obrigatório** ("Sentinel-2
  cloudless 2020 (https://s2maps.eu), EOX IT Services GmbH, com dados Copernicus Sentinel
  modificados (CC BY 4.0)"); Natural Earth (domínio público); IBGE (dados abertos, citar ano).
  Peças CC BY / CC BY-SA exigem crédito, link da licença e indicação de alterações; CC BY-SA exige
  mesma licença em derivados. Checklist completo em `CREDITOS-E-LICENCAS.md`.
- **Referências de terceiros** (mp4/quadros em `referencias/`) são só para estudo; nunca usar
  trechos delas dentro dos nossos vídeos.
- **Windows:** para salvar imagens use **PIL** (`mapa_kit.salvar`), **nunca `cv2.imwrite`** — ele
  falha em silêncio no caminho com acento "Padrão".
- **Mapa Vivo (obrigatório):** todo projeto tem `plano_visual.json` aprovado no gate antes de renderizar; todos os entrypoints `render*.py` usam `exigir_plano` e param (código 2) se reprovar. Mesmo mapa/base > 5 s contínuos, look repetido, troca fraca, falta de slider/comparação/destaque/contorno e ganchos com lacuna > 3,2 s, densidade <3/10 s ou menos de 5 tipos **bloqueiam o render** — não são sugestões. No QA, rodar o auditor de vídeo e conferir a folha de contato. Auditoria do Zerão entregue (reprovado) em `projetos/zerao/auditoria/`.
- **Supersampling:** `ss=2` no quadro-chave; `ss=1` (ou cache de camadas) nos quadros do vídeo.
- **Caches/segredos:** não versione `__pycache__/`, `recursos/kit-mapa/dados/tiles_cache/`,
  `referencias/_intermediarios/`, `.env`, cookies/tokens. O `.gitignore` da raiz já cobre.
- **Ao mudar uma decisão**, atualize a fonte (`CANAL.md`, `docs/00-CONTEXTO.md`, status em
  `projetos/README.md`) para o próximo agente não depender de conversa.


## Atualização editorial

Antes de idear ou selecionar pautas do Arquivo 404, leia `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`. A ficha-mestra está em `CANAL.md`. A estratégia amplia o canal para oito motores editoriais, múltiplas linguagens de mapa e participação do público. O banco antigo de ideias é acervo, não limite. Não iniciar produção enquanto o status em `CANAL.md` estiver pausado.


## Atualização de pesquisa, pipeline e QA

- Para temas, não depender apenas do banco de referências. Usar `docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md` para radar, score e experimentos.
- Para cada projeto novo, copiar `projetos/_modelo/`; `recursos/template-short/` é referência Farroupilha, não starter genérico. Quando fizer sentido, use IDs de palavra do VTT/SRT como âncoras de revisão; veja `docs/07-INTEGRACAO-DATAMEET-E-EDITOR.md`.
- Antes de qualquer render, seguir G0–G8 em `docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`, aprovar o `plano_visual.json` no Mapa Vivo (`recursos/mapa-vivo/LEIA.md`) e executar `validar.py` quando houver master (que também roda o gate do plano e o auditor de vídeo no venv-mapa).
- O pipeline novo ainda precisa ser testado em um projeto real autorizado; não declarar o QA validado até esse teste.
