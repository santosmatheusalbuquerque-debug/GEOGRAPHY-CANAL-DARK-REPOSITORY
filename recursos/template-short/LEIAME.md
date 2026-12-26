# Implementação de referência — render v2 do Farroupilha

> **Atenção:** esta pasta não é o starter genérico. `ferramentas/render.py` é uma cópia do render2 do Farroupilha, com assets, timeline, cores, tempos, mapas e nomes de locais daquele vídeo. Ele depende de `narracoes/palavras.json`, `baixados/`, do kit de mapas e de uma estrutura específica do projeto. Não copiar para novos vídeos sem refatorar todas essas dependências.

O starter oficial para projetos novos é `projetos/_modelo/`:
- `render.py`: quadro-chave genérico, a ser adaptado para cada pauta;
- `audio.py`: mix genérico usando `audio/narracao.mp3` e `audio/eventos.json`;
- `validar.py`: validação de dados e master;
- `BRIEFING.md`, `DADOS.json`, `ROTEIRO.md`, `CREDITOS.md`: contrato de projeto.

## O que esta implementação de referência demonstra

- alternância entre atlas político e satélite local;
- câmera interpolada, zooms e rotas;
- alvos, radar, pins, tooltips e carimbos;
- cores por fase narrativa;
- overlays de fotos históricas;
- sincronização de efeitos com eventos visuais.

## Correções já incorporadas no render de referência

- removidos flashes brancos de transição; os cenários usam cortes secos;
- grão estático e movimentos determinísticos para evitar flicker/jitter aleatório;
- coordenada do pin de Seival ajustada para a localidade de Seival, Candiota, usando o inventário do IPHAE — não afirmar que é o ponto exato da batalha;
- coordenada do Obelisco da Paz separada do campo histórico exato e identificada como memorial;
- comparação do charque reescrita para distinguir aumento aproximado no preço final do produto gaúcho (+25%) de tributação do produto oriental (4%);
- comparação tributária removida do beat da paz de 1845;
- cena da guerra abre espaço para o mapa e identifica as duas experiências republicanas;
- CTA recebe painel próprio para não cobrir a leitura cartográfica;
- contador reduzido de 25 ticks rápidos para 8 eventos espaçados.

## Como usar

Usar como referência de técnicas e cenas, não como script drop-in. Ao adaptar:
1. substituir dados e coordenadas pelos do novo projeto;
2. definir timeline e cenas conforme a narração aprovada;
3. verificar limites e colisões em todos os quadros-chave;
4. conferir que os assets e licenças pertencem ao projeto atual;
5. rodar o preflight e QA do modelo.
