# 02 — Método de produção de um vídeo-mapa (do dado ao Short)

> Vale para qualquer vídeo do canal: história dark (Arquivo 404) ou geografia/what-if. O
> princípio é o mesmo: **o mapa é o palco**, a narração define o tempo, cada frase é uma batida
> visual e nada vai para o render final sem os portões abaixo.
> Regra de ouro do projeto: **um quadro-chave aprovado antes do vídeo inteiro; legenda por último;
> todo número com fonte.**

---

## 0. Resumo do fluxo e os portões

```
Pauta → Dados → Roteiro → Voz → Quadro-chave → Render → Montagem → Conferência → Upload
         G1      G2        G3     G4             (F4)      G5        G6
```

| Portão | O que precisa estar pronto | Quem aprova |
|---|---|---|
| **G1 — Dados** | `DADOS.json` com todo número, valor, unidade, fonte, URL, ano e `conferido: true` | agente + usuário se houver dúvida |
| **G2 — Roteiro** | `ROTEIRO.md` com todas as batidas, fala literal e imagem/ação; duração confere com a fala | usuário |
| **G3 — Voz** | `audio/narracao.wav` (ou `.mp3`) + tempos (VTT/SRT); duração real medida | — |
| **G4 — Plano visual + quadro-chave** | `plano_visual.json` aprovado no Mapa Vivo + 1 quadro 1080×1920 no estilo final (saída do `render.py`), aprovado | gate automático + **usuário (obrigatório)** |
| **G5 — Montagem** | mix com voz + trilha + legendas + vídeo; checklist técnico completo; render só depois do G4 e do plano aprovado | agente |
| **G6 — Conferência** | assistir com som, conferir números, créditos e descrição | usuário |

**Nunca** pule o G4 para "adiantar" o render. **Nunca** inicie um vídeo se a produção estiver
pausada (`CANAL.md`).

Crie o projeto copiando o modelo:

```powershell
Copy-Item -Recurse "projetos\_modelo" "projetos\<slug>"
```

O modelo já traz `BRIEFING.md`, `DADOS.json`, `ROTEIRO.md`, `CREDITOS.md`, `plano_visual.json`,
`render.py` (esqueleto que importa o kit, chama o gate do Mapa Vivo e gera o quadro-chave) e
`validar.py` (que também audita plano e vídeo no Mapa Vivo). Crie também as pastas `audio/`,
`quadros/`, `entrega/`.

---

## 1. Pauta e briefing (F0)

1. **Escolha o tema.** Pode vir de `referencias/youtube/outro-mapa/IDEIAS.md` (4 motores, 20 ideias)
   ou do usuário. Critérios que uma pauta precisa passar:
   - promessa visual em 2 s (mapa na tela + pergunta);
   - uma ideia só, levada ao extremo;
   - o mapa é o palco (não é um vídeo de slide com mapa de fundo);
   - número ou comparação conferível;
   - o espectador se procura (meu estado / meu país / "e se fosse comigo?");
   - payoff visual surpreendente + pergunta/CTA no fim.
2. **Preencha `BRIEFING.md`**: slug, motor, formato/duração-alvo, referências de guia, gancho
   (frase + o que aparece no frame 0), promessa, payoff, CTA, paleta/fontes, voz, riscos.
3. **Tom do Arquivo 404** (quando for pauta de história/curiosidade): dark, mistério, narração
   séria, mapa escurecido, trilha sombria. Nada de tom infantil; o humor, se houver, é irônico e
   seco. Para pautas de geografia/what-if, o playbook das refs vale como está.

---

## 2. Dados e fontes (F1) — portão G1

**Todo número que vai aparecer na tela ou na fala precisa estar em `DADOS.json`, conferido.**
Nada entra no roteiro "de cabeça" nem em conta aproximada sem checagem.

```json
{
  "id": "area_bir_tawil",
  "valor": 2060,
  "unidade": "km²",
  "rotulo_no_video": "2.060 km²",
  "fonte": "IBGE / fonte oficial (exemplo — substituir pela fonte real)",
  "url": "https://...",
  "ano": 2024,
  "conferido": true
}
```

