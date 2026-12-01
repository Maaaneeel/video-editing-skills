"""Generate timestamped transcripts for local media with mlx-whisper on Apple Silicon."""

import argparse
import json
import sys
from pathlib import Path

import mlx_whisper


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path, help="Directory containing full audiovisual files")
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", required=True, help="Local model directory or MLX model identifier")
    args = parser.parse_args()

    failures = []
    for source in sorted(args.media.iterdir()):
        if source.suffix.lower() not in {".mp4", ".mkv", ".webm", ".mov"}:
            continue
        output = args.output / source.stem / "whisper.json"
        if output.exists():
            continue
        output.parent.mkdir(parents=True, exist_ok=True)
        try:
            result = mlx_whisper.transcribe(
                str(source), path_or_hf_repo=args.model, word_timestamps=True,
                condition_on_previous_text=False, verbose=None,
            )
            for segment in result["segments"]:
                segment.pop("tokens", None)
                segment["revisar"] = (segment["no_speech_prob"] >= 0.5
                                      or segment["avg_logprob"] <= -1.0
                                      or segment["compression_ratio"] >= 2.4)
            result.update({"id": source.stem, "modelo": "mlx-whisper:" + Path(args.model).name,
                           "estado": "transcricao_automatica_pendente_de_revisao"})
            temporary = output.with_suffix(".tmp")
            temporary.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            temporary.replace(output)
            print(f"{source.stem}: {result['language']} / {len(result['segments'])} segmentos", flush=True)
        except Exception as error:
            print(f"{source.stem}: {error}", file=sys.stderr)
            failures.append(source.stem)
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
