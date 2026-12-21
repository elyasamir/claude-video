"""work/words_out.json -> work/captions.ass (portrait, ink text on the cream band under the frame)."""
import json, re
words = json.load(open("work/words_out.json"))
FIX = [(r"\bchat ?(gbt|gpt|gp|gtp)\b|\bchatgbt\b", "ChatGPT"), (r"\bmeta ?ai\b", "Meta AI"), (r"\bgoogle ?flow\b", "Google Flow"),
       (r"\bcap ?cut\b|\bkapkat\b|\bcapkat\b", "CapCut"), (r"\bprom\b|\bprompt\b", "prompt")]
def fix(t):
    for a, b in FIX: t = re.sub(a, b, t, flags=re.I)
    return t
lines, cur = [], []
for w, s, e in words:
    if cur:
        txt = " ".join(x[0] for x in cur + [[w]])
        if s - cur[-1][2] > 0.55 or len(txt) > 40 or len(cur) >= 8 or cur[-1][0].endswith((".", "?", "!")):
            lines.append(cur); cur = []
    cur.append([w, s, e])
if cur: lines.append(cur)
ts = lambda t: f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
out = []
for i, ln in enumerate(lines):
    st = ln[0][1]; en = ln[-1][2] + 0.25
    if i + 1 < len(lines): en = min(en, lines[i + 1][0][1] - 0.02)
    if en - st < 0.5: en = st + 0.5
    txt = re.sub(r"\s+([,.?!])", r"\1", fix(" ".join(x[0] for x in ln))).strip()
    out.append(f"Dialogue: 0,{ts(st)},{ts(en)},Cap,,0,0,0,,{txt}")
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter,46,&H00222B2B,&H00222B2B,&H00E8EFF4,&H00E8EFF4,-1,0,0,0,100,100,0,0,1,0,0,2,110,110,62,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open("work/captions.ass", "w").write(head + "\n".join(out) + "\n")
print(len(out), "captions")
