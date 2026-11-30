"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(251.3, "Topik malam ini"), (321.8, "Support & resistance klasik"),
      (720.7, "Dynamic S&R: moving average"), (905.0, "Volume profile & POC"),
      (1000.0, "Fibonacci retracement"), (1090.0, "Fair value gap (FVG)"),
      (1570.0, "Contoh trade: di mana nak entry?"), (2246.0, "Entry di zone, jangan kejar harga"),
      (2330.8, "Market structure"), (3124.9, "Market phase"),
      (3681.2, "Contoh entry & keputusan trade"), (3922.4, "Setup FVG reversal"),
      (4688.1, "Fibo untuk target TP"), (4899.2, "Pengumuman: rebate brokerage"),
      (5300.6, "Penutup")]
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
