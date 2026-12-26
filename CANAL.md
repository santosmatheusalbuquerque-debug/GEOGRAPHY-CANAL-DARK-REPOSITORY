# CANAL: Arquivo 404

> Ficha-mestra da identidade e da direção editorial. Atualizar aqui primeiro quando uma decisão mudar.

## Identidade

- **Nome:** Arquivo 404
- **Posicionamento:** curiosidades que fazem o espectador olhar duas vezes para o mundo — com mapas, comparações visuais, desafios, histórias e descobertas.
- **Nicho editorial:** entretenimento factual. Geografia é o principal território visual, mas não limita as pautas a países, estados e capitais.
- **Âncora de público:** Brasil como ponto de partida frequente (estados, cidades, cotidiano, cultura e referências brasileiras), conectado a histórias e comparações globais.
- **Papel do mapa:** não é papel de parede. É interface, tabuleiro, pista, escala, personagem e mecanismo da revelação. Cada vídeo deve escolher a representação cartográfica que melhor conta aquela ideia.
- **Tom:** curioso, provocativo e divertido; humor leve/irônico quando couber. Mistério e narração documental continuam disponíveis para histórias e temas estranhos — não são uma obrigação em toda pauta.
- **Voz de referência:** Antonio (pt-BR masculina), já gerada em `narracoes/bir-tawil-ptbr-antonio.mp3`. A escolha de voz pode ser revista por formato, mas não foi alterada nesta atualização.
- **Watermark:** @arquivo404 (provisório — confirmar se o @ oficial for diferente).

## Princípios editoriais

1. **Premissa antes do assunto:** começar com uma pergunta, disputa, desafio ou imagem impossível de ignorar.
2. **Brasil como conexão, não como prisão:** alternar pautas brasileiras, globais e universais; quando possível, criar uma ponte com a experiência brasileira.
3. **Listas como formato prioritário:** nos próximos lotes, priorizar listas progressivas de cinco itens (“5 lugares…”, “5 coisas…”, “5 fatos…”), com um microgancho por item e payoff crescente. Alternar com quiz, investigação, comparação, transformação, rota e história para evitar repetição.
4. **Mapa com função narrativa:** usar mapa político, satélite, relevo, clima, densidade, rotas, anamorfose, globo, mapa histórico ou outras camadas conforme a história.
5. **Participação realista:** convidar a pausar, adivinhar, localizar, escolher A/B ou sugerir o próximo mapa. Não fingir que o vídeo renderizado possui botões clicáveis.
6. **Retenção com recompensa:** abrir uma lacuna específica, entregar pequenas respostas ao longo do vídeo e pagar a promessa no final. Sem “fica até o fim” vazio.
7. **Fato conferível:** números, limites, distâncias e comparações precisam de fonte, ano, unidade e definição.

## Formatos e embalagem

- **Formato principal:** Shorts verticais 9:16, 1080×1920, 30 fps.
- **Duração de teste:** 20–45 s como ponto de partida; estender apenas quando a progressão justificar.
- **Variação visual:** trocar linguagem, base, forma/moldura e paleta; zoom, pan ou recorte no mesmo canvas não contam como mudança. Nenhum mapa/base passa de **5,0 s contínuos** (meta 4,5 s), mesma base no máximo 2 aparições (3ª só callback final), look não se repete e cada beat muda ≥2 eixos. Vídeos ≥18 s exigem contorno dinâmico, mapa deslizante/comparativo e destaque de região. Gate Mapa Vivo obrigatório.
- **Retenção:** gancho no frame 0 (≤0,2 s), intervalo máximo de **3,2 s** (meta 2,8 s), mínimo de **3 ganchos por 10 s** e 5 tipos diferentes; cada item de lista tem microgancho de entrada e saída.
- **Séries:** formatos reconhecíveis e repetíveis, mas com perguntas e mapas diferentes.
- **CTA:** priorizar uma pergunta específica que tenha resposta fácil e interessante; evitar pedir like/inscrição mecanicamente em todo vídeo.

## Status

- [x] Kit de mapas e ambiente preparados (`recursos/kit-mapa/`, ambientes Python)
- [x] Referências analisadas e régua de qualidade documentada
- [x] Direção editorial v3 (26/12/2026): listas progressivas de cinco itens como formato prioritário, microganchos densos e mapas mais interativos — ver `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`
- [x] Banco de pautas original preservado como arquivo de ideias (`referencias/youtube/outro-mapa/IDEIAS.md`)
- [x] 1º Short publicado no canal: **Farroupilha — "Por que o Rio Grande do Sul quase virou um país independente?"** (26/12/2026, 49 s, v1) — https://youtube.com/shorts/x9vFlFwDXDI · análise e correções P0 em `projetos/farroupilha/ANALISE-YOUTUBE.md`
- [x] Mapa Vivo v1.1.0 (26/12/2026): gate anti-repetição, auditor de MP4, efeitos cartográficos e regras reforçadas de ganchos (≤3,2 s; ≥3/10 s; ≥5 tipos); autoteste aprovado e gate conectado a todos os entrypoints `render*.py` (starter, Farroupilha v1/v2 e Zerão PT/EN). O Zerão entregue foi reprovado na auditoria (`projetos/zerao/auditoria/`).
- [ ] Decidir se o Zerão terá uma v2 com a reestruturação visual proposta (aprovada no Mapa Vivo, **não renderizada**) — `projetos/zerao/auditoria/plano_visual_proposto.json`
- [ ] Validar os novos formatos com uma primeira bateria de Shorts e métricas reais
- [ ] Confirmar @ oficial do canal
- [ ] Definir se/como a voz Antonio será mantida em formatos mais leves
- [ ] Produção de vídeo — **pausada a pedido do usuário (26/12/2026)**

---

## Regra operacional

Atualizações de identidade devem refletir primeiro neste arquivo e depois em `docs/00-CONTEXTO.md`, `README.md` e documentos de método. A atualização editorial não autoriza renderizar ou publicar vídeos: produção segue pausada até novo pedido explícito.
