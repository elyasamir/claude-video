"""Plan cuts from audio energy (keeps speech AND playback of generated clips), removing
silences, transcribed fillers and the first copy of immediate repeats.

usage: python3 -I tools/plan_energy.py transcript.json audio.wav out_dir '[[excl_start, excl_end], ...]'
writes out_dir/cuts.json and out_dir/words_out.json
"""
import json, sys, re, wave
import numpy as np
tr, wav, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
EXCL = json.loads(sys.argv[4]) if len(sys.argv) > 4 else []
segs = json.load(open(tr))
wf = wave.open(wav); a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768
db = 20 * np.log10(np.sqrt(np.convolve(a ** 2, np.ones(160) / 160, "same")[::160]) + 1e-6)   # 10 ms frames
FLOOR = max(np.percentile(db, 10) + 15, -48)
T = len(db) / 100

words = [[w["w"].strip(), float(w["s"]), float(w["e"])] for s in segs for w in s["words"] if w["w"].strip()]
norm = lambda w: re.sub(r"[^\w%.-]", "", w.lower())
FILL = {"aa", "aaa", "ah", "eh", "ehh", "em", "emm", "erm", "hmm", "mm", "um", "umm", "uh"}
drop = [[s, e] for t, s, e in words if norm(t) in FILL]
# immediate repeats: drop the first copy
i = 0; keepw = [True] * len(words)
while i < len(words):
    hit = False
    for n in (4, 3, 2, 1):
        if i + 2 * n > len(words): continue
        A = [norm(x[0]) for x in words[i:i + n]]; B = [norm(x[0]) for x in words[i + n:i + 2 * n]]
        if A == B and all(A) and words[i + n][1] - words[i + n - 1][2] < 1.5 and (n > 1 or len(A[0]) > 2):
            for k in range(i, i + n): keepw[k] = False; drop.append([words[k][1], words[k][2]])
            i += n; hit = True; break
    if not hit: i += 1
words = [w for w, k in zip(words, keepw) if k and norm(w[0]) not in FILL]
drop += EXCL
words = [w for w in words if not any(x0 <= w[1] < x1 for x0, x1 in EXCL)]

# voiced mask from energy, small holes closed
v = db > FLOOR
for x0, x1 in drop: v[int(x0 * 100):int(x1 * 100)] = False
ranges, i, n = [], 0, len(v)
while i < n:
    if v[i]:
        j = i
        while j < n and v[j]: j += 1
        ranges.append([i / 100, j / 100]); i = j
    else: i += 1
merged = []
for s, e in ranges:
    s, e = max(0, s - 0.08), min(T, e + 0.14)
    if merged and s - merged[-1][1] <= 0.35: merged[-1][1] = max(merged[-1][1], e)
    else: merged.append([s, e])
# re-apply hard removals after padding
final = []
for s, e in merged:
    parts = [[s, e]]
    for x0, x1 in drop:
        nxt = []
        for p0, p1 in parts:
            if x1 <= p0 or x0 >= p1: nxt.append([p0, p1]); continue
            if p0 < x0: nxt.append([p0, x0])
            if x1 < p1: nxt.append([x1, p1])
        parts = nxt
    final += [p for p in parts if p[1] - p[0] > 0.15]
ranges = [[round(s, 3), round(e, 3)] for s, e in final]
starts, acc = [], 0.0
for s, e in ranges: starts.append(acc); acc += e - s
def to_out(t):
    lo, hi = 0, len(ranges) - 1
    while lo < hi:
        m = (lo + hi + 1) // 2
        if ranges[m][0] <= t: lo = m
        else: hi = m - 1
    s, e = ranges[lo]
    return starts[lo] + min(max(t, s), e) - s
out = [[t, round(to_out(s), 3), round(to_out(e), 3)] for t, s, e in words]
json.dump(ranges, open(OUT + "/cuts.json", "w")); json.dump(out, open(OUT + "/words_out.json", "w"), ensure_ascii=False)
print(f"floor {FLOOR:.1f} dB  ranges {len(ranges)}  kept {acc/60:.1f} of {T/60:.1f} min")
