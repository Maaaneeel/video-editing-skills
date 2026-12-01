#!/usr/bin/env python3
"""Monta os cinco clipes locais de um manifesto aprovado em um MP4 vertical."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path

from preparar import carregar_manifesto

WIDTH, HEIGHT = 1080, 1920
BANDA = 336
ALTURA_DO_CLIPE = HEIGHT - 2 * BANDA
CORES_POSICOES = ("#fff03c", "#ff9e31", "#ff3a39", "#2de9f1", "#ffffff")
ALTURAS_POSICOES = (505, 649, 793, 937, 1081)
FPS = 30
AUDIO_RATE = 48000
SAMPLES_PER_FRAME = AUDIO_RATE // FPS
FONT_CANDIDATES = (
    "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    "/usr/share/fonts/liberation-sans/LiberationSans-Bold.ttf",
)


@dataclass(frozen=True)
class Trecho:
    arquivo: Path
    posicao: int
    inicio_ms: int
    fim_ms: int
    quadros: int
    audio: str
    rotulo: str
    enquadramento_vertical: float
    enquadramento_horizontal: float
    ganho_audio_db: float


def executar(comando):
    result = subprocess.run(comando, capture_output=True, text=True, check=False)
    if result.returncode:
        detail = result.stderr.strip() or f"código {result.returncode}"
        raise ValueError(f"{comando[0]} falhou: {detail}")
    return result.stdout


def sondar(arquivo):
    info = executar([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file,pipe", "-show_streams", "-show_format",
        "-of", "json", str(arquivo),
    ])
    return json.loads(info)


def duracao_video_ms(info, stream):
    for value in (stream.get("duration"), info["format"].get("duration")):
        try:
            seconds = Decimal(str(value))
        except InvalidOperation:
            continue
        if seconds.is_finite() and seconds > 0:
            return int(seconds * 1000)
    raise ValueError("Duração da faixa de vídeo indisponível.")


def preparar_trechos(clips):
    trechos = []
    total_ms = total_quadros = 0
    for clip in clips:
        posicao = clip["posicao"]
        arquivo = Path(clip["arquivo"])
        info = sondar(arquivo)
        streams = info.get("streams", [])
        video = next((stream for stream in streams if stream["codec_type"] == "video"), None)
        if video is None or video.get("disposition", {}).get("attached_pic"):
            raise ValueError(f"Posição {posicao}: o arquivo precisa de uma faixa de vídeo.")
        inicio, fim = clip["entradaFonteMs"], clip["saidaFonteMs"]
        duracao = duracao_video_ms(info, video)
        if fim > duracao:
            raise ValueError(f"Posição {posicao}: fim em {fim} ms excede a duração de {duracao} ms.")
        audio = clip["audio"]
        if audio == "original_sem_fala" and not any(s["codec_type"] == "audio" for s in streams):
            raise ValueError(f"Posição {posicao}: escolha 'mutar' para um arquivo sem faixa de áudio.")
        total_ms += fim - inicio
        limite = (total_ms * FPS + 500) // 1000
        quadros = limite - total_quadros
        if quadros < 1:
            raise ValueError(f"Posição {posicao}: o trecho precisa ocupar pelo menos um quadro.")
        total_quadros = limite
        trechos.append(Trecho(arquivo, posicao, inicio, fim, quadros, audio,
                              clip.get("rotuloOpcional") or "",
                              clip.get("enquadramentoVertical", .5),
                              clip.get("enquadramentoHorizontal", .5),
                              clip.get("ganhoAudioDb", 0)))
    return trechos


def escolher_fonte(opcao):
    if opcao is not None:
        return str(opcao)
    for fonte in FONT_CANDIDATES:
        if Path(fonte).is_file():
            return fonte
    return "DejaVuSans-Bold.ttf"


def ajustar_texto(texto, medida, largura, max_linhas):
    if "\n" in texto:
        linhas_explicitas = [linha.strip() for linha in texto.splitlines() if linha.strip()]
        if len(linhas_explicitas) <= max_linhas and all(medida(linha) <= largura for linha in linhas_explicitas):
            return linhas_explicitas
        return []
    linhas = []
    linha = ""
    for palavra in texto.split():
        teste = f"{linha} {palavra}".lstrip()
        if linha and medida(teste) > largura:
            linhas.append(linha)
            linha = palavra
        else:
            linha = teste
    if linha:
        linhas.append(linha)
    if len(linhas) <= max_linhas and all(medida(linha) <= largura for linha in linhas):
        return linhas
    return []


def fonte_e_linhas(ImageFont, fonte, texto, largura, tamanhos, max_linhas):
    for tamanho in tamanhos:
        face = ImageFont.truetype(fonte, tamanho)
        linhas = ajustar_texto(texto, face.getlength, largura, max_linhas)
        if linhas:
            return face, linhas
    raise ValueError(f"Texto longo demais para a tela: {texto!r}")


def desenhar_linha_do_titulo(desenho, linha, face, y, indice):
    palavras = linha.split()
    ligacoes = {"ranking", "top", "5", "with", "the", "of", "de", "do", "da", "dos", "das", "com"}
    acentos = ("#ff403a", "#ffffff", "#ffffff") if indice == 0 else ("#fff03c", "#ffffff", "#2de9f1")
    x = (WIDTH - face.getlength(linha)) / 2
    destaque = 0
    for palavra in palavras:
        cor = "#ffffff"
        if palavra.casefold() not in ligacoes:
            cor = acentos[min(destaque, len(acentos) - 1)]
            destaque += 1
        desenho.text((x, y), palavra, font=face, anchor="lm", fill=cor)
        x += face.getlength(palavra + " ")


def criar_sobreposicao(titulo, trechos, trecho, fonte, destino):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as exc:
        raise ValueError("Pillow é necessário para desenhar o ranking. Use o script gerar.py com uv.") from exc

    imagem = Image.new("RGBA", (WIDTH, HEIGHT))
    desenho = ImageDraw.Draw(imagem)
    titulo_fonte, linhas = fonte_e_linhas(ImageFont, fonte, titulo, 960, (76, 70, 64, 58, 52, 44, 38), 2)
    passo = titulo_fonte.size + 18
    for i, linha in enumerate(linhas):
        y = BANDA / 2 + passo * (i - (len(linhas) - 1) / 2)
        desenhar_linha_do_titulo(desenho, linha, titulo_fonte, y, i)

    numeral = ImageFont.truetype(fonte, 83)
    for item in trechos:
        posicao = item.posicao
        y = ALTURAS_POSICOES[posicao - 1]
        desenho.text((48, y), f"{posicao}.", font=numeral, anchor="lm", fill=CORES_POSICOES[posicao - 1],
                     stroke_width=9, stroke_fill="#080808")
        if posicao < trecho.posicao or not item.rotulo.strip():
            continue
        tamanhos = (45, 40, 35, 30, 26) if posicao == trecho.posicao else (37, 33, 29, 25)
        rotulo_fonte, (rotulo,) = fonte_e_linhas(ImageFont, fonte, item.rotulo, 720, tamanhos, 1)
        desenho.text((188, y), rotulo, font=rotulo_fonte, anchor="lm", fill="#ffffff",
                     stroke_width=4, stroke_fill="#141414")

    imagem.save(destino)


def segundos(ms):
    return f"{ms / 1000:.3f}"


def montar(titulo, trechos, fonte, pasta, destino):
    entrada = []
    filtros = []
    for i, trecho in enumerate(trechos):
        sobreposicao = pasta / f"rank-{trecho.posicao}.png"
        criar_sobreposicao(titulo, trechos, trecho, fonte, sobreposicao)
        media, camada = 2 * i, 2 * i + 1
        entrada.extend([
            "-ss", segundos(trecho.inicio_ms), "-threads", "2",
            "-protocol_whitelist", "file,pipe", "-i", str(trecho.arquivo),
            "-threads", "1", "-protocol_whitelist", "file,pipe", "-i", str(sobreposicao),
        ])
        filtros.append(
            f"[{media}:v:0]setpts=PTS-STARTPTS,fps={FPS}:start_time=0,"
            f"scale={WIDTH}:{ALTURA_DO_CLIPE}:force_original_aspect_ratio=increase:force_divisible_by=2:reset_sar=1,"
            f"crop={WIDTH}:{ALTURA_DO_CLIPE}:(iw-ow)*{trecho.enquadramento_horizontal:.4f}:"
            f"(ih-oh)*{trecho.enquadramento_vertical:.4f},"
            f"pad={WIDTH}:{HEIGHT}:0:{BANDA}:color=black,setsar=1,format=yuv420p,"
            f"trim=end_frame={trecho.quadros}[imagem{i}]"
        )
        filtros.append(f"[imagem{i}][{camada}:v:0]overlay=repeatlast=1:format=yuv420[v{i}]")
        amostras = trecho.quadros * SAMPLES_PER_FRAME
        if trecho.audio == "original_sem_fala":
            som = (f"[{media}:a:0]aresample={AUDIO_RATE}:first_pts=0,"
                   "aformat=channel_layouts=stereo")
            if trecho.ganho_audio_db:
                som += f",volume={trecho.ganho_audio_db:.3f}dB"
            som += ",apad"
        else:
            som = f"anullsrc=r={AUDIO_RATE}:cl=stereo"
        filtros.append(f"{som},atrim=end_sample={amostras},asetpts=PTS-STARTPTS[a{i}]")
    fluxos = "".join(f"[v{i}][a{i}]" for i in range(len(trechos)))
    filtros.append(f"{fluxos}concat=n={len(trechos)}:v=1:a=1[video][audio]")
    executar([
        "ffmpeg", "-v", "error", "-xerror", "-nostdin", "-filter_complex_threads", "2",
        *entrada, "-filter_complex", ";".join(filtros), "-map", "[video]", "-map", "[audio]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-threads:v", "4",
        "-pix_fmt", "yuv420p", "-fps_mode", "cfr", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "160k", "-ar", str(AUDIO_RATE), "-ac", "2",
        "-map_metadata", "-1", "-movflags", "+faststart", str(destino),
    ])


def validar_saida(arquivo, quadros):
    info = sondar(arquivo)
    streams = info.get("streams", [])
    video = next((s for s in streams if s["codec_type"] == "video"), {})
    audio = next((s for s in streams if s["codec_type"] == "audio"), {})
    if (video.get("codec_name"), video.get("width"), video.get("height"),
            video.get("avg_frame_rate"), video.get("nb_frames")) != (
            "h264", WIDTH, HEIGHT, f"{FPS}/1", str(quadros)):
        raise ValueError("O MP4 não corresponde ao formato ou à contagem de quadros esperada.")
    if (audio.get("codec_name"), audio.get("sample_rate"), audio.get("channels")) != (
            "aac", str(AUDIO_RATE), 2):
        raise ValueError("O MP4 não contém áudio AAC estéreo a 48 kHz.")


def renderizar(manifesto, destino, fonte):
    if destino.suffix.lower() != ".mp4":
        raise ValueError("Use a extensão .mp4 para a saída.")
    if os.path.lexists(destino):
        raise ValueError(f"A saída já existe: {destino}")
    for ferramenta in ("ffmpeg", "ffprobe"):
        if shutil.which(ferramenta) is None:
            raise ValueError(f"Instale {ferramenta} e adicione-o ao PATH.")
    conteudo = carregar_manifesto(manifesto)
    trechos = preparar_trechos(conteudo["clips"])
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".topfiveology-", dir=destino.parent) as temporaria:
        pasta = Path(temporaria)
        intermediario = pasta / "short.mp4"
        montar(conteudo["titulo"], trechos, escolher_fonte(fonte), pasta, intermediario)
        validar_saida(intermediario, sum(t.quadros for t in trechos))
        os.link(intermediario, destino)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifesto", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("--fonte", "--font", type=Path, help="Arquivo TTF/OTF para os textos na tela")
    args = parser.parse_args()
    try:
        renderizar(args.manifesto, args.saida, args.fonte)
    except (KeyError, OSError, ValueError) as exc:
        print(f"Render interrompido: {exc}", file=sys.stderr)
        return 1
    print(args.saida.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
