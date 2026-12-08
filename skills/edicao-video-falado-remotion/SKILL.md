---
name: edicao-video-falado-remotion
description: Monte vídeos falados e Reels no Remotion a partir de material bruto ou de uma edição existente. Use para organizar cortes, legendar pela fala, reenquadrar, sincronizar efeitos e entregar uma exportação conferida.
---

# Edição de vídeo falado no Remotion

Identifique se o pedido é uma montagem completa ou uma revisão de corte, legenda, enquadramento ou áudio. Em revisões, use a versão aprovada mais recente como base e priorize os trechos que o usuário apontou. Preserve o bruto e nomeie cada nova exportação.

## Escopo dos elementos e revisões

Separe legenda da fala, texto de ênfase, ilustração de tela inteira e chamada final. “Tirar os motions de texto” não significa remover as legendas. Quando o usuário pede “só X”, remova também elementos extras do mesmo encerramento que não sejam X. Faça a revisão sobre a última entrega, preservando tudo que não foi solicitado alterar.

“Sem B-roll” pode significar manter o apresentador visível, inclusive sem cartelas ilustradas em SVG ou cenas geradas. Use a interpretação já estabelecida pelo usuário; trocar a tecnologia da cena não satisfaz a restrição editorial. No caso Bora Orar/Vitória, a oração deve ficar em plano contínuo com legendas, salvo nova direção explícita. Consulte [o aprendizado dos vídeos da Vitória](references/vitoria-escopo-e-revisoes.md) para a distinção entre história, oração e pergunta final.

## Da gravação para a montagem

1. Inspecione imagem e som com `ffprobe`. Verifique resolução, orientação, timestamps, contagem de quadros, taxa de áudio e características de cor. Use a taxa do projeto quando já houver uma montagem. Se a gravação for VFR, mapeie pelos timestamps ou prepare uma base CFR antes de fazer cortes por índice.
2. Reaproveite uma transcrição por palavra se ela corresponder à mídia em uso. Use Whisper local ou o transcritor autorizado quando precisar gerar uma. Compare as palavras dos trechos que serão editados com a fala. Marque gancho, fim de ideias, pausas, recomeços e trechos cuja continuidade foi solicitada.
3. Faça uma passagem de voz e corte antes de acrescentar efeitos. Use a transcrição para encontrar a frase e a forma de onda ou a escuta para posicionar a emenda. Preserve consoantes, sílabas finais e pausas com função de sentido. Aplique fades breves em cortes de áudio que produzam estalos e confirme que eles preservam os ataques.
4. Mantenha uma lista de intervalos do bruto com fim exclusivo. Derive a posição de cada trecho na edição pela soma dos trechos mantidos. Remapeie voz, legendas e âncoras visuais a partir dos mesmos intervalos. Uma palavra que caiu no trecho removido sai da legenda. Em revisões curtas, registre também as posições na versão que entrou na revisão.
5. Divida as legendas por unidade de sentido. Em tela vertical, blocos de 3 a 5 palavras são um ponto de partida. Confira palavras cortadas, contraste, leitura em tamanho de celular e áreas que a interface da plataforma cobre. Use zoom e reenquadramento a serviço da fala e dos gestos. Inspecione a cor da pele e do fundo no mesmo quadro da origem, especialmente depois de converter HDR para SDR.

## Som, render e entrega

- Para os trechos que pedem animação, marque frase, quadro da ação e espaço para a legenda. Use `$motion-graphics-remotion` se for necessário criar os gráficos e houver acesso à skill.
- Separe voz e efeitos para revisar os níveis e evitar dobrar o som de uma versão anterior. Respeite a direção musical mais recente. Posicione cada efeito pelo ponto audível que ele marca. Um whoosh pode começar antes do corte e atingir o pico no papel. Uma confirmação sincroniza pelo ataque do toque. Guarde a diferença entre o início do arquivo e o ponto de sincronismo.
- Confira início e fim das emendas, palavras antes e depois dos cortes, transições de enquadramento e os momentos com efeito sonoro. Revise os blocos contínuos na velocidade normal. Use `ffprobe` após exportar para conferir quadros, duração, streams e formato. Ao trocar somente a mixagem e manter o mesmo corte, use cópia do stream de imagem quando o contêiner permitir e compare o hash do stream entre as versões.
- Ao alterar apenas gráficos, preserve o corte, as legendas e o áudio. Se a mixagem não mudou, copie o stream de áudio da última entrega quando compatível e confira seu hash. Registre a versão por nome de arquivo e características visuais; “V2” sozinho pode ser ambíguo.
- Entregue o arquivo pedido. Quando a edição for editável, mantenha no projeto a lista de cortes, as legendas, as fontes e os pontos de sincronismo necessários para reproduzir o resultado.

Leia [o caso Bora Orar](references/caso-bora-orar.md) quando precisar de um exemplo completo de remapeamento, mixagem ou revisão de um vídeo já editado.
