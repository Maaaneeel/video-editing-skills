# Timeline e conferência

## Mapear os planos

Mantenha os tempos no relógio da referência. Em cada plano, registre `primeiro quadro`, `PTS`, `elemento`, `evento`, `recorte ou asset` e `profundidade`. Separe os eventos internos dos cortes secos. Por exemplo, em uma lousa suspensa, a chegada, a desaceleração do balanço e o zoom sob a máscara óptica são três eventos em um mesmo plano. Confira os quadros anterior e posterior antes de classificá-los.

Ferramentas locais úteis quando `ffprobe` e `ffmpeg` estiverem disponíveis:

```bash
ffprobe -v error -select_streams v:0 -show_streams -show_format -of json referencia.mp4
ffprobe -v error -select_streams v:0 -show_frames \
  -show_entries frame=best_effort_timestamp_time,duration_time -of csv=p=0 referencia.mp4
ffmpeg -hide_banner -i referencia.mp4 -an \
  -vf "select='gt(scene,0.16)',showinfo" -f null -
```

A sensibilidade de `scene` depende do material. Para mudanças graduais e animação localizada, examine sequências consecutivas em região de interesse, como a faixa de legenda, o rosto ou a área do gráfico. Use índices decodificados iniciados em zero para pedir uma faixa com `select='between(n,INI,FIM)'`, e gere folhas com `scale` e `tile`. O índice de quadro e o PTS são mais confiáveis que o arredondamento de segundos em VFR.

Para fonte CFR, duração visual é `quadros / fps`. Com multiplicador inteiro `k`, use `from={primeiroQuadro * k}` e duração `(primeiroQuadroSeguinte - primeiroQuadro) * k` nos `Sequence` do Remotion. Dentro da cena, `useCurrentFrame() / k` dá o tempo local na unidade dos quadros da fonte, inclusive nos quadros intermediários. Para VFR ou taxa sem múltiplo inteiro, retime pelo PTS, declare como arredondou os cortes e confira os casos de borda no render.

## Conferir o render

1. Faça o probe da saída e compare duração, resolução, taxa e contagem decodificada. Se houver um passe de profundidade, confira também a igualdade de duração e de alinhamento com o render colorido. Uma mão clara em primeiro plano deve ocluir o objeto atrás nas duas saídas. Examine alfa, faixa de foco, enquadramento e posição dos textos em três momentos de uma ação representativa.
2. Se a fonte estiver disponível e a geometria coincidir, compare por índice em CFR compatível ou alinhe os PTS previamente. Use SSIM ou diffs para encontrar segmentos discrepantes. Grão, fontes, texturas novas e pequenas diferenças de fase afetam a métrica. Examine se os cortes, as silhuetas e o movimento cumprem o pedido antes de aceitar ou rejeitar uma versão pelo índice.

Exemplo para **fonte CFR a 16 fps** e **render CFR a 32 fps**, com zero comum e dimensões iguais. Selecione explicitamente os quadros 0, 2, 4 etc. do render. O filtro `fps` pode escolher outra fase da amostragem.

```bash
ffmpeg -hide_banner -i referencia.mp4 -i render.mp4 -filter_complex \
  "[1:v]select='not(mod(n,2))',setpts=N/(16*TB)[par];[0:v][par]ssim=stats_file=ssim-quadros.log" \
  -an -f null -
```

Confira que o log tem uma linha por quadro da fonte. Compare ambas as versões com a mesma referência, geometria e fase se o pedido for avaliar uma revisão. Na entrega, explique onde houve inspeção visual e onde houve medição automatizada.

## Áudio quando solicitado

Preserve os materiais e as decisões de áudio autorizados no projeto. Para analisar uma referência publicada, combine alinhamento por palavra com energia da mixagem, checando novamente pausas longas que a transcrição pode ter inventado. Silêncio da mixagem, pausa de fala e corte visual são eventos distintos. Um arquivo final permite localizar os intervalos preservados e as mudanças audíveis. Estimar a duração removida de uma gravação requer o bruto.
