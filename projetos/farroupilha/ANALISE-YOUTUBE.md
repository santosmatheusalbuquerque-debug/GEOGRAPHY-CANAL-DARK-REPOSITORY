# Análise do Short publicado — "Por que o Rio Grande do Sul quase virou um país independente?"

- **Link:** https://youtube.com/shorts/x9vFlFwDXDI · **ID:** `x9vFlFwDXDI` · canal **ARQUIVO 404**
- **Publicado:** 26/12/2026 (upload_date `20261226`) · **coletado em:** 26/12/2026, com 2 inscritos e 0 visualizações (cedo demais para ler retenção; esta análise é do que está na tela, no som e nos metadados, contra as refs 01–04 de `time/REGUA_REFERENCIA.md` e as regras de `BASE_ARQUIVO404.md` / `docs/01-REFERENCIAS-E-ESTILO.md`).
- **O que foi ao ar:** `entrega/farroupilha.mp4` (**v1**, 48,86 s) com o áudio antigo. A **v2** (`ferramentas/render2.py`, `previa2/`, `recursos/template-short/`) e o áudio remixado (`entrega/farroupilha_audio_novo.mp4`) são posteriores à publicação e **não** estão no vídeo publicado.
- **Evidências e scripts:** tudo em `projetos/farroupilha/analise/` — `medidas.json`, `medidas_extra.json`, `medidas_audio.json`, `medidas_video_extra.json`, `medir.py`, `medir_extra.py`, `medir_audio.py`, `medir_video_extra.py` e `quadros/` (folhas de contato 1 fps 5 q/s no gancho e no CTA, quadros inteiros, recortes, miniatura).

---

## 1. Veredito em 6 linhas

1. **O que já está no nível das referências:** gancho no quadro 0 (watermark) e título completo em **0,10 s**; título-pergunta forte (3 linhas, Anton, amarelo no "PAÍS?"); legendas karaokê de 1 linha, caixa alta, 2–3 palavras; voz Antonio seca e clara; 3 imagens reais de época; 3 carimbos com "punch"; contador 0→25%; CTA com pergunta + pedido; mix em −14,7 LUFS e pico −4,4 dBFS; densidade baixa (não lota a tela).
2. **O que mais separa de "profissional":** o vídeo é **um único mapa de satélite com a mesma silhueta do RS por 49 s**, **zero cortes de cena**, e os únicos dois "eventos" são dois **flashes brancos de 0,84 s** (8,0–8,7 s e 42,5–43,2 s) que estouram o brilho (124 contra média 47). Nenhum zoom local em Porto Alegre, Seival, Laguna ou Ponche Verde; nenhuma seta, rota ou divisão na guerra. As refs 01/02 viajam no mapa com 2 e 11 picos gráficos; 03/04 cortam a cada 2,4–3,15 s e 1,5 s.
3. **O que é obrigatório corrigir agora (sem re-render):** a **descrição publicada não tem nenhum crédito** — falta o crédito obrigatório EOX (CC BY 4.0). Também faltam fontes, hashtags, e a categoria está em "People & Blogs". Os textos prontos estão no §5.
4. **Erro de mapa na v1:** o pin "1836 · SEIVAL" foi cravado em (−53,47, −30,49) — **Caçapava do Sul**, cerca de **105 km ao norte** do local real da Batalha do Seival (Candiota/Bagé, ≈ 31°25′S 53°43′W, conforme Wikipedia EN e Prefeitura de Candiota). E **Ponche Verde nunca é marcado no mapa**: os carimbos "PAZ · 1845"/"ANISTIA" caem sobre o sul do RS, dando a entender que o tratado foi ali. A v2 do template já põe pin em Ponche Verde, mas confira a coordenada (região de Dom Pedrito).
5. **O áudio publicado é o antigo, com chiado:** nas pausas, **46,9 % da energia está acima de 300 Hz** (ruído branco do drone). A remixagem local (`audio_novo`) derruba para **7,7 %** — mas não foi a publicada. O YouTube não deixa trocar áudio de Short publicado; a correção vale para os próximos.
6. **O que a v2 já cobre:** cenário cartográfico no gancho e no CTA, 5 satélites locais (POA, Seival, Laguna, Ponche Verde, Uruguai), cor por fase (ouro/sangue/frio), tooltips, rota Piratini→Laguna, punch-ins — é exatamente a direção certa (checklist em `recursos/template-short/LEIAME.md`). Falta só publicar um Short novo com ela.

