# Análise das 4 referências — o playbook "Outro Mapa & cia."

> O que é: dissecação dos 4 Shorts enviados (gancho, estrutura, imagens, tipografia, som e
> por que viralizaram) + o kit de estilo que vamos usar nas nossas criações.
> Onde estão os arquivos: esta pasta (`referencias/youtube/outro-mapa/`), um diretório por
> vídeo com `info.json`, `*.mp4`, `*.vtt`, `transcricao.txt`, `frames/tNNN.jpg` (1 quadro por
> segundo) e `sheet_NN.jpg` (folha de contato com 12 quadros por folha). O extrator é
> `_analise/extrair_quadros.py`.
>
> Companheiro deste doc: [`IDEIAS.md`](IDEIAS.md) (banco de pautas e os 3 pilotos sugeridos).
> Contexto geral do repositório: [`docs/00-CONTEXTO.md`](../../../docs/00-CONTEXTO.md).

---

## 1. Resumo executivo (o que os 4 têm em comum)

Os quatro vídeos são da mesma família: **geografia do Brasil explicada como entretenimento
de Shorts**, e todos orbitam o mesmo gatilho visual — **o Chile comprido e fino** ("fininho")
como régua, piada ou adversário.

| Lei | Como aparece nos 4 |
|---|---|
| **1. Promessa visual nos primeiros 2 s** | Mapa na tela + pergunta ("Se o Brasil fosse fininho…?", "Qual foi o nome…?", "Chile virou meme, mas por quê?", mapa vermelho + "Parte 2"). |
| **2. Uma ideia só, levada ao extremo** | Uma pergunta por vídeo; nenhum desvio lateral. O vídeo inteiro é a resposta. |
| **3. O mapa é o palco** | Satélite real (refs 1 e 2), mapa vetorial/estados (ref 4), memes + mapinha (ref 3). O Brasil é sempre o protagonista; o Chile é o "fininho". |
| **4. Números na tela dão crédito** | Contadores gigantes (4.270 KM → 177 KM → 40.008 KM), estados carimbados, comparações ("1" vs "0,9" Chiles). |
| **5. O espectador se procura no mapa** | "Meu estado aparece?", "meu país é o mais forte?", "meu nome está na lista?", "e se fosse com o Brasil?" |
| **6. Payoff visual + pergunta/CTA no fim** | Brasil dá a volta na Terra e dá de cara consigo; Helena vence em 17 estados + "você registraria?"; "essa é a zoeira"; "pode ficar com o território do Chile" + like/inscreva. |
| **7. Som contínuo** | Voz didática (ou vozes de personagem) + trilha sem silêncio; volume alto e constante. |

**Frase-resumo do posicionamento que vamos herdar:**
*"Geografia do Brasil que parece mentira — mapas reais, números conferíveis, uma pergunta
absurda por vídeo."*

---

## 2. Tabela comparativa

| | **Ref 1 — Outro Mapa** | **Ref 2 — O Mundo Contou** | **Ref 3 — Zrekun** | **Ref 4 — PapakixzCountryballs** |
|---|---|---|---|---|
| Título | Até onde o Brasil iria se fosse fininho como o Chile? | Qual foi o NOME DE BEBÊ mais registrado em CADA ESTADO do Brasil em 2025? | Por Que o Chile Virou um Meme? | Chile Tenta Dominar o Brasil e é Dominado! (Pt.02) |
| Link | https://www.youtube.com/shorts/9w-Stz0gyyI | https://www.youtube.com/shorts/2EcywthNRsE | https://www.youtube.com/shorts/I1Ut4DOyVmk | https://www.youtube.com/shorts/VRgWXeYjcT4 |
| Canal (inscritos) | Outro Mapa (@OutroMapa) — 4,45 mil | O Mundo Contou (@omundocontou) — 5,09 mil | Zrekun (@zrekun) — 2,9 mi | PapakixzCountryballs — 158 mil |
| Publicação | 25/12/2026 | 14/11/2026 | 07/10/2026 | 28/06/2024 |
| Views / likes / comentários | 516.890 / 8.342 / 162 | 1.298.487 / 43.762 / 3.800 | 1.894.610 / 27.897 / 224 | 2.547.578 / 69.268 / 448 |
| Duração | 46 s | 87 s | 28 s | 40 s |
| Formato | 1440×2560, 30 fps | 1080×1920, 30 fps | 1080×1920, 60 fps | 720×1280, 25 fps |
| Estilo | Explicador what-if em mapa de satélite | Listicle de dados "cada estado" | Explicador de meme / trend | Countryball narrativo |
| Voz | Narração calma, didática, ~170 ppm | Narração de listagem, ~192 ppm | Narração acelerada, ~184 ppm | Vozes de personagem, ~106 ppm |
| Cortes de cena | 0 (câmera contínua) | 0 (pans/zooms no mapa) | Dezenas (ritmo 60 fps) | 6 |
| Áudio | −15,0 LUFS, pico −3,2 dBTP | −14,0 LUFS, pico −0,3 dBTP | −18,0 LUFS, pico −2,4 dBTP | −12,6 LUFS, pico +0,5 dBTP (clipando) |
| Silêncio (< −32 dB) | 0,89 s em 46 s | 0,83 s em 87 s | 0 s | 4,96 s (respiros entre falas) |
| Fonte da imagem | Sentinel-2 cloudless (EOX), créditos na descrição | Satélite + malha estadual | Memes UGC + mapa + pimenta | Mapa vetorial + countryballs |

