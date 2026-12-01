# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "Pillow"]
# ///
"""Measure one local Short with FFmpeg/FFprobe and create review evidence."""

import argparse
import csv
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

WIDTH = 72
HEIGHT = 128
SAMPLE_RATE = 16000
WINDOW = 320


def run(*args):
    return subprocess.run(args, check=True, capture_output=True).stdout


def ffmpeg(source, *args):
    return run("ffmpeg", "-v", "error", "-threads", "2", "-filter_threads", "1",
               "-i", str(source), *args)


def csv_file(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(columns)
        writer.writerows(rows)


def maxima(strength, times, threshold, min_gap):
    selected = []
    for index in np.argsort(strength)[::-1]:
        if strength[index] < threshold:
            break
        time = times[index]
        if all(abs(time - times[other]) >= min_gap for other in selected):
            selected.append(int(index))
    return sorted(selected)


def measure_frames(source, output, times):
    raw = ffmpeg(source, "-an", "-map", "0:v:0", "-vf", f"scale={WIDTH}:{HEIGHT}:flags=area",
                 "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-")
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, HEIGHT, WIDTH)
    if len(frames) != len(times):
        raise ValueError(f"FFprobe listed {len(times)} frames and FFmpeg decoded {len(frames)}")
    delta = np.abs(np.diff(frames.astype(np.int16), axis=0, prepend=frames[:1]))
    mean_delta = delta.mean(axis=(1, 2))
    changed = (delta >= 32).mean(axis=(1, 2)) * 100
    fields = (frames.mean(axis=(1, 2)), mean_delta, changed,
              delta[:, :36].mean(axis=(1, 2)), delta[:, 36:92, 10:62].mean(axis=(1, 2)),
              delta[:, 92:].mean(axis=(1, 2)))
    csv_file(output / "quadros.csv",
             ("quadro", "tempo_s", "luma_media", "delta_luma", "area_delta_32_pct",
              "delta_topo", "delta_centro", "delta_base"),
             ((i, f"{t:.6f}", *(f"{field[i]:.3f}" for field in fields))
              for i, t in enumerate(times)))
    strength = np.where(changed >= 18, mean_delta, 0)
    candidates = maxima(strength, times, 12, 0.22)
    return [{"quadro": i, "t": round(float(times[i]), 4),
             "delta_luma": round(float(mean_delta[i]), 2)} for i in candidates]


def dbfs(values):
    return 20 * np.log10(np.maximum(values, 0.00001))


def measure_audio(source, output, start):
    raw = ffmpeg(source, "-vn", "-map", "0:a:0", "-ac", "1", "-ar", str(SAMPLE_RATE),
                 "-c:a", "pcm_f32le", "-f", "f32le", "-")
    audio = np.frombuffer(raw, dtype="<f4")
    n = len(audio) // WINDOW
    if n < 2:
        return [], {}
    windows = audio[:n * WINDOW].reshape(-1, WINDOW)
    times = np.arange(n) * (WINDOW / SAMPLE_RATE) + start
    rms = dbfs(np.sqrt(np.mean(windows ** 2, axis=1)))
    peak = dbfs(np.abs(windows).max(axis=1))
    spectrum = np.abs(np.fft.rfft(windows * np.hanning(WINDOW)))
    flux = np.maximum(np.diff(np.log1p(spectrum), axis=0, prepend=np.log1p(spectrum[:1])), 0).mean(axis=1)
    hz = np.fft.rfftfreq(WINDOW, 1 / SAMPLE_RATE)
    low = (spectrum[:, hz <= 200] ** 2).sum(axis=1)
    total = (spectrum ** 2).sum(axis=1)
    low_share = low / np.maximum(total, 1e-8)
    csv_file(output / "audio-20ms.csv", ("tempo_s", "rms_dbfs", "pico_dbfs", "fluxo_espectral",
                                       "energia_ate_200hz_pct"),
             ((f"{t:.5f}", f"{r:.2f}", f"{p:.2f}", f"{f:.6f}", f"{l * 100:.2f}")
              for t, r, p, f, l in zip(times, rms, peak, flux, low_share)))
    strength = np.where(rms > -40, flux, 0)
    candidates = maxima(strength, times, max(0.025, np.quantile(strength, .97)), 0.16)
    events = [{"t": round(float(times[i]), 4), "rms_dbfs": round(float(rms[i]), 2),
               "fluxo": round(float(flux[i]), 5)} for i in candidates]
    return events, {"janelas": n, "inicio_s": start, "rms_mediano_dbfs": round(float(np.median(rms)), 2),
                    "pico_downmix_dbfs": round(float(peak.max()), 2),
                    "silencio_abaixo_de_-45dbfs_pct": round(float(np.mean(rms < -45) * 100), 2)}