Boas práticas:
- **Prioridade de fontes:** IBGE (malhas, áreas, população, PIB, censo), Banco Mundial/ONU,
  Natural Earth (fronteiras), órgãos oficiais dos países (ex.: `gob.cl`), NASA/USGS/Wikimedia para
  imagens. Para temas históricos: documentos, mapas de época, imprensa da época, museus.
- **Registre o ano** de cada dado e a **definição** (ex.: França metropolitana ou com territórios
  ultramarinos? "cidade" = sede municipal? área total ou habitável?).
- **Cuidado com a armadilha da conta fácil:** confira a operação em `comparacoes` no JSON e escreva
  o resultado por extenso na fala para o TTS não errar (ex.: "dois mil e sessenta quilômetros
  quadrados").
- **Licenças das imagens:** cada imagem/foto baixada vira uma linha no `CREDITOS.md` com autor,
  licença e URL. CC BY exige crédito; CC BY-SA exige crédito + mesma licença em derivados; CC0
  não exige; NASA/USGov em geral domínio público (confirmar). Detalhes em `CREDITOS-E-LICENCAS.md`.
- Imagens próprias: mapas, contornos, carimbos, contadores e satélite processado pelo kit.

Portão **G1**: rode uma checagem final (mental ou script) — todo `valor` citado no roteiro existe
em `DADOS.json`, com `conferido: true`, e a URL responde.

---

## 3. Roteiro e batidas (F2) — portão G2

O roteiro é uma tabela de **batidas** (frases curtas = uma imagem que muda):

| # | Tempo | Fala (locução literal) | Imagem / ação na tela | Número em tela | Fonte |
|---|---|---|---|---|---|
| 1 | 0:00–0:03 | (gancho) | quadro 0 já tem mapa + pergunta | — | — |
| … | … | … | … | … | … |

### Estruturas que funcionam (medidas nas refs)
- **What-if / história em 30–50 s (5–8 batidas):** gancho (0–3 s) → o objeto/regra que explica
  (3–10 s) → desenvolvimento com números subindo/descendo (10–25 s) → virada/payoff (25–35 s) →
  conclusão + CTA (35–45 s).
- **Cada estado em 50–70 s:** gancho + promessa (0–6 s) → capítulos por região (N→CO→NE→S→SE) com
  carimbo acumulativo → quebra de padrão como clímax → payoff numérico + pergunta final.
- **Meme/trend em 28–35 s:** trend + pergunta (0–4 s) → causa (4–7 s) → rajada de 4–6 exemplos
  (7–24 s) → conclusão/bordão (24–28 s).
- **História dark (Bir Tawil etc.) em 35–45 s:** pergunta/paradoxo (0–5 s) → origem/regra que
  explica (5–15 s) → o detalhe decisivo ou anedota (15–30 s) → pergunta ao espectador + CTA
  (30–40 s), como no rascunho do Bir Tawil.

### Fala e legenda
- Fala em pt-BR, frases curtas, 2,8–3,2 palavras/s (≈ 170–192 ppm). 38 s ≈ 100–115 palavras.
- Números sempre por extenso no texto que vai para o TTS (evita erro de leitura).
- **Legendas:** 2 linhas no máximo, 52–66 px, branco com contorno preto, caixa alta (padrão das
  refs), palavra-chave/destaque em amarelo `#FFD400`. O texto da legenda é a fala literal, sem
  parênteses. Quebre as linhas para caber (≈ 24–30 caracteres por linha no Inter 60 px; teste no
  quadro).
- Escreva no `ROTEIRO.md` as linhas de legenda já com `\n` se necessário; a legenda final será
  montada depois, a partir dos tempos reais da voz.

Portão **G2**: o usuário lê o `ROTEIRO.md` e aprova (ou pede ajuste). Só então gere a voz.

---

## 4. Voz e tempos (F3) — portão G3

**A voz define o tempo do vídeo.** Gere a narração depois do roteiro aprovado; se mudar uma
palavra, gere de novo.

### Opção A — TTS neural (`edge-tts`, instalado — ver `docs/03-AMBIENTE-E-SETUP.md`)
Voz oficial do canal: **Antonio** (`pt-BR-AntonioNeural`). Alternativas: `pt-BR-FranciscaNeural`,
`pt-PT-DuarteNeural`, `pt-PT-RaquelNeural`.

```powershell
edge-tts --voice pt-BR-AntonioNeural `
  --file "narracoes\meu-video-texto.txt" `
  --write-media "narracoes\meu-video-antonio.mp3" `
  --write-subtitles "narracoes\meu-video-antonio.vtt"
```

- O texto de entrada deve ser **um parágrafo por frase** (ou frases bem pontuadas); cada frase
  vira um bloco com tempo no `.vtt` (o arquivo sai com timestamps no formato SRT, vírgula).
- Ajustes opcionais: `--rate=-5%` (mais lento/sério), `--pitch=-5Hz`; para o Arquivo 404, testar
  `--rate=-4%` a `-8%` antes se quiser mais peso — o quadro-chave deve ser refeito se a duração
  mudar muito.
- **Confira o `.vtt`:** a duração total e os tempos de cada frase viram a grade de batidas do
  `ROTEIRO.md`. Leve o mp3 para `projetos/<slug>/audio/narracao.mp3` e o VTT junto.

### Opção B — gravação própria
Grave em local silencioso, microfone perto (10–15 cm), sem estourar; exporte WAV 48 kHz mono. O
usuário pode gravar a voz do canal (mais autoral, sem depender de TTS). Mantenha o mesmo texto
aprovado e refaça os tempos a partir do áudio (ou use um transcritor/timestamps, ex.:
`faster-whisper` nos venvs do plugin).

### Conferir a duração
```powershell
ffprobe -v error -show_entries format=duration -of csv=p=0 "projetos\<slug>\audio\narracao.mp3"
```

Portão **G3**: `audio/narracao.*` existe e tem duração medida; a grade de tempos do `ROTEIRO.md`
foi atualizada com os tempos reais (frase a frase). O tempo total do vídeo = duração da voz +
folga de ~0,5–1 s no fim (se houver respiro na trilha).

> **Licença/TTS:** o `edge-tts` usa o serviço TTS da Microsoft de forma não oficial. Para um canal
> monetizado, avalie usar gravação própria ou um TTS com licença comercial explícita. Registre a
> voz/ferramenta em `CREDITOS.md`.

---

## 5. Quadro-chave (F4 / G4) — o portão mais importante

Objetivo: **uma imagem 1080×1920 que mostra o estilo final do vídeo** — mapa, iluminação/paleta,
tipografia, legendas, crédito de rodapé. É a prova visual antes de investir no render inteiro.

1. Copie `projetos/_modelo/` para `projetos/<slug>/` e edite `render.py` (o esqueleto já importa
   `recursos/kit-mapa` e gera `quadros/quadro_chave.png`). A API está em
   `recursos/kit-mapa/LEIA.md`.
2. Escolha o **enquadramento** (`Camera.enquadrar`, `margens=(topo, base, esq, dir)` — use topo
   ≥ 230 e base ≥ 420 para não brigar com a UI do Shorts) e o **fundo** (`pintar_satelite` com
   `fonte="eox"`; o cache de tiles acelera muito a 2ª execução).
3. Desenhe o mapa: países/estados com `desenhar_geometrias` (preenchimento + contorno grosso;
   use os lookups `procurar_feature` / `props["uf"]`). Para destaque, use as cores do
   `docs/01` ou a paleta dark definida no briefing.
4. Textos: título no topo com `texto(..., fonte_nome="anton")`; número gigante; legenda de 2
   linhas com `legenda`; linha de crédito pequena no rodapé (EOX CC BY 4.0 etc.).
5. Rode com o Python do `venv-mapa`:
   ```powershell
   & "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe" "projetos\<slug>\render.py"
   ```
6. Abra a imagem, **mostre ao usuário** e espere o OK (G4). Se ele pedir ajuste, refaça só o
   quadro-chave até aprovar. Só depois escreva o render de todos os quadros.

Checklist do quadro-chave: frame 0 legível como miniatura; margens seguras; contraste do mapa;
legenda e título não colidem; no máximo 5 elementos fora a legenda; fonte com acentos correta;
créditos visíveis/registrados.

> Dica de performance: o demo com 322 tiles baixou em ~105 s na 1ª vez e roda em ~9 s com cache.
> Para o quadro-chave use `ss=2` (2160×3840 → 1080×1920). Para os 1.000+ quadros do vídeo, use
> `ss=1` ou renderize só as camadas que mudam (ver §6).

### 5.1 Plano visual (Mapa Vivo) — obrigatório antes do render

Depois da voz (G3) e antes de renderizar qualquer quadro, escreva `projetos/<slug>/plano_visual.json`:
um beat para cada trecho visual com `t0`/`t1` (tempos reais da fala), `base` (canvas), `linguagem`,
`forma`, `paleta` e `interacoes`; liste os `ganchos` (pergunta, anomalia visual, contraste, número,
revelação, virada, pattern interrupt, comparação, payoff, CTA) e registre `promessa` e `payoff`.
O esquema e o vocabulário completos estão em `recursos/mapa-vivo/LEIA.md`; o modelo começa preenchido
em `projetos/_modelo/plano_visual.json`.

Regras que o gate **reprova** (não são sugestão): mesmo mapa/base por mais de **5,0 s contínuos**
(meta 4,5 s); mesma `base` mais de 2× (3ª só como callback após 60 %); look `(base, forma, paleta)`
repetido; troca entre beats que muda menos de 2 eixos; mais de 2 beats seguidos / 8 s da mesma
linguagem ou uma linguagem acima de 50 %; beat sem interação; falta de contorno dinâmico, slider/lupa
ou destaque em vídeo ≥ 18 s; primeiro gancho depois de 0,2 s; lacuna de gancho > 3,2 s (meta 2,8 s);
menos de 3 ganchos/10 s ou menos de 5 tipos; CTA antes dos últimos 25 %; payoff fora de 55–97 %.

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py "recursos\mapa-vivo\auditar.py" plano "projetos\<slug>\plano_visual.json" --gate
```

Todos os entrypoints `render*.py` do modelo e dos projetos existentes chamam `exigir_plano(PROJ / "plano_visual.json", sys_exit=True)` no início do `main`: **sem plano aprovado não sai quadro nenhum** (código de saída 2). Para variar o mapa de
verdade (máscara/moldura, paleta, contorno animado, slider de comparação, painel deslizante,
spotlight, transição por máscara), use os efeitos de `recursos/mapa-vivo/` — ver `exemplo.py` e
`exemplos/demo_efeitos.jpg`. No G4, mostre também a linha do tempo (beats e ganchos) ao usuário.

---

## 6. Render e movimento (F5)

### 6.1 Como animar sem renderizar tudo do zero
O `mapa_kit.py` desenha um quadro por chamada. Para 30 fps × 40 s = 1.200 quadros, você precisa
de um `render.py` que produza `quadros/q%05d.png` (q00000, q00001, …). Estratégias, da mais
simples à mais rápida:

1. **Câmera em movimento (what-if/história):** para cada quadro, calcule a câmera interpolando
   entre câmeras de início/fim (interpole `cx`, `cy` em Mercator e `mpp` em escala logarítmica
   para zoom suave), pinte o satélite e desenhe as geometrias. Com `ss=1` e cache de tiles é
   viável; renderize por trecho (um script por bloco de tempo) e retome se precisar.
2. **Camadas estáticas + overlays:** renderize o mapa-base de um trecho uma vez (PNG em
   `quadros/_cache/`); nos quadros seguintes, só componha por cima os elementos que animam
   (número, seta, carimbo, pulso, barra, legenda de mapa). Use PIL/OpenCV para o composicional.
3. **Pulos de câmera (cada estado):** um único quadro-base por estado; gere só os quadros de
   transição/zoom e repita o quadro parado via ffmpeg (`-loop`/concat) quando o plano for longo.
4. **Globo/órbita:** renderize o globo com `pyproj`/`geopandas`+`matplotlib` ou projete um
   ortográfico próprio; o fundo estrelado pode ser um PNG fixo. Mantenha o satélite/mapa no
   centro e a câmera contínua.
5. **Legendas:** **não** desenhe a legenda da fala nos quadros; queime-a na montagem (F6) para
   poder ajustar o texto e os tempos sem re-renderizar o vídeo.

### 6.2 Nomes e duração
- `projetos/<slug>/quadros/q00000.png` … `qNNNNN.png`, **30 fps** (1200 quadros = 40,0 s).
  Certifique que o nº de quadros × 1/30 s cobre a duração da voz + folga.
- Codifique depois como `-framerate 30`.

### 6.3 O que já vem pronto (não reinvente)
- `Camera.enquadrar`, `pintar_satelite`, `carregar_geojson`, `desenhar_geometrias`, `texto`,
  `legenda`, `salvar` — ver `recursos/kit-mapa/LEIA.md` e o demo em
  `recursos/kit-mapa/exemplos/demo_sulamerica.png`.
- Dados: `paises_50m.geojson` (242 países) e `brasil_ufs.geojson` (27 UFs com `uf`/`nome`).
  Se precisar de rios, relevo ou admin-1 de outros países, baixe GeoJSON do Natural Earth e
  registre em `DADOS.json`/`CREDITOS.md` (fonte e licença).
- Para país/estado extra: `procurar_feature(feats, ADMIN="Chile")` ou `uf="SP"`.
- **Variação visual e gate:** `recursos/mapa-vivo/` (`LEIA.md`) traz `tonalizar` (paletas),
  `aplicar_moldura`, `mascara_forma`, `ContornoAuto`, `pintar_regiao`, `slider_comparacao`,
  `deslizar_painel`, `mapa_deslizante`, `spotlight`, `transicao_mascara`, `radar`, `ripple`,
  `tooltip`, `carimbo`, `rota`, `setas_fluxo` — e o gate `exigir_plano` que já vem ligado no
  `projetos/_modelo/render.py`. Use `plano.beat_em(t)` para consultar o beat/interações ativos.
- Para animações de texto/números: interpolar o valor com uma curva suave (ex.: `smoothstep`) e
  chamar `texto` de novo por quadro; para contadores, formate em pt-BR (`1.234`).

### 6.4 Codificando os quadros (só quando o G4 já foi aprovado)
```powershell
ffmpeg -y -framerate 30 -i "projetos\<slug>\quadros\q%05d.png" `
  -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -r 30 "projetos\<slug>\quadros\video_silencioso.mp4"
```
(O `video_silencioso.mp4` é uma etapa de conferência; o master final é montado em F6.)

---

## 7. Montagem: voz + trilha + legendas + master (F6)

Tudo com o ffmpeg (instalado: ffmpeg 9.1). Rode a partir da raiz do projeto ou use caminhos
relativos para evitar problemas com acentos e espaços.

### 7.1 Legendas `.ass` (ou `.srt`)
Monte `entrega/legendas.ass` a partir do texto da fala e dos tempos do VTT da voz. Estilo base
para 1080×1920 (ajuste no teste):

```
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Legenda,Inter,60,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,80,80,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.10,0:00:05.40,Legenda,,0,0,0,,{\an2}Existe um pedaço de terra\Nque Egito e Sudão disputam...
```

- `\N` = quebra de linha; 2 linhas no máximo; até 2–3 frases curtas por bloco ou blocos de
  ~2–4 s; destaque em amarelo com `{\c&H00D4FF&}` (BGR: `#FFD400` → `&H00D4FF`).
- `MarginV=330` deixa a legenda na região ~75–80 % da altura (acima da UI do Shorts). Ajuste
  olhando o quadro.
- Se preferir `.srt`, o ffmpeg também queima com `subtitles=`; o `.ass` dá controle de estilo.
  Use a mesma fonte dos assets (`Inter` ou `Montserrat`) via `fontsdir=recursos/fontes`.

### 7.2 Trilha e mix
- Escolha a trilha em banco livre (YouTube Audio Library, Pixabay, Free Music Archive — confira
  a licença e registre no `CREDITOS.md`) ou faça a sua. O plugin tem efeitos sintetizados em
  `.opencode/edit-labs-ai/skills/motion-arquivo/motor/kit/sfx/` e ferramentas de som; podem ser
  usados como base.
- A música deve ficar **15–18 dB abaixo da voz**; um `sidechaincompress` (ducking) ajuda.
  Exemplo de pré-mix (voz em `audio/narracao.mp3`, trilha em `audio/trilha.mp3`):

```powershell
ffmpeg -y -i "projetos\<slug>\audio\narracao.mp3" -stream_loop -1 -i "projetos\<slug>\audio\trilha.mp3" `
  -filter_complex "[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=15:release=200[voz];[1:a]aresample=48000,volume=0.08[trilha];[trilha][voz]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=300[duck];[voz][duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[mix]" `
  -map "[mix]" -t <DURACAO> -c:a pcm_s16le "projetos\<slug>\audio\mix_pre.wav"
```
  (Ajuste `volume=0.08` para a música ficar 15–18 dB abaixo da voz; verifique medindo os
  níveis com `ebur128`.)
- **Master:** normalização de loudness em 2 passadas para **−14 LUFS, TP ≤ −1 dBTP, LRA 11**:
  1) medir:
  ```powershell
  ffmpeg -hide_banner -i "projetos\<slug>\audio\mix_pre.wav" -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -
  ```
  2) aplicar os valores `input_i`, `input_tp`, `input_lra`, `input_thresh`, `target_offset`:
  ```powershell
  ffmpeg -y -i "projetos\<slug>\audio\mix_pre.wav" -af "loudnorm=I=-14:TP=-1:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true:print_format=summary" -ar 48000 -c:a pcm_s16le "projetos\<slug>\audio\mix_final.wav"
  ```
  Se preferir simplicidade, a passada única `-af loudnorm=I=-14:TP=-1:LRA=11` funciona, mas a
  dupla costuma render mais precisa. Confira no `ebur128` que o integrado ficou em −14 ± 0,5 LU
  e o true peak ≤ −1 dBTP.

