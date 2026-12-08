---
name: motion-graphics-remotion
description: Crie motion graphics editáveis no Remotion para vídeos falados. Use para animar títulos, cartelas, ilustrações, elementos atrás da pessoa, transições e chamadas sincronizadas com fala, gestos e efeitos sonoros.
---

# Motion graphics no Remotion

Parta da edição em uso e das palavras ou ações que o usuário quer destacar. Em cada trecho, decida o que o gráfico precisa fazer. Um título nomeia uma ideia, uma ilustração demonstra um conceito e um sinal de confirmação conclui uma ação.

## Identidade visual e quantidade de motion

Preserve fontes, cores, fundos e transições que o usuário escolheu antes de aumentar a dinâmica. “Cenários e personagens móveis” pede ações entre peças independentes: montagem, deslocamento, reação, articulação e contato. Zoom em uma ilustração inteira não substitui essas ações. Prefira um fundo estável com elementos que entram e interagem quando essa for a referência escolhida.

A preferência por motion numa história não autoriza preencher a oração ou outro trecho de repouso. Respeite o plano contínuo e a quantidade de elementos definidos para cada trecho. Para Bora Orar/Vitória, leia [papel, verde, gestos e interações](references/vitoria-papel-e-interacoes.md) antes de reutilizar a direção visual.

## Referências servem apenas para análise

- Em recriações, é proibido reaproveitar qualquer mídia do vídeo usado como referência. Isso inclui frames inteiros, regiões de frames, recortes com alfa, fundos limpos por inpainting, elementos extraídos e qualquer faixa ou trecho de áudio. A regra vale também para revisões de projetos já montados e quando o motor de render muda.
- Use a referência para medir composição, cor, ritmo, câmera e oclusão. Crie ou obtenha mídia de origem independente e mantenha os arquivos de análise fora dos assets da composição. Antes de exportar, confira a origem de todos os assets efetivamente chamados pelo projeto. Substitua tudo que veio da referência ou cuja origem não puder ser verificada.
- Na edição de uma gravação entregue como material de trabalho, aplique máscaras e gráficos à própria gravação. O papel de material de trabalho deve estar claro no pedido e é diferente do papel de uma referência de estilo.

## Marque os acontecimentos na timeline

- Para cada gráfico, anote o quadro da faixa editada, a frase ou gesto, o elemento, o plano de profundidade e o momento em que ele precisa estar legível. Marque separadamente o primeiro quadro visível, a chegada e a saída quando houver animação prolongada.
- Escolha o formato pela ação. Uma palavra curta pode aparecer ao lado ou atrás do rosto. Uma explicação pode receber cartela com uma imagem e revelações em sequência. Uma chamada de interface pode ter entrada, resposta e confirmação. Veja o plano alguns quadros antes e depois para decidir onde há espaço e o que deve ficar na frente.
- Respeite o tempo de leitura, o enquadramento, as legendas e as margens de publicação. Abra espaço com recuo de câmera quando o gesto ou a tipografia precisar dele. Prefira uma ideia dominante por trecho.

## Monte elementos editáveis

1. Construa texto, números, formas e componentes de interface em React/CSS ou SVG. Use ilustrações com alfa quando a borda do recorte participa da composição. Separe as peças que precisam se mover individualmente. Defina ponto de giro para objetos articulados, como a dobradiça de uma porta.
2. Coloque cada evento em uma `Sequence` com posição e duração em quadros. Calcule a animação com `useCurrentFrame` e `interpolate` ou `spring`. Use o quadro local para entrada, sustentação e saída. Sobreposições usam a mesma timeline global. O [componente MotionCue](assets/MotionCue.tsx) dá uma entrada e uma saída configuráveis para um elemento curto. Use-o como base quando esse perfil de movimento fizer sentido.
3. Dê função a cada fase. Antecipe o gesto com uma entrada curta, desacelere ou assente no ponto legível e segure até o espectador entender. Use atrasos em letras e ícones quando a ordem comunica algo. Reserve o overshoot para peças que ganham peso com ele.
4. Para texto atrás de uma pessoa, use a ordem vídeo de fundo, gráfico, cópia do vídeo mascarada pela silhueta e detalhes de primeiro plano. Use o mesmo quadro, escala, âncora e enquadramento nas duas cópias do vídeo. Se a máscara vier de segmentação por quadro, confira sua continuidade no recorte, nos cabelos e nas mãos em movimento. Um gráfico lateral funciona como alternativa quando a máscara não fica estável na tomada.
5. Marque o som pela ação que ele acompanha. Um whoosh pode começar antes do primeiro quadro da cartela e atingir o pico no assentamento. Uma tecla coincide com a revelação. O plim de confirmação acompanha a mudança de estado. Use o pico ou o ataque do arquivo para calcular sua posição, conforme o papel do som.

## Revise no ritmo da edição

Veja uma prévia do início, da chegada e da saída em torno de cada ponto crítico. Confira o trecho em velocidade normal e inspecione os quadros de corte ou de oclusão quando houver dúvida. Verifique legenda, rosto, mãos, colisões e bordas do quadro. Depois de renderizar, confira de novo os trechos que dependem de máscara ou sincronismo de áudio no arquivo codificado.

Para um movimento de câmera que atravessa vários pontos de interesse ou um gráfico que progride com um marcador, use o [método de câmera e gráficos sincronizados](references/camera-e-graficos.md). Ele vale para Remotion, HyperFrames e outros motores que permitem dirigir a animação pelo tempo.

Leia [o caso Bora Orar](references/caso-bora-orar.md) para adaptar um título em profundidade, uma porta que abre em cena ou um cartão de comentário. Quando a tarefa for reconstruir o visual de um vídeo de referência com medidas quadro a quadro, `$remotion-depth-rebuild` tem o procedimento específico.