def contact_sheet(source, output, times, cuts):
    targets = [0, .33, .67, 1, 1.33] + list(np.linspace(1.8, max(1.8, times[-1]), 15))
    uniform = np.searchsorted(times, targets).clip(0, len(times)-1)
    strongest = sorted(cuts, key=lambda cut: cut["delta_luma"], reverse=True)[:10]
    chosen = sorted(set(uniform) | {cut["quadro"] for cut in strongest})
    selection = "+".join(f"eq(n\\,{i})" for i in chosen)
    w, h = 144, 256
    raw = ffmpeg(source, "-an", "-map", "0:v:0",
                 "-vf", f"select={selection},scale={w}:{h}:force_original_aspect_ratio=decrease,"
                        f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:black,setsar=1",
                 "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-")
    if len(raw) != len(chosen) * w * h * 3:
        raise ValueError("Selected frames did not match the rendered contact sheet")
    columns = min(6, len(chosen))
    step = h + 19
    sheet = Image.new("RGB", (w * columns, step * ((len(chosen) + columns - 1) // columns)), "#131622")
    draw = ImageDraw.Draw(sheet)
    for j, index in enumerate(chosen):
        position = (j % columns * w, j // columns * step)
        offset = j * w * h * 3
        image = Image.frombytes("RGB", (w, h), raw[offset:offset + w * h * 3])
        sheet.paste(image, (position[0], position[1] + 19))
        draw.text((position[0] + 4, position[1] + 2), f"{times[index]:.2f}s  #{index}", fill="white")
    sheet.save(output / "contato.jpg", quality=84)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source, output = args.video.resolve(), args.output
    output.mkdir(parents=True, exist_ok=True)
    probe = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(source)))
    frame_info = json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0",
                                "-show_frames", "-show_entries", "frame=best_effort_timestamp_time",
                                "-of", "json", str(source)))["frames"]
    base = float(probe["format"].get("start_time") or "0")
    times = np.array([float(frame["best_effort_timestamp_time"]) - base for frame in frame_info])
    video = next(track for track in probe["streams"] if track["codec_type"] == "video")
    audio = next((track for track in probe["streams"] if track["codec_type"] == "audio"), None)
    cuts = measure_frames(source, output, times)
    events, audio_stats = measure_audio(source, output, float(audio.get("start_time", base)) - base) if audio else ([], {})
    contact_sheet(source, output, times, cuts)
    duration = float(probe["format"]["duration"])
    for event in events:
        event["a_ate_80ms_de_mudanca_visual"] = any(abs(event["t"] - cut["t"]) <= .08 for cut in cuts)
    report = {"id": source.stem, "duracao_s": duration, "largura": video["width"],
              "altura": video["height"], "avg_frame_rate": video["avg_frame_rate"],
              "quadros": len(times), "primeira_mudanca_visual_s": cuts[0]["t"] if cuts else None,
              "audio": audio_stats, "mudancas_visuais_candidatas": cuts, "transientes_candidatos": events}
    (output / "medicoes.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{source.stem}: {len(times)} frames / {len(cuts)} visual candidates / {len(events)} audio transients")


if __name__ == "__main__":
    main()
