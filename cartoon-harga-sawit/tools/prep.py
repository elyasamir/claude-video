"""From the dialogue audio: line ranges, mouth keyframes per character and caption chunks -> work/data.json
Video time = audio time + A (title animates before the first line)."""
import json, subprocess, numpy as np, re
A = 0.6
L = json.load(open("tools/lines.json")); W = json.load(open("work/words.json"))["dialog"]
keys = ["Kenapa","Pak","Pertama","Kedua","Ketiga","Kepempat","Dan","Jadi","Grup"]
idx = []; i = 0
for k in keys:
    while not W[i]["w"].strip(",.?").startswith(k): i += 1
    idx.append(i)
idx.append(len(W))
lines = []
for n, x in enumerate(L):
    ws = W[idx[n]:idx[n+1]]
    s, e = ws[0]["s"], ws[-1]["e"]
    if x["id"] == "l08": s = 37.87  # the laugh comes before the first transcribed word
    lines.append({"id": x["id"], "who": x["who"], "s": s, "e": e, "text": x["text"]})
# mouth: RMS envelope at 15 fps
a = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i","assets/vo/dialog.wav","-f","s16le","-ac","1","-ar","16000","-"]), np.int16).astype(np.float32)/32768
hop = 16000//15
env = np.array([np.sqrt(np.mean(a[j:j+hop]**2)) for j in range(0, len(a)-hop, hop)])
env = env / np.percentile(env, 95)
mouth = {"aiman": [], "pakmat": []}; last = {"aiman": None, "pakmat": None}
for f, v in enumerate(env):
    t = f/15
    who = next((l["who"] for l in lines if l["s"]-0.05 <= t <= l["e"]+0.1), None)
    for c in mouth:
        lv = 0 if c != who else (0 if v < 0.12 else 1 if v < 0.45 else 2)
        if lv != last[c]: mouth[c].append([round(t+A,3), lv]); last[c] = lv
# captions: script words in chunks, timed by character share inside each line
caps = []
for l in lines:
    words = l["text"].split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= 5 or len(" ".join(cur)) > 26 or re.search(r"[.?!,]$", w) and len(cur) >= 2:
            chunks.append(" ".join(cur)); cur = []
    if cur: chunks.append(" ".join(cur))
    tot = sum(len(c) for c in chunks); t = l["s"]
    for c in chunks:
        d = (l["e"]-l["s"]) * len(c)/tot
        caps.append({"s": round(t+A,2), "e": round(t+d+A,2), "who": l["who"], "t": c}); t += d
for k in range(len(caps)-1):  # hold each caption until the next one, unless the gap is long
    if caps[k+1]["s"] - caps[k]["e"] < 0.6: caps[k]["e"] = caps[k+1]["s"]
json.dump({"A": A, "lines": [{**l, "s": round(l["s"]+A,2), "e": round(l["e"]+A,2)} for l in lines],
           "mouth": mouth, "caps": caps, "dur": round(len(a)/16000+A,2)}, open("work/data.json","w"), ensure_ascii=False)
for l in lines: print(l["id"], round(l["s"]+A,2), round(l["e"]+A,2))
print(len(mouth["aiman"]), len(mouth["pakmat"]), len(caps))
