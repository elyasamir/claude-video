"""Section cards (source seconds) -> work/sections.json on the edited timeline (uses measured piece durations if given)."""
import json, sys, glob, subprocess
SEC = [(14.0, "1", "ChatGPT", "Bina <em>idea</em> &amp; jalan cerita"),
       (240.0, "2", "Meta AI", "Jana <em>gambar</em> watak"),
       (364.0, "3", "ChatGPT", "Prompt video ikut <em>template</em>"),
       (448.0, "4", "Google Flow", "Jana <em>video</em> pertama"),
       (605.0, "5", "CapCut", "Potong &amp; <em>sambung</em> scene"),
       (925.0, "6", "Google Flow", "Watak lain pula <em>bercakap</em>"),
       (1020.0, "7", "ChatGPT", "Betulkan scene yang <em>tak jadi</em>"),
       (1187.0, "8", "CapCut", "Gabung &amp; <em>hasil akhir</em>")]
cuts = json.load(open("work/cuts.json"))
durs = [e - s for s, e in cuts]
if len(sys.argv) > 1:
    ps = sorted(glob.glob(sys.argv[1] + "/p*.ts"))
    durs = [float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout) for p in ps]
starts, acc = [], 0.0
for d in durs: starts.append(acc); acc += d
def to_out(t):
    for (s, e), o in zip(cuts, starts):
        if t < s: return o
        if t <= e: return o + t - s
    return acc
out = [{"num": n, "tool": tool, "title": title, "t": round(to_out(t), 2)} for t, n, tool, title in SEC]
json.dump(out, open("work/sections.json", "w"), ensure_ascii=False, indent=1)
for s in out: print(s["num"], f'{int(s["t"]//60)}:{s["t"]%60:05.2f}', s["tool"])
print("total", round(acc, 2))
