# Auditoria Mapa Vivo — zerao.mp4

- **Tipo:** video
- **Duração:** 32.20 s
- **Resultado:** REPROVADO (4 erro(s), 1 alerta(s))

## Métricas

- `duracao_s`: 32.2
- `fps`: 30.0
- `quadros`: 966
- `resolucao`: 1080x1920
- `amostras`: 322
- `cortes`: 6
- `cortes_por_10s`: 1.86
- `trechos`: 7
- `trecho_mais_longo_s`: 11.0
- `grupos_de_fundo_repetido`: 2
- `limiar_corte`: 19.66

## Erros

- **V_MAPA_LONGO** (0.00–11.00 s): fundo contínuo por 11.00 s (0.00-11.00 s), sem corte/troca de mapa (limite 5.0 s). — *Dica:* quebre com nova base, forma, paleta ou mapa antes de 5 s.
- **V_MAPA_LONGO** (16.50–22.00 s): fundo contínuo por 5.50 s (16.50-22.00 s), sem corte/troca de mapa (limite 5.0 s). — *Dica:* quebre com nova base, forma, paleta ou mapa antes de 5 s.
- **V_FUNDO_REPETIDO** (12.70–28.10 s): mesmo fundo reaparece em 3 trechos (total 9.90 s): 12.7-16.5, 22.0-25.1, 25.1-28.1. — *Dica:* troque o canvas/base ou mude forma+paleta+cor para o mesmo lugar não parecer o mesmo mapa.
- **V_FUNDO_REPETIDO** (16.50–32.20 s): mesmo fundo reaparece em 2 trechos (total 9.60 s): 16.5-22.0, 28.1-32.2. — *Dica:* troque o canvas/base ou mude forma+paleta+cor para o mesmo lugar não parecer o mesmo mapa.

## Alertas

- **A_POUCOS_CORTES**: 6 trocas de fundo em 32.2 s (1.9 por 10 s; meta >= 2,0). — *Dica:* conteúdo novo a cada 2-5 s; troque o fundo, não só o zoom.

## Trechos de fundo contínuo

| # | início (s) | fim (s) | duração (s) | grupo de fundo repetido |
|---|---|---|---|---|
| 0 | 0.00 | 11.00 | 11.00 | — |
| 1 | 11.00 | 12.70 | 1.70 | — |
| 2 | 12.70 | 16.50 | 3.80 | 1 |
| 3 | 16.50 | 22.00 | 5.50 | 2 |
| 4 | 22.00 | 25.10 | 3.10 | 1 |
| 5 | 25.10 | 28.10 | 3.00 | 1 |
| 6 | 28.10 | 32.20 | 4.10 | 2 |