---

## 3. Ficha por vídeo

### 3.1 Ref 1 — "Até onde o Brasil iria se fosse fininho como o Chile?" (Outro Mapa)

**Gancho (0–3 s):** *"Se o Brasil fosse fininho igual ao Chile, até onde ele chegava?"*
Na tela desde o frame 0: mapa de satélite da América do Sul, Brasil inteiro verde com contorno
amarelo, Chile contornado de vermelho, e uma **fita vertical verde** (o Brasil "fininho")
atravessando o mapa. A pergunta é contrafactual e visual ao mesmo tempo.

**Anatomia (beats):**

| Tempo | Beat | O que está na tela |
|---|---|---|
| 0:00–0:03 | **Pergunta** | Brasil verde/amarelo; fita verde vertical; Chile vermelho. |
| 0:03–0:10 | **O Chile é a régua** | Chile destacado; régua branca vertical "4.270 KM"; seta amarela "177 KM DE LARGURA MÉDIA". |
| 0:10–0:17 | **Compara com o Brasil** | "4.378 KM" (altura do Brasil) vs "4.270 KM" (Chile) — praticamente empate; largura do Brasil "4.326 KM". |
| 0:17–0:23 | **Espreme o Brasil** | Duas **mãos de desenho** apertam o mapa dos dois lados; contador "LARGURA" desce: 4.283 → 2.700 → 1.054 → 890 → 217 → **177 KM**; o Brasil vira uma fita. |
| 0:23–0:28 | **A fita sobe** | Atlântico, Groenlândia (11.809 → 13.541 km), Polo Norte (14.382 km). |
| 0:28–0:35 | **Desce do outro lado da Terra** | Globo azul em órbita; Rússia, Coreia, Austrália, Antártida; contador sobe 15.021 → 15.814 → 16.854 → 17.791 → 19.280 → 24.268 → 31.222 → 35.459 km. |
| 0:35–0:39 | **Dá de cara com ele mesmo** | 40.008 km; "COMEÇO" com brilho amarelo no ponto de partida; a fita fecha o círculo. |
| 0:39–0:42 | **A volta ao mundo** | Globo pequeno ao centro, anel amarelo completo em volta. |
| 0:42–0:46 | **Payoff** | "+8.048 KM" em laranja; comparação final: **"1"** Chile vs **"0,9"** Chile (o que sobra é quase dois Chiles). |

