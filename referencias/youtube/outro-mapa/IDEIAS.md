# Banco de ideias — baseado nas 4 referências

> Critérios que toda ideia precisa passar (as 5 leis dos refs):
> 1) **promessa visual em 2 s** (mapa na tela + pergunta); 2) **uma ideia só**;
> 3) **mapa como palco**; 4) **número ou comparação conferível**; 5) **o espectador se procura**
> (meu estado / meu país / eu) + payoff visual + pergunta ou CTA no fim.
>
> Nenhum número abaixo deve ir para o vídeo sem conferência na fonte oficial (IBGE, Banco Mundial,
> Natural Earth, cartórios, etc.). As ideias estão agrupadas pelos 4 "motores" que aparecem nos
> refs. No fim, os **3 pilotos recomendados**.

---

## Motor A — "E se…?" (herdeiro da Ref 1, Outro Mapa)

Formato: 35–50 s, narração calma, satélite escuro, globo, câmera contínua, contador numérico.
A pergunta tem que caber numa frase e o payoff tem que ser um lugar/número surpreendente.

| # | Título / gancho | Estrutura em 4 batidas | Payoff | Dados p/ conferir | Esforço |
|---|---|---|---|---|---|
| A1 | **Se você cavasse um túnel do Brasil até o outro lado da Terra, onde sairia?** | (1) "Cava um túnel reto aqui do Brasil…" — globo com furo; (2) o túnel atravessa o centro da Terra; (3) sai do outro lado: mostrar que a saída muda conforme a região (Norte, Nordeste, Sul…); (4) "O Brasil tem 4 cantos e cada um sai num lugar diferente do mundo." | Sair no Japão/China/Indonésia/oceano — calcular as antípodas exatas com Natural Earth + shapely; provavelmente a maioria cai no oceano e uma parte em terra firme na Ásia. | Coordenadas extremas do Brasil (IBGE/Natural Earth); cálculo de antípoda; países/territórios do outro lado. | Médio |
| A2 | **Quantos Chiles cabem dentro do Brasil?** | (1) Chile é uma tirinha; (2) o Brasil é uma areazona; (3) encaixar cópias do Chile dentro do contorno do Brasil, uma a uma (contador 1… 11); (4) sobra um pedaço. | "Área do Brasil ÷ área do Chile ≈ 11 Chiles" (confirmar: 8.509.380 ÷ 756.102 ≈ 11,25). | Áreas oficiais IBGE e Chile (sem território antártico). | Médio |
| A3 | **Até onde você chegaria andando 1.000 km em linha reta a partir da sua cidade?** | (1) "Se você saísse andando 1.000 km em linha reta de São Paulo…"; (2) círculo de 1.000 km se desenhando sobre o mapa; (3) onde para: "dá para atravessar X estados"; (4) comparar com o Chile (4.270 km = quase 4,3 vezes). | Depende da cidade; visual do círculo cortando estados. | Fronteiras estaduais Natural Earth/IBGE; distância em linha reta. | Baixo |
| A4 | **Qual é o ponto do Brasil mais longe de qualquer capital?** | (1) pergunta; (2) mapa do Brasil com 27 capitais marcadas; (3) círculos de distância crescendo; (4) sobra um "vazio" no meio do país. | Um ponto isolado (a calcular com dados do IBGE); visual: buraco no mapa. | Coordenadas das 27 capitais; malha do Brasil; cálculo de ponto mais distante (diagrama de Voronoi). | Médio |
| A5 | **E se o Brasil fosse espremido até a largura de um estado?** (ex.: até a largura de Sergipe) | (1) Sergipe é o menor estado; (2) espremer o Brasil até a largura de Sergipe; (3) a fita sai do mapa e vai para o espaço; (4) até onde vai? | Comparação com diâmetro da Lua/Terra; confirmar contas. | Áreas e larguras oficiais; cálculo. (Parente próximo da Ref 1 — só usar se quiser continuar a série "fininho".) | Médio |

---

## Motor B — "Qual é o X em cada estado?" (herdeiro da Ref 2, O Mundo Contou)

Formato: 50–75 s, satélite com carimbos, ordem geográfica (N → CO → NE → S → SE), padrão +
quebra de padrão, payoff + pergunta final. É o motor com maior potencial de comentários
("meu estado").