---

## 2. Ficha técnica — publicado × entrega local

| | publicado (YouTube) | `entrega/farroupilha.mp4` | `entrega/farroupilha_audio_novo.mp4` |
|---|---|---|---|
| vídeo | AV1 Main 1080×1920, 30 fps, 1 466 quadros, **1,30 Mbps** | H.264 High 1080×1920, 30 fps, 1 465 quadros, 12,06 Mbps | (mesmo vídeo) |
| áudio | AAC 44,1 kHz estéreo 128 kbps | AAC 48 kHz 192 kbps | AAC 48 kHz |
| duração / tamanho | 48,924 s · 8,76 MB | 48,859 s · 74,86 MB | 48,83 s · 74,86 MB |
| loudness (EBU R128) | −14,7 LUFS · LRA 1,9 LU · pico −4,4 dBFS | −14,7 · 1,8 · −4,4 | −14,8 · 1,8 · −4,5 |
| canal | L−R máx −41,5 dB (média −81,9) → **conteúdo mono** | mono | mono |

- **PSNR publicado × entrega local** em 10 instantes: **34,4–37,1 dB** global e **32,8–40,3 dB** no recorte do mapa (`quadros/cmp_crop_22.50_local_vs_publicado.jpg`). Confirma que o publicado é a mesma edição de `entrega/farroupilha.mp4`; a transcodificação AV1 a 1,3 Mbps segura o grão e não cria banding visível.
- O `som/mix.wav` atual (−14,8 LUFS, pico −1,5 dBFS no WAV) foi regerado às 01:29 pelo `audio.py` novo; não corresponde ao que está no ar.
- `ferramentas/bin/ffmpeg.exe` e `.venv` citados no `STATUS.md` estão na verdade em `ferramentas/` da **raiz** (o `render.py` usa `RAIZ/ferramentas/bin/ffmpeg.exe`); a pasta `projetos/farroupilha/ferramentas/` tem só os 8 `.py`.

---

## 3. Medido × régua das referências

