# Projetos

Cada vídeo novo mora numa pasta própria: `projetos/<slug>/` (copie `_modelo/`).
Antes de começar, leia `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`, pontue a pauta em
`docs/05-SISTEMA-DE-PAUTAS-PESQUISA-E-TESTES.md` e siga os gates em
`docs/06-PIPELINE-DE-VIDEO-E-QUALITY-GATES.md`. O banco antigo é um acervo de referência, não limite editorial.

## Estrutura de um projeto

```
projetos/<slug>/
├── BRIEFING.md      conceito, motor, formato, duração-alvo, referências
├── DADOS.json       TODOS os números usados, com valor, fonte, URL e ano
├── ROTEIRO.md       tabela de beats: tempo, fala, imagem, número, transição
├── plano_visual.json  beats (base, linguagem, forma, paleta, interacoes) + ganchos, promessa, payoff — gate Mapa Vivo
├── CREDITOS.md      imagens, dados, fontes e licenças
├── validar.py       preflight de dados, gate do plano e QA do master (inclui auditor de vídeo)
├── render.py        quadro-chave e cenas (usa recursos/kit-mapa; para sem plano aprovado)
├── audio.py         mixagem genérica a partir de narração/eventos
├── audio/           narração, stems, eventos e mix final
├── quadros/         quadro-chave aprovado + quadros renderizados
└── entrega/         mp4 final, legendas .ass/.srt, descricao.txt
```

## Portões obrigatórios (regra do Edit Labs AI + decisão deste canal)

1. **Dados conferidos** — todo número de `DADOS.json` tem fonte e ano; nada entra no roteiro sem estar lá.
2. **Roteiro aprovado** — `ROTEIRO.md` com todas as batidas e a fala completa.
3. **Plano visual aprovado (Mapa Vivo)** — `plano_visual.json` com beats, linguagens, formas,
   paletas, interações e ganchos passa em `auditar.py plano ... --gate` (`recursos/mapa-vivo/LEIA.md`):
   nenhum mapa/base > 5,0 s contínuos, sem look repetido, troca real entre beats (≥ 2 eixos),
   contorno + deslizante + destaque, ganchos a cada ≤ 4 s. O `render.py` chama `exigir_plano` e
   **para (código 2)** sem plano aprovado.
4. **Quadro-chave aprovado** — 1 quadro 1080×1920 no estilo final (saída do `render.py`);
   **nenhum vídeo inteiro é renderizado antes deste ok**.
5. **Voz antes do motion** — a narração (TTS neural ou gravada) define os tempos.
6. **Conferência final** — assistir com som, conferir todos os números, créditos na descrição,
   mix −14 LUFS / true peak ≤ −1 dBTP; `validar.py --video` + `auditar.py video --folha` sem erro
   (sem fundo contínuo > 5 s nem fundo repetido em 3+ trechos).

## Status atual

**1 vídeo publicado.** O **1º Short do canal** foi ao ar em **26/12/2026**: **Farroupilha — "Por que o
Rio Grande do Sul quase virou um país independente?"** (https://youtube.com/shorts/x9vFlFwDXDI,
49 s, v1) — projeto em `projetos/farroupilha/`. O `roteiro.md` guarda a versão histórica original; `ROTEIRO.md` é o rascunho corrigido v2; `BRIEFING.md`, `DADOS.json` e `CREDITOS.md` foram adicionados para rastreabilidade.
A análise medida contra as refs 01–04, com os problemas P0 identificados (descrição sem créditos, capa, legenda automática e pin do Seival) e as correções preparadas localmente, ainda pendentes no Studio, está em
`projetos/farroupilha/ANALISE-YOUTUBE.md`. A pasta `recursos/template-short/` é uma **implementação de referência Farroupilha**, não um starter genérico. O starter oficial está em `projetos/_modelo/` e inclui `render.py`, `audio.py` e `validar.py`. O render2 local é material de desenvolvimento, não o que está publicado.

O rascunho anterior continua parado: **Bir Tawil — "o país que ninguém quer"** tem narração
texto/voz em `narracoes/` e peças em `baixados/` (com `fonte.json`), mas ainda faltam `BRIEFING.md`,
`DADOS.json`, `ROTEIRO.md`, quadro-chave e render. A produção está **pausada a pedido do usuário**
(`CANAL.md`); detalhes em `docs/00-CONTEXTO.md` §3 e §5. Os pilotos de geografia em
`referencias/youtube/outro-mapa/IDEIAS.md` seguem no banco de pautas.

Ao começar um projeto, copie o modelo: `Copy-Item -Recurse "projetos\_modelo" "projetos\<slug>"`.


## Direção de pauta atualizada (26/12/2026)

Antes de escolher tema, consultar `docs/04-ESTRATEGIA-EDITORIAL-E-MAPAS.md`. O banco em `referencias/youtube/outro-mapa/IDEIAS.md` continua disponível como acervo de referências, mas não limita novas pautas. Alternar motores e linguagens de mapa; toda proposta deve ter promessa clara, progressão, payoff, participação possível e fonte verificável. A atualização editorial não retoma a produção pausada.

## Zerão (pedido do usuário, 26/12/2026)

projetos/zerao/ — Short entregue: `entrega/zerao.mp4` (1080x1920, 30 fps, 32,2 s, -14,6 LUFS, TP -4,2 dBTP). Roteiro do usuário preservado; voz Antonio +4%; créditos em `CREDITOS.md`; dados/fontes em `DADOS.md`. Coordenada do estádio ajustada pela imagem Esri (lat 0.0009, lon -51.0795): o Equador real passa logo ao sul do gramado. Render: `ferramentas/render_jpgs.ps1` (quadros JPEG fora do OneDrive + encode 1 thread; a máquina do usuário fica sem RAM livre com o render direto). Limpar `C:\Users\Mathe\zerao_frames` após render.

**Auditoria Mapa Vivo (26/12/2026) — REPROVADO:** o Short entregue repete mapas além do limite e tem um gancho único no começo. Plano atual: 14 erros / 1 alerta (`C_BR` 8,70 s contínuos, `CAMPO` 5,50 s, 4 looks repetidos, 5 trocas fracas, `mapa_politico` por 10,90 s, sem slider, 4,10 s sem gancho). Vídeo entregue: 4 erros / 1 alerta (fundo contínuo de 11,00 s em 0–11 s — o zoom até o Amapá não conta como troca —, `CAMPO` 5,50 s, fundo de satélite em 3 trechos, 6 cortes). Evidências, folha de contato e uma proposta de v2 aprovada no gate (12 beats, 7 linguagens, 14 ganchos, trecho máximo 4,1 s, **não renderizada**) estão em `projetos/zerao/auditoria/README.md`. O `ferramentas/render.py` do Zerão passou a chamar o gate e **para (código 2)** enquanto não houver `projetos/zerao/plano_visual.json` aprovado; a proposta só deve ser copiada para lá quando o render desenhar de fato os beats/linguagens dela.

Versão EN (26/12/2026): `entrega/zerao_en.mp4` — mesma timeline PT com voz e textos em inglês (`ferramentas/gen_voz_en.py`, `render_en.py`, `audio_en.py`, `render_jpgs_en.ps1`; narração em `narracoes_en/`, som em `som_en/`). Gate Mapa Vivo pulado nesta cópia a pedido do usuário. Créditos EN em `CREDITOS_EN.md`.
