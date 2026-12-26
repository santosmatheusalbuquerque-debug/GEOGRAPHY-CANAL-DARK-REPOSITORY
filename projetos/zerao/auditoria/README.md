# Auditoria Mapa Vivo — Zerão

Auditoria do Short **já entregue** (`projetos/zerao/entrega/zerao.mp4`, 32,2 s) feita pelo
`recursos/mapa-vivo` em 26/12/2026. O vídeo entregue **não foi alterado**. Produção segue pausada.

## Arquivos

| Arquivo | O que é |
|---|---|
| `plano_visual_atual.json` | linha do tempo REAL do vídeo entregue, reconstruída de `ferramentas/render.py` (`SEG`, `CUTS`, `SAT_CFG`) e dos tempos de fala |
| `auditoria-plano.json/.md` | resultado do gate no plano atual: **REPROVADO, 15 erros e 3 alertas** (régua Mapa Vivo v1.1.0) |
| `auditoria-video.json/.md` | resultado do auditor de vídeo no MP4 entregue: **REPROVADO, 4 erros e 1 alerta** |
| `folha_trechos.jpg` | folha de contato dos trechos de fundo detectados no MP4 (com o grupo de fundo repetido) |
| `plano_visual_proposto.json` | proposta de reestruturação para uma v2, alinhada às palavras reais da narração: **APROVADA, 0 erros e 0 alertas** (16 ganchos; régua v1.1.0) |
| `auditoria-proposta.json/.md` | resultado do gate na proposta (inclui o callback final autorizado) |

## O que reprova no vídeo entregue

**No plano (15 erros e 3 alertas, após a régua v1.1.0):**

- `E_MAPA_LONGO` — `C_BR` fica **8,70 s contínuos** (0,00–8,70 s, beats `b01`+`b02`+`b03`);
  `CAMPO` fica **5,50 s** (16,40–21,90 s).
- `E_VISUAL_REPETIDO` — 4 looks repetidos: `C_BR` (sem moldura, escuro) em 3 beats;
  `MAC`, `ZERAO` e `CAMPO` (todos sem moldura) em 2 beats cada.
- `E_TROCA_FRACA` — 5 trocas mudam menos de 2 eixos: `b01→b02` e `b02→b03` mudam **0**;
  `b03→b04`, `b05→b06` e `b08→b09` mudam só a base (o zoom no Amapá e a troca de canvas de
  satélite continuam parecendo o mesmo mapa).
- `E_LINGUAGEM_SEGUIDA` — `mapa_politico` por 4 beats / 10,90 s.
- `E_SEM_GRUPO` — nenhum beat usa mapa deslizante/comparativo (slider, lupa, camadas, abas).
- `E_GANCHO_LACUNA` — 4,10 s sem nenhum evento de gancho entre 0,00 e 4,10 s.
- Alerta: `A_GANCHO_LACUNA` — 3,80 s sem gancho entre 12,60 e 16,40 s.

**No vídeo (4 erros):** o auditor visual confirma o problema e mostra o efeito na tela:

- `V_MAPA_LONGO` — fundo contínuo de **11,00 s** (0,00–11,00 s) e de **5,50 s** (16,50–22,00 s).
  Note que o zoom `C_BR → C_AP` em 8,7 s **não** conta como troca de fundo no vídeo: para quem
  assiste, é o mesmo mapa com zoom.
- `V_FUNDO_REPETIDO` — o fundo de satélite aparece em 3 trechos (12,7–16,5, 22,0–25,1,
  25,1–28,1 = 9,9 s) e o campo desenhado em 2 trechos (16,5–22,0 e 28,1–32,2 = 9,6 s).
- Alerta: `A_POUCOS_CORTES` — 6 trocas de fundo em 32,2 s (1,86 por 10 s; meta ≥ 2,0).

## O que a proposta muda (para uma v2, quando o usuário autorizar)

`plano_visual_proposto.json` mantém a fala e a duração (32,2 s) e reorganiza a tela em **12 beats**
com **9 bases de canvas**, **7 linguagens** e **16 ganchos** (11 tipos), sem nenhum trecho acima de
**4,1 s** e sem lacunas acima de **2,55 s**:

- o gancho inicial virou `Brasil político em hexágono noturno` (0–2,1 s) → `globo girando` (2,1–4,3 s);
- `MAC` e `ZERAO` em satélite agora usam recortes diferentes (escudo ciano × círculo gelo) e
  entram com slider;
- o campo de 16,5–22,1 s virou dois canvases (`campo_linha` em faixa verde e
  `campo_dois_hemisferios` em portal noturno) com payoff em 18,0 s;
- a volta final do campo em 28,1 s é o único `callback: true` (3ª aparição autorizada no terço final);
- 1990 e o apelido viraram relevo âmbar e grade hexagonal carmim, cada um com seu gancho.

A proposta **não foi renderizada** e depende de canvas/linguagens que o render atual ainda não tem
(globo, coropleta, relevo, grade hex) e dos efeitos de `recursos/mapa-vivo`. Só copie para
`projetos/zerao/plano_visual.json` quando o render realmente desenhar esses beats: o
`ferramentas/render.py` agora exige um plano aprovado antes de gerar qualquer quadro.

## Reproduzir a auditoria

Na raiz do repositório, com o Python do `venv-mapa`:

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py "recursos\mapa-vivo\auditar.py" plano "projetos\zerao\auditoria\plano_visual_atual.json" --gate
& $py "recursos\mapa-vivo\auditar.py" video "projetos\zerao\entrega\zerao.mp4" `
    --folha "projetos\zerao\auditoria\folha_trechos.jpg" --gate
& $py "recursos\mapa-vivo\auditar.py" plano "projetos\zerao\auditoria\plano_visual_proposto.json" --gate
```