| grandeza | este Short | refs 01–04 | leitura |
|---|---|---|---|
| duração / formato | 48,9 s · 1080×1920 · 30 fps | 18–122 s · 1080×1920 (04 em 1440×1920 60 fps) | ok, dentro de 28–70 s |
| 1º grafismo | selo em **0,00 s**; título em **0,10 s** (≥ 5 % da área do topo) | 01/03/04 em 0,00 s; 02 em 0,10–0,20 s | **ok, no padrão** |
| cortes de cena (score ≥ 0,18) | **0** | 0 · 0 · 18 · 6 | estilo "mapa contínuo", como 01/02 |
| trocas de câmera/gráfico | **2 picos**, 0,4/10 s — só os flashes brancos de 8,4 s e 42,85 s | 01: 2 picos (0,3/10 s) · 02: 11 picos (0,9/10 s) · 03: 15–18 cortes (2,5–3,0/10 s) · 04: 11 cortes (6/10 s) | contagem ok, mas 100 % dos picos são flash, zero são informação/mapa novo |
| energia de movimento por s (diff médio, 0–255) | mediana **0,72** · p90 2,13 · máx 21,0 · 3 % parado | 01: 2,01/6,26 · 02: 1,15/8,05 · 03: 1,21/7,46 · 04: 4,08/14,59 (60 fps) | **o vídeo mais parado dos cinco** (mediana 4× menor que a ref 01 e 2,8× menor que a 04); picos só em 8,0–8,7 e 42,5–43,1 |
| brilho / massa escura | **47,6** / **84,8 %** | 01: 63,9/80,2 % · 02: 119/14,6 % · 03: 202/5 % · 04: 114/32 % | alinhado ao 01 (o mais dark); 25 % mais escuro que ele; saturação 130,4 = igual à do 01 |
| paleta dominante | `#151d11` 41,7 % · `#0a101c` 39,8 % · `#4d3128` 7,5 % · `#9b731a` 4,9 % · `#c2c0bd` 3,6 % | 01: `#0b1a20` 36 % · `#1f2f36` 36 % · `#44423f` 18 % | verde-escuro + azul-marinho + ferrugem/ouro; coerente com 01 |
| legenda | Inter 800 60 px: altura de maiúscula 44 px + contorno 7 px de cada lado → **≈ 58 px visíveis**; 51 blocos, **1–3 palavras**, mediana **0,71 s**, mín **0,34 s**, máx 1,47 s | 52–66 px, caixa alta, 2–4 palavras, karaokê, centro-inferior | tamanho dentro da régua; blocos de 1 palavra e 0,34–0,40 s (CINCO, NOVE, MESES, ANOS) passam rápido demais |
| largura / margem | largura máx **928 px** → bloco "DA REPÚBLICA RIO-GRANDENSE" (23,04–24,50 s) em x 76–1004 (**+ contorno ≈ 69–1011**), fora da margem 80–960 | — | 1 bloco estoura; demais ok |
| título / CTA | Anton 84/120 px no gancho; 96 px no CTA; selo 40 px | títulos 75–145 px | hierarquia ok (título 2,7× a legenda no gancho; CTA 2,2×) |
| elementos fora a legenda (por quadro) | 1–4 (título; cartão; carimbo; pin) — pico ~5 em 38–42 s (2 carimbos + contador + rótulo + RS), 4 em 30–31 s | mediana 2–4, máx 5–7 | dentro do teto, mas os de 30–31 s e 38–42 s se **sobrepõem** (ver §4.7) |
| fala | 128 palavras (números por extenso), 0,10–47,86 s, **161 ppm**; 11 frases; pausas > 0,3 s: **nove de 0,79–0,80 s** + uma de 0,31 s | — | ppm bom; pausas idênticas de 0,8 s soam mecânicas |
| loudness | −14,7 LUFS · LRA 1,9 · pico −4,4 dBFS | 01: −14,7/1,8/−1,5 · 02: −14,5/2,9/−1,4 · 03: −15,3/1,8/−4,2 · 04: −9,7/3,8/+0,5 | loudness e pico **ok**; LRA baixíssimo (mix "achatado", como 01/03) |
| fundo nas pausas | **−30,5 dB RMS** com fala a −17,1 dB → **13,4 dB abaixo da voz**; **46,9 % da energia > 300 Hz** | regra: trilha ~18 dB abaixo, efeitos 15–19 dB, "chiado" ≤ 15 % > 300 Hz | fundo alto e com chiado; a remixagem local dá 7,7 % > 300 Hz (mesma distância RMS, mas só subgrave audível) |
| SFX | 41 eventos (9 impactos, 5 whooshes, 2 pins, 25 ticks a **13/s** em 1,9 s) | efeitos não medidos nas refs | muitos impactos iguais; ticks de 77 ms lembram metralhadora |
| cauda | 1,0 s depois da última palavra (−38 dB) | 01 cai a −42 dB no último s | ok, mas 0,4–0,5 s já bastava |

---

## 4. Problemas em ordem de prioridade

### P0 — para resolver agora, sem re-render

**1. Descrição publicada sem créditos (violação de licença) e sem fontes.**
O texto publicado tem 4 parágrafos genéricos (fala em "estudantes de história", "resumos históricos semanalmente"), não cita uma fonte e **não traz o crédito EOX obrigatório** (Sentinel-2 cloudless 2020, CC BY 4.0) nem o crédito do charque (Pedro Antunes, CC BY 2.0) nem IBGE. O `CREDITOS.md` do projeto já tinha a linha pronta — ninguém colou. Ação: substituir a descrição pelo texto do §5 (YouTube Studio → Editar). Também: **fixar um comentário** com as fontes e uma errata ("o pin do Seival no vídeo está deslocado; a batalha foi em Candiota/Bagé") — cuidado para não soar amador; uma linha só.

**2. Título, categoria e tags.**
- Título atual (106 caracteres): `Por que o Rio Grande do Sul quase virou um país independente? 🌍🤔 #historia #geografia #brasil`. As 3 hashtags no título viram 3 links azuis acima do título e comem espaço; `#historia` está sem acento; 🌍🤔 são genéricos. Sugestão: `Por que o Rio Grande do Sul quase virou um país independente?` e mandar as hashtags para a descrição. Alternativas: `O Rio Grande do Sul quase virou um país — e durou 9 anos` / `A República que o Brasil quase perdeu: Rio Grande do Sul, 1835–1845`.
- **Categoria:** está em `People & Blogs`; mudar para **Education** (ou Entertainment). Ajuda o YouTube a entender o conteúdo.
- **Tags:** só 5 (`República Rio-Grandense`, `Guerra dos Farrapos`, `Bento Gonçalves`, `República Juliana`, `história do Brasil`). Acrescentar: `Revolução Farroupilha`, `Rio Grande do Sul`, `República de Piratini`, `República Piratini`, `história do Rio Grande do Sul`, `Brasil Império`, `século XIX`, `história brasileira`, `farroupilhas`, `Ponche Verde`.
- **Promessa "semanalmente":** o texto diz "Inscreva-se para receber novos resumos históricos semanalmente". Se não houver cadência semanal, troque por "novos vídeos".

