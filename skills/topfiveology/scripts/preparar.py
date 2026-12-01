"""Valida o manifesto de aquisição e montagem do TopFiveology."""

import json
from pathlib import Path
from urllib.parse import urlsplit

FORMATO = {"canvas": [1080, 1920], "fps": 30, "fala": False, "locucao": False}
TIPOS_DE_ORIGEM = {"proprio", "autorizacao", "licenca_comercial", "cc_by"}
EXTENSOES_DE_VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi"}


def texto_real(value):
    return isinstance(value, str) and bool(value.strip()) and "\0" not in value


def url_https(value):
    if not texto_real(value):
        return False
    try:
        url = urlsplit(value)
        return url.scheme == "https" and bool(url.hostname) and url.username is None and url.password is None
    except ValueError:
        return False


def validar_clipe(clipe, posicao, pasta, permitir_download):
    if not isinstance(clipe, dict) or type(clipe.get("posicao")) is not int or clipe["posicao"] != posicao:
        raise ValueError("Informe as cinco posições na ordem #5 até #1.")
    if clipe.get("estadoDeUso") != "liberado":
        raise ValueError("Obtenha a liberação documentada ou substitua o candidato.")
    if not texto_real(clipe.get("fonte")):
        raise ValueError("Registre o link original ou a origem do arquivo.")

    origem = clipe.get("proveniencia")
    if not isinstance(origem, dict):
        raise ValueError("Registre a proveniência e as permissões.")
    tipo = origem.get("tipo")
    if not isinstance(tipo, str) or tipo not in TIPOS_DE_ORIGEM:
        raise ValueError("Informe um tipo válido em proveniencia.tipo.")
    for campo in ("autor", "comprovante"):
        if not texto_real(origem.get(campo)):
            raise ValueError(f"Preencha proveniencia.{campo}.")
    comprovante = origem["comprovante"]
    if tipo != "proprio" and not (url_https(comprovante) or (pasta / comprovante).expanduser().is_file()):
        raise ValueError("Inclua um link HTTPS ou arquivo local que documente a liberação.")
    for campo in ("edicao", "compilacao", "youtubeMonetizado"):
        if origem.get(campo) is not True:
            raise ValueError(f"Confirme a permissão em proveniencia.{campo}.")
    if tipo == "cc_by" and not texto_real(origem.get("credito")):
        raise ValueError("Inclua o crédito com título, autor, fonte e licença CC BY.")
    if "credito" in origem and not texto_real(origem["credito"]):
        raise ValueError("Informe o texto do crédito ou omita o campo.")

    inicio = clipe.get("entradaFonteMs")
    fim = clipe.get("saidaFonteMs")
    if type(inicio) is not int or type(fim) is not int or not 0 <= inicio < fim:
        raise ValueError("Preencha entradaFonteMs e saidaFonteMs com um intervalo crescente em milissegundos.")
    if clipe.get("audio") not in ("mutar", "original_sem_fala"):
        raise ValueError("Escolha mutar ou original_sem_fala em audio.")
    if clipe["audio"] == "original_sem_fala" and (
        origem.get("audio") is not True or origem.get("audioRevisadoSemFala") is not True
    ):
        raise ValueError("Para preservar o áudio, confirme a permissão e revise o recorte sem fala.")
    ganho = clipe.get("ganhoAudioDb", 0)
    if type(ganho) not in (int, float) or not -12 <= ganho <= 12:
        raise ValueError("Use ganhoAudioDb entre -12 e 12 dB.")
    if clipe["audio"] == "mutar" and ganho:
        raise ValueError("ganhoAudioDb só se aplica ao áudio original.")
    if "rotuloOpcional" in clipe and clipe["rotuloOpcional"] != "" and not texto_real(clipe["rotuloOpcional"]):
        raise ValueError("Informe um rótulo em texto ou deixe-o vazio.")

    for campo in ("enquadramentoVertical", "enquadramentoHorizontal"):
        foco = clipe.get(campo, .5)
        if type(foco) not in (int, float) or not 0 <= foco <= 1:
            raise ValueError(f"Use {campo} entre 0 e 1.")

    if not texto_real(clipe.get("arquivo")):
        raise ValueError("Informe o caminho do arquivo de vídeo.")
    arquivo = (pasta / Path(clipe["arquivo"]).expanduser()).resolve()
    if arquivo.suffix.lower() not in EXTENSOES_DE_VIDEO:
        raise ValueError("Use um arquivo de vídeo MP4, MOV, WebM, MKV, M4V ou AVI.")
    download = clipe.get("downloadDireto")
    if download is not None and not url_https(download):
        raise ValueError("downloadDireto precisa apontar para uma URL HTTPS de mídia liberada.")
    if not arquivo.is_file() and not (permitir_download and download and not arquivo.exists()):
        raise ValueError(f"Arquivo de vídeo ausente: {arquivo}")
    return {**clipe, "arquivo": arquivo}


def carregar_manifesto(path, *, permitir_download=False):
    """Valida campos e permissões declaradas. Retorna caminhos absolutos dos clipes."""
    path = Path(path).resolve()
    try:
        dados = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ValueError(f"Não foi possível ler o manifesto: {error}") from error
    if not isinstance(dados, dict) or not texto_real(dados.get("titulo")):
        raise ValueError("Informe um título no manifesto.")
    formato = dados.get("formato")
    if (
        not isinstance(formato, dict) or formato.get("canvas") != FORMATO["canvas"]
        or formato.get("fps") != 30 or formato.get("fala") is not False
        or formato.get("locucao") is not False
    ):
        raise ValueError("Use formato vertical 1080×1920 a 30 fps, com fala e locução desativadas.")
    clipes = dados.get("clips")
    if not isinstance(clipes, list) or len(clipes) != 5:
        raise ValueError("O manifesto precisa conter exatamente cinco clipes.")

    validados = []
    pendencias = []
    for posicao, clipe in zip(range(5, 0, -1), clipes):
        try:
            validados.append(validar_clipe(clipe, posicao, path.parent, permitir_download))
        except (ValueError, OSError) as error:
            pendencias.append(f"#{posicao}: {error}")
    if pendencias:
        raise ValueError("\n".join(pendencias))
    if len({clipe["arquivo"] for clipe in validados}) != 5:
        raise ValueError("Use cinco arquivos de origem distintos.")
    return {**dados, "clips": validados}
