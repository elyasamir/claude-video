"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(117.0, "Topik: spread trading"), (201.0, "Apa itu spread?"),
      (337.0, "Kelebihan spread: margin rendah"), (426.0, "Pilih kontrak spread: S1 & S2"),
      (585.0, "Code spread di TradingView"), (650.0, "Baca harga spread: positif & negatif"),
      (911.0, "Spread di QST"), (1054.0, "Spread bergerak slow & steady"),
      (1273.0, "Demo: buy spread di QST"), (1568.0, "Fokus harga entry, bukan P&L"),
      (1821.0, "TP & stop loss untuk spread"), (1969.0, "Harga TradingView vs platform"),
      (2139.0, "Spread di iTrade"), (2217.0, "Margin penuh & overnight"),
      (2313.0, "Beza S1 dan S2"), (2601.0, "Broker fee & code kontrak"),
      (2981.0, "Strategi: multiple timeframe"), (3469.0, "Entry: sell di resistance, buy di support"),
      (3707.0, "Spread untuk newbie"), (3755.0, "Demo order di iTrade"),
      (3978.0, "Demo QST mobile: watchlist & chart"), (4468.0, "Order ticket: TP & stop loss"),
      (5356.0, "P&L overnight di QST"), (5505.0, "Penutup")]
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
