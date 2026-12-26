# 06 — Pipeline de vídeo, motor visual e gates de qualidade

> Versão 2 · 26/12/2026. Inclui extensão opcional para âncoras word-ID/revisão após estudo de Agent Video Editor. Objetivo: produzir vídeos consistentes, verificáveis, visualmente variados e baratos de iterar. O pipeline separa pesquisa, narrativa, mapas, áudio, render e QA. Nenhum render completo antes da aprovação do quadro-chave.

## 1. Fluxo oficial

`Descoberta → Pesquisa → Dados → Briefing → Roteiro → Voz → Storyboard → Quadro-chave → Render → Montagem → QA → Publicação → Aprendizado`

| Gate | Entrega mínima | Condição de avanço |
|---|---|---|
| G0 — Pauta | ficha e pontuação em `docs/05` | ângulo original, mapa útil, risco aceitável |
| G1 — Pesquisa/dados | `DADOS.json`, fontes e definições | cada afirmação central tem fonte, data e status conferido |
| G2 — Roteiro | `ROTEIRO.md` com beats e fala literal | gancho, progressão, payoff e CTA coerentes |
| G3 — Voz | narração + VTT/SRT + duração | voz clara, pronúncia e pausas revisadas |
| G4 — Plano visual/quadro-chave | `plano_visual.json` aprovado no Mapa Vivo + quadro 0 e quadros de cada cena crítica | gate sem erros; legibilidade, mapa correto, margens e hierarquia aprovados pelo usuário |
| G5 — Render/montagem | vídeo, áudio, legendas e créditos | render completo só após G4; o `render.py` recusa rodar sem `plano_visual.json` aprovado |
| G6 — QA técnico/editorial | relatório `validar.py` + checklist manual | sem erro bloqueador; vídeo assistido com som |
| G7 — Publicação | título, descrição, capa, idioma, legendas e URL | autorização do usuário antes de publicar ou editar Studio |
| G8 — Aprendizado | métricas e pós-mortem | dados registrados; próxima hipótese definida |

A produção permanece pausada enquanto `CANAL.md` disser que está pausada. Atualizar documentação, dados e scripts não autoriza renderizar nem publicar.

## 2. Estrutura obrigatória de projeto

Copiar `projetos/_modelo/` para `projetos/<slug>/`. Manter:
- `BRIEFING.md`: promessa, público, motor, visual e riscos;
- `DADOS.json`: números, coordenadas, comparações e fontes;
- `ROTEIRO.md`: fala e beats;
- `plano_visual.json`: linha do tempo visual (beats com `base`, `linguagem`, `forma`, `paleta`, `interacoes`) + `ganchos`, `promessa` e `payoff` — auditado pelo Mapa Vivo (§5.1); beats podem opcionalmente apontar para IDs estáveis de palavra no manifesto `audio/palavras.json`.
- `CREDITOS.md`: assets e licenças;
- `validar.py`: preflight e QA técnico;
- `audio/`: voz, trilha, stems e master;
- `quadros/`: quadro-chave e frames;
- `entrega/`: master, legendas e descrição.

Um projeto não deve depender de caminhos para pastas de outro projeto, de nomes fixos como `farroupilha`, ou de uma narração global. Caminhos devem ser derivados de `Path(__file__)` e os parâmetros de cada vídeo devem morar no projeto.

## 3. Contrato de dados e pesquisa

Cada registro factual deve ter:
- `id` único;
- valor numérico e unidade, quando aplicável;
- rótulo que aparece na tela;
- fonte, URL, ano/data de referência;
- definição e escopo;
- `conferido: true` somente após abrir e validar a fonte;
- observação de incerteza ou conflito, quando houver.

Para comparações, registrar os IDs dos dois lados, operação, resultado e regra de arredondamento. `validar.py` confere a aritmética, mas não substitui a conferência histórica, estatística ou cartográfica.

