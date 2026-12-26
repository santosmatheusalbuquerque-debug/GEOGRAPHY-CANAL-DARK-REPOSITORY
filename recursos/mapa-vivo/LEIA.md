# Mapa Vivo (`recursos/mapa-vivo`)

Biblioteca + gate que **impede** o defeito nº 1 dos Shorts do Arquivo 404: o mesmo mapa (ou o mesmo
canvas com zoom/corte) ocupando a tela por muito tempo e o vídeo depender de um único gancho no
começo. O Mapa Vivo tem três partes:

1. **Gate de plano** (`mapa_vivo.regras`): lê o `plano_visual.json` do projeto e **reprova o render**
   (exceção `MapaRejeitadoError`, `SystemExit(2)` ou `--gate` devolvendo 1) quando alguma regra dura
   é ferida. Não é sugestão: o render não começa sem plano aprovado.
2. **Efeitos cartográficos** (`mapa_vivo.efeitos`): máscaras/moldura, paletas, contornos animados,
   slider de comparação, painel deslizante, mapa deslizante (pan/zoom/rotação), spotlight,
   transição por máscara, radar, tooltip, carimbo, rota com seta, setas de fluxo — para variar de
   verdade o mapa em vez de só dar zoom.
3. **Auditor de vídeo pronto** (`mapa_vivo.video` + `auditar.py video`): mede o MP4 e reprova trecho
   de fundo contínuo > 5 s e fundo reaproveitado demais. Serve para conferir o que foi entregue e
   para pegar o caso "o plano dizia que mudava, mas na tela continua o mesmo mapa".

```
recursos/mapa-vivo/
├── auditar.py              CLI: `plano` e `video`
├── palavras.py             parser VTT/SRT para tokens estáveis `w00001`…
├── validar_ancoras.py      confere âncoras word-ID e tempos de beats
├── exemplo.py              valida o exemplo e desenha exemplos/demo_efeitos.jpg + demo_quadro.jpg
├── exemplo_plano.json      plano de 32 s que passa no gate (régua de exemplo)
├── testes.py               autoteste (regras, variações, efeitos, CLI)
├── exemplos/               saídas do exemplo.py
└── mapa_vivo/
    ├── __init__.py         exporta tudo
    ├── regras.py           Plano, Beat, Gancho, Payoff, Regras, auditar_plano, exigir_plano
    ├── efeitos.py          desenho (PIL/NumPy)
    └── video.py            auditar_video (cv2/PIL)
```

