# 00 — Contexto do projeto (leia primeiro)

> Este repositório contém **tudo** o que foi aprendido, decidido e construído até agora para o
> canal: identidade, referências analisadas, medições, método de produção, kit de mapas, fontes,
> dados, plugin de edição, rascunho do primeiro vídeo e regras de créditos/licenças.
> Qualquer agente de IA deve conseguir continuar o trabalho a partir daqui, sem depender de
> conversas anteriores nem de arquivos fora do repositório.

---

## 1. Em uma frase

**Arquivo 404** é um canal de Shorts (9:16) de **entretenimento factual com mapas como linguagem visual**: perguntas curiosas, desafios, investigações, comparações, histórias e transformações. O Brasil é uma âncora de identificação, não um limite. O tom principal é curioso e provocativo, com espaço para mistério/documentário conforme a pauta. A direção v2 está em `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`. A produção de vídeo continua **pausada** por decisão do usuário.

### Identidade atual e referências

1. **A identidade vigente** está em [`CANAL.md`](../CANAL.md): Arquivo 404 é entretenimento factual com mapas como linguagem visual, Brasil como âncora e curiosidade/provocação como tom. Listas progressivas de cinco itens são o formato prioritário dos próximos lotes; a produção permanece pausada até pedido explícito.
2. **O primeiro Short publicado** é Farroupilha v1 (26/12/2026), não Bir Tawil. Bir Tawil é um rascunho antigo de narração e assets, sem vídeo final.
3. **O playbook das referências de geografia** está em [`referencias/youtube/outro-mapa/ANALISE.md`](../referencias/youtube/outro-mapa/ANALISE.md) e [`IDEIAS.md`](../referencias/youtube/outro-mapa/IDEIAS.md). As referências sustentam estudo de formato, câmera, tipografia e ritmo; não definem o tom nem obrigam a copiar mapas de satélite.

Há ainda um **segundo conjunto de 4 referências medidas** em `referencias/01..04*.mp4` +
`time/REGUA_REFERENCIA.md` (Burros, Transnístria, "E se o Brasil saísse navegando", Countries that
Expanded) — foram usadas para medir ritmo, texto, cor, cortes e som e gerar a régua de qualidade
(ver `docs/01-REFERENCIAS-E-ESTILO.md`).

---

## 2. Identidade do canal (fonte: `CANAL.md`)

| Campo | Valor |
|---|---|
| **Nome** | Arquivo 404 |
| **Nicho** | entretenimento factual: desafios, investigações, comparações, histórias e transformações |
| **Foco** | mapas como linguagem visual e mecanismo narrativo; nem toda pauta precisa ser exclusivamente geográfica |
| **Tom** | curioso e provocativo; modo dark/documental quando a pauta pedir |
| **Voz oficial** | Antonio (`narracoes/bir-tawil-ptbr-antonio.mp3`), pt-BR masculina |
| **Watermark** | `@arquivo404` (provisório — confirmar se o @ oficial for diferente) |
| **Formato** | vertical 1080×1920, 30 fps, 20–45 s como ponto de partida (conforme o motor) |
| **Posicionamento** | perguntas curiosas respondidas visualmente; listas progressivas de cinco itens como formato prioritário; Brasil é âncora, não limite. Consultar `docs/04`, `docs/05` e `docs/06`. |

> Se o usuário mudar qualquer campo acima, **atualize `CANAL.md` primeiro**; os docs derivados
> (`README.md`, este arquivo) devem refletir a mudança.

---

## 3. Estado atual

