# Auditoria Mapa Vivo — Zerão — Short entregue em 26/12/2026 (linha do tempo REAL, reconstruída de ferramentas/render.py)

- **Tipo:** plano
- **Duração:** 32.20 s
- **Resultado:** REPROVADO (15 erro(s), 3 alerta(s))

## Métricas

- `duracao_s`: 32.2
- `beats`: 10
- `ganchos`: 11
- `cobertura_s`: 32.2
- `maior_trecho_continuo_s`: 8.7
- `base_mais_longa`: C_BR
- `bases_distintas`: 5
- `total_aparencias_base`: 8
- `combos_visuais`: 5
- `combos_repetidos`: 4
- `linguagens`: 3
- `linguagem_dominante`: satelite
- `share_linguagem_dominante`: 0.36
- `tipos_interacao`: 11
- `primeiro_gancho_s`: 0.0
- `maior_lacuna_gancho_s`: 4.1
- `ganchos_por_10s`: 3.42
- `tipos_gancho`: 8
- `beat_medio_s`: 3.22
- `beat_mais_longo_s`: 5.5

## Erros

- **E_MAPA_LONGO** (0.00–8.70 s): mapa/base 'C_BR' fica 8.70 s contínuos na tela (limite duro 5.0 s; beats b01_gancho, b02_impossivel, b03_acontece_no_brasil). — *Dica:* troque de base ou de mapa até 4.5 s; não emende beats do mesmo canvas.
- **E_MAPA_LONGO** (16.40–21.90 s): mapa/base 'CAMPO' fica 5.50 s contínuos na tela (limite duro 5.0 s; beats b07_campo_equador). — *Dica:* troque de base ou de mapa até 4.5 s; não emende beats do mesmo canvas.
- **E_VISUAL_REPETIDO** (0.00–8.70 s): look repetido (base=C_BR, forma=sem_moldura, paleta=escuro) em 3 beats (t=0.00, 4.10, 6.20 s). — *Dica:* mude ao menos a forma ou a paleta a cada volta — de preferência também a base.
- **E_VISUAL_REPETIDO** (10.90–28.09 s): look repetido (base=MAC, forma=sem_moldura, paleta=frio) em 2 beats (t=10.90, 25.00 s). — *Dica:* mude ao menos a forma ou a paleta a cada volta — de preferência também a base.
- **E_VISUAL_REPETIDO** (12.60–25.00 s): look repetido (base=ZERAO, forma=sem_moldura, paleta=frio) em 2 beats (t=12.60, 21.90 s). — *Dica:* mude ao menos a forma ou a paleta a cada volta — de preferência também a base.
- **E_VISUAL_REPETIDO** (16.40–32.20 s): look repetido (base=CAMPO, forma=sem_moldura, paleta=padrao) em 2 beats (t=16.40, 28.09 s). — *Dica:* mude ao menos a forma ou a paleta a cada volta — de preferência também a base.
- **E_TROCA_FRACA** (4.10–6.20 s): de b01_gancho->b02_impossivel só muda 0 eixo(s) (nenhum); mínimo 2 entre base, linguagem, forma e paleta. — *Dica:* ex.: nova base + nova forma, ou nova linguagem + nova paleta.
- **E_TROCA_FRACA** (6.20–8.70 s): de b02_impossivel->b03_acontece_no_brasil só muda 0 eixo(s) (nenhum); mínimo 2 entre base, linguagem, forma e paleta. — *Dica:* ex.: nova base + nova forma, ou nova linguagem + nova paleta.
- **E_TROCA_FRACA** (8.70–10.90 s): de b03_acontece_no_brasil->b04_amapa_macapa só muda 1 eixo(s) (base); mínimo 2 entre base, linguagem, forma e paleta. — *Dica:* ex.: nova base + nova forma, ou nova linguagem + nova paleta.
- **E_TROCA_FRACA** (12.60–16.40 s): de b05_satelite_macapa->b06_satelite_estadio só muda 1 eixo(s) (base); mínimo 2 entre base, linguagem, forma e paleta. — *Dica:* ex.: nova base + nova forma, ou nova linguagem + nova paleta.
- **E_TROCA_FRACA** (25.00–28.09 s): de b08_zerao_inauguracao->b09_satelite_macapa_apelido só muda 1 eixo(s) (base); mínimo 2 entre base, linguagem, forma e paleta. — *Dica:* ex.: nova base + nova forma, ou nova linguagem + nova paleta.
- **E_LINGUAGEM_SEGUIDA** (0.00–10.90 s): 'mapa_politico' seguida por 4 beats / 10.90 s (b01_gancho..b04_amapa_macapa). — *Dica:* alterne a linguagem (máx. 2 beats e 8.0 s).
- **E_SEM_GRUPO**: o vídeo não usa nenhum recurso do grupo obrigatório 'mapa deslizante/interativo (slider, comparacao, mapa_deslizante, deslizar_painel, lupa, camada_alternavel, abas, toggle)'. — *Dica:* inclua ao menos um beat com esse tipo de interação e registre em 'interacoes'.
- **E_GANCHO_LACUNA** (0.00–4.10 s): 4.10 s sem gancho de 0.00 s até o próximo gancho (4.10 s) (máx. 3.2 s). — *Dica:* insira um evento de gancho (pergunta, número, virada, pattern interrupt...) antes de 4 s.
- **E_GANCHO_LACUNA** (12.60–16.40 s): 3.80 s sem gancho de 12.60 s até o próximo gancho (16.40 s) (máx. 3.2 s). — *Dica:* insira um evento de gancho (pergunta, número, virada, pattern interrupt...) antes de 4 s.

## Alertas

- **A_GANCHO_LACUNA** (16.40–19.50 s): lacuna de 3.10 s sem gancho de 16.40 a 19.50 s (meta 2.8 s).
- **A_GANCHO_LACUNA** (21.90–25.00 s): lacuna de 3.10 s sem gancho de 21.90 a 25.00 s (meta 2.8 s).
- **A_GANCHO_LACUNA** (25.00–28.10 s): lacuna de 3.10 s sem gancho de 25.00 a 28.10 s (meta 2.8 s).
