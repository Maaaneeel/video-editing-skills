# Câmera aprovada e iluminação em revisão

## Decisão de 30/11/2026

O usuário aprovou explicitamente o jogo de câmera do teste Balaão de dez segundos, versão três. Sua observação foi “você entendeu a câmera”. Ele apontou que a iluminação piorou bastante. Essa aprovação cobre a direção da câmera. Os demais componentes continuam sujeitos à revisão indicada para cada um.

## O que reproduzir da câmera

- Um voo contínuo parte de uma vista aérea muito afastada e chega à ação. A distância inicial estabelece o lugar e a aproximação entrega um gesto legível.
- A câmera muda de ângulo enquanto o personagem age. A descida da sela é um acontecimento que ela acompanha, com o peso passando do assento aos pés.
- A aproximação seguinte chega ao detalhe necessário para compreender a ação. No teste, o ângulo traseiro mostra a garupa, a cauda, a mão e o efeito de contato.
- O voo recua, orbita e revela o anjo na estrada. O novo ângulo entrega uma informação da história e muda o centro de atenção.
- Use uma trajetória contínua de posição, alvo e lente, com aceleração e desaceleração suaves. Escolha poucos cortes quando a história realmente precisar. Uma nova cena pode ser revelada pelo voo ou pelo trecho oculto de uma passagem de tempo.
- Cada ângulo tem uma ação e uma descoberta. Faça o gesto e seu efeito visíveis antes de conduzir o olhar para outro ponto. Adapte distâncias e tempos à duração e ao tamanho dos personagens.

## O que corrigir da iluminação

A fonte do teste usa Workbench com luz de estúdio, sombras e cavity habilitados. Essa configuração determina o sombreado. O usuário descreveu o resultado como mais escuro e pior que a referência. O tempo de render é insuficiente para explicar essa mudança de aparência.

Use o Salomão como referência de acabamento. A próxima revisão deve buscar rostos brancos legíveis, luz principal identificável, preenchimento que preserve olhos e boca e separação entre personagem, roupa, sela e cenário. Mantenha outlines legíveis e sombras de contato. O anjo pode ter uma luz de revelação coerente com a cena.

Teste os enquadramentos extremos antes do render completo. Compare montado, descida, contato e revelação em tamanho de celular. Se o Workbench limitar a direção da luz, teste EEVEE com materiais estilizados e iluminação controlada. O motor e os valores de luz permanecem parâmetros em teste até o usuário avaliar o resultado.

## Evidências locais do projeto de origem

O vídeo aprovado está em `out/balaao-drone-10s/v3/balaao-drone-10s.mp4`. A cena editável está em `out/balaao-drone-10s/v3/balaao-drone.blend`. Esses caminhos são relativos ao projeto original e os arquivos de mídia devem ser fornecidos quando a skill for usada em outro computador.

A versão três possui trezentos quadros a trinta fps, dez segundos e um plano contínuo. Houve mapas de profundidade dos trezentos quadros para a relação entre tronco e animal. A revisão visual completa do arquivo foi interrompida pelo limite de créditos solicitado pelo usuário. A revisão seguinte, versão quatro, ficou incompleta. Preserve essa distinção ao escolher a referência.
