"""Portrait assembly: intro + (cut footage inset in a rounded frame on the cream layout,
section cards, captions, soft sfx) + outro.

usage: python3 -I tools/assemble.py out.mp4
inputs (work/): g_intro.mp4, cut.mp4, g_secNN.mov, sections.json, captions.ass, g_outro.mp4
        (assets/): bg.png, mask.png, sfx/pop.wav
"""
import json, subprocess, sys
D = subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","work/cut.mp4"]).decode().strip()
out = sys.argv[1]
secs = json.load(open("work/sections.json"))
inp = ["-i", "work/g_intro.mp4", "-i", "work/cut.mp4", "-loop", "1", "-framerate", "30", "-t", D, "-i", "assets/bg.png", "-loop", "1", "-framerate", "30", "-t", D, "-i", "assets/mask.png"]
N0 = 4
for s in secs: inp += ["-i", f"work/g_sec{s['num']}.mov"]
inp += ["-i", "assets/sfx/pop.wav", "-i", "work/g_outro.mp4"]
POP = N0 + len(secs); OUTI = POP + 1
f = []
f.append("[0:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[vi]")
f.append("[0:a]aresample=48000,aformat=channel_layouts=stereo[ai]")
f.append("[1:v]scale=900:1600:flags=lanczos,fps=30,format=rgba[cv]")
f.append("[3:v]format=gray,scale=900:1600[mk]")
f.append("[cv][mk]alphamerge[cr]")
f.append("[2:v]format=rgba[bg]")
f.append(f"[bg][cr]overlay=90:150:shortest=1,trim=duration={D}[b0]")
last = "b0"
for k, s in enumerate(secs):
    i = N0 + k
    f.append(f"[{i}:v]crop=1080:520:0:0,format=rgba,setpts=PTS-STARTPTS+{s['t']}/TB[c{k}]")  # card lives in the top 520px
    f.append(f"[{last}][c{k}]overlay=0:0:eof_action=pass[b{k+1}]")
    last = f"b{k+1}"
f.append(f"[{last}]subtitles=work/captions.ass:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[vb]")
labels = ["[a0]"]
f.append("[1:a]aresample=48000,aformat=channel_layouts=stereo[a0]")
if secs:
    f.append(f"[{POP}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.35,asplit={len(secs)}" + "".join(f"[p{k}]" for k in range(len(secs))) if len(secs) > 1 else f"[{POP}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.35[p0]")
    for k, s in enumerate(secs):
        ms = int((s["t"] + 0.2) * 1000)
        f.append(f"[p{k}]adelay={ms}|{ms}[s{k}]"); labels.append(f"[s{k}]")
f.append("".join(labels) + f"amix=inputs={len(labels)}:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[ab]")
f.append(f"[{OUTI}:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[vo]")
f.append(f"[{OUTI}:a]aresample=48000,aformat=channel_layouts=stereo[ao]")
f.append("[vi][ai][vb][ab][vo][ao]concat=n=3:v=1:a=1[v][a]")
cmd = ["ffmpeg", "-v", "error", "-stats", "-y", *inp, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
       "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("ASSEMBLED", out, flush=True)
