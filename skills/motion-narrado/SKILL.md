---
name: motion-narrado
description: Dirige e entrega motion graphics narrados com roteiro, locução, arte independente, movimentos editáveis e revisão por três espectadores. Use para construir um filme narrado original ou adaptar a gramática visual de uma referência.
---

# Motion narrado

Assuma a direção criativa. Determine a ideia que o espectador deve entender ao final. Use duração, formato, voz, orçamento e materiais já combinados. A saída padrão é 30 fps. Escolha a estética pelo conteúdo e pela referência do projeto.

## Do som à cena

1. Identifique a versão da voz e alinhe a fala por frase. Para uma montagem existente, preserve o áudio aprovado. Para um filme novo, escreva e grave a narração dentro do tempo disponível. A pausa também ocupa tempo. Marque viradas da ideia, contatos, silêncios e ênfases. Se houver música, librosa pode sugerir ataques para verificar pela escuta.
2. Com uma referência, confirme a identidade do vídeo, leia os PTS e decodifique o intervalo completo. Examine todos os quadros solicitados, inclusive os dois lados dos cortes. Registre, por plano, instante, âncora visual, ação, texto, direção da câmera, oclusão, entrada, sustentação e saída. Pranchas ajudam a localizar mudanças. Para julgar ritmo, examine a sequência temporal. Se a referência acabar cedo, declare o intervalo de extensão.
3. Sem referência, use o roteiro para propor uma metáfora visual concreta e uma sequência de estados. Defina o que o espectador vê antes e depois da frase-chave. Construa um animatic ou poses-chave quando a relação espacial precisar ser resolvida. A direção visual deve funcionar com o som desligado e a locução deve continuar inteligível ao ouvir apenas a voz.
4. No plano de cada cena, descreva a posição do foco nas duas dimensões, quem inicia o gesto, o que reage, o instante de contato e o que ainda está em tela no próximo corte. Alterne ação, acomodação e leitura conforme a frase. Meça na referência quando o pedido for fidelidade. Para formato novo, recomponha essas relações.

## Da cena ao arquivo

Em Remotion, [timeline.ts](assets/timeline.ts) fornece seleção de plano e amostragem de chaves a partir de segundos. Copie o módulo no projeto ou importe-o de uma dependência local. Use `shotAt(frame / fps, iniciosEmSegundos)` para localizar a cena e `sampleCues` para posição, foco ou escala. Cada chave informa o instante, o valor e a curva de chegada. Projete as chaves a partir do gesto de cada cena.

Escolha componentes ou crie-os para a ação específica. Use lemo-opuscar como repertório para material, hierarquia e iluminação. Consulte a receita de câmera ou transição correspondente em video-shotcraft. Filtre ambas pela intenção do plano. Use a skill de edição falada para cortes, relógios e voz, a de motion no Remotion para coreografar eventos e a de reconstrução por profundidade quando máscaras, foco e parallax definirem a cena. Se uma skill estiver ausente, faça a operação diretamente com o motor disponível.

Gere ou obtenha imagens de fonte independente. Guarde no projeto a origem dos arquivos consumidos e separe a referência de análise dos assets de saída. Construa tipografia, máscaras, rótulos e dados em camadas editáveis. Ao mudar o enquadramento, determine se a câmera segue o mesmo assunto ou se a próxima imagem entra por uma janela fixa. Um quadro deve poder ser renderizado isoladamente com o mesmo resultado. Para colisão 3D, simule com passo fixo em Rapier e grave as transformações antes da renderização paralela. Para movimento definido por design, anime diretamente pelas posições e tempos acordados.

Em um estilo novo, teste no render a decisão de maior incerteza e corrija localmente. Preserve os componentes e parâmetros que funcionarem para o projeto seguinte em que forem pertinentes. Entregue fonte, mídia final e parâmetros de reprodução.

## Três avaliações independentes

Para cada versão candidata à entrega, convoque três subagentes com perspectivas de crítico de arte minucioso, espectador jovem entusiasmado e avaliador neutro. Dê a cada um os mesmos arquivos e a mesma escala, sem revelar notas dos outros. O jovem relata o que aprovaria e o que conseguiu acompanhar, conservando as observações reais. Cada avaliador informa intervalo observado, método e limitações.

Com referência, peça duas notas de 0 a 10. **Fluidez** considera trajetória, aceleração, pausas de leitura e continuidade no vídeo entregue. **Similaridade** considera os pares de quadros correspondentes, composição, escala, hierarquia, máscara, direção e fase das ações. A nota individual é a média das duas e a geral é a média dos três avaliadores. Atribua similaridade apenas ao tempo comum. Para filme inteiramente original, compare com o animatic ou as poses acordadas, identificando essa base. Sem base de comparação, reporte similaridade e nota combinada como indisponíveis.

Use `scripts/comparar.py REFERENCIA RENDER ARQUIVO.csv` para mapear todos os PTS da referência dentro do tempo comum à saída CFR e localizar divergências de luminância. Requer Python 3, FFmpeg e FFprobe. O indicador numérico orienta a inspeção dos pares. Registre os problemas com quadro ou timestamp, corrija os de maior impacto e apresente as notas da versão efetivamente entregue.
