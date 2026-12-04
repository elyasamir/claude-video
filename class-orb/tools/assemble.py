"""Final assembly: intro + (edited class with brand frame, chapter cards, captions) + outro.

usage: python3 -I tools/assemble.py out.mp4
inputs (work/): cut.mp4, g_intro.mov, g_outro.mp4, g_chNN.mov, chapters.json, captions.ass; assets/brand_frame.png
"""
import json, subprocess, sys
out = sys.argv[1]
ch = json.load(open("work/chapters.json"))
LIM = ["-t", sys.argv[2]] if len(sys.argv) > 2 else []
inp = ["-i", "work/g_intro.mov", *LIM, "-i", "work/cut.mp4", "-loop", "1", "-i", "assets/brand_frame.png"]
for c in ch: inp += ["-i", f"work/g_ch{c['num']}.mov"]
inp += ["-i", "work/g_outro.mp4"]
N0 = 3                                  # first chapter input index
OUTI = N0 + len(ch)

f = []
f.append("[0:v]scale=1920:1080,fps=30,format=yuv420p,setsar=1[vi]")
f.append("[0:a]aresample=48000,aformat=channel_layouts=stereo[ai]")
f.append("[1:v]scale=1920:1080:flags=lanczos,fps=30,setsar=1[b0]")
f.append("[2:v]format=rgba[bf]")
f.append("[b0][bf]overlay=0:0:shortest=1[b1]")
last = "b1"
for k, c in enumerate(ch):
    i = N0 + k; t = c["t"]
    f.append(f"[{i}:v]crop=1920:200:0:0,format=rgba,setpts=PTS-STARTPTS+{t}/TB[c{k}]")  # card lives in the top 200px; cropping keeps queued frames small
    f.append(f"[{last}][c{k}]overlay=0:0:eof_action=pass[b{k+2}]")
    last = f"b{k+2}"
f.append(f"[{last}]subtitles=work/captions.ass:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[vb]")
# body audio: class voice + chapter sfx
mix = ["[1:a]aresample=48000,aformat=channel_layouts=stereo[a0]"]
labels = ["[a0]"]
for k, c in enumerate(ch):
    i = N0 + k; ms = int(c["t"] * 1000)
    mix.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[s{k}]")
    labels.append(f"[s{k}]")
f += mix
f.append("".join(labels) + f"amix=inputs={len(labels)}:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[ab]")
f.append(f"[{OUTI}:v]scale=1920:1080,fps=30,format=yuv420p,setsar=1[vo]")
f.append(f"[{OUTI}:a]aresample=48000,aformat=channel_layouts=stereo[ao]")
f.append("[vi][ai][vb][ab][vo][ao]concat=n=3:v=1:a=1[v][a]")
cmd = ["ffmpeg", "-v", "error", "-stats", "-y", *inp, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
       "-movflags", "+faststart", out]
print(" ".join(cmd[:6]), "...", flush=True)
subprocess.run(cmd, check=True)
print("ASSEMBLED", out, flush=True)