### Coordenadas e mapas

- Preferir dados oficiais (IBGE, IPHAE, órgãos municipais, institutos geográficos) e conferir em uma segunda fonte independente quando o pin sustentar uma afirmação central.
- Guardar longitude, latitude, datum, fonte, escala/precisão e o que o ponto representa.
- Diferenciar: localidade, sede municipal, monumento/memorial, campo histórico, frente militar e coordenada exata do evento.
- Se só houver coordenada de memorial, nomear o pin como “marco/obelisco” ou “região histórica”; não o apresentar como local exato do acontecimento.
- Não deslocar um pin para um ponto bonito do mapa. Se a precisão não puder ser defendida, usar área sombreada ou marcador regional.
- Em distâncias e rotas, declarar se são geodésicas, em linha reta, por estrada ou estimativas de viagem. Não misturar essas medidas.

### Fontes e conflitos

Prioridade: documento primário, órgão oficial, artigo acadêmico revisado, museu/arquivo/universidade; depois imprensa de qualidade; enciclopédia colaborativa como pista, não como única prova. Quando fontes divergem, registrar as versões e escolher a formulação mais cautelosa. Não esconder incerteza com números decimais excessivos.

## 4. Roteiro: uma frase, uma mudança visual com propósito

Cada beat deve especificar:
- tempo aproximado e fala literal;
- objetivo narrativo;
- o que muda no mapa/quadro;
- número ou rótulo exibido;
- origem do dado;
- interação do espectador, se houver;
- `base`, `linguagem`, `forma`, `paleta` e `interacoes` registradas no `plano_visual.json` (ver §5.1);
- gancho/evento de retenção do trecho (qual dos tipos do Mapa Vivo);
- som/evento, apenas se ajudar a leitura.

Estrutura-base de 20–45 s (adaptar à história):
- 0–1,5 s: imagem e promessa;
- 1,5–5 s: regra do desafio ou contexto mínimo;
- 5–20 s: 2–4 etapas/pistas com informação nova;
- 20–35 s: complicação, virada ou exceção;
- final: payoff e pergunta específica.

Não sacrificar clareza para encaixar duração fixa. O texto do TTS deve ser escrito para fala natural, com nomes e números testados. Números por extenso no texto de voz ajudam a pronúncia; rótulos gráficos podem usar algarismos. Legenda/transcrição deve permanecer fiel ao que foi falado, sem trocar palavras por números e comprometer acessibilidade.

## 5. Design de mapas e linguagem visual

Escolher o mapa que melhor explica a pauta:
- satélite: textura real e exploração;
- atlas político: países/UFs e fronteiras;
- topográfico: relevo e barreiras;
- clima: chuva, temperatura e vento;
- densidade/heatmap: concentração e vazios;
- cartograma: deformação proporcional a uma variável;
- fluxo/rotas: deslocamentos, conexões e comparação de caminhos;
- globo/projeção: escala global, fusos e antípodas;
- mapa histórico: fronteiras e linhas do tempo;
- grade/hexágonos: jogos, votação e cobertura;
- batimetria: relevo submarino;
- imagem aérea + mapa: localização e contexto humano.

### Movimento e cortes

- Cada corte deve representar mudança de assunto, escala, tempo, evidência ou ponto de vista.
- Preferir cortes secos, match cuts, pans/zooms contínuos e transições por máscara; evitar flashes brancos e blur que escondem o corte.
- Evitar movimento aleatório por quadro. Grão, shake, jitter e posição de elementos devem ser determinísticos para que o mesmo frame seja reproduzível.
- Não usar ruído visual para fingir dinamismo. O movimento deve guiar o olhar para uma informação.
- **Nenhum mapa/base fica mais de 5,0 s contínuos na tela** (meta 4,5 s). Zoom, pan ou troca de texto no mesmo canvas não contam como troca: para quebrar o trecho é preciso mudar de base, de forma/moldura ou de paleta — de preferência mais de um eixo. A regra é dura e reprova no render (Mapa Vivo, §5.1).
- A cada 2–5 s, procurar um evento de informação, não uma troca cosmética.
- Cartões, pins, tooltips, carimbos e legenda precisam ser testados juntos em quadros-chave.