### 7.3 Master final (vídeo + áudio + legenda queimada)
```powershell
ffmpeg -y -framerate 30 -i "projetos\<slug>\quadros\q%05d.png" -i "projetos\<slug>\audio\mix_final.wav" `
  -vf "ass=projetos/<slug>/entrega/legendas.ass:fontsdir=recursos/fontes" `
  -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 `
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest `
  "projetos\<slug>\entrega\<slug>.mp4"
```
- Use caminhos com `/` no filtro `ass=` (evita o `:` do drive) e rode a partir da raiz.
- `-shortest` corta no fim do menor fluxo; idealmente quadros e áudio têm a mesma duração.
- Nome do arquivo final: `entrega/<slug>.mp4` (1080×1920, 30 fps, H.264 + AAC, faststart).

### 7.4 Exportar legenda separada (opcional, acessibilidade/descrição)
```powershell
ffmpeg -y -i "projetos\<slug>\entrega\<slug>.mp4" -vn -c:s srt "projetos\<slug>\entrega\<slug>.srt"
```
ou converta o `.ass`/`.vtt` com o próprio ffmpeg.

---

## 8. Conferência final (G6) e publicação

### Checklist técnico
- [ ] `ffprobe` no mp4: 1080×1920, 30 fps, H.264 + AAC, duração = voz + folga.
- [ ] `ebur128`: integrado ≈ −14 LUFS, true peak ≤ −1 dBTP, sem clipping.
- [ ] Mix: voz audível e à frente; música 15–18 dB abaixo; sem estouro; sem corte abrupto no fim.
- [ ] Assistir **com som**, do início ao fim, no celular ou em janela 9:16.
- [ ] `auditar.py video` (ou `validar.py --video`) sem erro do Mapa Vivo: nenhum fundo contínuo > 5 s, nenhum fundo repetido em 3+ trechos; folha de contato conferida.

