# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow"]
# ///
"""Adquire arquivos liberados quando necessário e renderiza um Short TopFiveology."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from preparar import carregar_manifesto


def adquirir_clipe(clipe):
    arquivo = clipe["arquivo"]
    if arquivo.is_file():
        return
    if not shutil.which("curl"):
        raise ValueError("Instale curl para baixar os arquivos com downloadDireto.")
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".topfiveology-", dir=arquivo.parent) as pasta:
        temporario = Path(pasta) / arquivo.name
        resposta = subprocess.run([
            "curl", "--disable", "--silent", "--show-error", "--fail", "--location",
            "--proto", "=https", "--proto-redir", "=https", "--max-redirs", "4",
            "--connect-timeout", "12", "--max-time", "180", "--max-filesize", "536870912",
            "--output", str(temporario), "--", clipe["downloadDireto"],
        ], capture_output=True, text=True)
        if resposta.returncode != 0 or not temporario.is_file() or temporario.stat().st_size == 0:
            raise ValueError(f"#{clipe['posicao']}: falha ao obter o arquivo liberado (curl {resposta.returncode}).")
        leitura = subprocess.run([
            "ffprobe", "-v", "error", "-protocol_whitelist", "file,pipe", "-select_streams", "v:0",
            "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(temporario),
        ], capture_output=True, text=True)
        if leitura.returncode != 0 or leitura.stdout.strip() != "video":
            raise ValueError(f"#{clipe['posicao']}: downloadDireto precisa entregar um arquivo de vídeo utilizável.")
        try:
            os.link(temporario, arquivo)
        except FileExistsError:
            if not arquivo.is_file():
                raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifesto", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("--font", type=Path, help="Arquivo de fonte para os elementos na tela")
    args = parser.parse_args()
    try:
        manifesto = carregar_manifesto(args.manifesto, permitir_download=True)
        if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
            raise ValueError("Instale FFmpeg e FFprobe antes de gerar o vídeo.")
        if args.saida.suffix.lower() != ".mp4":
            raise ValueError("Use um caminho de saída com extensão .mp4.")
        if args.saida.resolve() in {args.manifesto.resolve(), *(c["arquivo"] for c in manifesto["clips"])}:
            raise ValueError("Escolha um caminho de saída diferente dos arquivos de entrada.")
        if os.path.lexists(args.saida):
            raise ValueError(f"A saída já existe: {args.saida}. Escolha um novo caminho.")

        creditos = [clipe["proveniencia"]["credito"] for clipe in manifesto["clips"] if clipe["proveniencia"].get("credito")]
        arquivo_creditos = args.saida.with_suffix(".creditos.txt")
        if creditos and os.path.lexists(arquivo_creditos):
            raise ValueError(f"O arquivo de créditos já existe: {arquivo_creditos}. Escolha um novo caminho.")
        for clipe in manifesto["clips"]:
            adquirir_clipe(clipe)
        comando = [sys.executable, str(Path(__file__).with_name("renderizar.py")), str(args.manifesto), str(args.saida)]
        if args.font:
            comando += ["--font", str(args.font)]
        status = subprocess.run(comando).returncode
        if status != 0:
            return status
        if creditos:
            with arquivo_creditos.open("x", encoding="utf-8") as destino:
                destino.write("\n".join(dict.fromkeys(creditos)) + "\n")
            print(f"Créditos para publicar: {arquivo_creditos}")
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