**3. Capa (thumbnail) automática e fraca.**
O `video.webp` que o YouTube gerou (1280×720) é o quadro de ~14,5 s (pin "20 SET 1835" + legenda "SETEMBRO"), com **barras laterais espelhadas e desfocadas**, escuro, **sem o título nem a pergunta**. Quem vê o Short no grid/canal não enxerga o gancho. Ação: no Studio, escolher/definir capa (se a conta já permite capa própria de Shorts, subir um 1080×1920 com o título do gancho; nos próximos, já deixar um quadro "capa" em ~1,5 s).

**4. Legendas automáticas do YouTube erradas.**
O VTT automático (pt) transcreve **"Shark"** onde a fala é *charque* (3 vezes) e **"Ceival"** onde é *Seival*. O áudio está correto (o TTS fala "xar-que" e "sei-VAL"); o erro é do reconhecimento. Como as legendas queimadas existem, isso quase não aparece para quem assiste com som, mas atrapalha busca/SEO e acessibilidade. Ação: subir um `.srt`/`.vtt` correto (temos os 51 blocos em `medidas_extra.json`) em Studio → Legendas → pt-BR; ou desligar a legenda automática em pt.

**5. Pin do Seival ~105 km ao norte; Ponche Verde sem ponto no mapa.**
`render.py` linha 340 usa `(-53.47, -30.49)` = **Caçapava do Sul**. A Batalha do Seival (10/09/1836, proclamação da República Rio-Grandense) foi nas terras do atual **Candiota/Bagé**, ≈ **31°25′S 53°43′W** (`-53.73, -31.42`, Wikipedia EN "Battle of Seival"; Prefeitura de Candiota). No quadro `f_18.50.jpg` o pin cai no centro geométrico do RS. E "Ponche Verde" (Tratado de 01/03/1845, região do atual **Dom Pedrito**, ≈ −30,98, −54,67) nunca vira pin: a fala diz "em Ponche Verde" e os carimbos "PAZ · 1845"/"ANISTIA" são carimbados sobre o **sul do RS**, como se ali fosse o local. Para o Short publicado não há correção possível além da errata em comentário/descrição; na v2 e no template, corrigir as duas coordenadas (e conferir a do Laguna/SC: hoje a v1 pinta o **estado inteiro** de SC como República Juliana, quando a república existiu em Laguna e arredores — melhor um pin em Laguna + SC esmaecida). A v1 também não mostra **1839** na tela (só "REPÚBLICA JULIANA" e "4 MESES"); incluir o ano junto do carimbo.

### P1 — para o próximo vídeo / versão v2 (alguns já atacados pelo template v2)

**6. Um mapa só, câmera quase imóvel, variedade zero de cenário (o maior problema de retenção).**
- 0 cortes de cena em 49 s; 1 único fundo (satélite EOX sul do Brasil) do quadro 0 ao 1465; a única mudança de escala é o corte de canvas em 8,4 s (A→B), escondido num flash branco. O RS ocupa ~200 px de altura no gancho (10 % da tela) e só cresce depois dos 8 s; durante os 8,4 s iniciais o "mapa" é quase só textura escura.
- As refs que mais retêm fazem o oposto: 03 corta a cada 2,4–3,15 s; 04 a cada 1,5 s; 01 e 02 viajam no mapa com a câmera e mudam o gráfico a cada frase. A régua do canal (BASE §3–4) pede **2–4 eventos visuais por frase**. Hoje há ~1 por frase no máximo.
- Os dois flashes brancos (dilatação gaussiana + mistura 94 % com branco em ±0,42 s → ~0,84 s de clara/difusa) são o pior tipo de transição num vídeo dark: o brilho médio salta de 47 para **124** (2,6×), duas vezes, e não há nenhum corte real que o justifique. A v2 do template troca por punch-in + corte seco + whoosh: certo.
- **Correção prática:** cada lugar citado ganha um satélite local ou zoom (Porto Alegre, Seival, Laguna, Ponche Verde, fronteira com o Uruguai para o charque); alternar cenário a cada 4–5 s; rota/setas para tropas e comércio; marcas de território que mudam (RS vermelho → volta ao Brasil; SC verde só na região de Laguna). Nada de flash branco.