### Checklist editorial
- [ ] `plano_visual.json` aprovado no Mapa Vivo; cada beat tem função, troca visual real (≥ 2 eixos) e interação.
- [ ] Ganchos a cada ≤ 4 s (≥ 2 por 10 s, ≥ 4 tipos), payoff dentro da promessa e CTA específico no fim.
- [ ] Frame 0 tem o gancho (mapa + pergunta/título) e é legível como miniatura.
- [ ] Legendas sincronizadas, 2 linhas, sem cortar palavras, acentuação correta.
- [ ] **Todos os números** conferem com `DADOS.json` (e com as fontes).
- [ ] O payoff aparece e é compreensível; CTA/pergunta no fim.
- [ ] Nenhum elemento encostando na UI do Shorts (topo/base).
- [ ] Créditos de imagens/dados/música completos e corretos no `CREDITOS.md` e na descrição.

### Descrição do vídeo (modelo em `projetos/_modelo/CREDITOS.md`)
- 1ª linha: a pergunta/gancho do vídeo.
- 2–3 linhas com os achados e números principais.
- `📊 Dados:` fontes, anos, URLs.
- `🛰️ Imagens de satélite:` crédito obrigatório EOX (Sentinel-2 cloudless 2020, CC BY 4.0) e/ou
  Esri, se usados.
