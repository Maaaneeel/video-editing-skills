# Gerar o MP4 automaticamente

Para pedidos de geração, faça a busca e seleção em [fontes de clipes](fontes-clipes.md). Depois preencha um manifesto JSON com cinco clipes assistidos e liberados. O [piloto do catálogo](piloto.json) é uma lista de candidatos. Passe para a versão de render depois de obter os arquivos e confirmar o uso.

Execute a partir da pasta da skill ou informe o caminho completo de `scripts/gerar.py`. O comando usa Python, Pillow, FFmpeg e FFprobe. Curl é necessário apenas para download direto. O modo `uv run --script` prepara o ambiente Python com Pillow.

```bash
uv run --script scripts/gerar.py /caminho/do/manifesto.json /caminho/do/top5.mp4
```

Você pode adicionar `--font /caminho/fonte.ttf`. Informe um novo nome de saída ao gerar outra versão. O script usa os arquivos locais existentes e obtém somente os arquivos ausentes que tenham `downloadDireto` HTTPS preenchido. Esse link precisa ser de mídia autorizada pelo fornecedor ou titular. A validação vem antes do download. Quando houver créditos no manifesto, a geração também cria um arquivo `.creditos.txt` para usar na publicação. Quando uma licença exigir crédito na imagem, confira se a apresentação atende a essa condição antes de entregar a versão de publicação.

## Campos

| Campo | Valor |
| --- | --- |
| `titulo` | Título curto na língua do episódio. Use uma quebra de linha quando precisar controlar as duas linhas. |
| `formato` | `{"canvas":[1080,1920],"fps":30,"fala":false,"locucao":false}` |
| `clips` | Cinco objetos na ordem #5, #4, #3, #2, #1. |
| `posicao`, `fonte`, `arquivo` | Número inteiro, link de origem ou descrição do arquivo próprio, e caminho do vídeo absoluto ou relativo à ficha. Os cinco arquivos devem ser distintos. |
| `entradaFonteMs`, `saidaFonteMs` | Inteiros em ordem crescente. Use os tempos verificados no arquivo de origem. A duração do vídeo é derivada desses cortes. |
| `audio` | `original_sem_fala` quando o clipe tiver faixa original autorizada e o trecho estiver conferido. Use `mutar` quando a fonte estiver sem faixa utilizável no formato pedido. |
| `ganhoAudioDb` | Ganho opcional de −12 a +12 dB no áudio original. O padrão é 0 dB. Meça o pico depois do render. |
| `estadoDeUso` | `liberado` após checagem. Use `pendente` na ficha de candidatos. |
| `proveniencia` | Objeto com `tipo` (`proprio`, `autorizacao`, `licenca_comercial` ou `cc_by`), `autor`, `comprovante` e `edicao`, `compilacao`, `youtubeMonetizado` iguais a `true`. |
| `enquadramentoVertical` | Número opcional de 0 a 1 para escolher a área no recorte central. O padrão é 0,5. Use 0 para cima e 1 para baixo. |
| `enquadramentoHorizontal` | Número opcional de 0 a 1. Use 0 para esquerda, 0,5 para centro e 1 para direita. |
| `rotuloOpcional`, `downloadDireto` | Texto curto ou link HTTPS do arquivo de mídia, quando necessário. |
| `proveniencia.credito` | Texto de crédito conforme a licença. Para CC BY, inclua título da obra, autor, fonte e licença. |
| `proveniencia.audio`, `proveniencia.audioRevisadoSemFala` | As duas devem ser `true` ao preservar o áudio da fonte. |

Para filmagem própria, `comprovante` pode descrever o registro da captação ou a confirmação do titular. Para origem de terceiros, salve a autorização ou licença em um arquivo local, ou use o link HTTPS que a documenta. Verifique a evidência antes de preencher os campos. O script valida a presença e consistência dessa declaração.

Exemplo de um dos cinco itens para filmagem própria:

```json
{
  "posicao": 5,
  "fonte": "Filmagem própria durante a montagem do evento",
  "arquivo": "clipes/05.mp4",
  "entradaFonteMs": 600,
  "saidaFonteMs": 3700,
  "audio": "mutar",
  "estadoDeUso": "liberado",
  "proveniencia": {
    "tipo": "proprio",
    "autor": "TopFiveology",
    "comprovante": "Captação e uso confirmados pelo titular",
    "edicao": true,
    "compilacao": true,
    "youtubeMonetizado": true
  }
}
```

Antes de entregar, veja o início, as quatro trocas e o fim, e confira o áudio em volume baixo. Se faltar uma fonte após buscar alternativas, entregue a ficha de candidatos com a pendência por posição. Retome o render dos arquivos já confirmados assim que a lacuna for resolvida. A publicação depende de autorização.
