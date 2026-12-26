# 07 — Integração de referências externas: DataMeet e Agent Video Editor

> Versão 1 · 26/12/2026. Integração seletiva para o Arquivo 404. As referências não substituem o motor cartográfico, o Mapa Vivo nem os gates do canal.

## Decisão de arquitetura

| Referência | Adotar | Não importar como dependência principal |
|---|---|---|
| DataMeet Maps | fontes rastreáveis, importação opcional de Shapefile, conversão GeoJSON, metadados/licença por dataset | todos os dados da Índia no kit padrão; camadas eleitorais/administrativas sem pauta; tratar todas as camadas como CC BY 4.0 |
| Agent Video Editor | IDs estáveis por palavra, timeline ancorada à narração, revisões por comentários/blocos, preservação de versões, render incremental e QA humano | aplicação completa, servidor, dependência do Claude Code, OpenRouter/ElevenLabs obrigatório, arquitetura de face-cam/Reels como padrão |

## 1. DataMeet Maps — geodados opcionais

O DataMeet organiza geodados em Shapefile e recomenda conversão via GDAL `ogr2ogr`. O Kit de Mapas já usa GeoJSON; a integração mantém esse formato interno e oferece ingestão opcional.

### Importador implementado

`recursos/kit-mapa/integracao_datameet.py` oferece:
- `listar`: catálogo de datasets.
- `baixar <dataset>`: baixa os componentes do Shapefile e converte para GeoJSON EPSG:4326 via `ogr2ogr`.
- `validar <dataset>`: verifica estrutura GeoJSON, FeatureCollection, features e geometrias.
- `--forcar`: refaz a importação.

Datasets catalogados:
- `india-districts-2011`: distritos da Índia baseados em fontes heterogêneas e referências do Censo 2011. Licença específica indicada pela pasta Districts: CC BY 2.5 India.
- `india-states-admin2`: camada da pasta States sob a licença geral do repositório CC BY 4.0, salvo indicação específica.

**Nenhum dataset foi baixado nesta integração.** O notebook não tem `ogr2ogr` instalado; por isso o importador exige GDAL no PATH e não tenta instalar dependências automaticamente.

### Uso futuro

```powershell
$py = "$env:USERPROFILE\.local\share\edit-labs-ai\venv-mapa\Scripts\python.exe"
& $py "recursos\kit-mapa\integracao_datameet.py" listar
& $py "recursos\kit-mapa\integracao_datameet.py" baixar india-districts-2011
& $py "recursos\kit-mapa\integracao_datameet.py" validar india-districts-2011
```

Os GeoJSON importados ficam em `recursos/kit-mapa/dados/externos/datameet/`; não substituem Natural Earth nem IBGE. Cada import grava origem, licença, data de acesso e hashes SHA-256 em `fontes.json`.

### Regra de licenças

O README geral do DataMeet declara CC BY 4.0 como regra geral, exceto quando uma camada indica licença própria. O README da pasta Districts informa CC BY 2.5 India. A licença específica prevalece. Na publicação, cumprir atribuição, link da licença e indicação de alterações. GeoJSON estruturalmente válido não prova precisão, topologia nem correção dos atributos.

## 2. Agent Video Editor — edição ancorada à fala

A ideia transferível é que segundos são uma visualização derivada; a referência estável deve ser a palavra ou trecho falado. O repositório usa IDs de palavra e offsets, separa etapas e mantém histórico de revisão.

### Contrato opcional para projetos novos

A partir desta integração, um novo `plano_visual.json` pode acrescentar:

```json
{
  "ancoras": {
    "arquivo": "audio/narracao.vtt",
    "unidade": "palavra",
    "ids_estaveis": true
  },
  "beats": [
    {
      "id": "b01",
      "t0": 0.0,
      "t1": 2.8,
      "fala": {
        "inicio": "w00001",
        "fim": "w00008",
        "offset_inicio": -0.03,
        "offset_fim": 0.05
      }
    }
  ]
}
```

Este é um contrato opcional, não uma alteração retroativa. `t0/t1` continuam obrigatórios para o Mapa Vivo e o render; `fala.inicio/fim` são âncoras semânticas para recalcular tempos quando voz ou cortes mudarem. IDs devem ser gerados uma vez por versão de narração e preservados. Se a fala mudar, gerar uma nova versão de transcrição e remapear explicitamente; não reutilizar IDs por posição.

### Revisão e preservação de versões

Princípios para a próxima evolução do pipeline:
- comentários de revisão apontam para `beat_id` e, quando disponível, `word_id`; timestamp é apenas referência visual daquela versão;
- guardar comentário, decisão (aplicado/respondido/não aplicado), justificativa curta e versão onde foi resolvido;
- correção local não deve alterar cenas não relacionadas;
- versões antigas, vídeo publicado e render atual são artefatos separados e imutáveis;
- uma correção editorial não vira regra permanente sem validação/aceite do usuário;
- revisar novamente o vídeo inteiro, mesmo quando a mudança foi localizada.

O starter ainda não possui app de revisão nem cache incremental por beat. **O servidor do Agent Video Editor não foi instalado nem executado.** A integração atual é de arquitetura/documentação; não introduz novas chaves, serviços externos ou processos em segundo plano.

## 3. Próximas evoluções técnicas (não executadas)

1. Criar parser VTT/SRT que atribua IDs estáveis e valide cobertura, sobreposição e âncoras.
2. Adicionar validação opcional de `fala.inicio/fim` no Mapa Vivo, conferindo IDs no manifesto de palavras e tempos do VTT.
3. Gerar folha de storyboard com beat, texto, tempo e imagem-chave; vincular comentários aos beats/âncoras.
4. Evoluir `validar.py` para detectar alterações em dados/voz/plano e invalidar apenas caches derivados afetados.
5. Só depois de testar o ciclo com um Short autorizado, avaliar uma UI local de revisão.

## 4. Estado e limites

- Implementado: importador opcional DataMeet, catálogo/licenças, política de integração e contrato opcional de ancoragem/revisão.
- Não executado: download/conversão de dados DataMeet (GDAL ausente); instalação/execução do editor externo; render, quadro-chave, publicação.
- Mapa Vivo permanece como gate principal. A produção de vídeo continua pausada.
