"""Cut the source into the keep-ranges (cuts.json) and join them, 4 segments at a time.

usage: python3 -I tools/cut_video.py source.mp4 cuts.json work_dir out.mp4
Each range is re-encoded on its own (frame-accurate, 15 ms audio fades so joins don't click),
then all pieces are joined with the concat demuxer without another encode.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

src, cuts, work, out = sys.argv[1:5]
ranges = json.load(open(cuts))
os.makedirs(work, exist_ok=True)

def piece(i):
    s, e = ranges[i]; d = e - s
    p = os.path.join(work, f"p{i:05d}.ts")
    if os.path.exists(p) and os.path.getsize(p) > 0: return p
    af = f"afade=t=in:d=0.015,afade=t=out:st={max(0, d - 0.015):.3f}:d=0.015"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", src, "-t", f"{d:.3f}",
                    "-vf", "fps=30,format=yuv420p", "-af", af + ",aresample=48000",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-g", "60",
                    "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-f", "mpegts", p + ".tmp"], check=True)
    os.replace(p + ".tmp", p)
    return p

with ThreadPoolExecutor(4) as ex:
    paths = []
    for k, p in enumerate(ex.map(piece, range(len(ranges)))):
        paths.append(p)
        if k % 100 == 0: print(f"piece {k}/{len(ranges)}", flush=True)
lst = os.path.join(work, "list.txt")
with open(lst, "w") as f:
    for p in paths: f.write(f"file '{os.path.abspath(p)}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                "-movflags", "+faststart", out], check=True)
print("joined", out, flush=True)
