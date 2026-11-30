"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(159.5, "Topik: oscillator & divergence"), (276.7, "Apa itu RSI?"),
      (342.3, "Stochastic RSI & MACD"), (388.9, "Overbought, oversold & level 50"),
      (594.0, "RSI: market sideway vs trending"), (787.0, "Bias bullish / bearish dengan RSI"),
      (938.0, "Bullish divergence: 3 jenis reversal"), (1294.0, "Hidden divergence (continuation)"),
      (1470.0, "Latihan: cari divergence di chart"), (2089.0, "Bearish divergence"),
      (2316.0, "Bearish divergence di chart"), (2677.0, "Indicator RSI divergence"),
      (2852.0, "Contoh entry: 2 candle high"), (3353.0, "Target TP & cut loss guna ATR"),
      (3509.0, "Recap & penutup")]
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
