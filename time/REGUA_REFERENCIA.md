# RÉGUA DE REFERÊNCIA — 4 Shorts de geografia/história (referencias/)

Lido em 25/12/2026. Arquivos em `referencias/` (não alterados). Quadros em `time/ref_quadros/`
(`NN_folhaK.jpg` = 1 quadro/s; `NN_gancho_folha1.jpg` = 4 quadros/s nos 3 primeiros s; 04 em 2 q/s).
Scripts em `time/ref_scripts/`. Medidas numéricas em `ref_quadros/cortes.json`, `movimento.json`,
`cor_texto.json`, `onset.json`.

## Como cada número foi medido

| grandeza | método |
| --- | --- |
| cortes | ffmpeg `select='gt(scene,0.30)'` + 2ª passada sensível (0,18, pico local) em 03; em 04 os cortes de 1 quadro a 60 fps foram achados por diff de quadro (`movimento.py`), porque o scene do ffmpeg perdeu 7 de 11 |
| duração de plano | intervalos entre cortes + início/fim |
| densidade / respiro | **contagem visual** em folha de contato (amostra de 10 quadros por vídeo; 01/02/03 a 1 q/s, 04 a 2 q/s). Conta elementos gráficos **fora a legenda** (título, balão, carimbo de ano, rótulo, ícone, pin). Margem de erro ±1 |
| texto | altura de linha em px normalizada para largura 1080 (máscara de cor) + leitura das folhas |
| cor | HSV médio por quadro (amostra 0,5 s) + k-means k=6 sobre 400 quadros reduzidos |
| som | ffmpeg `ebur128=peak=true` (integrado, LRA, true peak) + RMS por segundo (`astats`, 8 kHz mono) |
| fala | não transcrita localmente (sem modelo de whisper em cache; nada baixado). 03 tem VTT do YouTube em `referencias/legendas/`. **Escuta humana pendente em todos** |

---

## Tabela 1 — Ritmo, texto e cor (medido)

