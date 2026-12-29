"""Split the one-take narration into script lines, time captions -> work/data.json (video time = audio + A)."""
import json, re, subprocess
A = 0.5
S = json.load(open("tools/script.json")); W = json.load(open("work/words.json"))["all"]
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
idx, i = [], 0
for n, x in enumerate(S):
    key = norm(x["say"])[:8]
    i = idx[-1] + 1 if idx else 0
    while not norm("".join(w["w"] for w in W[i:i+5])).startswith(key): i += 1
    idx.append(i)
idx.append(len(W))
lines, caps = [], []
for n, x in enumerate(S):
    ws = W[idx[n]:idx[n+1]]
    s, e = ws[0]["s"], ws[-1]["e"]
    words = [{"w": w["w"], "s": round(w["s"] + A, 2)} for w in ws]
    lines.append({"id": x["id"], "s": round(s + A, 2), "e": round(e + A, 2), "words": words})
    # whisper char timeline for this line
    tl, c = [], 0
    for w in ws:
        tl.append((c, w["s"])); c += len(w["w"]) + 1; tl.append((c - 1, w["e"]))
    T = c
    def at(f):
        p = f * T
        for (c0, t0), (c1, t1) in zip(tl, tl[1:]):
            if c0 <= p <= c1: return t0 + (t1 - t0) * ((p - c0) / (c1 - c0) if c1 > c0 else 0)
        return tl[-1][1]
    words_c = x["cap"].split(); chunks, cur = [], []
    for w in words_c:
        cur.append(w)
        if len(cur) >= 3 or len(" ".join(cur)) > 16 or re.search(r"[.?!,:]$", w): chunks.append(" ".join(cur)); cur = []
    if cur: chunks.append(" ".join(cur))
    tot = sum(len(k) + 1 for k in chunks); c0 = 0
    for k in chunks:
        cs, ce = at(c0 / tot), at((c0 + len(k)) / tot); c0 += len(k) + 1
        caps.append({"s": round(cs + A, 2), "e": round(ce + A, 2), "t": k})
for k in range(len(caps) - 1):
    if caps[k+1]["s"] - caps[k]["e"] < 0.8: caps[k]["e"] = caps[k+1]["s"]
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","assets/vo/all.wav"]))
json.dump({"A": A, "vodur": round(dur, 2), "lines": lines, "caps": caps}, open("work/data.json", "w"), ensure_ascii=False)
for l in lines: print(l["id"], l["s"], l["e"], l["words"][0]["w"], "...", l["words"][-1]["w"])
print(len(caps), "caps; vo", dur)