**7. Colisões e margens (o que faz parecer amador de perto).**
- **Cartões na margem direita:** o retrato de Bento (21,0–25,2 s, cx=820, larg 330, rot 4°) ocupa x≈655–1000 e y≈860–1290; o cartão da Laguna (29,85–31,9 s, cx=730, larg 520, rot 3°) ocupa x≈470–1000. Ambos passam de x=960 — na UI do Shorts os botões de like/comentário ficam nessa faixa. A regra do canal é x 80–960.
- **Cartão da Laguna cobre o próprio assunto:** em 30,0–31,9 s o quadro pinta SC de verde, mas o cartão da pintura "Expedição à Laguna" cobre ~90 % do SC; sobra um cotovelo verde no canto (`f_30.90.jpg`).
- **Carimbos empilhados:** em 28,65–31,2 s, "REPÚBLICA JULIANA" (y 1160) e "4 MESES" (y 1270) caem sobre o vermelho do RS e o canto do cartão; em 37,8–42,8 s, "PAZ · 1845" (y 1080) e "ANISTIA" (y 1230) ficam sobre o sul do RS; a legenda "ANISTIA" (y≈1450) repete o texto do carimbo. Em 30,75–31,21 s a legenda "MESES" repete o carimbo "4 MESES". Evitar carimbo + legenda com a mesma palavra no mesmo quadro.
- **CTA por cima do mapa:** em 45,3–48,9 s, "CURTE · ACOMPANHA / @ARQUIVO404" (y 1120/1200) cai em cima do contorno amarelo do RS (`f_48.50.jpg`). A v2 usa o fundo cartográfico navy no CTA e resolve.
- **Rótulo encostando no número:** "CHARQUE DE FORA" (y 380) e o contador de 170 px (y 480) quase se tocam; o contador também encosta na borda superior do RS (41,2–42,0 s).
- **Textos repetidos:** "REPÚBLICA RIO-GRANDENSE" já está no título de 4,4–8,1 s e volta como carimbo em 23,1 s; "REPÚBLICA JULIANA" é carimbo e legenda; "@ARQUIVO404" aparece 3 vezes no CTA (selo, texto grande e narração escrita "Arquivo quatro zero quatro").
- **Contorno do RS serrilhado:** a borda amarela/vermelha é um traço grosso (~10 px) sobre um polígono simplificado — de perto vira uma "minhoca" de degraus (`quadros/_crop_borda_rs.jpg`, `_crop_rs_frame0.jpg`). Nas refs os contornos são finos e lisos. Correção: polígono de maior resolução (IBGE UF em 1:250 000 ou Natural Earth 10m), suavização/Chaikin ou traço 4–6 px, e manter `ss=2` só onde há zoom.
- **Legenda:** o tamanho está dentro da régua (Inter 800 60 px → maiúscula de 44 px + 7 px de contorno de cada lado ≈ 58 px visíveis; 52–66 px nas refs), mas os blocos de 1 palavra com 0,34–0,40 s ("CINCO", "NOVE", "MESES", "ANOS", "A PAZ") não dão tempo de leitura — mínimo prático 0,5 s. O bloco "DA REPÚBLICA RIO-GRANDENSE" estoura a margem (928 px + 14 px de contorno = 942 px; x 69–1011). O karaokê funciona e a janela y≈1450 respeita a regra do canal (refs põem a legenda mais embaixo, ~0,87–0,95 da altura, e ficam sob a UI do Shorts; a decisão do canal de subir para 1450 está certa).

