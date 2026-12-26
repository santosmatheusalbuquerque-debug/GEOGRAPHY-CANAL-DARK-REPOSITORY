# Status — Farroupilha (Arquivo 404)

## Publicação

- [x] **v1 publicada** em 26/12/2026: https://youtube.com/shorts/x9vFlFwDXDI
- [x] Master publicado identificado: `entrega/farroupilha.mp4` (48,86 s, 1080×1920, 30 fps).
- [x] Preservada a distinção entre v1 publicada, `entrega/farroupilha_audio_novo.mp4` (teste com áudio remixado) e código/render2 local. O arquivo publicado não foi substituído.
- [ ] P0 do YouTube Studio ainda pendentes: descrição com créditos e fontes, categoria Education, capa/thumbnail, legenda corrigida e errata do pin de Seival. Nada foi alterado no Studio.

## Análise e arquivos de apoio

- [x] Análise pós-publicação em `ANALISE-YOUTUBE.md`, com medições, quadros, fontes e checklist.
- [x] `youtube/published/farroupilha.pt-BR.srt`: legenda corrigida com base nos tempos da narração original; corrige “Shark” e “Ceival” sem reescrever o que foi falado.
- [x] `youtube/published/descricao-corrigida.txt`: texto revisado para o Studio, com fontes, créditos EOX/IBGE/Natural Earth/charque e errata do mapa.
- [x] `youtube/published/tags-studio.txt`, `comentario-fixado-corrigido.txt` e `APLICAR-NO-STUDIO.md`: metadados, errata e ordem de aplicação preparados, não publicados.
- [x] `BRIEFING.md`, `DADOS.json`, `ROTEIRO.md` e `CREDITOS.md` criados/atualizados para rastreabilidade.
- [x] `validar.py` copiado do starter oficial; preflight de dados/legendas: **7 OK, 3 avisos, 0 erros** — 13 dados com fonte, 19 blocos SRT sem sobreposição. Avisos: pastas `audio/` e `quadros/` não existem no projeto legado; a conferência manual de correspondência entre texto, tela e narração continua obrigatória.
- [x] QA do master v1: 1080×1920, 30 fps, H.264/AAC, 48 kHz, 48,83 s sincronizados, true peak -4,4 dBFS. Loudness -14,7 LUFS: dentro da tolerância ampla de QA (±1 LU), mas 0,7 LU abaixo do alvo nominal -14 ±0,5.

## Revisão local v2 — não renderizada após as últimas correções

- [x] Código de referência atualizado: cortes secos no lugar de flashes; grão estático; jitter determinístico; menos ticks; cartão de Laguna deslocado para liberar o mapa de SC; cartão de guerra menor; painel de CTA; coordenadas da localidade de Seival e do Obelisco da Paz como memorial.
- [x] Novo enquadramento histórico v2: nem todos os farroupilhas eram separatistas; a República é apresentada como proclamação de 1836, com Antônio de Souza Netto, e a presidência de Bento/Jardim é explicada separadamente.
- [x] Linha do tempo v2 distingue Seival, proclamação em 11/09/1836, Convênio em 28/02/1845 e anúncio da paz em 01/03/1845.
- [x] Comparação do charque revisada: cerca de +25% no preço final do produto gaúcho versus 4% de tributação do produto oriental, segundo discurso de 1835 citado em artigo acadêmico. Não apresentar como duas alíquotas equivalentes.
- [x] Retirado o uso dos 25% como cláusula da paz de 1845.
- [x] Mix de áudio revisado no código: removida a camada de ruído contínuo, drone reduzido ~3,5 dB e master configurado para -14 LUFS / TP -1,2 dBTP.
- [x] Eventos sonoros revisados: 8 ticks espaçados em vez de 25 ticks a cada 76 ms.
- [ ] O código de áudio/eventos foi alterado, mas **não foi executado**; `som/mix.wav` e `farroupilha_audio_novo.mp4` continuam sendo saídas de uma versão anterior do script.
- [ ] Ainda falta validar, com fonte patrimonial específica, o ponto exato da Batalha do Seival. Até lá, o pin de localidade é explicitamente regional. O Obelisco da Paz está validado como memorial da região, não como campo exato do acordo.
- [ ] A narração/tempos da v2 ainda não existem; `render2.py` mantém uma timeline herdada da v1 e precisa ser retemporizada a partir da nova voz.
- [ ] Gerar novos quadros-chave e storyboard apenas após o usuário autorizar retomar a produção; `previa2/` é uma prévia anterior às últimas correções e não comprova o estado atual do código.
- [ ] Render completo somente depois de aprovação do roteiro, voz, quadro-chave e G4.

## Nota de integridade

A v1 publicada mantém o pin deslocado e o áudio antigo. A descrição, legenda SRT e comentário corrigidos estão preparados localmente, mas **não foram enviados ao YouTube Studio**. A decisão de editar metadados, aplicar a errata ou publicar uma nova versão pertence ao usuário.