O manifesto de palavras e o validador de âncoras usam apenas a biblioteca padrão do Python; o gate e efeitos seguem usando o Python do `venv-mapa` (numpy 2.0.2, PIL, cv2, shapely):

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
```

## Plano visual (`projetos/<slug>/plano_visual.json`)

Um JSON por vídeo. É o storyboard verificável: os tempos vêm da voz real (`palavras.json`/VTT),
cada beat declara o canvas (`base`), a linguagem cartográfica, a forma/moldura e a paleta, mais as
interações usadas; os `ganchos` são os eventos que seguram a atenção ao longo do vídeo.

```json
{
  "titulo": "Zerão v2 — plano visual",
  "duracao": 32.2,
  "promessa": "É possível jogar futebol em dois hemisférios ao mesmo tempo?",
  "payoff": {"t": 18.0, "texto": "No mesmo campo, cada metade cai em um hemisfério."},
  "beats": [
    {
      "id": "b01_gancho",
      "t0": 0.0, "t1": 2.1,
      "base": "brasil_politico",
      "linguagem": "atlas_politico",
      "forma": "hexagono",
      "paleta": "noite",
      "interacoes": ["contorno_animado", "mascara_forma", "texto_escala", "destaque_regiao"],
      "callback": false,
      "nota": "opcional: o que aparece e qual fala cobre o beat"
    }
  ],
  "ganchos": [
    {"t": 0.0, "tipo": "pergunta", "texto": "Dá para jogar futebol em dois hemisférios ao mesmo tempo?"},
    {"t": 28.1, "tipo": "cta", "texto": "Em qual hemisfério você faria seu gol: NORTE ou SUL?"}
  ],
  "meta": {"aviso": "campo livre"}
}
```

Campos:

- `duracao` (s): se omitido, usa o maior `t1`/`t`.
- `beats[]`: `id`, `t0`, `t1`, `base`, `linguagem`, `forma`, `paleta`, `interacoes[]`,
  `callback` (opcional, padrão `false`), `nota` (opcional). `base`, `linguagem`, `forma` e `paleta`
  são rótulos livres e estáveis do seu projeto (ex.: `C_BR`, `satelite`, `escudo`, `ciano` — use
  vocabulário consistente; strings diferentes = eixos diferentes).
- `ganchos[]`: `t`, `tipo` (vocabulário abaixo), `texto`.
- `promessa` (texto) e `payoff` (`{"t": s, "texto": "..."}`).
- `beats[].fala` (opcional): âncora estável da fala, `{inicio, fim, offset_inicio, offset_fim}`; `inicio/fim` são IDs `w00001`… do manifesto de palavras. `t0/t1` continuam a timeline compilada e obrigatória para o gate/render. Validar com `validar_ancoras.py`.
- `ancoras` (opcional): `{arquivo, unidade: "palavra", ids_estaveis: true}` aponta ao VTT/SRT e à semântica da transcrição.
- `meta` (opcional): qualquer anotação.

### Regras duras (reprovam o render)

| Código | Regra |
|---|---|
| `E_MAPA_LONGO` | o mesmo `base` não pode ficar mais de **5,0 s contínuos** na tela (beats vizinhos com o mesmo `base` somam). Meta de excelência: **4,5 s** (acima vira alerta `A_MAPA_LONGO`). |
| `E_BASE_REPETIDA` | uma `base` aparece no máximo **2 vezes** no vídeo; a 3ª só como `callback: true` e começando depois de **60 %** da duração. 4ª nunca. |
| `E_VISUAL_REPETIDO` | a combinação `(base, forma, paleta)` não pode se repetir em nenhum beat. Mudar só a paleta com mesma `base+forma` gera alerta `A_LOOK_PARECIDO`. |
| `E_TROCA_FRACA` | entre beats vizinhos é obrigatório mudar **pelo menos 2 eixos** dentre `base`, `linguagem`, `forma` e `paleta`. |
| `E_LINGUAGEM_SEGUIDA` | no máximo **2 beats seguidos** (e ≤ 8,0 s somados) da mesma `linguagem`. |
| `E_POUCAS_LINGUAGENS` | mínimo de linguagens cartográficas distintas: 1 (<10 s), **2** (10–19,9 s), **3** (20–44,9 s), **4** (≥45 s). |
| `E_LINGUAGEM_DOMINANTE` | nenhuma linguagem pode passar de **50 %** da duração. |
| `E_BEAT_SEM_INTERACAO` | todo beat precisa de ao menos 1 interação válida. |
| `E_INTERACAO_DESCONHECIDA` | interação precisa estar no vocabulário (abaixo). |
| `E_POUCAS_INTERACOES` | em vídeo ≥20 s, mínimo de **4 tipos** diferentes de interação no vídeo. |
| `E_SEM_GRUPO` | em vídeo ≥18 s, o vídeo precisa usar ao menos um recurso de **cada grupo obrigatório**: `contorno`, `deslizante`, `destaque`. |
| `E_GANCHO_INICIAL` | o primeiro gancho tem de estar em **t ≤ 0,2 s** (meta 0,15 s). |
| `E_GANCHO_LACUNA` | nenhuma lacuna entre ganchos pode passar de **3,2 s** (meta 2,8 s). Exceção: o CTA final ocupa a tela até o fim. |
| `E_POUCOS_GANCHOS` | mínimo de **3,0 ganchos por 10 s** de vídeo. |
| `E_POUCOS_TIPOS_GANCHO` | mínimo de **5 tipos** diferentes de gancho. |
| `E_TIPO_REPETIDO` | o mesmo tipo de gancho não pode aparecer **3 vezes seguidas**. |
| `E_SEM_CTA` / `E_CTA_ANTECIPADO` | precisa existir um gancho `cta`, e o último `cta` tem de começar depois de **75 %** do vídeo. |
| `E_SEM_PROMESSA` / `E_SEM_PAYOFF` | `promessa` (≥8 caracteres) e `payoff` são obrigatórios. |
| `E_PAYOFF_FORA` | `payoff.t` precisa estar entre **55 % e 97 %** da duração. |
| `E_PAYOFF_SEM_GANCHO` | precisa existir um gancho tipo `payoff` a até 1,0 s de `payoff.t`. |
| `E_ESTRUTURA` | beats ordenados, sem buraco nem sobreposição (>0,03 s), começando em 0,0 e terminando na `duracao`. |
| `E_GANCHO_FORA` / `E_TIPO_GANCHO_INVALIDO` | gancho dentro da duração e com tipo do vocabulário. |
| `E_PLANO_AUSENTE` | `exigir_plano` num arquivo que não existe (só no uso como gate). |

Alertas (não bloqueiam, mas o gate imprime): `A_MAPA_LONGO`, `A_LOOK_PARECIDO`, `A_GANCHO_LACUNA` (acima de 2,8 s),
`A_GANCHO_INICIAL`, `A_ABERTURA_FRACA`, `A_SEM_LACUNA`, `A_CTA_GENERICO`,
`A_GANCHO_SEM_TEXTO`. Info: `I_CALLBACK`.

Os limites vivem em `mapa_vivo.regras.Regras` (dataclass) e podem ser ajustados por projeto com
`exigir_plano(..., regras=Regras(...))` — não mude para "passar" um plano ruim sem decidir isso
como política do canal.

### Vocabulário de interações

| Grupo / uso | Nomes |
|---|---|
| **contorno** (obrigatório ≥18 s) | `contorno_animado`, `rota`, `radar`, `anel`, `ripple`, `setas_fluxo`, `varredura`, `morph` |
| **deslizante** (obrigatório ≥18 s) | `slider`, `comparacao`, `mapa_deslizante`, `deslizar_painel`, `lupa`, `camada_alternavel`, `abas`, `toggle` |
| **destaque** (obrigatório ≥18 s) | `destaque_regiao`, `coropleta`, `spotlight`, `foco` |
| extras | `mascara_forma`, `transicao_mascara`, `troca_paleta`, `tooltip`, `carimbo`, `texto_escala`, `contador`, `zoom_punch`, `botao_ab`, `globo_girando`, `pan`, `cartao_foto` |

### Vocabulário de ganchos

`pergunta`, `anomalia_visual`, `contraste`, `numero`, `promessa`, `revelacao`, `virada`,
`pattern_interrupt`, `comparacao`, `payoff`, `cta`, `callback`.
Abertura forte (primeiro gancho em ≤2 s): `pergunta`, `anomalia_visual`, `contraste`, `numero` ou
`promessa`.

### Vocabulário de efeitos

`FORMAS`: `retangulo`, `portal`, `hexagono`, `circulo`, `elipse`, `escudo`, `bandeira`, `papel`,
`losango`, `faixa`.
`PALETAS`: `noite`, `ambar`, `sepia`, `ciano`, `magenta`, `verde`, `carmim`, `gelo`, `lavanda`,
`padrao` (original, sem duotone).

## Usar no render (obrigatório)

No topo do `render.py` do projeto:

```python
import sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "recursos" / "mapa-vivo"))
from mapa_vivo import exigir_plano

