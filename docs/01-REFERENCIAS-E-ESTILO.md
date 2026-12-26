# 01 — Referências, estilo e régua de qualidade

> Este doc resume o que foi aprendido com **dois conjuntos de referências** e como isso vira o
> estilo dos nossos vídeos. Os arquivos canônicos, com todos os números e fichas, são:
> - **Conjunto A (geografia/Shorts)** — [`referencias/youtube/outro-mapa/ANALISE.md`](../referencias/youtube/outro-mapa/ANALISE.md)
>   e [`IDEIAS.md`](../referencias/youtube/outro-mapa/IDEIAS.md); mídia em `referencias/youtube/outro-mapa/`.
> - **Conjunto B (régua medida de 4 Shorts)** — [`time/REGUA_REFERENCIA.md`](../time/REGUA_REFERENCIA.md);
>   mídia em `referencias/01..04 - *.mp4`; folhas em `time/ref_quadros/`.
> - **Identidade e tom do canal** — [`CANAL.md`](../CANAL.md) (Arquivo 404, entretenimento factual com mapas, tom curioso/provocativo; modo documental quando a pauta pedir).

---

## 1. Conjunto A — as 4 referências de geografia (o playbook)

| Ref | Título / canal | Link | Views / likes | Duração / formato | O que ensina |
|---|---|---|---|---|---|
| 1 | "Até onde o Brasil iria se fosse fininho como o Chile?" — **Outro Mapa** | https://www.youtube.com/shorts/9w-Stz0gyyI | 516.890 / 8.342 | 46 s · 1440×2560 · 30 fps | What-if em satélite escuro, câmera contínua sem corte, contador gigante, payoff "1 vs 0,9 Chile" |
| 2 | "Qual foi o NOME DE BEBÊ mais registrado em CADA ESTADO do Brasil em 2025?" — **O Mundo Contou** | https://www.youtube.com/shorts/2EcywthNRsE | 1.298.487 / 43.762 (3,8 mil comentários) | 87 s · 1080×1920 · 30 fps | Lista "em cada estado": o espectador procura o próprio estado, carimbo acumulativo, quebra de padrão como clímax, pergunta final |
| 3 | "Por Que o Chile Virou um Meme?" — **Zrekun** | https://www.youtube.com/shorts/I1Ut4DOyVmk | 1.894.610 / 27.897 | 28 s · 1080×1920 · 60 fps | Explicador de trend/meme em rajada, palavras-chave em amarelo na legenda, 60 fps, cortes rápidos |
| 4 | "Chile Tenta Dominar o Brasil e é Dominado! (Pt.02)" — **PapakixzCountryballs** | https://www.youtube.com/shorts/VRgWXeYjcT4 | 2.547.578 / 69.268 | 40 s · 720×1280 · 25 fps | Countryball narrativo, série em partes, mapa como tabuleiro, humor de rivalidade (mas o ref tem áudio clipado e 720p — não copiar) |

### As 7 leis que os 4 têm em comum
1. **Promessa visual nos primeiros 2 s** — mapa na tela + pergunta já no frame 0.
2. **Uma ideia só, levada ao extremo** — o vídeo inteiro é a resposta a uma pergunta.
3. **O mapa é o palco** — satélite real ou mapa vetorial; o Brasil é protagonista; o Chile é o "fininho".
4. **Números na tela dão crédito** — contadores gigantes, carimbos, comparações ("1" vs "0,9").
5. **O espectador se procura no mapa** — "meu estado aparece?", "meu país é o mais forte?".
6. **Payoff visual + pergunta/CTA no fim** — o resultado surpreende e fecha com pergunta ou cutucada.
7. **Som contínuo** — voz didática + trilha sem silêncio, volume constante.

### Os 4 "motores" de pauta (ver `IDEIAS.md` para 20 ideias prontas)
| Motor | Pergunta-tipo | Formato | Ref de origem | Piloto sugerido |
|---|---|---|---|---|
| **A — "E se…?"** | "Se o Brasil fosse/espremesse/cavasse…?" | 35–50 s, câmera contínua, satélite escuro, contador | Ref 1 | **A1** túnel até o outro lado da Terra |
| **B — "Qual é o X em cada estado?"** | "Qual o X mais … de cada estado?" | 50–75 s, satélite carimbado, ordem geográfica N→CO→NE→S→SE, quebra de padrão | Ref 2 | **B1** cada estado fosse um país |
| **C — "Por que virou meme?"** | "Por que X é meme?" | 28–35 s, 60 fps, rajada de exemplos próprios, palavra-chave amarela | Ref 3 | **C1** "Por que o Acre não existe?" |
| **D — countryball/rivalidade** | "X tenta dominar Y…" | 35–45 s em partes, mapa tabuleiro, bolas com bandeira | Ref 4 | D1–D3 em `IDEIAS.md` |

