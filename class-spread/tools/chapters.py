"""Chapters (source seconds) -> output timeline; writes work/chapters.json."""
import json
cuts = json.load(open("work/cuts.json"))
CH = [(40.0, "Topik: fundamental analysis"), (139.0, "Kenapa fundamental? News bersifat lagging"),
      (223.0, "Production: sawit vs soybean oil dunia"), (483.0, "Gandum, sunflower oil & jagung"),
      (639.0, "Bekalan & permintaan minyak sayuran dunia"), (1033.0, "Rumusan industri sawit 2023 (MPOB)"),
      (1648.0, "Production & stockpile"), (1819.0, "Export = permintaan"),
      (2050.0, "Cuaca: banjir, El Nino & La Nina"), (2409.0, "Polisi biofuel: B40 & RFS"),
      (2826.0, "Acreage report"), (2922.0, "Trade policy: duti eksport & DMO Indonesia"),
      (3123.0, "Politik: perang Rusia-Ukraine"), (3312.0, "Seasonality"),
      (3614.0, "Spread: premium & discount"), (3795.0, "COT report"),
      (4067.0, "Soal jawab: Dalian & soybean oil"), (4547.0, "Penutup")]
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