PROJ = Path(__file__).resolve().parent
```

E **antes** de gerar qualquer quadro/vídeo (no `main`, antes do loop):

```python
exigir_plano(PROJ / "plano_visual.json", sys_exit=True)   # sai com código 2 se reprovar
```

- Sem plano aprovado, o render não roda (`E_PLANO_AUSENTE`).
- `exigir_plano` aceita caminho, `dict` ou `Plano`; `imprime="resumo"` (padrão), `True` (relatório
  completo) ou `False`. Sem `sys_exit=True`, levanta `MapaRejeitadoError` (tem `.relatorio`).
- Para consultar o beat ativo em cada tempo do render:
  ```python
  from mapa_vivo import Plano
  plano = Plano.de_json(PROJ / "plano_visual.json")
  beat = plano.beat_em(t)        # Beat | None (use beat.interacoes, beat.forma, beat.paleta...)
  ```
- `projetos/_modelo/render.py` já traz o gate ligado. `projetos/_modelo/validar.py` também audita
  `plano_visual.json` e, com `--video`, roda o auditor de vídeo.

## CLI

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
# plano (o gate): 0 = aprovado, 1 = reprovado com --gate, 2 = erro de uso/arquivo
& $py "recursos\mapa-vivo\auditar.py" plano "projetos\zerao\plano_visual.json" --gate
& $py "recursos\mapa-vivo\auditar.py" plano "plano.json" --json "saida\plano.json" --md "saida\plano.md" --completo
# vídeo pronto: detecta trechos de fundo contínuo, fundo repetido e ritmo de cortes
& $py "recursos\mapa-vivo\auditar.py" video "projetos\zerao\entrega\zerao.mp4" `
    --folha "saida\folha.jpg" --json "saida\video.json" --md "saida\video.md" --gate
