"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(226.0, "Topik: revision volume profile"), (258.0, "Volume profile perlukan TradingView berbayar"),
      (454.0, "Jenis volume profile: session VP HD"), (570.0, "Volume biasa vs volume profile"),
      (727.0, "VPOC, VAH & VAL"), (889.0, "Value area"),
      (984.0, "Buyer atau seller di POC? (footprint)"), (1278.0, "HVN & LVN"),
      (1465.0, "Cara guna: cari S&R di luar value area"), (1638.0, "Value area bergerak & failed auction"),
      (1916.0, "iFVG di luar value area"), (2001.0, "SBR & RBS dengan order block"),
      (2241.0, "Contoh: FVG & LVN sebagai support"), (2301.0, "Setting volume profile: value area 40%"),
      (2463.0, "Timeframe besar: periodic volume profile"), (2677.0, "TP & SL guna ATR"),
      (2829.0, "Volume profile terbaik masa sideways"), (2909.0, "Direction: divergence RSI & volume delta"),
      (3162.0, "Entry di sempadan value area"), (3300.0, "Penutup")]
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