### Interatividade cartográfica

Cada interação deve ter quatro fases: pergunta → tempo para agir → feedback visual → resposta. Usar alvo, radar, rota, slider temporal, máscara, contador, A/B ou camada que se transforma. Não renderizar “botões” que não funcionam. Se o público escolhe o próximo episódio, registrar o resultado e mostrar a consequência.

### Mapa Vivo: anti-repetição e ganchos múltiplos (gate obrigatório)

O `plano_visual.json` de cada projeto é auditado por `recursos/mapa-vivo/` (esquema, vocabulário e API completos em `recursos/mapa-vivo/LEIA.md`). Regras duras que **reprovam** o render:

- **Mapa/base contínuo ≤ 5,0 s** (meta 4,5 s). Beats vizinhos com o mesmo `base` somam; zoom, pan ou troca de texto no mesmo canvas não quebram o trecho.
- **Mesma `base` no máximo 2 vezes** no vídeo; a 3ª só como `callback: true` e depois de 60 % da duração. Nenhum look `(base, forma, paleta)` repetido.
- **Troca forte entre beats vizinhos**: mudar ao menos 2 eixos entre `base`, `linguagem`, `forma` e `paleta`.
- **Variedade de linguagem**: ≥ 3 linguagens cartográficas em vídeos de 20–44,9 s (2 em 10–19,9 s; 4 em ≥ 45 s); nenhuma acima de 50 % da duração; no máximo 2 beats seguidos (≤ 8 s) da mesma linguagem.
- **Interação**: todo beat tem ao menos uma interação; em vídeo ≥ 18 s, usar pelo menos um recurso de cada grupo — contorno dinâmico, mapa deslizante/comparativo (slider, lupa, camadas, abas) e destaque de região.
- **Ganchos múltiplos**: primeiro gancho em ≤ 0,2 s; lacuna entre ganchos ≤ 3,2 s (meta 2,8 s; o CTA final cobre até o fim); ≥ 3 ganchos por 10 s; ≥ 5 tipos; nenhum tipo 3× seguidas; CTA depois de 75 %; `promessa` e `payoff` dentro de 55–97 % da duração, com gancho `payoff` no mesmo instante.

