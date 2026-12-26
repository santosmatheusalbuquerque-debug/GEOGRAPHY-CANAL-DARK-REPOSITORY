# BASE ARQUIVO 404 — método de produção de Shorts virais

> Síntese de tudo o que está nesta pasta: o plugin `edit-labs-ai` (GitHub `paullabs/edit-labs-ai`,
> branch `main` de 08/11/2026 — a cópia local é praticamente idêntica, com pequenos ajustes de Windows),
> o kit de mapas (`recursos/kit-mapa/`), as 4 referências de geografia (`time/REGUA_REFERENCIA.md`) e
> as 4 referências do Outro Mapa (`referencias/youtube/outro-mapa/`). **Leia este arquivo antes de qualquer
> vídeo; só abra os originais quando precisar de um detalhe.**

---

## 1. O que o plugin entrega (skills e quando usar)

| skill | para quê | relevante para nós? |
| --- | --- | --- |
| `edit-labs-ai` (porta de entrada) | perguntas, escolha de estilo, combinados | sempre |
| `colagem-historia` | curiosidade histórica em papel antigo, 20–32 s, sem voz, caneta vermelha | **sim** (fatos históricos leves) |
| `motion-arquivo` | "documentário de arquivo": narrado, 10 qps, câmera nunca para, cada palavra vira evento na tela | **sim** (histórias narradas, tom sério) |
| `explicador-vox` | "por que X acontece", 30–60 s, voz + legenda, papel creme → carvão na ação | **sim** (explicadores de mapa/fato) |
| `colagem-camadas` | o que tem "por dentro" (corpo, máquina), camadas 3D registradas | pouco |
| `motion-vox` | motion sobre talking head; legenda queimada, cutaways, B-roll | legenda e SFX reaproveitáveis |
| `corte-viral`, `decupagem-inteligente`, `time-motion` | cortar vídeos longos, bruto → master, time de 4 agentes | só se vier vídeo bruto |
| `referencias/` | banco de estilos (vox-clean, documentario-dramatico, gravura-bw-acento…), paletas, regras de design | consulta |

Ficha mais próxima do tom **dark**: `referencias/fichas-de-estilo/documentario-dramatico.md` (foto P&B granulada em
moldura de negativo, papel de jornal, um único vermelho `#C35853` só para anotação; corte ~2,75 s; deriva lenta de
câmera). Não misturar com `colagem-documental` (colorida) nem `colagem-barroca` com `vox-clean`.

## 2. Estilo do Arquivo 404 (decisões do canal)