| # | Título / gancho | Estrutura em 4 batidas | Payoff | Dados p/ conferir | Esforço |
|---|---|---|---|---|---|
| B1 | **Se cada estado do Brasil fosse um país, qual seria o maior, o mais rico e o mais populoso?** | (1) "E se as fronteiras do Brasil virassem fronteiras internacionais?" — mapa do Brasil com estados virando países; (2) área: Amazonas seria maior que o Peru; (3) população: SP seria a Argentina; (4) PIB: SP/DF/RJ entrariam no topo mundial; fecho: "qual estado seria uma potência?" | Ranking de 3 categorias com comparativos internacionais; o estado do espectador aparece. | Áreas (IBGE), população (Censo 2022 / estimativas 2024–2025), PIB (IBGE 2023/2024), comparativos Banco Mundial. | Médio |
| B2 | **Qual país tem o tamanho de cada estado do Brasil?** | Tour pelos 27 estados: estado em destaque + bandeira/contorno do país equivalente; agrupar por região. | "Seu estado é do tamanho de…" — SP ≈ Reino Unido, BA ≈ Espanha, MG ≈ França, etc. (confirmar cada par). | Áreas IBGE × Banco Mundial/ONU; cuidado com França metropolitana × ultramarina. | Médio |
| B3 | **Qual é a cidade mais alta de cada estado do Brasil?** | Tour por estados: altitude da cidade campeã (contador de metros) + miniatura de mapa. | Campos do Jordão (SP) e as surpresas por região — confirmar lista oficial. | IBGE (altitudes), prefeituras/turismo; checar definição de "cidade" (sede municipal). | Alto |
| B4 | **Qual é o ponto mais alto de cada estado?** | Mesmo formato, mas com picos/montanhas em vez de cidades. | Pico da Neblina (AM) e os picos estaduais; visual de montanha + mapa. | IBGE, cartas topográficas, literatura geográfica. | Alto |
| B5 | **Qual estado brasileiro é o mais longe do mar?** | Tour curto (só alguns estados ou todos): distância até o litoral em km, com seta até a praia mais próxima. | Estados "cercados" por outros (MT, MS, GO, TO, AC, RO…) com distâncias surpreendentes. | Cálculo com Natural Earth + malha estadual. | Médio |
| B6 | **Qual é o time de futebol mais popular de cada estado?** | Mapa + bola/escudo + nome do time; regiões como capítulos. | Sul dominado por dois clubes; Nordeste espalhado; etc. (confirmar pesquisa). | Pesquisa recente (Datafolha, Quaest, IBGE ou similar) + ano. | Médio |

---

## Motor C — "Por que virou meme?" / explicador de trend (herdeiro da Ref 3, Zrekun)

Formato: 28–35 s, 60 fps, rajada de exemplos, mapa como "molde" da piada, legendas com
palavra-chave em amarelo, encerramento com bordão. Melhor fazer os próprios exemplos
(ilustrações/renders) em vez de compilar memes de terceiros.

| # | Título / gancho | Estrutura em 4 batidas | Payoff | Dados p/ conferir | Esforço |
|---|---|---|---|---|---|
| C1 | **Por que o Acre "não existe"?** | (1) "Você já ouviu que o Acre não existe? Mas por quê?" — mapa do Brasil com o Acre piscando; (2) o meme; (3) os números reais do Acre (área maior que vários países, população, distância, fuso horário); (4) "O Acre existe — e é maior que Portugal." | Comparação de área e distância; fuso 2h atrás de Brasília; "o estado mais ocidental". | IBGE (área/população), distâncias, fusos. | Baixo |
| C2 | **Por que todo mundo desenha a África (e o Brasil) do tamanho errado?** | (1) Mapa-múndi comum; (2) "a Groenlândia parece do tamanho da África…"; (3) comparar com o tamanho real (encaixar a Groenlândia dentro da África); (4) projeção de Mercator distorce perto dos polos. | "O mapa que você conhece está certo no formato e errado no tamanho." | Projeções cartográficas (texto didático), áreas reais (Natural Earth/Banco Mundial). | Médio |
| C3 | **Por que o Chile é o país mais comprido do mundo?** | (1) "O país mais comprido do mundo…"; (2) mapa do Chile com 4.270 km; (3) comparar com Brasil, EUA, Rússia; (4) explicar a geografia (Andes + Pacífico). | Chile é uma "tira" de 4.270 km; ligação direta com a piada dos refs. | Dados oficiais (gob.cl/IBGE). | Baixo |
| C4 | **Por que o Brasil tem 4 fusos horários (e o Acre vive 2h atrasado)?** | (1) "Se você mora em Rio Branco e liga pro Rio, que horas são?"; (2) mapa do Brasil cortado por 4 faixas; (3) Fernando de Noronha adianta, Acre atrasa; 4) explicar. | Visual de faixas coloridas no mapa; curiosidade cotidiana. | Decreto/lei dos fusos, IBGE/ONU. | Baixo |
| C5 | **Por que a linha do Equador corta o Brasil e quase ninguém lembra em quais estados?** | (1) "A linha do Equador passa em quais estados do Brasil?" — chute; (2) linha desenhada no mapa; (3) revelar os estados (confirmar no Natural Earth/IBGE: Amapá, Pará e…) e o que muda de hemisfério; (4) quiz embutido. | Mapa com a linha; quiz embutido. | Natural Earth (admin-1) + IBGE. | Baixo |