**8. O conflito central não é explicado na tela (roteiro × vídeo).**
O roteiro previa no beat 2 "25 % riscado × 4 % no uruguaio" com a foto do charque; o vídeo mostra a foto do charque (9,9–13,4 s) e um carimbo **"IMPOSTO +25%"** — **sem dizer 25 % sobre o quê, quem pagava nem que o charque uruguaio pagava 4 %**. Sem o 4 %, "esgotaram o Rio Grande" fica sem prova visual e o espectador não entende por que aquilo era insustentável. No fim, o contador sobe até 25 % com o rótulo "CHARQUE DE FORA" (ambíguo: "de fora" = estrangeiro; e "paga 25 %" de quê?). **Correção:** no beat do charque, dois cartões/valores lado a lado — "CHARQUE GAÚCHO: 25 %" × "CHARQUE URUGUAIO: 4 %" (ou a conta "6× mais imposto"), e no tratado "IMPOSTO SOBRE O CHARQUE ESTRANGEIRO: 25 %". Confirmar as fontes em `roteiro.md` e registrá-las em `DADOS.json` (que ainda não existe para este projeto).

**9. O beat "Guerra longa, república dividida" não mostra a divisão nem a guerra.**
32,0–34,05 s: só a pintura da Carga de Cavalaria (Litran) e o texto "QUASE 10 ANOS DE GUERRA"; o mapa volta ao RS vermelho sem SC, sem setas, sem frentes, sem a divisão. É a frase mais abstrata do roteiro e a mais fraca em imagem. **Correção:** manter o RS vermelho e o SC/região de Laguna em outra cor, setas de tropas, ou um "split" (o RS se dividindo em duas cores) — o que o template v2 já prevê com `setas()`/`rota()`.

**10. Som publicado: chiado do drone e níveis fora da regra do canal.**
- O missão "trilha sombria" virou drone de senoides + ruído branco low-pass: nas pausas **46,9 % da energia fica entre 300 Hz e 4 kHz** (36,5 % em 300–1000 Hz + 10,4 % em 1–4 kHz), ou seja, um **chiado audível** nos 9,5 s sem fala. O `audio_novo` (só tonal, lowpass 10 kHz) reduz isso a **7,7 %**; nada mais foi alterado.
- Mesmo no áudio novo, o fundo nas pausas fica **13,4–13,6 dB abaixo da voz**; a regra do canal é trilha ~18 dB abaixo (efeitos 15–19 dB). Como o drone novo é quase todo subgrave (92 % < 300 Hz), o incomodo cai muito — mas ainda vale baixar o drone uns 3–4 dB ou aplicar ducking de 3–4 dB durante a fala, para o fundo ficar em ~−17 dB.
- 41 eventos de SFX: 9 impactos iguais, 5 whooshes, 2 pins e **25 ticks a 13/s** em 1,9 s (contador). Os ticks viram um zumbido de metralhadora; usar 8–10 ticks (a cada 0,2 s) ou trocar por um "slide" de tom subindo com o número.
- Mix 100 % mono (L−R máx −41,5 dB): no celular não muda nada, mas fones perdem a chance de panorâmica; pode deixar o drone em estéreo leve (L/R diferentes), mantendo a voz no centro.
- Loudness/pico estão corretos (−14,7 LUFS, −4,4 dBFS); o LRA 1,8 é baixo (o mix não respira). Master em −14,0 ± 0,3 deixaria 0,7 dB de margem dentro da meta.

**11. Ritmo da narração e das pausas.**
161 ppm é adequado; mas o TTS devolve **nove pausas com exatamente 0,79–0,80 s** (o `edge-tts` insere pausa por pontuação) e o vídeo mantém todas. Resultado: o ritmo pulsa "fala-fala-fala-pausa de 0,8 s" dez vezes com o mesmo compasso — mecânico. Em especial a pausa de 0,79 s logo depois do gancho (2,84→3,63 s) esfria o início. **Correção:** encurtar na edição as pausas de frase para 0,35–0,55 s (cortando silêncio do `voz.mp3` e recalculando `palavras.json`/eventos), mantendo uma pausa longa só antes do CTA. E a cauda de 1,0 s depois da última palavra (47,86→48,86 s) pode cair para 0,4–0,5 s.

**12. Duração e estrutura.**
49 s com 8 frases de conteúdo + CTA de 6,1 s (12,4 % do vídeo, 42,85 s→fim). O gancho promete "quase virou um país", a resposta (República Rio-Grandense, 1835–1845) só chega a partir de 3,6 s e o "quase" só é respondido no CTA (funciona como callback). Cabe mais eficiência: (a) chegar ao conflito (imposto) em ~3,8 s; (b) CTA em 4,5–5 s (sem 1 s de silêncio final). Nada dramático — o problema de retenção é a imagem parada, não o tamanho.

