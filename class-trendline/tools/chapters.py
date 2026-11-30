"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(25.0, "Topik malam ini"), (53.6, "Trendline: sambung support & resistance"),
      (348.0, "Timeframe & confirm breakout"), (532.0, "Channel"),
      (774.0, "Chart pattern bermula dari trendline"), (841.0, "Cup & handle"),
      (991.0, "Ukur target cup & handle"), (1196.0, "Double bottom (W)"),
      (1381.0, "Double top (M)"), (1502.0, "Falling & rising wedge (diagonal)"),
      (1894.0, "Soal jawab: cup & handle besar"), (2042.0, "Maklum balas & kelas seterusnya"),
      (2249.0, "Diagonal vs triangle vs channel"), (2380.0, "Penutup")]
starts, acc = [], 0.0
for s, e in cuts: starts.append(acc); acc += e - s
def to_out(t):
    for (s, e), o in zip(cuts, starts):
        if t < s: return o
        if t <= e: return o + t - s
    return acc
out = [{"num": f"{i+1:02d}", "title": t, "t": round(to_out(s), 2)} for i, (s, t) in enumerate(CH)]
json.dump(out, open("work/chapters.json", "w"), ensure_ascii=False, indent=1)
for c in out: print(c["num"], f'{int(c["t"]//60)}:{c["t"]%60:05.2f}', c["title"])
print("total", round(acc, 2))