Todos os entrypoints `render*.py` (starter, Farroupilha v1/v2 e Zerão PT/EN) chamam `exigir_plano(PROJ / "plano_visual.json", sys_exit=True)` **antes** de gerar qualquer quadro: sem plano aprovado o processo para (código 2). O `validar.py` também audita o plano e, com `--video`, roda o auditor visual do MP4 (`V_MAPA_LONGO` > 5 s; `V_FUNDO_REPETIDO` em 3+ trechos ou total > 5 s; alerta de poucos cortes). Para rodar à mão, com o Python do `venv-mapa`:

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py "recursos\mapa-vivo\auditar.py" plano "projetos\<slug>\plano_visual.json" --gate
& $py "recursos\mapa-vivo\auditar.py" video "projetos\<slug>\entrega\<slug>.mp4" --folha "saida\folha.jpg" --gate
```

O auditor de vídeo é visual: corte seco e transição forte contam como troca de fundo; zoom/corte no mesmo mapa **não** conta (de propósito — é o defeito que queremos pegar). Fundos parecidos por acaso podem cair no mesmo grupo; conferir o relatório e a folha de contato. Nem o gate nem o auditor substituem a revisão humana de mapa e dados.

## 6. Composição e margens de segurança

Referência para Shorts 1080×1920:
- conteúdo principal entre x=80 e x=960;
- zona útil de conteúdo aproximadamente y=260–1420;
- legenda de fala em y≈1450, com ajuste após visualização em celular;
- título/gancho no topo sem colidir com nome do canal ou interface;
- manter CTAs e informação essencial fora da coluna direita de botões;
- texto de uma linha não deve ultrapassar aproximadamente 880 px incluindo contorno;
- cartões não podem cobrir o local geográfico que a fala está explicando.

No quadro-chave, conferir miniatura em tamanho pequeno, acentos, contraste, hierarquia, área segura e leitura sem áudio. Conferir também no preview do app, não só na tela cheia do desktop.

## 7. Sistema de áudio

Metas de partida, sujeitas à escuta:
- loudness integrado: −14 LUFS ±0,5;
- true peak: ≤ −1 dBTP;
- trilha contínua em pausas e sob voz: aproximadamente 17–18 dB abaixo da voz, ajustada por escuta;
- voz no centro e inteligível; trilha pode ter estéreo discreto;
- ruído tonal/ambiente sem chiado perceptível; energia acima de 300 Hz nas pausas ≤15% como alarme de QA, não como substituto de audição;
- efeitos pontuais sem mascarar sílabas; limitar impactos repetidos;
- contador com até 8–10 ticks espaçados, ou um único som contínuo de subida;
- pausas variáveis e naturais; não manter pausas idênticas de 0,8 s em toda frase;
- evitar clipping, distorção e cauda excessiva.

Ducking deve ser medido no mix final. O valor do fader sozinho não prova que a trilha está 18 dB abaixo da voz. Fazer medição por trechos de fala e pausas, e ouvir em celular/fones.

## 8. Legendas, acessibilidade e metadados

- Legendas queimadas: 1–2 linhas, alto contraste, sem cobrir o mapa importante.
- Sincronizar com o áudio final, não com uma versão antiga da voz.
- Exportar SRT/VTT corrigido para nomes próprios, lugares e termos que ASR costuma errar.
- Revisar pronúncia de topônimos antes de gerar a voz definitiva.
- Título: promessa clara, sem encher de hashtags/emojis.
- Descrição: resumo curto, fontes e créditos obrigatórios, licenças e alterações, CTA específico.
- Categoria e tags devem refletir o conteúdo real; tags não substituem título, descrição e qualidade.
- Capa/thumbnail: preparar frame dedicado e verificar o que a interface atual do YouTube permite para Shorts; não presumir que a capa automática escolherá o melhor quadro.

## 9. QA automatizado e humano

Executar:
```powershell
py -3.12 "projetos\\<slug>\\validar.py"
py -3.12 "projetos\\<slug>\\validar.py" --video "entrega\\<slug>.mp4"
```

O script verifica arquivos-base, JSON, referências de dados, contas, SRT (timestamps, sobreposição e número de linhas), resolução, fps, codecs, sincronização, loudness e pico. Com o Python do `venv-mapa`, ele também roda o gate do `plano_visual.json` e, com `--video`, o auditor visual do Mapa Vivo; para relatórios JSON/Markdown e folha de contato, use `recursos/mapa-vivo/auditar.py` (§5.1). Ele não consegue validar sozinho se o mapa está historicamente correto, se a legenda faz sentido, se a composição colide com UI, se o gancho prende ou se o payoff satisfaz.

### Checklist humano obrigatório

- [ ] O frame 0 comunica a premissa sem áudio.
- [ ] O gancho é pago; sem clickbait vazio.
- [ ] Cada afirmação central aparece em `DADOS.json` e tem fonte.
- [ ] Pins e rotas têm significado geográfico correto; memorial não é confundido com local exato.
- [ ] O mapa revela algo, não é só fundo.
- [ ] `plano_visual.json` aprovado no Mapa Vivo; nenhum mapa/base passou de 5 s contínuos na tela.
- [ ] Nenhum look `(base, forma, paleta)` repetido; cada troca de beat muda ao menos 2 eixos; há slider/comparação, contorno animado e destaque de região.
- [ ] Ganchos a cada ≤ 3,2 s (meta 2,8 s; ≥ 3 por 10 s, ≥ 5 tipos), CTA específico no fim e payoff dentro da promessa.
- [ ] Se for lista, cada item tem microgancho de entrada, prova visual, revelação e ponte para o próximo; o item final entrega o maior payoff.
- [ ] Folha de contato do auditor de vídeo conferida: sem fundo repetido em 3+ trechos.
- [ ] Cada cena tem uma função e uma mudança informativa.
- [ ] Não há flash branco, flicker, jitter aleatório, serrilhado, artefatos ou transições involuntárias.
- [ ] Nenhum cartão cobre o objeto explicado.
- [ ] Textos e legendas respeitam margens e são legíveis em celular.
- [ ] Voz e música estão equilibradas; sem chiado, clipping ou SFX excessivos.
- [ ] SRT/VTT revisado e sincronizado.
- [ ] Créditos e licenças completos na descrição.
- [ ] Assistir do início ao fim com som e sem pausas.
- [ ] Revisar um frame a cada troca de cena e uma folha de contato do vídeo inteiro.

## 10. Publicação e pós-mortem

Antes de editar Studio, trocar descrição, capa, legenda ou publicar, pedir confirmação do usuário. Após publicar:
1. guardar URL, data, título e versão exata do master;
2. preservar o arquivo publicado; nunca substituir mentalmente v1 por uma renderização local posterior;
3. registrar mudanças entre versões;
4. coletar métricas após janelas comparáveis (por exemplo, 24 h, 7 dias e 28 dias), sem tratar a primeira hora como veredito;
5. identificar o maior ponto de queda e o maior momento de retenção;
6. registrar uma hipótese para o próximo Short.

## 11. Decisão específica sobre Farroupilha v1

- O publicado é `entrega/farroupilha.mp4` (v1); não é o áudio remixado nem o render2.
- Não tentar “trocar” o áudio do Short publicado: preparar um novo upload só se o usuário decidir.
- A v2 local é material de desenvolvimento, não uma substituição publicada.
- Corrigir o mapa e as afirmações antes de qualquer novo uso: Seival deve apontar para a localidade histórica com rótulo de aproximação; Ponche Verde deve apontar para o marco/região histórica e não fingir coordenada exata do campo.
- A comparação 25% × 4% deve explicar que a fala de 1835 citava aumento aproximado de 25% no preço final do charque gaúcho, enquanto o produto oriental era tributado em 4%; não resumir os dois como alíquotas equivalentes sem contexto.
- Não apresentar 25% como cláusula do Tratado de Ponche Verde. Separar o contexto tributário de 1835 da paz/anistia de 1845.
- O erro do pin no vídeo já publicado deve ser corrigido com transparência se a descrição/comentário for atualizado; o usuário decide se quer aplicar isso no Studio.

## 12. Auditoria Mapa Vivo do Zerão (26/12/2026)

O Short entregue `projetos/zerao/entrega/zerao.mp4` (32,2 s) foi **reprovado** no Mapa Vivo no plano e no vídeo: `C_BR` ficou 8,70 s contínuos no plano (o zoom até o Amapá não quebra o fundo na tela — 11,0 s no auditor de vídeo), `CAMPO` ficou 5,50 s, 4 looks se repetiram, `mapa_politico` ficou 10,9 s seguidos, não houve slider/comparação e o primeiro intervalo sem gancho teve 4,1 s. Evidências em `projetos/zerao/auditoria/` (`README.md`, relatórios JSON/MD, folha de contato) e uma proposta de v2 aprovada no gate (12 beats, 7 linguagens, 14 ganchos, trecho máximo 4,1 s), **não renderizada**. A regra vale para qualquer vídeo novo: plano aprovado antes do render e auditor de vídeo no QA.