- **Nicho:** acontecimentos históricos e fatos curiosos, o **mapa é o palco** de todo vídeo.
- **Tom dark:** satélite escurecido (oceano #0B1F3A–#183056 ou preto), papel carvão #232325 / #121212 nas
  passagens dramáticas, vinheta, grão leve; **um único acento saturado** (vermelho ou amarelo) na ação.
- **Voz:** Antonio (pt-BR masculina), grave, ritmo de documentário. Voz −16 LUFS, trilha ~18 dB abaixo com ducking,
  efeitos 15–19 dB abaixo da voz, **master −14 LUFS, true peak ≤ −1,2 dBTP**.
- **Sem voz (opcional):** master ≈ −20 LUFS (sem voz, mais baixo).
- **Watermark:** @arquivo404 no topo, pequena.
- **Saída:** 1080×1920, 30 fps, H.264 yuv420p, faststart.
- **Duração-alvo:** 30–50 s (história), até ~70 s no formato "cada estado/cada país".

## 3. Gatilhos e "fontes de dopamina" → regras de produção

O plugin é honesto: não existe "zoom a cada 2 s = dopamina". O que se mede é comportamento. Traduzido para a
prática (fonte: `corte-viral/docs/02-psicologia-do-feed.md`, `01-principios.md`, `05-regras-de-selecao.md`):

| gatilho | regra prática | métrica-alvo |
| --- | --- | --- |
| **Orientação imediata** | âncora no quadro 0: mapa + pergunta ou número (nossas refs: legenda/título em **≤ 0,2 s**) | orientação 0–1,5 s |
| **Lacuna específica de informação** | pergunta concreta ("qual país ninguém quer?") e não suspense vago ("você não vai acreditar…") | promessa até ~2,5 s |
| **Primeiro valor** | recompensa parcial antes do payoff (1º número, 1º mecanismo) | até 6 s (rápida) / 8 s (contradição) / 12 s (história) |
| **Microprogressão** | um evento novo na tela a cada 0,2–0,6 s; novo beat semântico a cada 3–7 s (história: 5–10 s) | `max_seconds_without_new_value` baixo |
| **Surpresa coerente** | virada que muda o modelo mental **e é explicada** (mecanismo + prova) | mecanismo presente |
| **Stakes / relevância** | "meu país / meu estado / eu" aparece; consequência real (risco, perda, dinheiro, identidade) | stakes claros até 5 s |
| **Números como evento** | contador subindo dentro do plano (ref 04: % sobe 248 → 2568%), carimbo de número, comparação ("1 vs 0,9 Chile") | 1 número por plano |
| **Fluência de processamento** | frases curtas, 1 ideia por beat, legenda 2–4 palavras com palavra atual em amarelo, no máximo 3 cores vivas | dívida de contexto baixa |
| **Fechamento** | final que paga a promessa: resposta + carimbo, **callback ao início** ("Burro, né?") ou CTA de comentário ("COMENTA AÍ!") | closure alto |
| **Valor social (compartilhar)** | conteúdo que ensina, surpreende, gera debate ("meu estado seria uma potência?") | pergunta pessoal no fim |

**Nunca** (o que não funciona mesmo parecendo estimulante): começar com "fica até o final", cortes a cada 0,5 s sem
mudança de sentido, legenda arco-íris, esconder a resposta óbvia, logo longo, fade-in, zoom de 0,3 s, câmera que vai
e volta, master clipando.

**Estruturas válidas de gancho:** `Answer first` (resposta → mecanismo → prova → implicação),
`Answer preview` (parte da resposta → pergunta restante → mecanismo → resposta completa), `Stakes first`
(consequência → contexto mínimo → escalada → resolução — a melhor para história).

## 4. Régua visual medida das referências (o que copiar)

De `time/REGUA_REFERENCIA.md` e `referencias/youtube/outro-mapa/ANALISE.md`:

1. Gancho gráfico em ≤ 0,2 s (título, mapa, pergunta no quadro 0).
2. **Um mundo só, câmera viajando** no mapa (refs 01 e 02: zero cortes em 78–122 s; ritmo por zoom/pan e gráficos
   que trocam, 0,3–0,9 por 10 s). Se passar de ~30 s num mundo só, trocar câmera a cada frase.
3. Explicador com bloco: plano mediano ~2,4 s, corte seco só quando muda assunto/piada.
4. Densidade fora a legenda: mediana 2–4, máximo 5–7 elementos; "poluído" = peso igual em tudo.
5. Legenda: um tamanho (52–66 px), 2–4 palavras, palavra atual em amarelo, centro-inferior (y ≈ 1440–1500;
   padrão motion-vox: bloco ~0,70H, corte seco, sem animação de entrada, ênfase rara — 2 por vídeo).
6. Título 2–2,5× a legenda (75–145 px), um por bloco, no topo; texto de apoio preso ao objeto.
7. Cor por bloco, não arco-íris (ref 01: 80% escuro + 3 acentos).
8. Mapa: Brasil/país com contorno grosso colorido; estado visitado em laranja carimbado (#E8912B); Chile raso
   vermelho; números gigantes Anton/Bebas com contorno preto.
9. Fecho: callback ou pergunta pessoal (gera comentários — ref 02: 3,8 mil).
10. Som: −14,5 a −15,3 LUFS com voz; o contraexemplo (04) clipa a −9,7 LUFS.

Margens seguras Shorts: x 80–960, y 260–1420 (topo ~220 px e base ~420 px livres); legenda em y ≈ 1320–1500.

## 5. Pipeline de produção (ordem obrigatória)

1. **Ganchos:** 5 opções de uma linha (caso real e absurdo, ≤ 14 palavras; teste: os 3 s prendem sem som?). Usuário escolhe.
2. **Roteiro com fontes:** cada afirmação com 2 fontes (museu, universidade, enciclopédia, jornal sério) ou a
   primária; número disputado usa "≈"; mito ganha frase que continua verdadeira ("ajudou a popularizar"). Saída:
   `projetos/<slug>/roteiro.md` + `FONTES.md`/`CREDITOS.md`. 👤 aprova.
3. **Estilo:** 1 principal + no máximo 1 de apoio (brief em `referencias/modelo/BRIEF_DE_ESTILO_modelo.md`).
4. **Quadro-chave:** 1 quadro no estilo final (kit de mapas, `ss=2`). 👤 aprova antes de qualquer render grande.
5. **Peças/assets:** mapa (tiles EOX/Esri + Natural Earth), imagens reais (Commons, Met CC0, Smithsonian, Wellcome,
   LOC, NASA). Lista com origem, licença, tamanho → 👤 "pode" para baixar.
6. **Voz:** Antonio (TTS gera com "pode" e custo antes, ou narração já pronta) → transcrição palavra a palavra
   (faster-whisper) → cada evento cai na palavra que o dispara (imagem chega −0,18 s antes da palavra).
7. **Cena/motion:** mapa animado com zoom/pan por keyframes, contadores, carimbos, carimbo cai na batida da trilha.
8. **Quadros de conferência:** folha a cada 1,5 s respondendo: entende? algo estranho? algo pequeno demais? algo
   cortado na margem? o plano tem ação? a ordem conta a história? 👤 aprova a folha.
9. **Som:** trilha + efeitos medidos (não escutados — escuta humana é pendente).
10. **Legenda e créditos por último** (depende do corte final da fala). Palavrão mascarado (`p*rra`).
11. **Render + verificação** (duração, LUFS, pico, sincronia) → `entrega/` + `CREDITOS.md` com a linha pronta para
    a descrição (EOX CC BY 4.0, IBGE, Banco Mundial etc.).

## 6. Mapa (nosso diferencial)

- Kit: `recursos/kit-mapa/mapa_kit.py` (Camera.enquadrar, pintar_satelite eox/esri com cache, desenhar_geometrias,
  texto, legenda, salvar — **sempre PIL, nunca cv2.imwrite** por causa do acento no caminho). Python:
  `C:\Users\Mathe\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe`. Guia: `recursos/kit-mapa/LEIA.md`.
- Fontes OFL prontas: `recursos/fontes/` (Anton, Bebas Neue, Oswald, Montserrat, Inter).
- Regras de mapa (REGRAS.md §5): "um mundo só, com a câmera viajando; alfinete numerado e o painel brota dele; 'o
  dobro' vira uma pilha-fantasma sobre a menor; o rótulo vale por frase". Números sempre em km² oficiais, nunca pixel.
- **Padrão visual v2 (feedback do Matheus, 26/12/2026):** não repetir o mesmo mapa, a mesma cor e o mesmo cenário
  parado. Template pronto: `recursos/template-short/` (render.py + audio.py + LEIAME.md). Regras: cenário trocado a
  cada ≤ 5 s (alternar político blueprint ↔ satélite global ↔ satélite local z8–10); grade de cor por fase (ouro,
  sangue, frio); câmera sempre viva (deriva + punch-in + shake); pelo menos 2 elementos "interativos" por ato (alvo
  pulsante, tooltip, clique, radar, rota animada, setas de fluxo). Ferramentas próprias do projeto: `ferramentas/.venv`
  e `ferramentas/bin/ffmpeg.exe` (não depender do venv-mapa, bloqueado pelo sandbox do AppData).

## 7. Material e licenças

- Pessoa real e nomeada: **só foto real licenciada**; nunca gerar rosto real. Pessoa anônima pode ser gerada, sem rosto.
- Aceitos: domínio público, CC0, CC BY (crédito obrigatório), CC BY-SA (crédito; derivado fica BY-SA).
- **Nunca:** NC, ND, "fair use", sem licença clara, IA no lugar de pessoa/objeto histórico, Gallica (BnF cobra uso
  comercial), British Museum (CC BY-NC-SA).
- Fotos de época, jornais, mapas antigos e objetos concretos > texto. Clip-art chapado "parece aula".

## 8. Comandos (Windows, PowerShell, caminho com espaços)

```powershell
$PL = (Resolve-Path .opencode/edit-labs-ai).Path
& "$PL/bin/editlabs-verificar.cmd"
& "$PL/bin/clpy.cmd" "<script>.py"          # motor de colagem
& "$PL/bin/mvpy.cmd" "<script>.py"          # motion-vox / motion-arquivo (tem faster_whisper)
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
```

## 9. Combinados com o usuário (valem sempre)

Perguntar pouco (máx. 3–4 múltipla escolha, recomendada primeiro, sem repetir o que já foi respondido — guardar em
`CANAL.md`). Gastar crédito só com "pode" explícito e custo antes; "segue" não autoriza. Não apagar nada (vai para
`_removidos/`). Fps, codec, níveis e margens são decisão técnica nossa.
- **Economia de tokens (pedido do Matheus, 26/12/2026, vale sempre):** reduzir ao máximo o número de tarefas/tool
  calls — juntar comandos, rodar tudo localmente (venv próprio + ffmpeg + tiles), não reler arquivos já vistos, não
  re-verificar o que já foi verificado, não refazer renders sem pedido. Preferir saldo diário da conta antes dos
  créditos (ajuste do lado da conta: suporte help.manus.im).

## 10. Pendências

- [ ] Segundo diretório de referência (GitHub) que o usuário vai enviar — analisar e integrar aqui.
- [ ] Confirmar @ oficial do canal.
- [ ] Modelo de voz/TTS para o Antonio (narrações existentes só do Bir Tawil).
