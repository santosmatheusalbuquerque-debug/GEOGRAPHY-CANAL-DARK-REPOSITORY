# Modelo de projeto — Arquivo 404

Este é o starter oficial. Ele separa documentação, dados, render de quadro-chave, mixagem e validação.

## Criar um projeto

Na raiz do repositório, PowerShell:

```powershell
$slug = "meu-video"
Copy-Item -Recurse "projetos\_modelo" "projetos\$slug"
New-Item -ItemType Directory -Force "projetos\$slug\audio","projetos\$slug\quadros","projetos\$slug\entrega" | Out-Null
```

## Arquivos

- `BRIEFING.md`: premissa, motor editorial, gancho, payoff, interação e riscos.
- `DADOS.json`: números, definições, URLs, coordenadas e comparações.
- `ROTEIRO.md`: fala e beats por cena.
- `plano_visual.json`: linha do tempo visual do Mapa Vivo — beats (`t0`, `t1`, `base`, `linguagem`, `forma`, `paleta`, `interacoes`, `callback`), `ganchos`, `promessa`, `payoff`. Opcionalmente, cada beat pode trazer `fala.inicio/fim` com IDs estáveis `wNNNNN` e offsets para sobreviver a ajustes de tempo. Esquema em `recursos/mapa-vivo/LEIA.md`.
- `CREDITOS.md`: autor, licença e URL de cada asset.
- `render.py`: esqueleto para gerar o quadro-chave 1080×1920 usando o kit; chama `exigir_plano` no início e **para (código 2)** sem `plano_visual.json` aprovado.
- `audio.py`: mix genérico a partir de `audio/narracao.mp3` e `audio/eventos.json`.
- `validar.py`: preflight de arquivos/dados, gate do plano e QA técnico do master (com o Python do `venv-mapa`, também o auditor de vídeo).
- `eventos.json`: lista de efeitos sonoros; começa vazia.

## Ordem de uso

1. Leia `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md` e pontue a pauta com `docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md`.
2. Preencha briefing, dados, roteiro e créditos.
3. Rode `py -3.12 "projetos\$slug\validar.py"` para validar a rastreabilidade.
4. Aprove o roteiro; só então gere a voz e os tempos reais (VTT/SRT).
5. Coloque a voz em `audio/narracao.mp3` e ajuste `audio/eventos.json`; rode `audio.py`.
6. Depois da voz, preencha `plano_visual.json` com os beats reais (tempos da fala, `base`, `linguagem`, `forma`, `paleta`, `interacoes`), `ganchos`, `promessa` e `payoff`; rode `& $py "recursos\mapa-vivo\auditar.py" plano "projetos\<slug>\plano_visual.json" --gate` até **0 erros**. Regras duras: mapa/base ≤ 5,0 s contínuos, sem look repetido, troca real (≥ 2 eixos) por beat, contorno + deslizante + destaque, gancho inicial ≤ 0,2 s, lacuna ≤ 3,2 s (meta 2,8 s), ≥ 3 ganchos/10 s, ≥ 5 tipos, CTA no fim. Listas de cinco itens são prioritárias; cada item precisa de microgancho de entrada e saída. Use os efeitos de `recursos/mapa-vivo/` para variar de verdade.
7. Adapte `render.py` ao tema (o gate já está ligado) e gere quadro-chave e storyboard.
8. Mostre o quadro-chave (e a linha do tempo de beats/ganchos) ao usuário e aguarde aprovação.
9. Só depois do G4 renderize o vídeo completo.
10. Rode `validar.py --video "entrega\<slug>.mp4"` e `auditar.py video ... --folha` (sem fundo contínuo > 5 s nem fundo repetido em 3+ trechos) e complete a revisão humana descrita em `docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`. Se o plano usar âncoras word-ID, rode `& $py "recursos\mapa-vivo\palavras.py" "projetos\$slug\audio\narracao.vtt" --output "projetos\$slug\audio\palavras.json"` e `& py -3.12 "recursos\mapa-vivo\validar_ancoras.py" "projetos\$slug\plano_visual.json" "projetos\$slug\audio\palavras.json"`.

## Importante

- `render.py` é um ponto de partida para quadro-chave, não um motor completo de animação. A timeline e as cenas devem ser definidas para cada vídeo.
- Não copie `recursos/template-short/ferramentas/render.py` como se fosse genérico: é uma implementação de referência ligada ao projeto Farroupilha.
- Não invente coordenadas, números, fontes ou licenças.
- Não gerar vídeo nem publicar enquanto a produção estiver pausada em `CANAL.md`.