---

## Motor D — countryball / rivalidade (herdeiro da Ref 4, PapakixzCountryballs)

Formato: 35–45 s em episódios ("Pt. 01, 02…"), mapa de estados como tabuleiro, bolas com
bandeiras e falas — sempre em 1080p e mix limpo (o ref. 4 é 720p e clipa). Humor leve, sem
ataque real a estados/países; o "conflito" é esportivo e zoeiro.

| # | Título / gancho | Estrutura em 4 batidas | Payoff | Dados p/ conferir | Esforço |
|---|---|---|---|---|---|
| D1 | **Se os estados do Brasil lutassem entre si, quem venceria? (Pt. 01)** | (1) mapa do Brasil com os 27 estados como territórios; (2) rodada 1: população; (3) rodada 2: PIB; (4) rodada 3: território; finalistas brigam. | "SP é a potência, mas o Amazonas tem o maior território…"; série em partes. | Censo 2022, PIB/IBGE; regras claras. | Alto |
| D2 | **Brasil × Argentina: quem é maior em cada número?** | (1) "Duelo sul-americano"; (2) área; (3) população; (4) PIB / Copas / etc. | Placar final; usar dados reais e esporte como desempate. | IBGE, Banco Mundial, FIFA. | Médio |
| D3 | **O estado mais forte do Brasil tenta dominar os outros — quem o derruba?** | (1) SP bola grande engole vizinhos; (2) estados pequenos se unem; (3) virada por PIB per capita/território; (4) final. | História original em 2–3 partes. | PIB, população, área. | Alto |

---

## Os 3 pilotos recomendados (para escolher UM e levar ao quadro-chave)

### 🥇 Piloto B1 — "Se cada estado do Brasil fosse um país…"
- **Por que primeiro:** junta o motor mais comprovado (Ref 2: 1,3 M views com 43 mil likes e 3,8 mil
  comentários) com o what-if da Ref 1; cada espectador procura o próprio estado; gera discussão
  ("meu estado seria uma potência").
- **Formato:** satélite escuro + contorno amarelo (Ref 1) com o estado visitado em laranja/carimbo
  (Ref 2); 60–70 s; regiões como capítulos; voz didática.
- **Batidas iniciais:** gancho "Se cada estado do Brasil fosse um país… qual seria a maior
  potência?" → Área (Amazonas > Peru; Pará > Colômbia? confirmar; SP ≈ Reino Unido) → População
  (SP ≈ Argentina; MG ≈ Portugal?) → PIB (SP, RJ, DF) → "No fim, qual estado você escolheria?"
- **Dados:** 100 % em fontes oficiais (IBGE + Banco Mundial); planilha de 27 linhas com área,
  população, PIB e país comparável; checar ano de cada dado.

### 🥈 Piloto A1 — "Se você cavasse um túnel do Brasil até o outro lado da Terra, onde sairia?"
- **Por que:** herdeiro direto e original do "Brasil fininho" (517 mil views): globo azul, câmera em
  órbita, número gigante; o payoff é inesperado e 100 % verificável por cálculo.
- **Formato:** 40–50 s; satélite escuro + globo; anel/túnel; contador de km; zero cortes.
- **Batidas iniciais:** "Cava um túnel aqui no Brasil…" → "ele atravessa o centro da Terra" →
  "do outro lado, onde você sai?" → testar 3 ou 4 pontos do país (Norte, Nordeste, Sul, Centro-Oeste)
  → revelar que a resposta muda e que quase sempre é água ou Ásia; "e do seu estado, onde sairia?"
- **Dados:** cálculo de antípoda (lat → −lat, lon → lon ± 180) + Natural Earth para checar se cai
  em terra; coordenadas extremas do Brasil (IBGE/Natural Earth).

### 🥉 Piloto C1 — "Por que o Acre 'não existe'? (o meme explicado com mapa)"
- **Por que:** motor de trend (Ref 3: 1,9 M views em 28 s), tema 100 % brasileiro, leve e
  compartilhável; os números reais do Acre (área maior que vários países) são o payoff.
- **Formato:** 28–35 s, 60 fps, corte rápido, mapa como "molde", memes visuais próprios (selo
  "EXISTE" / "NÃO EXISTE"), legendas com palavra-chave em amarelo, bordão final.
- **Dados:** área e população do Acre (IBGE), comparação com Portugal, fuso horário, distância de
  Brasília, origem do meme.

**Como decidir:** o Piloto B1 maximiza chance de viral + comunidade; o A1 maximiza a assinatura
visual autoral ("Outro Mapa" puro); o C1 é o mais rápido de produzir e o mais leve.