- `🗺️ Contornos:` Natural Earth / IBGE.
- Outras imagens: crédito + licença de cada uma (Wikimedia etc.).
- Hashtags relevantes (ex.: `#geografia #brasil #mapas #historia #shorts`).

Depois de publicar, atualize `projetos/<slug>/` (status, link do vídeo) e o status em
`projetos/README.md`.

---

## 9. Usando (ou não) as skills do Edit Labs AI

O plugin está vendorizado em `.opencode/edit-labs-ai/` e registrado em `.opencode/opencode.json`;
os 11 subagentes estão em `.opencode/agents/`. Para o método do canal:

- **Sempre vale** ler `.opencode/edit-labs-ai/REGRAS.md` (regras comuns: poucas perguntas, um
  quadro aprovado antes do vídeo inteiro, legenda por último, licenças etc.).
- **Entrada:** skill `edit-labs-ai` (a mesma lógica de portões e combinados).
- **Úteis como empréstimo de método:** `explicador-vox` (batidas ancoradas na fala, revisão),
  `motion-arquivo` (som, efeitos sintetizados), `time-motion` e seus subagentes
  (`edit-labs-ai:tm-referencias`, `tm-diretor-motion`, `tm-cacador-insets`, `tm-som`) para medir
  referência/estilo e planejar som; `di-revisor-leigo`/`di-diretor` para revisão.