### P2 — acabamento

- **Ano "1839" nunca aparece na tela** durante a República Juliana; o período 1835–1845 só aparece no cartaz inicial. Colocar "1839" no carimbo ("1839 · REPÚBLICA JULIANA") e "4 MESES" embaixo.
- **"20 SET 1835"** no pin de Porto Alegre está correto, mas a legenda diz só "Setembro"; o ano 1835 aparece escrito por extenso na legenda ("EM MIL OITOCENTOS E TRINTA E CINCO") — **as legendas queimadas usam números por extenso** ("EM MIL OITOCENTOS E TRINTA E SEIS NO SEIVAL", "VINTE E CINCO POR CENTO", "ARQUIVO QUATRO ZERO QUATRO"), enquanto os carimbos usam "1836", "1845", "25%". Padronizar: TTS lê por extenso, **legenda mostra o numeral** (1835, 1836, 1839, 1845, 25 %, @ARQUIVO404). Isso também encurta blocos (51 → ~38) e elimina blocos de 1 palavra/0,34 s.
- **Título do vídeo ≠ gancho falado:** o título pergunta "Por que…" e o gancho diz "Sabia que…". Não é erro, mas o alinhamento ajuda a promessa.
- **Legenda automática do YouTube OK para o resto:** "Ponche Verde", "farroupilhas", "Bento Gonçalves" saem certos; só "Shark"/"Ceival" e "República Riograndense" (grafia) fogem.
- **`CREDITOS.md`:** a linha pronta para a descrição usa redação diferente da obrigatória ("Sentinel-2 cloudless by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2020)"). Usar a redação de `CREDITOS-E-LICENCAS.md` (e do `mapa_kit.FONTES_TILES["eox"]["credito"]`), com link da licença CC BY 4.0 e indicação de alterações. Incluir também o crédito do charque (Pedro Antunes, CC BY 2.0, com link) — faltava no texto pronto.
- **Rastreabilidade do projeto:** corrigida nesta revisão: `BRIEFING.md`, `DADOS.json`, `ROTEIRO.md` e `CREDITOS.md` foram adicionados. `roteiro.md` original foi preservado como registro da v1; `ROTEIRO.md` é um rascunho corrigido v2, ainda não aprovado.
- **`STATUS.md`:** reescrito para distinguir v1 publicada, áudio alternativo, código render2 e prévias antigas; registra os P0 pendentes no Studio e o QA local.
- **Tamanho do repositório:** antes desta análise, `git add -A --dry-run` apontava **1 116 arquivos / 1 369,7 MB** — e `ferramentas/bin/ffmpeg.exe` (231 MB), `ffprobe.exe` (231 MB) e `previa/video_mudo.mp4` (176 MB) passam do **limite de 100 MB por arquivo do GitHub** (o push falharia). Adicionado ao `.gitignore` nesta tarefa: `ferramentas/.venv/`, `ferramentas/bin/`, `_removidos/`, `projetos/*/previa/`, `projetos/*/previa2/`, `projetos/*/entrega/*.mp4`, `projetos/*/som/*.wav`, `projetos/*/narracoes/*.mp3`. Resultado medido: **1 067 arquivos / 450,9 MB**, maior arquivo 60,7 MB (`referencias/02 - …mp4`); continuam versionáveis a análise, os scripts, `youtube/published/` (8,4 MB), `recursos/template-short/` e `render2.py`. Observação: `.opencode/edit-labs-ai` sozinho responde por 137,7 MB (plugin vendorizado — decisão anterior, não mexido).

---

## 5. Textos prontos para colar no YouTube Studio

> Conferir os links das fontes antes de colar (os do roteiro estão sem `https://`). Os créditos abaixo já seguem a redação obrigatória.

### 5.1 Descrição

**Usar a versão revisada e pronta para copiar em `youtube/published/descricao-corrigida.txt`.** Ela substitui o texto antigo desta análise, corrige a explicação dos percentuais 25%/4%, acrescenta fontes diretas, inclui o crédito obrigatório EOX, IBGE, Natural Earth e charque CC BY 2.0, e traz uma errata transparente para o pin de Seival. O arquivo é local; nada foi alterado no YouTube Studio.

### 5.1.1 Legendas corrigidas