| | **01 Burros** (Professor Bigodão) | **02 Transnístria** (Código Fronteira) | **03 E se o Brasil saísse navegando** (Por Trás da Coisa) | **04 Countries that Expanded** (Austro-Canadian Editz) |
| --- | --- | --- | --- | --- |
| duração / formato | 78,2 s · 1080×1920 · 30 fps | 121,7 s · 1080×1920 · 30 fps | 59,8 s · 1080×1920 · 30 fps | 18,3 s · 1440×1920 · 60 fps |
| cortes duros | **0** | **0** | 15 (score ≥0,30) / 18 (sensível) | 11 |
| cortes por 10 s | 0 | 0 | **2,5–3,0** | **6,0** |
| duração de plano | 1 plano de 78 s (câmera viaja no mapa) | 1 plano de 122 s (câmera viaja no mapa) | média 3,15 s · mediana **2,4 s** · mín 1,4 · máx 10,1 (bloco "quebra-cabeça", 26,6–36,7 s) | média 1,53 s · mediana **1,19 s** · mín 1,05 · máx 2,37 |
| trocas bruscas de câmera/gráfico | 2 picos (26,8 s; 37,8 s) = 0,3/10 s | 11 picos (29,0; 30,4; 42,9; 46,6; 54,3; 56,5; 63,2; 84,3; 100,6; 107,4…) = 0,9/10 s | — | junto com os cortes |
| 1º evento gráfico | **0,00 s** (legenda "DESSE" + balão "Me achas burro, ó pai?" já no quadro 0) | **0,10–0,20 s** (legenda "EXISTE UM PAÍS") · pin "?" 0,70 s · logo do canal 2,63 s | **0,00 s** (título "E SE O BRASIL SAÍSSE NAVEGANDO?" 2 linhas + mapa com personagens) · "CRACK!" 1,20 s · sorriso 2,0 s · chapéu do Brasil 2,6–2,8 s | **0,00 s** (bandeira no território) · nome "GERMANY" 0,03 s · "Lost: 12,4%…" 1,20 s |
| gancho (o que se vê) | pergunta irônica em balão + **zoom-out** de Ibéria para o mundo inteiro em ~2 s: "desse tamaninho conquistou tudo isso" | mapa da Europa + legenda pergunta; pin "?" cai na Transnístria; a seguir ícones (presidente, exército, moeda…) | pergunta escrita no topo + rachadura "CRACK!" no mapa e chapéu de capitão: o "e se" acontece na tela | lista rápida: bandeira + nome + "Lost: X% of Territory" (Alemanha → Marrocos → Cazaquistão) |
| densidade fora a legenda (mediana / máx) | **4 / 7** (bolas + balão + ano + rótulos; pico em 12 s, 31–32 s, 36–37 s) | **3 / 7** (pico 6–9 s: 5 ícones + pin; 50 s: "PÂNICO!" + bonecos) | **3 / 5** (título + 1–3 elementos) | **2 / 3** (bandeira + nome + %) |
| respiro (só base + legenda) | ≈0–5 % (carimbo de ano presente de 12 s ao fim) | ≈5 % (30, 73, 85 s) | ≈5–10 % | 0 % |
| texto: palavras por elemento | 2–4 (legenda karaokê, 2 linhas) | 2–4 (legenda karaokê, 1–2 linhas) | 1–4 (legenda karaokê) | nenhuma legenda de fala; nome do país + "Lost/Gained: N% of Territory" |
| texto: tamanhos | legenda 62–66 px (2 linhas, y≈0,90–0,95); balões, carimbo de ano e rótulos de mapa ≈30–45 px (estimados na folha) | legenda 54–56 px; título de topo **≈75 px, com brilho** (medido em "TRANSNÍSTRIA", 18 s); rótulos de ícone **≈19–21 px (minúsculos)** | legenda 52 px; título topo 2 linhas ≈140 px de bloco (≈2,5× a legenda); rótulos de estado ≈30–35 px (estimados) | nome **116 px** branco, caixa alta, topo; subtítulo vermelho/verde ≈50–78 px |
| texto: posição | legenda centro-inferior; balões presos às bolas; ano fixo no canto sup. esq.; rótulos sobre o território | legenda centro-inferior; títulos no topo; ícones em fileira no alto | título topo (2 linhas), legenda centro-inferior; rótulos colados nas formas | nome no topo, subtítulo logo abaixo; nada embaixo (fora marca d'água) |
| cor: brilho / saturação / massa escura | 63,9 / 130 / **80 % escuro** | 119 / 135 / 15 % | **202 / 172 / 5 %** (claro e saturado) | 114 / 117 / 32 % |
| cor: paleta dominante (k-means) | #0b1a20 36 %, #1f2f36 36 %, #44423f 18 % | #7c8249 40 %, #4d5f35 24 %, #19556f 15 %, #132f37 12 % | #2291e5 38 %, #e5ab45 20 %, #dad9cd 13 %, #2ea349 11 %, #564b97 9 % | #4c5233 26 %, #697c61 25 %, #0c1e23 23 %, #b4a66d 11 %, #eae8e5 8 %, #ac1b25 6,5 % |
| cor: acentos | vermelho (território Espanha), amarelo (palavra atual), verde (Portugal), branco | vermelho (destaque/"NÃO EXISTE"), amarelo (palavra atual), bandeiras (vermelho/verde) | blocos de fundo planos que trocam por piada: azul-mar → laranja (Minas) → roxo (Bolívia) → verde (3 cm) → azul-escuro (relógio) | vermelho (perdas) / verde (ganhos) sobre mapa oliva; bandeiras | 
| movimento/câmera | câmera **voa no mapa** (zoom-out 0–2 s; depois pan/zoom por região); rotas desenhadas; bolas andam/pulam | câmera voa no mapa + zoom-in forte em TIRASPOL (30–38 s); efeitos: "rebobinar" (39 s), congela com gelo (62 s), zoom-out (73 s) | corte duro + fundo radial de cor; onomatopeias "CRACK!", "CLAC!", "CLIQUE!"; objetos entram (chapéu, velocímetro, calendário, relógio girando 55–57 s) | corte duro a cada ~1,2 s com zoom/rotação no território; **bandeira troca no meio do plano** (1,2 s); **território perdido vira branco** (Marrocos 4,0–4,7 s); **% conta subindo dentro do plano** (Chad 248 % → 2568 % em 16,5–17,5 s); nome deforma em morph (2,25 s) |
| transições | nenhuma; troca por mudança de câmera e de gráfico | nenhuma hard cut; 3 efeitos de transição (rebobinar, gelo, zoom-out) | corte seco (15–18) | corte seco + morph do título |
| som: integrado / LRA / true peak | −14,7 LUFS / 1,8 LU / −1,5 dBFS | −14,5 / 2,9 / −1,4 | −15,3 / 1,8 / −4,2 | **−9,7** / 3,8 / **+0,5 (clipa)** |
| som: RMS por segundo | ~−18 ± 2 dB, contínuo; último s cai a −42 | ~−17,6 ± 2 dB | ~−18,5 ± 2 dB | −17 dB em 0–8 s → **−8 dB de 9,4 s ao fim (+8 dB de golpe)** |
| som: voz / trilha / efeitos | fala inferida pela legenda e pelo balão; trilha contínua. Efeitos: **não medidos** | fala inferida pela legenda; trilha contínua. Efeitos: **não medidos** | **fala confirmada** (VTT do YouTube, 60 s, 2–5 palavras por cue); trilha contínua | sem legenda: **hipótese de só trilha** (RMS sem valas de fala). Efeitos: **não medidos** |

---

## Tabela 2 — O que cada uma ensina

| ref | ideia central | mecânica de gancho | o que ela faz que dá para copiar | fraqueza medida (não copiar) |
| --- | --- | --- | --- | --- |
| **01 Burros** | país pequeno que ficou gigante | pergunta em balão + zoom-out revelador; volta no fim ("Burro, né?") | mundo único (mapa) onde a câmera viaja; rotas desenhadas; carimbo de ano; balões presos ao personagem; callback no fecho | 1 plano contínuo de 78 s sem pausa; quase sem respiro; rótulos ~30 px |
| **02 Transnístria** | país que existe mas não é reconhecido | "existe um país que tem presidente, exército, moeda…" com pin "?" caindo no mapa | ícones em fileira que **desaparecem** ("pendência → não existe"); comparação de tamanho com o DF; título grande com brilho; fecho com pergunta + "COMENTA AÍ!" | rótulos de ícone 19–21 px (abaixo de qualquer mínimo); títulos com brilho pesado; 122 s |
| **03 E se o Brasil…** | "e se…?" com callback (Minas sem mar) | pergunta escrita no quadro 0 + o "e se" acontecendo (CRACK! + chapéu) em 1,2–2,8 s | fundo plano que troca de cor por piada; título fixo no topo por bloco; onomatopeia como prova da ação; callback repetido como bordão | desenho vetorial chapado; 1 corte a cada 2,4 s (mais lento que 04); personagens com olhos (não usar como material) |
| **04 Countries that Expanded** | quem mais ganhou/perdeu território | número na tela ("Lost: 12,4%") já em 1,2 s; 12 países em 18 s | corte a cada 1,2 s; bandeira preenchendo território; **território perdido em branco**; contador de % subindo no plano; 1 nome + 1 número por plano | loudness −9,7 LUFS com true peak +0,5 dB (clipa); 60 fps sem necessidade; sem contexto humano |

---

## O que faz parecer profissional (regras com quadro de prova)

1. **Gancho gráfico em ≤ 0,2 s**: legenda, título ou bandeira já no quadro 0–0,2 s. Prova: `01_gancho_folha1.jpg` 0,00 s; `02_onset_folha1.jpg` 0,10–0,20 s; `03_onset_folha1.jpg` 0,00 s; `04_gancho_folha1.jpg` 0,03 s.
2. **Um mundo só, câmera viajando** (mapas): 01 e 02 têm **zero cortes duros** em 78 e 122 s; o ritmo vem de zoom/pan e de gráfico que troca (0,3–0,9 picos/10 s). Prova: `01_folha1.jpg` 0–5 s; `02_folha1.jpg` 11–19 s.
3. **Lista/edição rápida: 6 cortes por 10 s, plano mediano 1,2 s** (04). Prova: `04_folha1.jpg` (cortes em 1,15 · 2,2 · 3,5 · 4,67 · 5,85 · 7,03 · 8,23 · 9,4 s).
4. **Explicador com bloco: 2,4 s por plano, corte seco só quando muda o assunto/piada** (03, 19 planos). Prova: `03_folha1.jpg` 4,3 s (1º corte), 10,7 s, 12,6 s.
5. **Densidade fora a legenda: mediana 2–4, máximo 5–7**. Acima de 5 elementos simultâneos só em piada pontual (02 em 6–9 s e 50 s; 01 em 12 s e 31–32 s). Prova: folhas 01/02/03.
6. **Legenda = 1 tamanho só, 52–66 px, caixa alta, 2–4 palavras, palavra atual em amarelo, centro-inferior** nos três vídeos com fala. Prova: `01_folha1.jpg` 14 s; `02_folha1.jpg` 7 s; `03_folha1.jpg` 29 s.
7. **Título hierárquico: 2–2,5× a legenda** (75–145 px), um por bloco, no topo, e o texto de apoio preso ao objeto (rótulo em cima do território, balão na boca da bola, carimbo de ano no canto). Prova: 02 `02_folha1.jpg` 15–16 s; 03 `03_gancho_folha1.jpg` 0 s; 01 `01_folha1.jpg` 12–19 s.
8. **Cor por contraste de bloco, não por arco-íris**: 01 é 80 % escuro com 3 acentos; 03 é claro/saturado (brilho 202) e troca o fundo inteiro por piada (laranja→roxo→verde). Prova: `03_folha1.jpg` 11 s / 13 s / 15 s / 51 s.
9. **O número é evento**: em 04 o "%" sobe dentro do plano (Chad 248 → 2568 % em 16,5–17,5 s); em 02 o "370.000 HABITANTES" e o "DF 5.790 km²" entram como carimbo. Prova: `04_folha2.jpg` 16,5–18 s; `02_folha1.jpg` 25–29 s.
10. **Fecho que volta ao início** (01: balão "Burro, né?" em 77 s; 03: "E MINAS? CONTINUA SEM MAR" em 58–59 s) **ou CTA de comentário** (02 em 121 s: "VAI SOBREVIVER… OU SUMIR DO MAPA?" + "COMENTA AÍ!"). Prova: folhas finais.
11. **Nível de som de Short: −14,5 a −15,3 LUFS, true peak abaixo de −1 dB** (01, 02, 03). O 04 (−9,7 LUFS, +0,5 dBTP) é o contraexemplo.

## Sinais de amador a evitar neste vídeo

- Rótulo de ícone minúsculo (02 usa 19–21 px) — abaixo de 50 px não entra.
- Título com brilho pesado (glow) em todas as cenas (02) — vira cara de canal amador.
- Mais de 5 elementos fora a legenda no mesmo quadro (01 em 12 s e 31–32 s; 02 em 7 s e 50 s).
- 1 plano de 78–122 s sem respiro: se o vídeo passar de ~30 s num mundo só, trocar câmera a cada frase (regra: 2–4 eventos por frase).
- Master clipando (−9,7 LUFS / +0,5 dBTP como no 04).
- Desenho vetorial chapado com olhos (03) — serve como ritmo/estrutura, **não** como material.
- Legenda entrando antes do motion/som fecharem (ordem do plugin) — as 3 refs com legenda usam karaokê, então a legenda depende do corte final.

## Hipóteses (não medidas)

- Que 01 e 02 tenham narração: inferido da legenda karaokê e do balão; não transcrito, não ouvido.
- Que 04 seja só trilha: RMS uniforme e sem legenda sugerem; não confirmado.
- Que o "boil" (tremida de desenho) de 03 seja ~3–4 qps: visto nas folhas, não medido.
- Efeitos sonoros por 10 s: não medidos em nenhum (escuta humana pendente).
- Que o gancho de 01 funcione "sem som": só dá para afirmar que o quadro 0 já tem balão e legenda legíveis (imagem prende); o teste de 3 s sem som não foi feito.
