# Motion graphics em Bora Orar

Os projetos V5 a V8 alternaram cartelas de ensino com animações na própria tomada. As cartelas permitiam sustentar fotos e frases longas enquanto a voz seguia. Na tomada, a mão e a cabeça do Cícero podiam passar na frente de letras e objetos. A oração ficou com a legenda e o plano contínuo. Use os momentos de repouso pedidos para o novo vídeo.

## Três construções que podem ser adaptadas

- **Palavra de ênfase.** Em “DEUS” e “FÉ”, as letras de papel chegam com pequeno atraso entre si. Projete a posição num quadro em que a palavra esteja legível e nos seguintes em que o rosto possa ocluir parte dela. Ajuste o deslocamento para manter a leitura. O punch de “FÉ” acontece antes da cartela da Bíblia.
- **Objeto associado ao gesto.** A porta começa a subir no quadro local 4 e gira em torno da dobradiça entre os quadros 16 e 47. A palavra “PORTAS” começa a entrar no quadro local 19. O som de cinco notas começa no quadro 884 da V8, que corresponde ao quadro local 21 da animação. O texto e a porta ficam atrás da silhueta, com um detalhe de gesto na frente.
- **Interface que muda de estado.** O cartão de comentário entra, revela “AMÉM” nos quadros locais 4, 7, 10 e 13 e mostra o check verde no 17. O som de confirmação acompanha o verde. Em “compartilhe”, o swipe tem seu pico durante o voo do avião. O fechamento da ação recebe um toque mais curto.

No projeto `video-projects/bruto-14d48bee`, os arquivos `src/Motion.tsx`, `src/TeachingDepth.tsx` e `src/ReelsGraphics.tsx` mostram as três construções. `src/motions-profundidade.json` marca os intervalos na V5. O `scripts/mascaras-profundidade.swift` exporta máscaras de luminância do Apple Vision por quadro para essa base a 30 fps. Em um novo projeto, gere a máscara sobre a tomada que realmente será renderizada e remapeie os intervalos se houver cortes. A máscara usada aqui é de silhueta. Para movimento relativo entre planos, combine planos recortados e anime cada um na profundidade desejada.

## Exemplo com o componente reutilizável

Copie `MotionCue.tsx` para o projeto Remotion. Este exemplo abre uma palavra em 10 quadros, sustenta e sai nos 7 últimos quadros. Em 30 fps, o quadro 450 corresponde a 15 s. Coloque a sequência na ordem de composição adequada à tomada.

```tsx
<MotionCue
  from={450}
  durationInFrames={42}
  enterFrames={10}
  exitFrames={7}
  placement={{justifyContent: 'center', alignItems: 'flex-start', paddingLeft: 110}}
>
  <div style={{background: '#f3dcac', color: '#17243e', fontSize: 90, padding: '16px 28px'}}>
    PORTAS
  </div>
</MotionCue>
```