> Este conjunto é um acervo de referências, não a identidade inteira do canal. O primeiro Short publicado do **Arquivo 404** foi **Farroupilha v1**; **Bir Tawil** permanece como rascunho antigo. A estratégia atual está em `docs/04` e o sistema de pauta em `docs/05`.

---

## 2. Conjunto B — a régua medida dos 4 Shorts de referência

Medições em `time/REGUA_REFERENCIA.md` e `time/ref_quadros/*.json` (scripts em `time/ref_scripts/`).
Referências: **01 Burros** (Professor Bigodão, 78,2 s), **02 Transnístria** (Código Fronteira,
121,7 s), **03 E se o Brasil saísse navegando** (Por Trás da Coisa, 59,8 s), **04 Countries that
Expanded Over Time** (Austro-Canadian Editz, 18,3 s, 60 fps).

### O que os números mostram
| Grandeza | 01 Burros | 02 Transnístria | 03 E se o Brasil… | 04 Countries that Expanded |
|---|---|---|---|---|
| Cortes duros | **0** | **0** | 15–18 | 11 (a cada ~1,2 s) |
| Câmera | voa no mapa | voa no mapa + zoom fortíssimo | corte + fundo plano colorido | corte + zoom/rotação |
| 1º evento gráfico | 0,00 s | 0,10–0,20 s | 0,00 s | 0,03 s |
| Densidade fora a legenda (mediana/máx) | 4 / 7 | 3 / 7 | 3 / 5 | 2 / 3 |
| Legenda | 62–66 px, 2 linhas, centro-inferior | 54–56 px, 1–2 linhas | 52 px, 2 linhas | sem legenda de fala |
| Título | balões/ano 30–45 px | topo ≈ 75 px com brilho | topo 2 linhas ≈ 140 px | nome 116 px |
| Loudness / true peak | −14,7 LUFS / −1,5 dBFS | −14,5 / −1,4 | −15,3 / −4,2 | **−9,7 / +0,5 (clipa!)** |
| Cor | 80 % escuro, 3 acentos | paleta oliva/vermelho | claro e saturado; fundo troca por piada | oliva + vermelho/verde |

### As 11 regras do "que faz parecer profissional" (com prova em `time/ref_quadros/`)
1. **Gancho gráfico em ≤ 0,2 s**: legenda, título ou bandeira já no quadro 0.
2. **Um mundo só, câmera viajando** (mapas): zero cortes duros em 78 s e 122 s; ritmo por zoom/pan
   e gráfico que muda (0,3–0,9 picos por 10 s).
3. **Lista/edição rápida: ~6 cortes por 10 s, plano mediano de ~1,2 s** (ref 04).
4. **Explicador com bloco: ~2,4 s por plano**, corte seco só quando muda o assunto/piada (ref 03).
5. **Densidade fora a legenda: mediana 2–4, máximo 5–7**; acima de 5 só em piada pontual.
6. **Legenda = um tamanho só, 52–66 px, caixa alta, 2–4 palavras por linha, 2 linhas no máximo**,
   palavra atual/destaque em amarelo, centro-inferior.
7. **Título hierárquico: 2–2,5× a legenda** (75–145 px), um por bloco, no topo; texto de apoio preso
   ao objeto (rótulo sobre o território, balão na boca da bola, carimbo de ano no canto).
8. **Cor por contraste de bloco, não arco-íris**: base escura + poucos acentos, ou fundo saturado
   que troca inteiro por piada.
9. **O número é um evento**: o contador sobe/desce dentro do plano (ex.: % subindo); o número entra
   como carimbo, não como texto parado.
10. **Fecho que volta ao início ou pergunta que gera comentário** (callback / CTA explícito).
11. **Som de Short: −14,5 a −15,3 LUFS, true peak abaixo de −1 dB** (o ref 04 é o contraexemplo).

### Sinais de amador a evitar
- Rótulo minúsculo (19–21 px); **abaixo de 50 px não entra** em texto de apoio.
- Glow/brilho pesado em todas as cenas (cara de canal amador).
- Mais de 5 elementos fora a legenda no mesmo quadro.
- Um plano de 78–122 s sem respiro: se passar de ~30 s num mundo só, troque de câmera/foco a cada
  frase (regra: 2–4 eventos por frase).
- Master clipando (−9,7 LUFS / +0,5 dBTP).
- Desenho vetorial chapado com olhos (ref 03) — serve de ritmo/estrutura, não de material.
- Legenda antes do motion/som fecharem (a legenda é a última etapa).

---

## 3. Kit de estilo (o que usar na prática)

