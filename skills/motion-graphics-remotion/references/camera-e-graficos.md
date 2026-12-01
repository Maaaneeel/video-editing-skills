# Câmera e gráficos sincronizados

1. Marque no relógio final as mudanças de assunto, as palavras-chave e os contatos que o espectador precisa ver. Anote destino da câmera, ponto que deve continuar nítido, quadro de chegada e duração de leitura. Um zoom ganha função quando revela algo, muda a escala da informação ou antecipa uma ação.
2. Quando a ação continua no mesmo cenário, monte um palco com todos os objetos já posicionados. Defina uma trajetória da câmera passando pelos alvos e preserve velocidade entre chaves consecutivas na mesma direção. Desacelere nas mudanças de direção e mantenha o assunto principal inteiro no ponto de leitura. Dê folga ao fundo para o enquadramento não expor as bordas.
3. Separe o movimento local do movimento de câmera. Deixe posição, escala e giro do objeto em uma camada interna e aplique o movimento de câmera no plano externo. Os níveis próximos reagem mais à câmera. Partes que interagem fisicamente podem ter ordem de oclusão diferente e compartilhar a mesma profundidade de deslocamento.
4. Quando um gráfico leva um marcador ou ativa marcos, calcule tudo a partir de um só progresso. Use a distância ao longo da própria curva para obter a ponta do traço, a posição do marcador e o instante de confirmação. Separe os títulos de tela dos objetos sujeitos a perspectiva. Revele o texto, assente e deixe ler.
5. Sincronize o efeito sonoro com o quadro do contato ou da confirmação. Confira a câmera em reprodução normal e nos quadros dos pontos intermediários. Em um trecho contínuo, procure saltos de escala e mudanças bruscas de direção, além de cortes da imagem.

## Exemplo da montagem dos vikings

Uma única composição atravessa aldeia, baú e praia. A câmera passa da situação geral a um close no baú e depois recua para mostrar o embarque. A mão tem animação própria. O fundo do baú e a frente compartilham a transformação da câmera com a mão, e a frente a oclui por z-index. O traço do Atlântico, o navio e os pontos de passagem compartilham a mesma curva em outra composição. Esse procedimento reaproveita técnicas observadas nos estudos anteriores, com arte e áudio de origem independente.

## Anime o que muda dentro do plano

- Para uma ação com ferramenta, separe corpo, braço e objeto. Encaixe os pivôs do ombro e do punho e faça a ferramenta herdar o movimento dos dois. Marque a ponta de contato na arte. Esse ponto no quadro do impacto posiciona a reação, as partículas e o efeito sonoro. Revise a antecipação, o contato e o recuo em quadros consecutivos.
- Para água, use cristas, espuma e o barco em planos diferentes. Faça as cristas mudarem de forma e fase ao longo do tempo. As mais próximas podem ter maior amplitude e velocidade. Vincule a espuma de contato à posição do casco.
- Para um mapa, mantenha a geografia fixa no plano cartográfico e anime a máscara de entrada, a rota e os marcadores. Revele o nome de uma parada quando o marcador a encontra. O mesmo progresso pode acionar um anel e um som curto.

## Ajuste por quadro a uma referência

Meça todos os quadros do recorte pedido. Registre os cortes, o tamanho dos assuntos, a posição do horizonte e os deslocamentos relativos a uma imagem âncora de cada plano. No projeto novo, escolha âncoras para a escala e a posição da arte independente. Use o rastreio confiável para corrigir a velocidade e a direção entre essas âncoras. Antecipe a revelação de um mapa conforme a cobertura medida e confirme quando a imagem precisa estar completa. Quando o rastreio falhar, interpole apenas dentro do mesmo plano. Confira o render quadro a quadro e compare os trechos com maior diferença antes de refinar. Os dados numéricos orientam o ajuste. A referência permanece fora da composição.

Registre a comparação por plano antes de aceitar um ajuste. Uma aproximação que melhora o machado ou a aldeia pode alterar a escala de outra cena. Compare as exportações pelos mesmos índices e adote os ajustes que aproximam enquadramento, timing e leitura no plano em que serão usados.

## Mantenha as ações físicas contínuas

- Para uma mão que coloca ou retira um objeto, defina o quadro de contato e o da soltura. Até a soltura, mova mão e objeto no mesmo espaço. Mantenha a mão opaca e só encerre seu clipe quando a silhueta tiver saído completamente da tela ou estiver ocluída.
- Para um golpe, separe braço e antebraço e mantenha fixos os comprimentos dos dois segmentos. A partir da trajetória da lâmina, calcule a posição do punho, resolva o cotovelo e deixe o ombro reagir. Confirme que o ponto de contato está dentro do alcance mesmo durante o recuo do tronco.
- Quando o mar ou o fundo tremer, retire o ruído de rastreio do cenário. Use uma trajetória de horizonte independente com aceleração suave. A oscilação das ondas e do casco continua nos planos próprios.
