# Blender e pipeline do projeto

## Referências locais

O projeto fica em `~/Documents/ChatGPT/Canal dark histórias dos heróis da fé`. Caminhos abaixo são relativos à raiz do projeto.

| Material | Uso |
| --- | --- |
| `out/balaao-drone-10s/v3/balaao-drone-10s.mp4` | Câmera explicitamente aprovada. A iluminação dessa versão precisa melhorar. |
| `out/casa-blender/v6/casa-na-rocha.mp4` | Referência complementar para câmera, construção em etapas, contato e legenda. |
| `out/casa-blender/v6/checagem-dos-bracos.mp4` | Cena e mapa de profundidade sincronizados. Os dois braços permanecem legíveis durante a martelada. |
| `out/casa-blender/v6/casa-na-rocha.blend` | Cena editável, com terreno, câmera, esqueleto e alvos de mão. |
| `video-projects/casa-blender/build_v4.py` | Fonte da composição que gerou o estilo da V6, com planos, ações, câmera e efeitos. O nome do script antecede o nome dessa saída. |
| `video-projects/casa-blender/check_hammer_depth.py` | Rasteriza profundidade a partir das malhas e da câmera e registra sobreposições e colisões no trecho da ferramenta. |
| `video-projects/casa-blender/finish.py` | Compõe a imagem final com a faixa de áudio e legendas, e valida quadros e sincronismo. |
| `video-projects/pedro-blender/painted_ink.py` | Contorno texturizado com pigmento fosco e estável na superfície. Em `cast.py` há a barba de Jesus animada no ritmo da fala. |
| `out/fast-shorts/oil/o-ultimo-pote-davi.mp4` e `out/fast-shorts/axe/o-machado-emprestado-davi.mp4` | Referências anteriores de ritmo, desenho e som pontual. |
| `analysis/inkbeat-arms/notes.md` e `video-projects/inkbeat-blender-test/` | Referência de contato. O cotovelo abre para fora da roupa e a mão continua ligada à caneca durante a descida. |

As durações, coordenadas, vozes e eventos gravados nos projetos de referência pertencem a eles. Planeje cada novo episódio pelo áudio aprovado e recompute o fim e os contatos no tempo da nova cena.

## Aparência e escala

- Use Blender para cenário, câmera, oclusão e contato. A Casa na Rocha orienta a câmera. Para acabamento dos gráficos, use o Salomão como referência de volumes, iluminação e contornos. Compare Workbench com luz de estúdio e EEVEE estilizado conforme a cena. A geometria 3D fornece perspectiva e paralaxe. Use contornos escuros e seletivos. Quando houver textura de tinta, prenda o grão às coordenadas do objeto para ele acompanhar a cena.
- Projete os personagens em proporção ao cenário e às bancadas. Pés apoiados, bancada na cintura e mãos a uma distância plausível são referências visuais. A câmera altera a projeção do cenário. O terreno, as paredes e os móveis ficam ancorados enquanto os objetos envolvidos na ação se movem.
- Combine cabeça branca com volume discreto, sombra estilizada coerente com a direção da luz e feições 2D. Integre a cabeça ao corpo, usando uma sobreposição que preserve a silhueta ao girar. Reúna cabelo e acessório numa malha com cores por região. Use membros finos, de curvas simples, e roupas que leiam bem de frente, em três quartos e por trás.
- Mude paleta e luz quando a história mudar. Na Casa na Rocha, a progressão é alicerces, casas prontas, chuva e consequência. A chuva e a corrente têm ação própria. A água atinge a fundação e a casa cede ancorada ao chão até o impacto provocar a queda.

## Corpo, braço e profundidade

1. Prepare o movimento com esqueleto 3D. Mantenha o pé de apoio preso no mundo, dê peso ao quadril, oriente ombros e cotovelos e use juntas que dobrem pelo lado coerente com a pose. Desenhe os membros e o rosto sobre esse movimento.
2. Use alvos de mão no espaço do objeto. Confira preparação, pegada, sustentação, contato, efeito e soltura. Em um impacto, a face da ferramenta encontra o objeto no mesmo quadro do som. Em um apoio, a mão só solta depois que a superfície assume o peso.
3. Na martelada de referência, a mão direita anatômica segura o martelo e a esquerda firma a estaca. A estaca fica no encaixe e afunda em seu próprio eixo. O arco passa fora da cabeça. O ângulo em três quartos separa os braços na tela. Use o gesto ruim que motivou a V6 como lembrete: mãos fisicamente distantes podem parecer cruzadas no enquadramento.
4. Gere mapas separados para cada braço e mão, cabeça, ferramenta e objeto de apoio, usando a câmera real. Meça sobreposição na projeção e confira cruzamentos físicos pelas malhas. A geometria revela intersecções e o mapa revela o que se encobre na tela. Contato intencional de mão com o objeto é parte do teste. Se uma sobreposição indesejada aparece na imagem, ajuste a pose, o arco ou o ângulo e repita o teste.
5. Confira luz, som e contato no vídeo renderizado. Verifique que a mão, o apoio e o efeito aparecem juntos, que o objeto não some na borda antes de sair do quadro e que o gesto se entende no tamanho da tela de um celular.

## Render e finalização

- Guarde o texto aprovado, voz limpa, alinhamento, mix, composição e diagnóstico em uma pasta de versão. Só use a narração real para travar os tempos. Use legendas derivadas da faixa e da duração do clipe fechado.
- Gere a sequência numerada com Blender local. Se a execução falhar, continue nos quadros faltantes da mesma versão, mantendo o estado da cena. Finalize com o pipeline local de imagem, áudio e legendas. O projeto usa FFmpeg, FFprobe e Python com NumPy e Pillow. Use o verificador do episódio ou adapte os testes da Casa na Rocha.
- Verifique o MP4 já decodificado por inteiro. Conte quadros e duração, confira timestamps e presença de legenda por quadro e observe descontinuidades. Inspecione visualmente os quadros consecutivos dos primeiros três segundos e os trechos de maior risco, como mãos, olhos, objetos, entrada da chuva e mudanças de plano. Relate os números observados e indique a cobertura da análise.