```

Opções do `video`: `--max-continuo 5.0` (limite duro), `--meta-continuo 4.5`,
`--limiar-corte` (padrão automático: `max(16, mediana + 10·MAD, 4·mediana)` da diferença de fundo),
`--fps 10` (amostras por segundo).

Códigos do auditor de vídeo: `V_MAPA_LONGO` (ERRO, fundo contínuo > 5 s), `A_MAPA_LONGO` (ALERTA,
> 4,5 s), `V_FUNDO_REPETIDO` (ERRO, mesmo fundo em ≥3 trechos ou total > 5 s), `A_FUNDO_REPETIDO`
(ALERTA, 2 trechos somando > 5 s), `A_POUCOS_CORTES` (ALERTA, <2 trocas de fundo/10 s em vídeo ≥12 s),
`I_SEM_CORTES` (INFO).

**Limitações honestas do auditor de vídeo:** é um detector visual. Corte seco e transição forte
contam; zoom lento e troca de texto **não** contam como troca de fundo (de propósito — é o defeito
que queremos pegar). Dois mapas escuros parecidos podem cair no mesmo grupo por engano, e um mapa
escuro seguido de outro mapa escuro pode ser tratado como contínuo se a diferença ficar abaixo do
limiar; confira sempre o relatório e a folha de contato. Ele não substitui o gate do plano nem a
revisão humana do `docs/06`.

## API de efeitos (`from mapa_vivo import ...`)

Todas as funções recebem e devolvem `PIL.Image` em RGBA (exceto `slider_comparacao`, que compõe A|B)
e são determinísticas. Salve com **PIL** (nunca `cv2.imwrite` em caminho com acento).

| Função | Para quê |
|---|---|
| `tonalizar(im, paleta="noite", forca=0.68, escuro=0.0, dessat=0.0)` / `colorir` | duotone por paleta (troca o look do mesmo canvas). |
| `mascara_forma(size, forma, margem=0, feather=0, seed=0)` | máscara L da forma. |
| `aplicar_moldura(im, forma="hexagono", fundo=(8,12,20), margem=0, feather=12, cor_borda=None, largura_borda=0, sombra=True, seed=0)` | recorta o mapa na forma, troca o fundo, borda e sombra. |
| `pontos_forma(size, forma, margem=0, seed=0)` | vértices da forma (para desenhar você mesmo). |
| `texto(im, centro, txt, tamanho=72, cor=BRANCO, contorno=PRETO, largura_contorno=7, fonte_nome="anton", alpha=255, sombra=4, anchor="mm", peso=None)` | texto com contorno (fontes do repo: anton, bebas, oswald, montserrat, inter). |
| `texto_escala(im, centro, txt, tamanho=84, ..., escala=1.0)` | texto com "pop" de escala. |
| `tooltip(im, centro, txt, *, ancora=None, tamanho=34, largura_max=560, cor_fundo=..., cor_borda=..., seta=True, ...)` | caixa de anotação com seta até o ponto. |
| `carimbo(im, centro, txt, *, cor=(214,48,48), rot=-6.0, tam=60, ...)` | selo inclinado estilo etiqueta de arquivo. |
| `anel(im, centro, raio, cor=AMARELO, largura=6, inicio=0.0, fim=360.0, alpha=255, preenchimento=None)` | anel/arco. |
| `radar(im, centro, t, *, cor=AMARELO, r0=24, r1=110, vel=1.3, n=2, largura=6)` | anéis pulsantes (alvo), anima com `t`. |
| `ripple(im, centro, t, t0=0.0, *, cor=AMARELO, r0=14, r1=96, dur=1.1, n=3, largura=6)` | ondas curtas disparadas em `t0`. |
| `desenhar_contorno(im, pontos, cor=AMARELO, *, largura=6, progresso=1.0, fechado=True, tracejado=0.0, marcha=0.0, brilho=True, alpha=255)` | contorno progressivo e/ou tracejado animado ("formiga"). |
| `poligonos_px(cam, geom)` / `maior_poligono_px(cam, geom)` | geometria → lista de polígonos em px (usa `mapa_kit.Camera`). |
| `desenhar_contorno_geom(im, cam, geom, cor=AMARELO, **kw)` | o mesmo a partir de GeoJSON + câmera. |
| `ContornoAuto(geom, *, cor=AMARELO, largura=6, duracao=1.1, atraso=0.0, tracejado=26.0, fechado=True, brilho=True, alpha=255, velocidade_marcha=70.0)` → `.progresso(t)`, `.desenhar(im, cam, t)` | contorno progressivo + pulsante por tempo. |
| `pintar_regiao(im, cam, geom, *, cor=AMARELO, alpha=110, contorno=AMARELO, largura_contorno=6, progresso=1.0, preenchimento=True, fechado=True, tracejado=0.0, marcha=0.0)` | preenche e contorna UF/país. |
| `ponto_na_polilinha(pontos, frac)` → `(x, y, ang)` | posição ao longo de uma polilinha. |
| `rota(im, pontos, cor=AMARELO, *, progresso=1.0, largura=8, seta=True, tracejado=0.0, brilho=True, marcha=0.0, alpha=255)` | rota progressiva com ponta de seta. |
| `setas_fluxo(im, pontos, cor=AMARELO, *, t=0.0, n=5, velocidade=0.35, tamanho=20.0, largura=6, alpha=255, linha_fundo=70)` | chevrons em movimento (fluxo). |
| `spotlight(im, centro, raio, *, forca=0.65, suavidade=0.35, cor_foco=None)` | escurece o entorno, ilumina o ponto explicado. |
| `slider_comparacao(im_a, im_b, pos=0.5, *, eixo="x", divisor=True, cor=AMARELO, largura=8, raio=34, alpha=255)` | comparação A|B controlada por `pos` (0 = B puro, 1 = A puro; `x`: A à esquerda). |
| `deslizar_painel(im_base, painel, progresso=0.5, *, direcao="esquerda", sombra=True, fundo_painel=(10,14,22))` | painel/camada que entra deslizando (`esquerda`/`direita`/`cima`/`baixo`). |
| `mapa_deslizante(im_fonte, tamanho, centro, zoom=1.0, rotacao=0.0)` | recorta uma janela que desliza sobre um mapa maior (pan/zoom/rotação). |
| `transicao_mascara(im_a, im_b, progresso, *, tipo="circulo", origem=None, suavidade=24.0, cor_borda=None, largura_borda=0)` | transição A→B sem blur/flash: `wipe`, `wipe_baixo`, `diagonal`, `circulo`, `hexagono`, `losango`. |

Constantes: `AMARELO`, `BRANCO`, `PRETO`, `VERMELHO`, `CIANO`, `LARANJA`, `FORMAS`, `PALETAS`.
`fonte(nome="anton", tamanho=64, peso=None)` devolve a fonte do repo.

Exemplo mínimo de beat com troca real de look no mesmo lugar:

```python
from mapa_vivo import tonalizar, aplicar_moldura, pintar_regiao, radar, AMARELO