- **Para colagem/história em papel:** `colagem-historia` e `colagem-camadas` (outra estética, não
  a de mapa); o motor de colagem fica em `.opencode/edit-labs-ai/motor/colagem/`.
- **Assets grandes:** `editlabs-assets` (consulta) e `editlabs-baixar` (baixa pacotes) — ver
  `.opencode/edit-labs-ai/README.md`.
- **Comandos:** no PowerShell use os `.cmd` com caminho completo (ex.:
  `& ".opencode/edit-labs-ai/bin/editlabs-verificar.cmd"`), porque o PATH pode não estar
  atualizado na sessão. No OpenCode, as skills aparecem pelo `opencode.json`.
- As skills foram feitas para **edição de vídeo** (cortes/motion/colagem). Para os vídeos-mapa, o
  caminho principal é o **kit de mapas + este método**; as skills entram como apoio (som, revisão,
  assets), sem substituir os portões acima.

---

## 10. Erros comuns (e como evitar)

| Sintoma | Causa provável | Solução |
|---|---|---|
| Quadro não salva / some | `cv2.imwrite` com caminho acentuado ("Padrão") | use PIL (`mapa_kit.salvar`) |
| Tiles lentos na 1ª vez | cache vazio | normal: 1ª execução baixa; depois ~5–10 s por quadro; não apague `tiles_cache` sem motivo |
| Quadro com bordas serrilhadas | `ss=1` no quadro-chave | use `ss=2` e `salvar` (LANCZOS) |
| Números errados na fala | TTS leu "2.060" errado | escreva números por extenso no texto do TTS |
| Legenda fora de sincronia | mudou a voz/roteiro e não refez tempos | regenere VTT e refaça `.ass`; legenda é a última etapa |
| Vídeo e áudio com durações diferentes | nº de quadros não cobre a voz | `n_quadros = ceil((dur_voz + folga) * 30)`; re-renderize os quadros finais |
| Mix baixo/alto ou clipando | sem loudnorm ou música alta | meça `ebur128`, normalize −14 LUFS / TP −1, música 15–18 dB abaixo |
| Fonte .ttf ausente | clonou sem `recursos/fontes` | rode `scripts\instalar_kit_mapa.ps1` (baixa as OFL) |
| `bash\r` / `.cmd` não acha bash | CRLF em scripts do plugin | ver `docs/03-AMBIENTE-E-SETUP.md` e `.gitattributes` |