**Imagens, cor e tipo:**
- Satélite real (Sentinel-2 cloudless, EOX, CC BY 4.0, com crédito na descrição) sobre oceano
  azul-marinho (~#0B1F3A a #183056); terra em verde/bege natural.
- Brasil preenchido de verde com **contorno amarelo grosso**; Chile só com **contorno vermelho**.
- Globo 3D azul com brilho de atmosfera (sensação de órbita).
- Mãos de cartoon 2D (estilo adesivo, manga azul) entram como personagem cômico que "opera" o mapa.
- Números gigantes em sans **condensada bold caixa alta com contorno preto** (branco, amarelo e
  laranja); rótulos de lugares em branco; marca "@outromapa" pequena no topo.
- Legendas da narração queimadas a ~75–78 % da altura (duas linhas, branco bold, contorno preto),
  deixando o terço de baixo livre para o mapa.

**Som e ritmo:** narração calma, didática, sem bordão; trilha contínua (quase nenhum silêncio);
−15 LUFS; **zero cortes** — a câmera só anda, aproxima e gira. A cada ~1 s um número ou rótulo
novo aparece, o que dá sensação de progresso sem precisar de corte.

**Por que funciona:**
- Contrafactual absurdo ("e se…?") com dois objetos que todo mundo reconhece de cara.
- A matemática é simples e conferível — e o resultado surpreende (o Brasil "quase empata" com o
  Chile em comprimento; a sobra é 1,9 Chile).
- A fita é um **objeto visual memorável** que atravessa o vídeo; a câmera nunca corta, então
  vira uma jornada.
- Loop natural: começa e termina no Brasil/Chile; o último quadro repete o primeiro.

**Absorver:** palco de satélite escuro, contornos grossos coloridos, contador numérico gigante,
jornada contínua sem cortes, payoff com comparação inesperada ("1 vs 0,9").
**Evitar:** refazer a mesma pergunta; errar número (a descrição do vídeo lista todas as fontes:
IBGE, Banco Mundial, Natural Earth, gob.cl).

---

### 3.2 Ref 2 — "Qual foi o NOME DE BEBÊ mais registrado em CADA ESTADO…?" (O Mundo Contou)

**Gancho (0–6 s):** mapa de satélite do Brasil com os estados contornados; entra o título
**"NOMES DE BEBÊ"** em rosa neon com brilho + emoji 👶 + "2025"; os estados são preenchidos com
cores vivas; a voz pergunta *"Você sabe quais foram os nomes de bebês mais registrados em cada
estado do Brasil em 2025?"* (o VTT automático marca 1,99 s para o início da fala, mas o visual já
está trabalhando desde 0 s).

**Anatomia (beats):**

| Tempo | Beat | O que está na tela |
|---|---|---|
| 0:00–0:06 | **Promessa** | Título neon + mapa do Brasil colorido por estado + "2025". |
| 0:06–0:30 | **Norte (7 estados)** | AP → AC → RR → AM → PA → RO → TO. Estado em laranja com contorno branco + label do estado; nomes em amarelo ("Ravi", "Helena"). "Ravi e Helena" se repete à exaustão. |
| 0:30–0:37 | **Centro-Oeste (4)** | GO, MT, MS, DF — todos "Miguel e Helena". |
| 0:37–1:03 | **Nordeste (9) — o twist** | "Um Maria na frente do nome muda tudo": MA, PI, PE = Maria Cecília + Ravi; CE = Maria Cecília e Theo; AL = Maria Cecília e João Miguel; RN = Maria Helena e João Miguel; PB = Maria Helena e Miguel; SE = Maria Helena e Ravi; **BA foge do Maria** = Ravi e Helena. |
| 1:03–1:07 | **Sul (3)** | PR, SC, RS = Miguel e Helena. |
| 1:07–1:18 | **Sudeste (4)** | RJ, ES, SP = Ravi e Helena; **só MG troca** Ravi por Miguel. |
| 1:18–1:23 | **Payoff** | "Helena venceu em 17 estados e foi o nome mais registrado do país." |
| 1:23–1:27 | **CTA** | "E aí, você registraria algum desses nomes?" (3,8 mil comentários). |

**Imagens, cor e tipo:**
- Mapa de satélite real com recorte dos estados; a câmera **pula de estado em estado** (sem corte
  seco), e cada estado visitado **fica carimbado** no mapa — a tela vai acumulando labels
  ("CEARÁ / Maria Cecília / Theo", "ALAGOAS / Maria Cecília / João Miguel"…).