> O `CANAL.md` define o **tom** do Arquivo 404: mapa escurecido, trilha sombria, narração séria,
> história/curiosidade. O kit abaixo (extraído das refs e consolidado em `ANALISE.md` §4) é a
> **técnica**: saída, paleta, tipografia, vocabulário visual, ritmo, som e créditos. O quadro-chave
> de cada vídeo adapta o kit ao tom dark e precisa ser aprovado pelo usuário antes do render.

### 3.1 Saída
- **1080×1920 (9:16), 30 fps** (60 fps só em vídeo de meme/trend).
- **Duração-alvo:** 28–40 s para what-if/história curta; 40–50 s what-if com jornada; 50–70 s
  "cada estado"; 28–35 s meme/trend; 35–45 s countryball.
- **Margens seguras:** topo ~220 px e base ~420 px livres (UI do Shorts); legendas a ~75–80 % da
  altura (`y ≈ 1440–1540`), 2 linhas no máximo. O mapa ocupa o centro.
- **Ritmo de fala:** 170–192 palavras/min (≈ 2,8–3,2 palavras/s); frase curta = batida visual.

### 3.2 Paletas (das refs; cores em `mapa_kit.py`)
| Estilo | Fundo | Destaques | Texto |
|---|---|---|---|
| **Satélite escuro** (what-if) | oceano `#0B1F3A`–`#183056` + terra de satélite | Brasil verde `#3E8E4E` + contorno amarelo `#FFD400`; Chile contorno `#FF6B57` | branco, amarelo `#FFD400`, laranja `#FF9F1C`; contorno preto |
| **Satélite carimbado** (cada estado) | oceano petróleo `#0A2A38`–`#123A47` | estado visitado laranja `#E8912B` + contorno branco; título neon rosa `#FF4D8D` | estado branco; nomes `#FFD400`; contorno preto |
| **Meme/trend** | imagem do próprio exemplo (sem terceiros) | pimenta vermelha `#E63946`; título `#FFD400` | branco com contorno preto; palavra-chave `#FFD400` |
| **Countryball** | oceano azul `#2AA8F5` | vermelho `#B01818`, verde `#3C8C1E`, azul `#2446D8` | texto na cor do país, contorno escuro |

Para o **Arquivo 404 (dark)**: partir do "satélite escuro" e escurecer ainda mais o fundo
(vinheta/grão discreto), mantendo **poucos acentos** (um amarelo/âmbar e um vermelho) e o mapa
sempre legível. Não usar mais de 3 cores de acento no mesmo quadro. O tom sombrio vem da luz, da
trilha e da voz — não de rótulo minúsculo nem de glow pesado.

### 3.3 Tipografia (arquivos em `recursos/fontes/`, licença OFL)
| Papel | Fonte | Uso |
|---|---|---|
| Números e rótulos de mapa | **Anton**, **Bebas Neue**, **Oswald** 700 | caixa alta, contorno preto 6–10 px, sombra leve; números-chave em amarelo, rótulos em branco |
| Títulos de gancho | **Anton** / **Montserrat** 800–900 | branco/amarelo com contorno (ou neon rosa com glow moderado) |
| Legendas da narração | **Inter** 700–800 / **Montserrat** 700 | branco com contorno preto 4–6 px, 52–66 px, 2 linhas |
| Palavra-chave na legenda | mesma fonte | amarelo `#FFD400` (estilo ref 3) |

Anton, Bebas Neue, Oswald, Montserrat (normal e itálica) e Inter funcionam com acentos do
português (Ã, Ç, É, Í, Ó, Ê, Ô, Õ, À) no Pillow 11.3. No `mapa_kit.py`, `fonte_nome` aceita
`anton`, `bebas`, `oswald`, `montserrat`, `montserrat-italico`, `inter`; `peso` vale para as
variáveis.

### 3.4 Vocabulário visual reutilizável
- Mapa de satélite escuro como palco; contornos grossos coloridos por país/estado.
- Régua/barra de medida + seta; contador numérico gigante que sobe/desce.
- "Mapa-molde" (o Chile fininho) como régua ou piada.
- Mãos de cartoon/objetos adesivo que "operam" o mapa.
- Carimbo de estado que fica no mapa; capítulo por região.
- Anel de volta ao mundo no globo; marcador de "COMEÇO".
- Countryball com olhos expressivos e texto girando em volta.
- Objeto-símbolo forte (pimenta, bandeira, tiara, teodolito) ancorando a explicação.