mapa = tonalizar(base, "ciano", forca=0.75, escuro=0.15)
mapa = aplicar_moldura(mapa, "escudo", fundo=(2, 10, 18), margem=70, feather=10,
                       cor_borda=AMARELO, largura_borda=8)
mapa = pintar_regiao(mapa, cam, geom_uf, cor=AMARELO, alpha=110, progresso=0.8, tracejado=26, marcha=t * 60)
mapa = radar(mapa, ponto_px, t, cor=AMARELO)
```

Veja `exemplo.py` (folha de 6 efeitos em `exemplos/demo_efeitos.jpg` e quadro em
`exemplos/demo_quadro.jpg`) e `exemplo_plano.json`.

## Testar

```powershell
& $py "recursos\mapa-vivo\testes.py"        # regras + variações + efeitos + CLI; termina com "TUDO OK"
& $py "recursos\mapa-vivo\exemplo.py"       # valida exemplo_plano.json e regenera exemplos/
```

## Créditos e licenças (não mudam)

Os efeitos só desenham sobre imagens fornecidas pelo projeto. Tiles/dados continuam com as regras
de `CREDITOS-E-LICENCAS.md`: EOX Sentinel-2 cloudless = CC BY 4.0 com crédito obrigatório; Natural
Earth = domínio público; IBGE = dados abertos (citar ano); Esri/outros tiles exigem crédito e uso
conforme a licença. O Mapa Vivo não baixa dados nem tiles.

## Estado e decisões

- v1.2.0 (26/12/2026): parser VTT/SRT para tokens estáveis `w00001…`, extensão opcional `beats[].fala` e validador de âncoras. Teste smoke com VTT real gerou 102 tokens; validador aprovou âncoras e avisou corretamente quando os tempos eram estimados. Gate de render v1.1.0 permanece inalterado.
- A auditoria do Zerão entregue está em `projetos/zerao/auditoria/` (reprovado no plano e no vídeo).
- Produção de vídeo continua pausada conforme `CANAL.md`; ferramenta e docs não autorizam render.
