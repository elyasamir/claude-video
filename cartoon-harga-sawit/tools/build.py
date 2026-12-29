"""Assemble index.html from tools/body.html + work/data.json (captions, mouth keys, sfx)."""
import json, os, re, subprocess
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(H)
D = json.load(open("work/data.json"))
if not os.path.exists("assets/vo/dialog_n.wav"):
    subprocess.run(["ffmpeg","-v","error","-y","-i","assets/vo/dialog.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","assets/vo/dialog_n.wav"], check=True)
vodur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","assets/vo/dialog_n.wav"]))
END = 48.0
KW = r"(sawit|cuaca|eksport|soya|ringgit|MPOB|stok|WhatsApp|berita\w*|Kemarau|murah)"
caps = "".join(f'<div id="c{k}" class="{"pm" if c["who"]=="pakmat" else "am"}">{re.sub(KW, r"<i>\1</i>", c["t"], flags=re.I)}</div>' for k, c in enumerate(D["caps"]))
S = [0, 2.9, 5.7, 11.0, 17.6, 22.8, 28.0, 35.7, 38.3, 43.2]
sfx = [("sting", 0, 2.6, 0.5)]
sfx += [("whoosh", t - 0.15, 0.55, 0.35) for t in S[1:]]
sfx += [("pop", t + 0.15, 0.16, 0.35) for t in S[2:8]]            # badges
sfx += [("pop", S[1] + 0.6 + i * 0.3, 0.16, 0.3) for i in range(4)]  # question marks
sfx += [("blip", S[7] + 0.1 + i * 0.35, 0.32, 0.35) for i in range(3)] + [("blip", S[7] + 1.6, 0.32, 0.35)]
sfx += [("impact", S[5] + 1.2, 1.2, 0.3), ("hit", S[3] + 2.8, 0.9, 0.25), ("swipe", S[4] + 3.2, 0.28, 0.35)]
sfx += [("impact", S[9] + 0.2, 1.2, 0.4), ("ding", S[9] + 0.4, 1.6, 0.4)]
sfx_html = "\n".join(f'      <audio id="sfx{k}" src="assets/sfx/{n}.wav" data-start="{t:.2f}" data-duration="{d}" data-volume="{v}"></audio>' for k, (n, t, d, v) in enumerate(sfx))
data = {"mouth": D["mouth"], "lines": D["lines"], "caps": [{"s": c["s"], "e": c["e"]} for c in D["caps"]], "end": END}
s = open("tools/body.html").read()
for k, v in {"{{DUR}}": str(END), "{{CAPS_HTML}}": caps, "{{A}}": str(D["A"]), "{{VODUR}}": f"{vodur:.2f}", "{{SFX}}": sfx_html, "{{DATA}}": json.dumps(data)}.items():
    s = s.replace(k, v)
open("index.html", "w").write(s); print("ok", vodur)
