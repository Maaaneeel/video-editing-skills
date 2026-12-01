"""Alinha quadros por PTS para revisão de uma saída de taxa constante."""
import argparse
import bisect
import csv
import json
import subprocess
from pathlib import Path
from statistics import mean

def frames(path):
    args = ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
            "-show_entries", "frame=best_effort_timestamp_time,duration_time", "-of", "json", path]
    info = json.loads(subprocess.check_output(args))["frames"]
    pts = [float(row["best_effort_timestamp_time"]) for row in info]
    start = pts[0]
    times = [t-start for t in pts]
    duration = times[-1]+float(info[-1].get("duration_time") or (times[-1]-times[-2]))
    return times, duration

def run(reference, render, output):
    ref, ref_end = frames(reference)
    out, out_end = frames(render)
    common = min(ref_end, out_end)
    count = bisect.bisect_left(ref, common)
    def nearest(t):
        j = bisect.bisect_left(out, t)
        return min(range(max(0,j-1),min(j+2,len(out))), key=lambda k:abs(out[k]-t))
    def decode(path, limit):
        return subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0",
            "-vf", "scale=48:80,format=gray", "-fps_mode", "passthrough",
            "-frames:v", str(limit), "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    a, b = decode(reference, count), decode(render, nearest(ref[count-1])+1)
    pixels = 48*80
    target = -1
    try:
        with Path(output).open("w", newline="") as stream:
            rows = csv.writer(stream)
            rows.writerow(["fonte","pts_fonte","saida","pts_saida","erro_luma_0_255"])
            for i,t in enumerate(ref):
                if t >= min(ref_end,out_end):
                    break
                j = nearest(t)
                left = a.stdout.read(pixels)
                while target < j:
                    right = b.stdout.read(pixels)
                    target += 1
                if len(left)!=pixels or len(right)!=pixels:
                    raise ValueError("Decodificação incompleta")
                rows.writerow([i,t,j,out[j],round(mean(abs(x-y) for x,y in zip(left,right)),3)])
    finally:
        for proc in (a,b):
            proc.terminate()
            proc.stdout.close()
            proc.wait()

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for field in ("referencia","render","csv"):
        cli.add_argument(field)
    args = cli.parse_args()
    run(args.referencia,args.render,args.csv)
