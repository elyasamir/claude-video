"""Plan the edit of the long class recording from the whisper word timings + audio energy.

Keeps only spoken words (so silences and untranscribed "aaa/emm" fillers drop out), caps
words whisper stretched over long vowels, drops transcribed fillers and immediate repeats
("dia start, dia start" -> "dia start"), then merges into keep-ranges.

usage: python3 -I tools/plan_cuts.py transcript.json audio.wav start_s out_dir
writes out_dir/cuts.json (source ranges) and out_dir/words_out.json (words on the output timeline)
"""
import json, sys, re, wave
import numpy as np

tr, wav, START, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
segs = json.load(open(tr))
wf = wave.open(wav); a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768
db = 20 * np.log10(np.sqrt(np.convolve(a ** 2, np.ones(160) / 160, "same")[::160]) + 1e-6)   # 10 ms frames
FLOOR = np.percentile(db, 10) + 9

FILLERS = {"aa", "aaa", "aah", "ah", "eh", "ehh", "em", "emm", "erm", "er", "hmm", "mm", "um", "umm", "uh", "a"}
norm = lambda w: re.sub(r"[^\w%.-]", "", w.lower())

words = []
for s in segs:
    for w in s["words"]:
        t = w["w"].strip()
        if not t or w["s"] < START: continue
        words.append([t, float(w["s"]), float(w["e"])])

# 0) drop whole stretches: the pre-class wait / roll call, and anything after the sign-off
EXCL = json.loads(sys.argv[5]) if len(sys.argv) > 5 else []
words = [w for w in words if not any(x0 <= w[1] < x1 for x0, x1 in EXCL)]

# 1) drop fillers whisper did write down
words = [w for w in words if norm(w[0]) not in FILLERS]

# 2) cap stretched words: shrink each word's end to where its energy actually fades
def tighten(s, e, txt):
    cap = 0.35 + 0.09 * len(txt)
    if e - s <= cap: return s, e
    i0, i1 = int(s * 100), int(e * 100)
    seg = db[i0:i1]
    loud = np.where(seg > FLOOR)[0]
    if len(loud): e = min(e, s + (loud[-1] + 3) / 100)
    if e - s > cap * 1.6: e = s + cap * 1.6          # long sustained vowel ("aaaa") -> clip it
    # leading silence inside a word
    loud = np.where(db[int(s * 100):int(e * 100)] > FLOOR)[0]
    if len(loud) and loud[0] > 12: s = s + (loud[0] - 3) / 100
    return s, e
for w in words: w[1], w[2] = tighten(w[1], w[2], w[0])

# 3) immediate repeats: if n words (n=1..4) are said twice in a row, drop the first copy
def drop_repeats(ws):
    keep = [True] * len(ws); i = 0
    while i < len(ws):
        hit = False
        for n in (4, 3, 2, 1):
            if i + 2 * n > len(ws): continue
            A = [norm(x[0]) for x in ws[i:i + n]]; B = [norm(x[0]) for x in ws[i + n:i + 2 * n]]
            if A == B and all(A) and ws[i + n][1] - ws[i + n - 1][2] < 1.5 and (n > 1 or len(A[0]) > 2):
                for k in range(i, i + n): keep[k] = False
                i += n; hit = True; break
        if not hit: i += 1
    return [w for w, k in zip(ws, keep) if k]
before = len(words); words = drop_repeats(words); reps = before - len(words)

# 4) keep-ranges from words; short natural gaps are kept, long ones squeezed to ~0.25 s
PAD_IN, PAD_OUT, JOIN = 0.08, 0.14, 0.30
ranges = []
for t, s, e in words:
    s, e = max(0, s - PAD_IN), e + PAD_OUT
    if ranges and s - ranges[-1][1] <= JOIN: ranges[-1][1] = max(ranges[-1][1], e)
    else: ranges.append([s, e])
ranges = [[round(s, 3), round(e, 3)] for s, e in ranges if e - s > 0.12]

# 5) map words to the output timeline
out, off, ri = [], 0.0, 0
starts = []
acc = 0.0
for s, e in ranges: starts.append(acc); acc += e - s
def to_out(t):
    lo, hi = 0, len(ranges) - 1
    while lo < hi:
        m = (lo + hi + 1) // 2
        if ranges[m][0] <= t: lo = m
        else: hi = m - 1
    s, e = ranges[lo]
    return starts[lo] + min(max(t, s), e) - s
for t, s, e in words: out.append([t, round(to_out(s), 3), round(to_out(e), 3)])

json.dump(ranges, open(OUT + "/cuts.json", "w"))
json.dump(out, open(OUT + "/words_out.json", "w"), ensure_ascii=False)
src = ranges[-1][1] - ranges[0][0]
print(f"words {len(words)}  repeats dropped {reps}  ranges {len(ranges)}  kept {acc/60:.1f} min of {src/60:.1f} min")