### 3.5 Câmera e ritmo por motor
- **What-if / história em mapa:** zero corte; zoom/pan contínuo; 1 número/rótulo novo a cada ~1 s.
- **Cada estado:** "pulos" secos de câmera entre estados a cada 2–4 s; carimbo acumulativo.
- **Meme/trend:** 1–2 s por exemplo, 60 fps, muito corte.
- **Countryball:** câmera parada/zoom curto; foco no diálogo e nas cores.
- **Dark/história (Arquivo 404):** câmera lenta e deliberada sobre o mapa escuro, zoom para o
  detalhe, revelação em vez de corte: o mapa conta a história.

### 3.6 Som e mix
- **Voz:** 170–192 ppm; frases curtas; voz oficial **Antonio** (pt-BR) no Arquivo 404.
- **Trilha:** contínua, sem silêncio; **15–18 dB abaixo da voz** (ou ducking por sidechain);
  trilha sombria/ambient no Arquivo 404. Só usar música de banco livre ou própria e creditar.
- **Efeitos:** poucos, só onde a imagem mostra a ação; sintetizados ou de banco livre.
- **Master:** **−14 LUFS integrado, true peak ≤ −1 dBTP**; sem clipping. (As boas refs ficam em
  −14,5 a −15,3 LUFS; aspiramos −14 LUFS.)
- **Duração:** 28–70 s conforme o motor; se a história pedir mais de 60 s, garanta o motivo
  ("meu estado aparece") ou divida em partes (série).

### 3.7 Créditos e fontes (obrigatório)
| Fonte | O que dá | Licença / regra |
|---|---|---|
| **Sentinel-2 cloudless 2020 (EOX)** — `tiles.maps.eox.at` | satélite sem nuvens (padrão) | **CC BY 4.0; crédito obrigatório** na descrição: "Sentinel-2 cloudless 2020 (https://s2maps.eu), EOX IT Services GmbH, com dados Copernicus Sentinel modificados (CC BY 4.0)" |
| **Esri World Imagery** | satélite de alta resolução | atribuição; conferir termos para uso comercial |
| **Natural Earth** | países, estados, rios, relevo | domínio público |
| **IBGE** (malhas, áreas, população, PIB) | dados e contornos oficiais do Brasil | dados abertos; citar fonte e ano |
| **Banco Mundial / ONU** | áreas e populações de países | citar na descrição |
| **Wikimedia Commons / NASA / museus** | fotos e mapas históricos | ver `fonte.json` de cada peça e `CREDITOS-E-LICENCAS.md`; cumprir CC BY / CC BY-SA / CC0 |
| **Nossos renders** | mapas, contornos, carimbos, contadores | PIL + OpenCV + matplotlib/geopandas |

Regra herdada do Outro Mapa: **lista de dados e créditos na descrição de cada vídeo** — área,
comprimento, população, ano, URLs e fonte das imagens. Nunca publicar sem `CREDITOS.md` preenchido.

---

## 4. Checklist rápido de estilo (para o quadro-chave e o corte final)

- [ ] Frame 0 já mostra mapa + gancho visual/texto (≤ 0,2 s para o 1º evento).
- [ ] Uma pergunta só; o vídeo inteiro responde a ela.
- [ ] Mapa em tela cheia, margens seguras respeitadas (topo 220 px, base 420 px).
- [ ] No máximo 5 elementos fora a legenda (mediana 2–4).
- [ ] Legenda em 1 tamanho, 2 linhas, palavra-chave em amarelo, ~75–80 % da altura.
- [ ] Um número/rótulo novo a cada ~1 s; contador animando dentro do plano quando possível.
- [ ] Paleta com base + ≤ 3 acentos; contraste do mapa garantido.
- [ ] Payoff visual + pergunta/CTA nos últimos 3–4 s (ou callback do início).
- [ ] Loudness −14 LUFS, TP ≤ −1 dBTP, sem clipping; trilha 15–18 dB abaixo da voz.
- [ ] Créditos completos (imagens, dados, músicas, licenças) prontos para a descrição.


---

## 5. Evolução editorial e diversidade cartográfica

A régua visual medida neste documento continua válida como referência de legibilidade, hierarquia, ritmo e áudio, mas não deve congelar todos os vídeos em uma estética única. A direção editorial v2 amplia os motores de pauta e exige escolher a linguagem cartográfica conforme a pergunta: atlas político, satélite, topográfico, clima, densidade, cartograma, fluxo, rota, globo, mapa histórico, grade/hexágonos, projeções e imagem aérea contextual.

Interatividade em Shorts é participação guiada, não botão falso: pause e encontre, adivinhe antes da resposta, A/B, mapa contra o relógio, encontre o intruso, preveja a transformação e escolha a próxima camada. Dar tempo de resposta e fechar a pergunta visualmente. Alternar pelo menos quatro linguagens em uma sequência de cinco vídeos, quando a pauta permitir. Detalhes e exemplos em `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`.
