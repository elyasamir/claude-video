"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(6.8, "Apa itu ORB (opening range breakout)?"), (47.0, "Bila guna ORB: pagi, petang, malam"),
      (148.0, "Candle range: M5, M15 atau M30"), (230.0, "TP berasaskan ATR & win rate"),
      (281.0, "ORB untuk direction, entry di FVG"), (311.0, "Contoh trade Jumaat: +20 tick"),
      (417.0, "Kenapa ORB petang lebih baik"), (510.0, "Combine ORB dengan pullback & MA"),
      (615.0, "Win rate vs sasaran TP"), (708.0, "Weekly ORB: entry seminggu sekali"),
      (794.0, "ORB pagi ini: range besar"), (885.0, "ORB modified & keputusan minggu lepas"),
      (1083.0, "Live: tunggu range 10:45 pagi"), (1556.0, "Breakout & entry di FVG"),
      (1810.0, "Tiada FVG? Guna moving average"), (1873.0, "Tunggu candle close"),
      (1952.0, "ORB baru untuk sesi petang"), (2042.0, "Daily: sideways & sasaran RM5,000"),
      (2173.0, "Penutup")]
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
