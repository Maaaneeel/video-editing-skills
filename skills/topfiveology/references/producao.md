# Montagem de um Top 5 visual

## Do acervo à prévia

Receba uma ideia ou uma pasta de clipes. Para ideias sem mídia, entregue uma lista curta de fontes e o que buscar em cada posição. Onde houver vídeos, veja os candidatos no mudo. Marque em cada fonte o primeiro quadro com tensão legível, o desfecho e a reação final. Comece com a ação já em andamento, perto do clímax e com a resposta ainda em aberto. Numa cena de gato abrindo uma porta, entre quando ele mira a maçaneta e fique até a porta abrir e o gato reagir. Se houver um miado nessa sequência, preserve-o no ponto em que foi gravado. Um clipe que evolui pode ocupar 6–10 s, e um Short com cinco cenas que sustentem esse ritmo pode chegar a cerca de 40 s. Use um corte breve quando a graça acontecer logo. Na revisão, confira se cada segundo extra entrega movimento, expectativa ou reação.

O trabalho editorial fica na escolha e na ordem. Por exemplo, em “5 gatos que levaram caixas a sério”, procure cinco comportamentos diferentes, como investigar, empurrar, disputar, brincar e escolher o papelão. Comece por uma ação clara e termine com o comportamento mais surpreendente. Um pequeno replay ou uma anotação pode revelar um detalhe quando ele acrescenta graça. Cinco fontes muito parecidas pedem um tema mais específico ou material melhor.

Para testar o timing cômico, descreva o que o público espera e o que acontece no lugar. Abra na primeira ação que torna essa expectativa legível. Se houver duas tentativas, preserve o que muda de uma para a outra e corte a espera entre elas. Deixe uma pausa curta quando o olhar, o miado ou a imobilidade forem a reação. Saia quando a reação perdeu força. Use o rótulo para preparar a expectativa ou criar contraste com a imagem, sem antecipar a surpresa. Quando a cena não tiver um desfecho que justifique o corte, procure outro clipe.

## Ficha curta

Veja a [ficha preenchida](piloto.json). Cada item guarda a posição, origem, estado do uso, candidato e janela no episódio. Marque entrada, saída e momento da surpresa no vídeo de origem depois de conferir o arquivo. Use valores nulos onde o vídeo ainda precisa chegar. O número aparece junto à primeira ação. O título cabe em poucas palavras. Use rótulo adicional apenas quando ele esclarece o que a imagem pede que a gente observe.

| Camada | Decisão de edição |
| --- | --- |
| Imagem | Faixas pretas fixas no topo e na base, com a ação ocupando a área central até as bordas laterais. Ajuste o enquadramento para preservar o gesto ou a reação. |
| Abertura | Primeiro clipe já em ação e título colorido centralizado na faixa superior. |
| Posição | Coluna fixa de 1. a 5. na esquerda. Em cada corte, revele o rótulo da posição que entrou e mantenha os rótulos já revelados. |
| Som | Use o som que veio no clipe quando houver faixa autorizada e adequada. Dê preferência a miado, risada ou objeto captado na ação. Se faltar faixa no arquivo, a posição fica silenciosa. Adicione trilha ou efeitos quando pedidos. |
| Fechamento | Mostre o resultado da posição #1 e deixe a reação caber. Use o comentário para conversa ou referência bíblica quando houver conexão. |

## Render automático

Use o [manifesto de geração](manifesto.md). O executável aplica os cortes, o reenquadramento da faixa central, o cabeçalho colorido e a lista lateral. Mantém o áudio original quando autorizado e conferido no manifesto, com silêncio nos arquivos sem faixa utilizável. O FFprobe verifica o arquivo final. Já em tela pequena, confira se cada posição começa com ação e uma pergunta visual clara, mostra a resolução e preserva o som da reação. Confira também se os números deixam o gesto visível. Se uma posição ficou longa, ajuste a entrada ou a saída na ficha e gere uma nova versão.

A curadoria define quais momentos valem o episódio. Whisper é opcional para localizar fala. Mudança de quadro, pico de som ou views ajudam na triagem e precisam de conferência. [Fontes e licenças](fontes-clipes.md).

## Pós-publicação

Compare D+2 e D+7. Teste um fator por lote, como abertura no meio da ação versus meio segundo de preparação, duração, quantidade de texto ou uso de som ambiente. Compare episódios da mesma família e idade. Se a escolha de continuar estiver abaixo da mediana comparável, reveja o primeiro quadro. Se a curva cair numa posição, veja se a ação está legível ou se o preparo ficou longo. Preserve os clipes com boa reação mesmo quando pedem alguns segundos a mais. [Métricas de Shorts](https://support.google.com/youtube/answer/12220281?hl=pt-BR).
