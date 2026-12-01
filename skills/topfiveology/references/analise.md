# Auditoria de referência audiovisual

## Amostra

Capture a data e o universo público disponível na aba Shorts. Por canal, selecione dois mais recentes e, entre os demais, dois mínimos, dois pontos centrais por views e dois máximos. Deduplicate IDs e registre empates, títulos, contagem, duração e data. Reconfirme os selecionados nas páginas dos vídeos. Para uma comparação explicativa, faça ainda pares de tema, janela de publicação e duração e use idade comparável quando houver snapshots.

A contagem pública de Shorts inclui inícios e replays segundo a regra vigente. Registre métricas do Studio separadamente e só quando disponíveis. [Mudança na contagem](https://support.google.com/youtube/thread/333869549?hl=en&msgid=340936425). [Métricas de Shorts](https://support.google.com/youtube/answer/12220281?hl=pt-BR).

Se a aba pública estiver disponível, `yt-dlp --ignore-config --flat-playlist --dump-json URL_DA_ABA_SHORTS` pode registrar títulos, posição e estimativas. Confira as datas e os números dos finalistas nas páginas de cada Short. Use cópias locais permitidas e URLs públicas para referência. Mantenha cópias de terceiros no acervo de análise, com origem registrada. Só leve material para o vídeo publicado quando os direitos permitirem e houver contribuição editorial clara. Consulte [diretrizes de monetização de canal](https://support.google.com/youtube/answer/1311392?hl=pt-BR) e [política de Shorts](https://support.google.com/youtube/answer/12504220?hl=en).

## Evidência técnica

- Execute `uv run --script scripts/medir_short.py MIDIA.mp4 DIRETORIO` a partir da skill. Requer FFmpeg e FFprobe. Gera CSV de cada quadro decodificado com PTS, intensidade de mudança e regiões, CSV de áudio em janelas de 20 ms com RMS, pico e fluxo espectral, mudanças candidatas, transientes candidatos e folha de contato.
- Para fala, use `scripts/transcrever.py PASTA_MIDIA PASTA_SAIDA --model MODELO` com `mlx-whisper` e FFmpeg já instalados no Python. Preserve os estados de revisão de segmentos. Leia fala junto com a imagem e confirme texto em música, gritos, fala sobreposta e silêncio. Em ambiente sem MLX, use Whisper com timestamps e documente o backend. [MLX Whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper).
- No macOS, compile com `swiftc scripts/classificar_sons.swift -o /tmp/topfive-classificar-sons`. Converta o áudio em WAV mono PCM com FFmpeg e chame o binário com o WAV e o caminho de `sons.json`. O modelo padrão ajuda a localizar janelas de música, fala, canto, risos e outras classes. Janela sobreposta e classe de probabilidade alta continuam sendo pista. Ouça o trecho ao afirmar que um efeito específico entrou. [Apple SoundAnalysis](https://developer.apple.com/documentation/soundanalysis/classifying-sounds-in-an-audio-file).
- Inspecione o primeiro quadro, primeira ação, cada mudança de posição, preparação, recompensa, respiro e encerramento. Consulte o timestamp do quadro e use a folha como índice. Energia espectral pode vir de fala, música ou efeito. Junção visual/sonora dentro de 80 ms é coocorrência. Classifique spots revisados como fala, música, foley/ambiente, SFX de edição, pausa ou incerto.

## Do padrão à próxima hipótese

Use visualizações e múltiplo da mediana interna para descrever desempenho observado. Faça ao menos um contraste pareado e busque um contraexemplo para cada padrão importante. Expressões como “mais vídeos no estrato alto começam com ação já em curso” identificam a amostra. Para uma afirmação sobre retenção, use o Studio do proprietário.

Na série do canal, registre público e tema, permaneceu para assistir, duração média, porcentagem média, visualizações engajadas, horários das quedas, compartilhamentos e inscritos ganhos na mesma idade. Use a aba Ganhos para views válidas e horas válidas. Use a [documentação de busca e descoberta](https://support.google.com/youtube/answer/11914225?hl=en) para contexto de tema, competição e personalização.
