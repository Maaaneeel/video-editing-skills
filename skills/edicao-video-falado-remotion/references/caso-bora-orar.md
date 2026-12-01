# Caso Bora Orar

A versão final V8 tem 2.887 quadros a 30 fps, com imagem vertical de 1.080 × 1.920 e duração de 96,233 s. A estrutura foi promessa, ensino em três ideias, oração contínua e chamada para comentar e compartilhar. A direção aprovada para a V8 pediu voz mais efeitos. Na oração, a voz ficou sozinha. Esse balanço foi uma escolha editorial deste vídeo.

## Como a edição evoluiu

1. O Whisper local produziu a transcrição por palavra. Revisei candidatos de pausa e respiração pelo áudio. A montagem converteu os intervalos do bruto em trechos mantidos e derivou deles a posição das legendas.
2. A primeira sequência ganhou texto e zooms nas palavras-chave. O ensino alternou o apresentador, cartelas e gráficos breves. A oração recebeu legenda e enquadramento estável. Uma revisão comparou a cor com o bruto e trocou a conversão da base para SDR Rec.709.
3. O corte curto foi feito sobre o relógio da V5, removendo o intervalo `[177, 384)`. O novo plano entra no quadro 177 da V7, em 5,900 s, e usa o quadro 384 da V5. Os eventos que vêm depois da retomada adiantam 207 quadros na versão final.
4. A V8 reutilizou o vídeo da V7 e reconstruiu a mixagem com a voz limpa. O kit de oito efeitos do ElevenLabs substituiu os efeitos da revisão anterior. A trilha instrumental tinha sido retirada a pedido do usuário.
5. O arquivo final foi conferido com contagem de quadros, duração de áudio e vídeo, pico verdadeiro e hash do stream de imagem. A comparação com uma exportação de voz isolada confirmou onde havia efeitos e que a oração ficara só com a voz.

## Mapa de relógios

Para um intervalo mantido `[sourceFrom, sourceTo)` que começa em `outputFrom`, mapeie `outputFrame = outputFrom + sourceFrame - sourceFrom`. Guarde o relógio de cada arquivo. A gravação, a base de montagem, o MP4 final e um vídeo de referência podem ter cortes diferentes.

O keen no gancho usa o arquivo de clarão com 397 ms e pico a 305 ms. A âncora do pico está no quadro 174, em 5,800 s. A mixagem começa o clipe em aproximadamente 5,495 s e ele termina em 5,892 s, antes da emenda. Em outro projeto, use a posição da respiração e o corte real para recalcular essas marcas.

## Onde conferir a implementação

A partir da raiz de `video-projects/bruto-14d48bee`:

| Arquivo ou comando | Para que serve |
| --- | --- |
| `analise/cortes-e-pausas.csv` e `analise/MAPA-DE-EDICAO.md` | Mostram a revisão dos cortes e a primeira direção editorial. |
| `scripts/preparar.mjs` e `src/timeline-retencao.json` | Preparam a base e retimam as legendas com os intervalos mantidos. O script traz constantes e decisões da gravação do Cícero. Ao adaptar, use os dados da nova mídia. |
| `src/corte-direto.json` | Registra o quadro de corte e o quadro de retomada da revisão final. |
| `scripts/sfx-kit-cues.mjs` | Registra âncoras dos efeitos em quadros da V7 e o deslocamento dentro de cada WAV. |
| `npm run mixar:kit-sfx` | Exporta a V8 usando a V7 pronta, a voz preparada e os WAVs em `out/kit-sfx-elevenlabs`. |
| `npm run dev` | Abre o projeto no Remotion Studio. A composição da V8 se chama `BoraOrarKitSfx`. |
