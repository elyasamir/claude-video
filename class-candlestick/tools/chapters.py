"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(288.9, "Kenapa belajar candlestick?"), (422.8, "Warna & anatomi: OHLC, body, wick"),
      (1100.0, "Pola bullish: hammer, piercing, harami"), (1357.6, "Doji & pola di TradingView"),
      (1887.4, "Pola bearish: shooting star, engulfing"), (2279.4, "Dark cloud cover & piercing"),
      (2942.2, "3-bar reversal, support & FVG"), (3453.0, "Siapa dominan? Bull vs bear"),
      (3913.2, "Musim & penutup")]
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