- Estado visitado = preenchimento laranja (~#E8912B) + contorno branco; nome do estado em branco
  bold com contorno preto; nomes em amarelo bold com contorno preto.
- Título de abertura: rosa neon (#FF4D8D aprox.) com glow, fonte bold arredondada, emoji 👶.
- Oceano petróleo escuro (~#0A2A38).
- Legendas: branco bold com contorno preto, 2 linhas, parte inferior (~80 % da altura).

**Som e ritmo:** ~192 ppm (a mais rápida dos narrados); trilha contínua; −14 LUFS; 87 s — longo
para Shorts, mas sustentado pelo mecanismo de "espera o meu estado".

**Por que funciona:**
- **Todo espectador procura o próprio estado** no mapa e espera a vez dele — retenção até o fim.
- Repetição hipnótica ("Ravi e Helena" de novo…) cria padrão; as quebras ("Maria mudou tudo",
  "só Minas trocou") viram mini-clímax.
- Região como capítulo ("Agora o Nordeste…", "Indo para o Sul…") organiza 27 itens.
- Payoff numérico + pergunta pessoal no fim = comentários em massa (3,8 mil).
- Dado oficial, atual e curioso (cartórios, 2025).

**Absorver:** a fórmula **"Qual é o X em cada estado do Brasil?"**; ordem geográfica; carimbo
acumulativo; capítulo por região; quebra de padrão como clímax; pergunta final.
**Evitar:** copiar o tema (nomes 2025) e publicar qualquer dado sem checar a fonte oficial.

---

### 3.3 Ref 3 — "Por Que o Chile Virou um Meme?" (Zrekun)

**Gancho (0–4 s):** *"Você viu que o Chile virou um meme? Mas por quê?"* — mapa da América do
Sul com o Chile em vermelho e uma **pimenta vermelha gigante** desenhada por cima; texto "Chile"
amarelo; corte para meme de carro com "POR QUE?" amarelo gigante; corte para meme "POV: vc chega
na escola mas esquece que mora no chile" com legenda "viralizando".

**Anatomia (beats):**

| Tempo | Beat | O que está na tela |
|---|---|---|
| 0:00–0:04 | **Trend + pergunta** | Mapa + pimenta → "POR QUE?" → meme POV. |
| 0:04–0:07 | **A causa** | "O formato comprido e fino do país": mapa do Chile com "Chile" e "4.000 Miles". |
| 0:07–0:10 | **A trend** | Print da hashtag #chilememes (grade de vídeos). |
| 0:10–0:13 | **A regra da piada** | "Quase como um desenho animado": memes de coisas finas (casas, cactos, carros). |
| 0:13–0:22 | **Rajada de exemplos** | Pizza fininha com o mapa do Chile ao lado ("chile ahh pizza"), carro, prédio, campo de futebol, show, "Average things in Chile". |
| 0:22–0:25 | **Conclusão** | "Tudo começa a parecer o próprio mapa do Chile": mapa da América do Sul. |
| 0:24–0:28 | **Payoff besta** | "Como as pessoas andam no Chile": boneco 3D andando de lado com o mapinha ao lado; "Essa é a zoeira". |

**Imagens, cor e tipo:** colagem de memes UGC + mapas; pimenta vermelha 3D; títulos amarelos
(#FFD400) com contorno preto; legendas automáticas brancas com **palavra-chave em amarelo**
("viralizando", "sobre", "característica", "comprido", "chamada"…); 60 fps; muitos cortes;
pedaços de tela preta/letterbox aparecem com os memes (formato original de cada meme).

**Som e ritmo:** 28 s; ~184 ppm; trilha/trend contínua, sem silêncio; −18 LUFS.

**Por que funciona:** **trend-jacking** — pega um meme que já está na cabeça do público e
explica em 28 s; a pergunta é a mesma que o espectador faria; a rajada de exemplos engraçados
recompensa a cada 1–2 s; visual imediatamente engraçado (coisas finas = Chile).

**Absorver:** formato "explicador de meme/trend" curto (28–35 s), mapa nosso fazendo o papel de
"molde" da piada, legendas com palavra-chave em amarelo, encerramento com bordão.
**Evitar:** depender de memes de terceiros (direito autoral e dependência externa) — melhor criar
os nossos próprios exemplos visuais.

---

### 3.4 Ref 4 — "Chile Tenta Dominar o Brasil e é Dominado! (Pt.02)" (PapakixzCountryballs)

**Gancho (0–2 s):** mapa da América do Sul quase inteiro **vermelho** (Chile dominou tudo), com
textura de províncias/estados (cara de mapa de jogo de estratégia), e "Parte 2" piscando. A bola
do Chile (bandeira chilena, olhos semicerrados) já está em cena.

**Anatomia (beats):**

| Tempo | Beat | O que está na tela |
|---|---|---|
| 0:00–0:04 | **Provocação** | Mapa vermelho; bola do Chile com texto girando ("Você acha que a Rondônia é mais forte do que eu?"). |
| 0:04–0:10 | **A aposta** | Bola verde (Brasil) entra em cena; "tenta a sorte". |
| 0:10–0:20 | **A virada** | Rondônia (bola azul/amarela/verde com estrela) derrota o Chile: "Obrigado, Rondônia"; "agora me dá meu território". |
| 0:20–0:30 | **Ressurreição** | "Rondônia vai reviver os países": o mapa repinta (azul, depois verde, depois cada país com sua cor). |
| 0:30–0:36 | **Humilhação** | Países restaurados; "pode ficar com o território do Chile" — Chile encolhido de volta à faixa original. |
| 0:36–0:40 | **CTA** | "Se gostou deixe o like e se inscreva no canal!" com camada escura e brilho. |

**Imagens, cor e tipo:** mapa vetorial político com subdivisões (estados/províncias), oceano azul
chapado (#2AA8F5), países em cores saturadas (vermelho, verde, azul); countryballs com olhos
expressivos e bandeira; texto girando em volta das bolas; 720p, 25 fps (baixa qualidade de
propósito ou limitação).

**Som:** vozes de personagem + música; **−12,6 LUFS com pico +0,5 dBTP (clipando)** — bem alto,
estilo conteúdo infantil/gamer.

**Por que funciona:** narrativa de **rivalidade e vingança** ("Chile tenta dominar o Brasil e é
dominado"): o público brasileiro se identifica; continuidade ("Pt.02"); geografia como tabuleiro
de guerra; humor simple e visual; altíssimo compartilhamento.

**Absorver:** storytelling de conflito geográfico com humor, séries em partes, mapa de
províncias como tabuleiro, personificação de países/estados.
**Evitar:** áudio clipado, 720p e tom infantil demais; se fizermos countryballs, fazer em 1080p e
mix limpo (−14 LUFS, pico ≤ −1 dBTP).

---

## 4. O que "absorver" de concreto → kit de estilo

### 4.1 Especificações de saída
- **Tamanho:** 1080×1920 (9:16), 30 fps (60 fps só em vídeo de meme/trend).
- **Duração-alvo:** 30–50 s para what-if e trend; 50–70 s para "cada estado" (o ref. 2 prova que
  87 s funciona quando há "meu estado" em jogo).
- **Margens seguras:** topo ~220 px (UI do Shorts) e base ~420 px livres; legendas a ~75–80 % da
  altura (y ≈ 1440–1540), 2 linhas no máximo.
- **Mix:** −14 LUFS, true peak ≤ −1 dBTP; trilha ~15–18 dB abaixo da voz.

### 4.2 Paletas por estilo (aprox., tiradas dos quadros)

| Estilo | Fundo | Destaques | Texto |
|---|---|---|---|
| **Satélite escuro** (what-if) | oceano #0B1F3A–#183056; terra de satélite | Brasil verde #3E8E4E + contorno #FFD400; Chile contorno #FF6B57 | branco #FFFFFF, amarelo #FFD400, laranja #FF9F1C; contorno preto |
| **Satélite carimbado** (cada estado) | oceano petróleo #0A2A38–#123A47 | estado visitado laranja #E8912B + contorno branco; título neon rosa #FF4D8D | estado branco; nomes #FFD400; contorno preto |
| **Meme/trend** | imagem do meme (cheia) | pimenta vermelha #E63946; título amarelo #FFD400 | branco com contorno preto; palavra-chave em amarelo |
| **Countryball** | oceano azul #2AA8F5 | vermelho #B01818, verde #3C8C1E, azul #2446D8 | texto na cor do país, contorno escuro |

### 4.3 Tipografia (fontes baixadas em `recursos/fontes/`, licença OFL)
| Papel | Fonte | Uso |
|---|---|---|
| Números e labels de mapa | **Anton** / **Bebas Neue** / **Oswald 700** | caixa alta, contorno preto 6–10 px, sombra leve; números-chave em amarelo, rótulos em branco |
| Títulos de gancho | **Anton** / **Montserrat 800–900** | rosa neon com glow (ref. 2) ou amarelo com contorno (ref. 3) |
| Legendas da narração | **Inter 700–800** / **Montserrat 700** | branco com contorno preto 4–6 px, 58–64 px, 2 linhas |
| Palavra-chave na legenda | mesma fonte | amarelo #FFD400 (estilo ref. 3) |

Teste rápido já feito: Anton, Bebas Neue, Oswald, Montserrat (normal e itálica), Inter e
variáveis funcionam com acentos do português (Ã, Ç, É, Í, Ó, Ê, Ô, Õ, À) no Pillow 11.3.

### 4.4 Elementos gráficos reutilizáveis (o "vocabulário visual")
- Mapa de satélite escuro como palco; contornos grossos coloridos por país/estado.
- Régua/barra de medida + seta; contador numérico gigante que sobe/desce.
- "Mapa-molde" (o Chile fininho) como régua ou piada.
- Mãos de cartoon que "operam" o mapa; objetos adesivo que entram em cena.
- Carimbo de estado que fica no mapa; capítulo por região.
- Anel de volta ao mundo no globo; marcador de "COMEÇO".
- Countryball com olhos expressivos e texto girando em volta.
- Pimenta vermelha como símbolo visual do Chile (na ref. 3).

### 4.5 Ritmo e câmera
- **What-if:** zero corte; zoom/pan contínuo no mapa; um número/rótulo novo a cada ~1 s.
- **Cada estado:** "pulos" secos de câmera entre estados a cada 2–4 s; carimbo acumulativo.
- **Meme/trend:** 1–2 s por exemplo; 60 fps; muito corte.
- **Countryball:** câmera parada/zoom curto; foco no diálogo e nas cores do mapa.
- Fala: 170–192 ppm; frases curtas; cada frase = uma batida visual.

### 4.6 Fontes de imagem e dados (e licenças)
| Fonte | O que dá | Licença / observação |
|---|---|---|
| **Sentinel-2 cloudless (EOX)** — `tiles.maps.eox.at` | mosaico de satélite sem nuvens do mundo | CC BY 4.0; **crédito obrigatório na descrição** (foi o que o Outro Mapa fez). Testado: responde 200. |
| **Esri World Imagery** — `server.arcgisonline.com` | satélite de alta resolução | atribuição; conferir termos para uso comercial. Testado: responde 200. |
| **Natural Earth** — GeoJSON no GitHub (`nvkelso/natural-earth-vector`) | países, estados/províncias, rios, relevo | domínio público. Testado: responde 200. |
| **IBGE** | áreas, população (Censo 2022 / estimativas), PIB, malhas estaduais | dados abertos; citar a fonte e o ano. |
| **Banco Mundial / ONU** | áreas e populações de países para comparações | citar na descrição. |
| **Nossos próprios renders** | mapas, contornos, carimbos, contadores | PIL + OpenCV + matplotlib/geopandas. |

> Padrão do Outro Mapa que vamos copiar: **lista de dados e créditos na descrição** de cada
> vídeo (área do Brasil, do Chile, comprimento, circunferência da Terra, fonte das imagens).

---

## 5. Como transformar isso em criação aqui (o "motor de mapa")

### 5.1 O que já está pronto
- `recursos/kit-mapa/` — motor de quadros deste playbook (câmera Web Mercator, satélite
  EOX/Esri com cache, GeoJSON, texto com contorno, legenda, demo): ver `recursos/kit-mapa/LEIA.md`.
- `recursos/fontes/`: Anton, Bebas Neue, Oswald, Montserrat (normal + itálica), Inter + licenças OFL.
- Dados-base em `recursos/kit-mapa/dados/`: `paises_50m.geojson` (Natural Earth) e
  `brasil_ufs.geojson` (27 UFs do IBGE).
- `venv-mapa` (fora do repositório, recriável com `scripts/instalar_kit_mapa.ps1`): numpy 2.0.2,
  Pillow 11.3.0, OpenCV 4.10.0.84, shapely 2.2, geopandas 1.2.1, pyproj, mercantile,
  matplotlib 3.11.2, requests.
- O plugin `edit-labs-ai` completo está em `.opencode/edit-labs-ai/` (+ 11 subagentes em
  `.opencode/agents/`); os venvs dele (`~/.local/share/edit-labs-ai/`) se recriam com
  `editlabs-setup --colagem --recorte`. Instruções: `docs/03-AMBIENTE-E-SETUP.md`.

### 5.2 Pipeline de produção (do dado ao Short)
1. **Pauta e dados** — escolher o conceito em `IDEIAS.md`, levantar os números em fontes
   oficiais (IBGE, Banco Mundial, Natural Earth) e montar uma planilha/JSON de fatos + fontes.
2. **Roteiro e batidas** — 4 a 7 batidas; cada batida = uma frase = um quadro que muda.
3. **Voz primeiro** — gravar a narração (ou gerar TTS neural); a voz define o tempo.
4. **Motor de mapa** (script Python em `projetos/<slug>/`): baixar tiles/malhas, projetar em Web
   Mercator, desenhar contornos, preenchimentos, réguas, contadores e legendas de mapa; renderizar
   os quadros 1080×1920 a 30 fps com PIL/OpenCV (ou matplotlib para gráficos).
5. **Movimento** — keyframes de zoom/pan/câmera (globo, zoom no estado, "pulo" entre estados) e
   entradas de elementos (mola/atenuação) em cima dos quadros.
6. **Legendas e mix** — legendas ASS queimadas via ffmpeg/libass; trilha de banco livre bem abaixo
   da voz; mix −14 LUFS, true peak ≤ −1 dBTP.
7. **Conferência** — quadro-chave aprovado antes de renderizar o vídeo inteiro; assistir com som;
   conferir números; publicar com descrição + créditos.

### 5.3 Encaixe com as skills do Edit Labs AI
- `edit-labs-ai` continua sendo a porta de entrada e as regras de `REGRAS.md` valem (poucas
  perguntas, 1 quadro-chave antes do vídeo inteiro, portões curtos).
- `explicador-vox` e `motion-arquivo` emprestam método de batidas ancoradas na fala, som e
  revisão — a estética, porém, é a de mapa (não papel/colagem).
- `decupagem-inteligente`/`corte-viral` não são necessários aqui (não há bruto para decupar).

### 5.4 Decisões tomadas e o que ainda está em aberto
- **Canal:** identidade definida em `CANAL.md` — **Arquivo 404**, canal dark de acontecimentos
  históricos e fatos curiosos, com o mapa como palco de todo vídeo; narração séria. O estilo
  visual dos refs desta pasta vira a base técnica; o tom escuro/trilha sombria vêm do `CANAL.md`.
- **Voz:** definida em `CANAL.md` como **Antonio** (pt-BR masculina, via `edge-tts`); amostra em
  `narracoes/bir-tawil-ptbr-antonio.mp3` (38,2 s). Alternativas geradas: Francisca (33,3 s) e
  Duarte (33,5 s). Comandos em `docs/03-AMBIENTE-E-SETUP.md`.
- **Em aberto:** trilha (banco livre ou própria); link da referência de estilo do GitHub que o
  usuário vai indicar (`CANAL.md`); escolha de qual vídeo produzir quando a produção for retomada
  (o rascunho de narração pronto é o Short **Bir Tawil — "o país que ninguém quer"**; os pilotos
  de geografia em `IDEIAS.md` seguem no banco).
- **Produção:** pausada a pedido do usuário em 26/12/2026 (`CANAL.md`). Não iniciar nem renderizar
  vídeo sem um novo pedido explícito. Contexto atualizado em `docs/00-CONTEXTO.md`.

---

## 6. Arquivos nesta pasta
```
referencias/youtube/outro-mapa/
├── ANALISE.md              ← este arquivo
├── IDEIAS.md               ← banco de pautas + 3 pilotos sugeridos
├── _analise/extrair_quadros.py   (re-extrai quadros, folhas e transcrições; usa venv-corte)
├── 9w-Stz0gyyI/            mp4, info.json, 3 VTTs, transcricao.txt, 47 frames, 4 folhas
├── 2EcywthNRsE/            mp4, info.json, 3 VTTs, transcricao.txt, 87 frames, 8 folhas
├── I1Ut4DOyVmk/            mp4, info.json, VTT, transcricao.txt, 29 frames, 3 folhas
└── VRgWXeYjcT4/            mp4, info.json, VTT, transcricao.txt, 40 frames, 4 folhas
```