---

## 11. Direção editorial v2: variedade e participação

Antes de fechar uma pauta, consulte `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`. A pauta pode vir dos oito motores editoriais; não se restringe a rankings, números ou comparações de estados. Escolha a linguagem cartográfica que resolve a pergunta (político, satélite, relevo, clima, densidade, cartograma, fluxo, rota, globo, histórico, grade etc.). Não repetir automaticamente o mesmo fundo e o mesmo tipo de animação em vídeos consecutivos.

### Interação como parte do roteiro
- Defina explicitamente o que o espectador fará: pausar e localizar, adivinhar, escolher A/B, prever um resultado, encontrar o intruso ou sugerir a próxima camada.
- Reserve tempo visual real para a resposta antes de revelar; não faça pergunta retórica sem pausa ou consequência.
- O mapa deve responder à interação: revelar alvo, desenhar rota, alterar camada, mostrar placar ou transformar o território.
- Feche com pergunta específica e simples. Shorts comuns não têm botões de mapa clicáveis; não simular controles funcionais.

### Teste de variedade
Ao planejar uma sequência, verificar se os motores, os mapas e os movimentos se repetem. Como referência, buscar pelo menos quatro linguagens cartográficas em cinco vídeos, sem sacrificar coerência. Uma mudança visual só entra se trouxer nova informação. Dentro de um mesmo vídeo, a regra é dura: nenhum mapa/base mais de 5 s contínuos, troca real de look a cada beat, e o plano precisa passar no Mapa Vivo antes do render (ver §5.1 e `docs/06` §5.1).