| Item | Status | Onde |
|---|---|---|
| 4 Shorts de referência baixados e analisados (vídeo, VTT, transcrição, quadros, folhas, análise) | **pronto** | `referencias/youtube/outro-mapa/` (163,8 MB) |
| Banco de 20 ideias + 3 pilotos de geografia | **pronto** | `referencias/youtube/outro-mapa/IDEIAS.md` |
| 2º conjunto de 4 referências baixado + régua medida | **pronto** | `referencias/01..04*.mp4`, `time/REGUA_REFERENCIA.md` |
| Identidade do canal | **pronta** | `CANAL.md` |
| Kit de mapas (motor Python + dados + fontes + demo) | **pronto e testado** | `recursos/kit-mapa/`, `recursos/fontes/` |
| Plugin Edit Labs AI + 11 subagentes | **instalado no projeto** | `.opencode/` |
| Documentação, scripts de setup/verificação, `.gitignore` | **prontos** | `docs/`, `scripts/`, raiz |
| Roteiro do 1º Short (Bir Tawil): texto + narração + peças baixadas | **rascunho pronto** (§5) | `narracoes/`, `baixados/`, `ferramentas/` |
| `ROTEIRO.md`, `DADOS.json`, quadro-chave e render do Bir Tawil | **não iniciados** | — |
| 1º Short publicado: Farroupilha v1 (https://youtube.com/shorts/x9vFlFwDXDI, 26/12/2026, 49 s) | **publicado** — descrição sem créditos, capa automática, ASR com erros e problemas de mapa apontados na análise; não editar Studio sem autorização | `projetos/farroupilha/` |
| Análise pós-publicação medida contra as refs 01–04 (scripts + folhas + JSON) | **pronta** | `projetos/farroupilha/ANALISE-YOUTUBE.md`, `analise/` |
| Revisão local Farroupilha v2 (mapa, roteiro, dados, áudio e render) | **em revisão; não é o vídeo publicado** | `projetos/farroupilha/ROTEIRO.md`, `DADOS.json`, `ferramentas/render2.py` |
| Sistema editorial e pesquisa v3 | **documentado; listas de cinco itens prioritárias, ainda sem validação por lote de vídeos** | `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`, `docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md` |
| Pipeline e QA v1 + starter genérico | **documentado e implementado; falta teste com master real** | `docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`, `projetos/_modelo/` |
| Mapa Vivo v1.2.0 | **extensão de âncoras word-ID implementada e testada em smoke test**; gate v1.1.0 permanece como base e está ligado a todos os renderizadores | `recursos/mapa-vivo/` |
| Auditoria Mapa Vivo do Zerão entregue (26/12/2026) | **reprovado**: 15 erros no plano, 4 no vídeo (C_BR 8,7 s no plano / 11,0 s no vídeo, CAMPO 5,5 s, 4 looks repetidos, sem slider, lacuna de gancho 4,1 s) | `projetos/zerao/auditoria/` |
| Zerão v2 — reestruturação visual | **proposta aprovada no gate (0 erros), não renderizada; aguarda decisão do usuário** | `projetos/zerao/auditoria/plano_visual_proposto.json` |
| Implementação de referência Farroupilha | **não é template genérico** | `recursos/template-short/` |
| Produção de vídeo | **pausada a pedido do usuário** (`CANAL.md`, 26/12/2026) | — |
| Link da referência de estilo do GitHub que o usuário vai indicar | **aguardando o usuário** | `CANAL.md` |
| Publicação no GitHub (git init / commit / push) | **não feita** — repositório apenas preparado | instruções no `README.md` |

---

## 4. Mapa do conhecimento (o que foi aprendido e onde está)

| Assunto | Arquivo canônico | Resumo |
|---|---|---|
| Contexto e estado | `docs/00-CONTEXTO.md` | este arquivo |
| Referências, estilo e régua | `docs/01-REFERENCIAS-E-ESTILO.md` | leis dos 4 Shorts, paletas, fontes, som, regras do que parece profissional |
| Estratégia editorial e mapas | `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md` | motores, linguagens cartográficas, interatividade e banco de ideias |
| Sistema de pautas e testes | `docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md` | radar de descoberta, score, pesquisa, retenção e aprendizagem |
| Pipeline e quality gates | `docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md` | fluxo G0–G8, dados, mapa, áudio, legendas, QA e publicação |
| Método técnico do vídeo | `docs/02-METODO-VIDEO-MAPA.md` | comandos de mapa, render, montagem e portões |
| Ambiente e setup | `docs/03-AMBIENTE-E-SETUP.md` | instalar do zero, venvs, plugin, kit, TTS, problemas comuns |
| Análise das 4 refs de geografia | `referencias/youtube/outro-mapa/ANALISE.md` | ficha de cada vídeo, tabela comparativa, kit de estilo, pipeline |
| Banco de ideias | `referencias/youtube/outro-mapa/IDEIAS.md` | 20 pautas em 4 motores + pilotos B1, A1, C1 |
| Medições das outras 4 refs | `time/REGUA_REFERENCIA.md` | cortes, densidade, texto, cor, LUFS, 11 regras do "profissional" |
| Scripts das medições | `time/ref_scripts/*.py`, `time/ref_quadros/*.json` | medir.py, movimento.py, cor_texto.py, onset.py, alturas.py… |
| Extração das refs de geografia | `referencias/youtube/outro-mapa/_analise/extrair_quadros.py` | re-extrai quadros 1 fps, folhas e transcrições |
| Motor de mapas | `recursos/kit-mapa/LEIA.md` + `mapa_kit.py` | câmera Mercator, tiles EOX/Esri, GeoJSON, texto contornado, legenda |
| Anti-repetição de mapa e ganchos | `recursos/mapa-vivo/LEIA.md` | `plano_visual.json` obrigatório, limite de 5 s por mapa/base, troca real de look, efeitos de variação, auditor de vídeo |
| Dados-base | `recursos/kit-mapa/dados/` | `paises_50m.geojson` (Natural Earth), `brasil_ufs.geojson` (IBGE, 27 UFs) |
| Fontes | `recursos/fontes/` | Anton, Bebas Neue, Oswald, Montserrat (+itálica), Inter + licenças OFL |
| Prova visual do estilo | `recursos/kit-mapa/exemplos/demo_sulamerica.png` | quadro 1080×1920 gerado pelo kit |
| Modelo de projeto novo | `projetos/_modelo/` + `projetos/README.md` | BRIEFING, DADOS.json, ROTEIRO, CREDITOS, render.py |
| Plugin de edição (Edit Labs AI) | `.opencode/edit-labs-ai/`, `.opencode/agents/` | 9 skills, 11 subagentes, motor de colagem, regras |
| Instruções para agentes | `AGENTS.md` | porta de entrada do OpenCode/Claude e regras operacionais |
| Créditos e licenças | `CREDITOS-E-LICENCAS.md` | quem é dono de quê, o que é obrigatório creditar |
| Rascunho Bir Tawil | §5 abaixo | narração, vozes, peças, o que falta |
| Ambiente externo ao repo | `docs/03-AMBIENTE-E-SETUP.md` | venvs em `~/.local/share/edit-labs-ai/`, modelo u2net, TTS, PATH |

### Arquivos de mídia de referência

| Caminho | Conteúdo | Tamanho aprox. |
|---|---|---|
| `referencias/youtube/outro-mapa/<id>/` | 4 Shorts: `.mp4`, `info.json`, `.vtt`, `transcricao.txt`, `frames/tNNN.jpg` (1/s), `sheet_NN.jpg` (12 quadros/folha) | 163,8 MB (207 quadros) |
| `referencias/01..04 - *.mp4` | 2º conjunto de 4 Shorts usados na régua | 108 MB |
| `referencias/legendas/` | VTTs do vídeo "E se o Brasil saísse navegando" (KTKCcaVKNYI) | < 0,1 MB |
| `referencias/_intermediarios/` | downloads brutos + áudios separados do 2º conjunto (**duplicata temporária**, ignorada pelo git) | 107,6 MB |
| `time/ref_quadros/` | folhas de contato (1/s e ganchos 4/s) + `cortes.json`, `movimento.json`, `cor_texto.json`, `onset.json` | 7,1 MB |
| `baixados/<id>/` | peças do rascunho Bir Tawil + `fonte.json` (autor, licença, página, tamanho) | 7 MB |
| `narracoes/` | texto e 3 narrações do Bir Tawil (mp3 + vtt) | 0,6 MB |

### Estado externo ao repositório (recriável — ver `docs/03-AMBIENTE-E-SETUP.md`)

Venvs em `%USERPROFILE%\.local\share\edit-labs-ai\` (`venv-corte`, `venv-motion`, `venv-colagem`,
`venv-mapa`), modelo `~/.u2net/u2net.onnx`, `edge-tts` no Python 3.12 do usuário, programa `ffmpeg`
/ `yt-dlp` / `deno` no PATH, cache de tiles do kit em `recursos/kit-mapa/dados/tiles_cache/`
(ignorado pelo git) e o runtime do OpenCode. Nada disso é indispensável para **ler** o repositório;
tudo é recriável pelos scripts e instruções de `docs/03`.

---

## 5. Rascunho antigo — Bir Tawil ("o país que ninguém quer")

Este foi um dos primeiros conceitos pensados para o canal, antes da primeira publicação (Farroupilha v1). **Não é o primeiro vídeo publicado.** A produção está pausada; só a narração e as peças foram preparadas. Não há `.mp4` final nem pasta em `projetos/`. 

### O que existe

| Arquivo | Conteúdo |
|---|---|
| `narracoes/bir-tawil-texto.txt` | texto da locução (8 frases, 38,2 s na voz Antonio) |
| `narracoes/bir-tawil-ptbr-antonio.mp3` + `.vtt` | **voz oficial escolhida** (`CANAL.md`): pt-BR masculina, 38,208 s; tempos no VTT |
| `narracoes/bir-tawil-ptbr-francisca.mp3` + `.vtt` | alternativa feminina pt-BR, 33,312 s |
| `narracoes/bir-tawil-pt-pt-duarte.mp3` + `.vtt` | alternativa masculina pt-PT, 33,456 s |
| `ferramentas/baixar_pecas.py` | baixa as 10 peças aprovadas do Wikimedia Commons para `baixados/<id>/` (com `fonte.json`: autor, licença, crédito, página, tamanho, dimensões) |
| `baixados/<id>/` | as 10 peças já baixadas (7 MB) — ver tabela abaixo |

### Texto da narração (Antonio) e tempos

| # | Tempo | Fala |
|---|---|---|
| 1 | 00:00,10–00:05,43 | "Existe um pedaço de terra que Egito e Sudão disputam — para não ficar com ele." |
| 2 | 00:05,38–00:09,99 | "Por que ninguém quer dois mil e sessenta quilômetros quadrados de deserto?" |
| 3 | 00:09,99–00:17,90 | "A culpa é de duas fronteiras: a reta, de mil oitocentos e noventa e nove, e a torta, de mil novecentos e dois." |
| 4 | 00:17,90–00:22,93 | "Cada país fica com a que lhe dá o triângulo de Halaibe, muito mais valioso." |
| 5 | 00:22,93–00:25,76 | "Sobra para Bir Tawil o abandono." |
| 6 | 00:25,76–00:31,18 | "Em dois mil e catorze, um americano fincou bandeira lá para a filha virar princesa." |
| 7 | 00:31,18–00:34,46 | "E você, aceitaria esse país?" |
| 8 | 00:34,46–00:38,15 | "Deixa o like e se inscreve para a próxima história maluca." |

Fonte de tempos: `narracoes/bir-tawil-ptbr-antonio.vtt` (gerado pelo `edge-tts` junto com o mp3).

### Peças já baixadas (`baixados/`)

| id | O que é | Autor / origem | Licença |
|---|---|---|---|
| `sat_bir_tawil` | imagem de satélite de Bir Tawil (Landsat 8/OLI, NASA Worldview, 2021) | Landsat 8 / NASA | Domínio público (PD-USGov-NASA) |
| `iss_deserto` | ISS-36: pluma de poeira do Egito e Mar Vermelho | NASA | Domínio público (PD-USGov-NASA) |
| `mapa_eua_1962` | mapa da fronteira Egito–Sudão (Dept. of State, 1962) | U.S. Department of State | Domínio público (PD-USGov-State) |
| `mapa_halaib` | mapa do triângulo de Hala'ib (em inglês) | NordNordWest, Sting e User:Пакк | CC BY-SA 3.0 |
| `mapa_250k` | mapa topográfico 1:250.000 de Bir Tawil (NF 36-11) | Army Map Service (EUA) | Domínio público (EUA) |
| `gebel_elba` | área do protetorado de Gabal Elba (dentro de Hala'ib) | Reham Abobakr | CC BY-SA 4.0 |
| `bandeira_sudao_norte` | bandeira do "Reino do Norte do Sudão" | Samhanin | CC BY-SA 4.0 |
| `tiara_met` | tiara de acetato (1870–89), The Met | The Metropolitan Museum of Art | CC0 |
| `teodolito` | teodolito Ramsden de 3 pés (1791) | User:geni | CC BY-SA 4.0 |
| `regua_dobravel` | régua dobrável de bambu, 2 pés | Auckland War Memorial Museum | CC BY 4.0 |

> **Atenção às licenças:** as peças CC BY-SA e CC BY exigem crédito (e as CC BY-SA exigem que
> obras derivadas mantenham a mesma licença). Registre todas em `CREDITOS.md` do projeto e na
> descrição do vídeo antes de publicar. Detalhes em `CREDITOS-E-LICENCAS.md`.

### O que ainda falta para produzir o Bir Tawil (quando o usuário mandar retomar)

1. `projetos/bir-tawil/BRIEFING.md` — gancho visual frame 0, paleta dark, duração-alvo ~38–40 s.
2. `DADOS.json` — conferir e citar: área de Bir Tawil (≈ 2.060 km²), áreas de Hala'ib e do Egito/Sudão,
   datas das fronteiras (1899 reta / 1902 administrativa), o americano que fincou bandeira em 2014
   (Jeremiah Heaton) e o contexto; fonte de cada número.
3. `ROTEIRO.md` — batidas ancoradas nos tempos do VTT (8 blocos acima), imagem/ação por batida,
   créditos por peça.
4. Quadro-chave 1080×1920 (portão: mostrar ao usuário antes de renderizar tudo).
5. Render dos quadros + montagem com o mp3 + trilha sombria + legendas queimadas (2 linhas,
   Inter/Montserrat) + mix −14 LUFS / TP ≤ −1 dBTP.
6. `CREDITOS.md` e descrição pronta (créditos das peças, dados e licenças).

> Antes disso, reler `CANAL.md`: a produção está **pausada a pedido do usuário** e há um link de
> "referência do GitHub (canal de estilo preferido)" aguardando o usuário. Só retomar com pedido.

---

## 6. Decisões tomadas e pendências

**Tomadas**
- Canal: **Arquivo 404**, entretenimento factual com mapas como linguagem visual; tom curioso/provocativo e modo dark/documental quando a pauta pedir (`CANAL.md`).
- Voz oficial: **Antonio** via `edge-tts` (pt-BR); alternativas geradas (Francisca, Duarte).
- Formato técnico: 1080×1920, 30 fps, legendas queimadas 2 linhas, mix −14 LUFS / TP ≤ −1 dBTP
  (herdado da análise das refs e coerente com a régua).
- Satélite: **Sentinel-2 cloudless 2020 (EOX, CC BY 4.0)** como padrão (crédito obrigatório);
  contornos: Natural Earth (mundo) + IBGE (UFs); fontes OFL em `recursos/fontes/`.
- Plugin Edit Labs AI vendorizado em `.opencode/edit-labs-ai/` com 11 subagentes portados.
- Kit de mapas próprio (`recursos/kit-mapa/`) em vez de depender só de ferramentas externas.
- Mapa Vivo (`recursos/mapa-vivo/`, 26/12/2026): o render só começa com `plano_visual.json` aprovado (mapa/base ≤ 5 s contínuos, troca real entre beats, sem look repetido, contorno + slider + destaque, ganchos a cada ≤ 4 s) e o QA roda o auditor de vídeo. O Zerão entregue foi reprovado e ganhou uma proposta de v2 aprovada, ainda não renderizada.

**Pendências / em aberto**
- Farroupilha publicado (26/12/2026): aplicar no YouTube Studio os P0 de `projetos/farroupilha/ANALISE-YOUTUBE.md` §4–5 — descrição com créditos EOX/IBGE/charque + fontes e hashtags, categoria Education, capa com o título, legenda `.srt` corrigida ("charque"/"Seival"); decidir se/como registrar a errata do pin do Seival. O published é a v1 com o áudio antigo (chiado); a v2 e o áudio novo ficaram fora do que foi ao ar.
- Link da referência de estilo do GitHub que o usuário vai indicar (`CANAL.md`).
- Zerão: decidir se/como refazer o Short com a reestruturação visual proposta em `projetos/zerao/auditoria/plano_visual_proposto.json` (aprovada no gate, exige canvas/linguagens novos: globo, coropleta, relevo, grade hex). O vídeo entregue não foi alterado.
- Produção de vídeo pausada — retomar somente a pedido do usuário.
- Trilha/trilha sonora definitiva (banco livre ou própria) — ainda não escolhida.
- Roteiro, dados, quadro-chave e render do Bir Tawil (ver §5).
- Publicação no GitHub (git init/commit/push) — instruções no `README.md`.
- Definir a próxima pauta usando o score e o radar de `docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md`; não escolher só a partir do banco antigo.
- Validar a nova estrutura de projeto e QA com um master real quando o usuário autorizar retomar a produção.

---

## 7. Se você é o próximo agente de IA

1. Leia [`AGENTS.md`](../AGENTS.md) → [`CANAL.md`](../CANAL.md) → este arquivo.
2. Confira o ambiente com `powershell -ExecutionPolicy Bypass -File scripts\verificar_ambiente.ps1`.
   Se faltar algo, siga `docs/03-AMBIENTE-E-SETUP.md`.
3. Para **só explorar/entender**: leia `docs/04` e `docs/05` para estratégia/pautas, `docs/01` e `docs/02` para referências/método, e o pós-mortem em `projetos/farroupilha/ANALISE-YOUTUBE.md`.
4. Para **produzir um vídeo** (somente quando o usuário pedir): siga os gates G0–G8 em `docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`, crie `projetos/<slug>/` a partir de `projetos/_modelo/`, aprove o `plano_visual.json` no Mapa Vivo (`recursos/mapa-vivo/LEIA.md`; o render para sem ele), aprove roteiro e quadro-chave antes de renderizar e rode `validar.py` + `auditar.py video` no master.
5. Não invente números: todo número vai para `DADOS.json` com fonte, URL e ano. Não publique sem
   créditos. Não comece vídeo enquanto a produção estiver pausada.
6. Ao terminar uma etapa ou mudar uma decisão, atualize `CANAL.md`/`docs/00-CONTEXTO.md` e o
   status em `projetos/README.md` para o próximo agente não depender de conversa.

---

## 8. O que **não** fazer

- Não renderizar nem "adiantar" vídeo enquanto a produção estiver pausada.
- Não usar `cv2.imwrite` para salvar quadros (falha em silêncio no caminho com acento "Padrão" —
  use `PIL`, como `mapa_kit.salvar`).
- Não publicar vídeos de referência de terceiros como se fossem nossos; eles são estudo.
  Os direitos autorais continuam dos respectivos canais (ver `CREDITOS-E-LICENCAS.md`).
- Não commitar caches (`__pycache__/`, `recursos/kit-mapa/dados/tiles_cache/`,
  `referencias/_intermediarios/`); o `.gitignore` já cobre.
- Não colocar segredos, cookies, tokens ou caminhos absolutos de máquina nos arquivos do repo.


---

## 9. Direção editorial v3 (26/12/2026)

O Arquivo 404 é entretenimento factual com perguntas visuais e mapas como interface narrativa. Brasil é uma âncora, não limite geográfico. O tom é curioso, provocativo e divertido; mistério/documentário permanece para histórias específicas. **Listas progressivas de cinco itens passam a ser o formato prioritário dos próximos lotes**, com microgancho de entrada e saída em cada item, sem transformar a lista em curiosidades soltas. Ver `CANAL.md` e `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`.

A estratégia combina listas com quiz, comparação, investigação, what-if, rota, ranking narrativo, mapa no tempo e escolha da audiência. Mapas devem alternar base, linguagem, forma e paleta; contorno dinâmico, mapas deslizantes/comparativos e destaque de região são parte do vocabulário visual. A validação continua dependente das métricas reais dos Shorts. O banco antigo em `referencias/youtube/outro-mapa/IDEIAS.md` foi preservado como acervo, não como limite editorial.

**Estado:** documentação editorial atualizada; nenhuma pauta foi aprovada para produção. A produção de vídeo continua pausada, sem render ou publicação.

## 10. Mapa Vivo — anti-repetição e ganchos múltiplos (26/12/2026)

Pedido do usuário: impedir repetição de mapas (inclusive zoom/corte disfarçados), tornar a cartografia mais dinâmica e aumentar ganchos. Entregue em `recursos/mapa-vivo/` v1.1.0: gate obrigatório do `plano_visual.json` (mapa/base ≤5,0 s contínuos; mesma base ≤2 aparições, 3ª só callback; look único; ≥2 eixos alterados por beat; contorno dinâmico + mapa deslizante/comparativo + destaque de região; gancho inicial ≤0,2 s; lacuna ≤3,2 s, meta 2,8 s; ≥3 ganchos/10 s; ≥5 tipos; CTA e payoff). Biblioteca de efeitos inclui máscaras/molduras, paletas, contorno progressivo, slider, painel/mapa deslizante, spotlight, radar, rotas e transições. Auditor de MP4 detecta fundos longos/repetidos; todos os entrypoints `render*.py` do modelo, Farroupilha (v1/v2) e Zerão (PT/EN) chamam `exigir_plano`, e os validadores do modelo/Farroupilha rodam gate + auditor. Autoteste aprovado em 26/12/2026. Auditoria do Zerão entregue: vídeo original reprovado; proposta v2 aprovada no plano, não renderizada. Listas progressivas de cinco itens são o formato prioritário, com microgancho por item. Produção continua pausada.
