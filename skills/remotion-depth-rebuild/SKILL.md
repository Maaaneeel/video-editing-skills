---
name: remotion-depth-rebuild
description: Recria ou refina um vídeo de referência no Remotion com análise quadro a quadro, assets originais e máscaras de profundidade para compor foco, parallax e animação por plano. Use quando o usuário pedir uma recriação visual editável ou maior fidelidade à referência com esse método.
---

# Recriar vídeo com profundidade no Remotion

Produza uma composição editável que reproduza a ordem dos planos, o ritmo, a hierarquia visual e o movimento observados na referência. Respeite a escolha de mídia, formato e escopo do usuário. Ao refinar uma edição, examine o projeto e o render existentes para encontrar as diferenças visuais mais importantes antes de alterar a timeline.

Use o vídeo de referência somente para análise. É proibido colocar no projeto ou no render qualquer mídia derivada dele, incluindo quadros, fundos reconstituídos com pixels do vídeo, recortes, elementos extraídos, voz, trilha e efeitos sonoros. A regra vale para revisões e para outros motores de composição. Gere os assets ou obtenha-os de uma fonte independente e confira a procedência de todas as dependências antes de renderizar.

## Medir a referência

1. Faça o probe da mídia disponível. Registre dimensões, duração, FPS e timestamps de apresentação. Quando a solicitação for quadro a quadro, processe todos os quadros e examine visualmente sequências consecutivas em cortes, gestos, entradas e saídas. Uma folha amostrada serve para orientar a revisão.
2. Registre, por plano, o primeiro quadro, os eventos internos e os elementos que definem aquele trecho. Inclua enquadramento, cores, tipografia, objetos, oclusão, direção do movimento e ponto de foco. Confira primeiro os trechos citados pelo usuário. Um pico na diferença entre quadros pode ser um corte, um gesto, um flash ou uma troca de escala.
3. Leia [timeline-e-qa.md](references/timeline-e-qa.md) para medir ou comparar o render e para tratar a voz quando ela fizer parte do pedido. Se a mídia completa estiver inacessível, descreva a cobertura obtida antes de relatar qualquer conclusão quadro a quadro.

## Reconstruir os planos

1. Separe cenário limpo, recortes de assunto, objetos manipuláveis, tipografia e elementos ópticos. Gere os assets fotográficos que faltam com a ferramenta de imagem disponível. Peça alpha real para objetos que se movem, silhueta inteira, espaço nas bordas e perspectiva coerente com a cena. Em atlases, confira células, transparência e contornos após recortar. Guarde os arquivos consumidos pelo projeto em uma pasta local de assets.
2. Recrie texto, gráficos, máscaras, números e formas animadas como elementos editáveis. Use a referência para medir composição e movimento. Modele a ação observada. Um título em uma lousa suspensa pode combinar pivô, balanço e revelação de letras.
3. Atribua profundidades normalizadas às camadas com as máscaras alfa e componha na ordem de oclusão observada. Uma profundidade por recorte é suficiente para um efeito 2,5D; trate variações dentro de um objeto com outra máscara ou um mapa por pixel quando o enquadramento pedir. Descreva qual método foi usado.
4. Faça a câmera deslocar planos próximos mais que os distantes. Use a distância até o foco para dosar o desfoque. Anime entradas, saídas, giros e movimentos próprios em cada plano. Fixe lentes, vinhetas e outros elementos ópticos em coordenadas de tela. Controle separadamente a legibilidade da tipografia.
5. Para um ponto de partida, adapte [DepthStage.tsx](assets/DepthStage.tsx) ao projeto. O componente usa as dimensões da composição e renderiza em cores ou como mapa em cinza pela mesma árvore de camadas. Compartilhe máscaras, transformações e oclusões entre os dois passes. Componha títulos sobre superfícies no plano da superfície e legendas na tela.

## Renderizar e conferir

- Dirija tempo, câmera e efeitos pelo quadro atual. Mantenha a taxa da referência quando a correspondência exata por índice for necessária. Para dar mais fluidez sem mover os cortes de uma fonte CFR, prefira um FPS de saída múltiplo do original. Converta por tempo nos demais casos e confira a quantização.
- Gere previews no começo, no momento de maior ação e no fim dos planos críticos. Inspecione recorte, deslocamento relativo, foco, margens de segurança e máscaras. Veja o mapa de profundidade em paralelo para verificar as oclusões.
- Renderize a edição final e valide o arquivo codificado. Compare pelos timestamps, incluindo todos os quadros da fonte quando solicitado. Use diferenças de imagem para priorizar revisão visual e verifique a continuidade dos movimentos. Relate aproximações e a cobertura real da análise. Entregue o MP4 e o projeto editável, com um passe de profundidade sincronizado quando fizer parte do pedido ou ajudar a conferência.