`youtube/published/farroupilha.pt-BR.srt` foi montado a partir dos tempos da narração original em `narracoes/palavras.json`, preservando o que foi falado e corrigindo os erros automáticos “Shark” → “charque” e “Ceival” → “Seival”. O SRT está sincronizado com a v1 e pronto para revisão final antes de subir no Studio.

### 5.2 Título

`Por que o Rio Grande do Sul quase virou um país independente?` (hashtags saem do título)

### 5.3 Comentário fixado

Usar o texto revisado em `youtube/published/comentario-fixado-corrigido.txt`. Ele reconhece o erro do marcador sem afirmar que a coordenada de referência da localidade seja o ponto exato da batalha.

### 5.4 Ajustes no Studio (1 minuto)

- Categoria: Education · Idioma: Português (Brasil) · Comentários: permitidos.
- Capa: escolher quadro com o título do gancho (ou subir arte própria se o Studio permitir).
- Legendas: desligar automáticas em pt ou subir `.srt` correto; tags do §4.2.

---

## 6. Regras para o próximo Short (o que medir antes de publicar)

| checagem | critério | como |
|---|---|---|
| gancho | título/grafismo em ≤ 0,2 s | `analise/medir_video_extra.py` (`onset`) |
| cortes/eventos | 2–4 eventos visuais por frase; cenário troca a cada ≤ 5 s; ≥ 1 satélite local por lugar citado | `render.py --quadros` em cada troca + folha 1 fps |
| flash branco | proibido (brilho/s não pode passar de ~2× a média) | `medir_video_extra.py` (`cor.brilho_por_s`) |
| cenas | contar cortes/eventos: não deixar 0 em vídeo > 30 s | `medir.py` (`cenas_histerese`, `movimento.picos`) |
| margens | tudo em x 80–960, y 260–1420; legenda y≈1450; nada sobre o RS no CTA | medir caixa dos cartões/carimbos |
| legenda | Inter 800 ≥ 60 px (cap ≥ 44 px), 2–3 palavras, ≥ 0,5 s por bloco, numeral em vez de extenso, largura + contorno ≤ 880 px | `medir_extra.py` (`legendas`) |
| mapa | pin conferido em 2 fontes (lat/lon); local do tratado/batalha marcado; pin não no centro "genérico" | conferir cada coordenada do `render.py` |
| som | −14,0 ± 0,3 LUFS · pico ≤ −1 dBTP · pausas: > 300 Hz ≤ 15 % · fundo ≤ −17 dB em relação à fala · ≤ 10 ticks no contador | `medir_audio.py` |
| créditos | descrição com EOX (redação obrigatória), IBGE, CC BY com autor+licença+alterações, fontes | `CREDITOS-E-LICENCAS.md` (checklist) |
| ficha do vídeo | título sem hashtags, categoria Education, tags ≥ 10, descrição com pergunta CTA e sem promessa de cadência | §5 |
| capa | quadro com título (não capa automática) | Studio |

---

## 7. Arquivos gerados nesta análise (todos dentro do projeto)

```
projetos/farroupilha/ANALISE-YOUTUBE.md   # esta análise
projetos/farroupilha/analise/
├── medir.py                 # ffprobe, folhas de contato, cenas, movimento, cor, onset, PSNR (≈ 13 min)
├── medir_extra.py           # fala, blocos de legenda, tamanhos de fonte, stems de áudio (≈ 5 s)
├── medir_audio.py           # loudness, chiado nas pausas, canais, eventos (≈ 15 s)
├── medir_video_extra.py     # cenas/brilho/onset por ffmpeg, VTT do YouTube (≈ 40 s)
├── medidas.json             # números do medir.py
├── medidas_extra.json       # números do medir_extra.py
├── medidas_audio.json       # números do medir_audio.py
├── medidas_video_extra.json # números do medir_video_extra.py
└── quadros/                 # 1fps_folha1..2, gancho4_folha1, inicio10_folha1, cta4_folha1..2,
                             # f_*.jpg (quadros inteiros), cmp_* (local × publicado), crops, thumb_youtube.jpg
```

Rodar de novo (PowerShell, na raiz do projeto):

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py "projetos\farroupilha\analise\medir_extra.py"
& $py "projetos\farroupilha\analise\medir_audio.py"
& $py "projetos\farroupilha\analise\medir_video_extra.py"
# & $py "projetos\farroupilha\analise\medir.py"   # Pesado (decodifica o vídeo várias vezes); só se precisar refazer as folhas/PSNR.
```