### Critério de seleção ampliado
Além dos critérios do F0, avaliar: clareza em 2 segundos, surpresa visual, progressão em pelo menos três etapas, payoff, participação, potencial de replay/compartilhamento, verificabilidade e custo de produção. A estratégia sugere registrar viewed vs. swiped away, retenção por segundo, duração média, replays, compartilhamentos, comentários e inscritos por mil views após a publicação.

A atualização da estratégia não altera os portões G1–G6 e não autoriza iniciar produção enquanto `CANAL.md` mantiver o status pausado.


---

## 12. Atualização do sistema editorial, starter e QA (26/12/2026)

Este documento continua sendo o método técnico detalhado do kit de mapas. Para decisões atuais, use os documentos canônicos:
- `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`: oito motores editoriais, biblioteca cartográfica e mecânicas de participação.
- `docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md`: radar de tendências, fontes de descoberta, score de pauta e protocolo de experimentos.
- `docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`: fluxo G0–G8, regras de dados, coordenadas, composição, áudio, legendas e QA.

O starter oficial é `projetos/_modelo/`. Ele contém `BRIEFING.md`, `DADOS.json`, `ROTEIRO.md`, `CREDITOS.md`, `render.py` (quadro-chave), `audio.py` (mix genérico), `eventos.json` e `validar.py` (preflight/QA). A pasta `recursos/template-short/` é implementação de referência Farroupilha e não deve ser copiada como starter sem remover dependências específicas do projeto.

### Preflight e QA do master

Na pasta de cada projeto, executar:

```powershell
py -3.12 "projetos\\<slug>\\validar.py"
py -3.12 "projetos\\<slug>\\validar.py" --video "entrega\\<slug>.mp4"
```

O validador confere arquivos, estrutura básica de `DADOS.json`, campos de fonte, URLs, status conferido, aritmética de comparações, SRT (timestamps, sobreposição e linhas), codecs, resolução, fps, sincronização, loudness e pico. Com o Python do `venv-mapa`, ele também roda o gate do `plano_visual.json` e o auditor de vídeo do Mapa Vivo (`recursos/mapa-vivo/`, comandos em `LEIA.md`); para relatórios JSON/Markdown e folha de contato, use `auditar.py`. Ele não substitui a revisão humana de fatos, mapa, legenda, licenças, colisões, retenção ou áudio.

**Regra de pausa:** atualizar este método, o starter ou scripts não autoriza renderizar nem publicar. Produção permanece pausada enquanto `CANAL.md` indicar esse estado.
