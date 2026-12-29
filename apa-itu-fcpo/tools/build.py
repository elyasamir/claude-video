"""Assemble index.html from tools/body.html + work/data.json."""
import json, os, re, math, subprocess
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(H)
D = json.load(open("work/data.json"))
if not os.path.exists("assets/vo/all_n.wav"):
    subprocess.run(["ffmpeg","-v","error","-y","-i","assets/vo/all.wav","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","48000","-ac","2","assets/vo/all_n.wav"], check=True)
L = {l["id"]: l for l in D["lines"]}
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
def anchor(lid, word, frac, nth=0):
    l = L[lid]
    if word:
        hits = [w["s"] for w in l["words"] if norm(w["w"]).startswith(norm(word))]
        if len(hits) > nth: return hits[nth]
    return round(l["s"] + frac * (l["e"] - l["s"]), 2)
ANCH = {"h_rm50": ("s01","lima",.15), "h_untung": ("s01","untung",.45), "h_rugi": ("s01","rugi",.85),
  "s02_fcpo": ("s02","fcpo",.6), "s03_tiles": ("s03","singkatan",.15), "s03_crude": ("s03","krud",.33), "s03_fut": ("s03","futures",.48),
  "s03_mean": ("s03","maksudnya",.58), "s04_rujukan": ("s04","rujukan",.65), "s05_setuju": ("s05","setuju",.4), "s05_barang": ("s05","barang",.75),
  "s06_risau": ("s06","risau",.3), "s06_tiga": ("s06","3",.45), "s06_kunci": ("s06","kunci",.75), "s07_ladang": ("s07",None,.3),
  "s07_naik": ("s07","naik",.85), "s07_turun": ("s07","turun",.95), "s08_25": ("s08","25",.35), "s08_tan": ("s08","ringgit",.8),
  "s09_r1": ("s09","seringgi",.15), "s09_r50": ("s09","50",.5), "s09_formula": ("s09","darat",.72), "s09_total": ("s09","1",.85),
  "s10_tak": ("s10","tak",.08), "s10_margin": ("s10","majin",.45), "s10_untung": ("s10","untung",.75), "s10_rugi": ("s10","rugi",.82),
  "s11_beli": ("s11","beli",.25), "s11_jual": ("s11","jual",.5), "s11_salah": ("s11","ingat",.8),
  "s12_pagi": ("s12","pagi",.4), "s12_petang": ("s12","petang",.55), "s12_malam": ("s12","malam",.7),
  "s13_1": ("s13","kontrak",.3), "s13_2": ("s13","25",.5), "s13_3": ("s13","majin",.7), "s13_4": ("s13","bergerak",.85),
  "s14_follow": ("s14","follow",.5), "s14_next": ("s14","kenapa",.72)}
T = {k: anchor(*v) for k, v in ANCH.items()}
endStart = round(L["s14"]["e"] + 0.6, 2); END = round(endStart + 3.6, 2)
HD = {"s02":(1,"INTRO","Macam mana boleh jadi?","Jawapannya: FCPO"), "s03":(2,"NAMA DIA","FCPO tu apa?","Crude Palm Oil Futures"),
  "s04":(2,"NAMA DIA","Di mana didagangkan?","Bursa Malaysia Derivatives"), "s05":(3,"FUTURES","Futures tu apa?","Setuju harga dulu, hantar kemudian"),
  "s06":(4,"PEKEBUN","Pak Mat risau harga jatuh","Dia kunci harga awal"), "s07":(5,"TRADER","Aiman pula trader","Cari peluang bila harga bergerak"),
  "s08":(6,"SAIZ KONTRAK","1 kontrak = 25 tan","Harga dalam RM setiap tan"), "s09":(7,"KIRA SENDIRI","Naik RM1 = RM25","Untuk setiap kontrak"),
  "s10":(8,"MARGIN","Tak bayar nilai penuh","Letak deposit, dipanggil margin"), "s11":(9,"DUA ARAH","Boleh beli, boleh jual","Tapi jangkaan boleh salah"),
  "s12":(10,"WAKTU","Bila pasaran buka?","Isnin hingga Jumaat, waktu Malaysia"), "s13":(11,"RINGKASAN","Jadi, FCPO ialah...","4 perkara nak ingat"),
  "s14":(12,"SEKARANG","Faham dulu, baru trade","Follow untuk siri seterusnya")}
headers = "\n".join(f'<div class="hd" id="hd-{k}"><div class="badge"><b>{n}</b><span>{b}</span></div><div class="card"><h2>{t}</h2><p>{p}</p></div></div>' for k,(n,b,t,p) in HD.items())
dots = [0] + [HD[k][0] for k in sorted(HD)]
rays = "".join(f'<path d="M540 1000 L{540+1800*math.cos(math.radians(a)):.0f} {1000+1800*math.sin(math.radians(a)):.0f} L{540+1800*math.cos(math.radians(a+9)):.0f} {1000+1800*math.sin(math.radians(a+9)):.0f}Z" />' for a in range(0,360,18))
dashes = "".join(f'<rect x="{x}" y="1560" width="70" height="12" rx="6" />' for x in range(20,1080,140))
pillars = "".join(f'<rect x="{x}" y="764" width="56" height="316" />' for x in (290,400,512,624,734))
drums = "".join(f'<g transform="translate({330+105*c},{700+95*r}) scale(0.95)"><g class="dr"><use href="#drum" /></g></g>' for r in range(5) for c in range(5))
CK = ["Kontrak minyak sawit","25 tan setiap kontrak","Guna margin","Bergerak dua arah"]
checks = "".join(f'<g transform="translate(200,{610+140*i})"><g id="ck{i+1}"><g class="tick"><circle r="38" fill="#1f8a5a" /><path d="M-17 0 L-5 13 L18 -13" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" /></g><text x="70" y="20" font-size="58" fill="#1d2622">{t}</text></g></g>' for i,t in enumerate(CK))
KW = r"(FCPO|sawit|RM[\d,]+|25|untung|rugi|margin|Bursa|Futures|kontrak\w*|beli|jual|naik|turun|salah|risiko\w*|trade\.?|Follow|Pak Mat|Aiman|dunia|pagi|petang|malam|tan|deposit)"
caps = "".join(f'<div id="c{k}">{re.sub(r"(?<![\w>])" + KW + r"(?![\w<])", r"<i>\1</i>", c["t"])}</div>' for k, c in enumerate(D["caps"]))
S = [0] + [L[i]["s"] - 0.25 for i in sorted(L)][1:]
sfx = [("sting", 0.0, 2.6, 0.45)] + [("whoosh", t - 0.12, 0.55, 0.3) for t in S[1:]]
for k in ["h_rm50","s02_fcpo","s08_25","s11_salah","s09_total"]: sfx.append(("impact", T[k], 1.0, 0.35))
for k in ["h_untung","h_rugi","s03_tiles","s03_mean","s04_rujukan","s05_setuju","s05_barang","s06_risau","s06_kunci","s07_ladang","s09_r1","s09_r50","s10_margin","s10_untung","s10_rugi","s11_beli","s11_jual","s12_pagi","s12_petang","s12_malam","s13_1","s13_2","s13_3","s13_4","s14_next"]:
    sfx.append(("pop", T[k], 0.16, 0.3))
sfx += [("click", T["s14_follow"] + 0.75, 0.2, 0.5), ("ding", T["s09_total"] + 0.1, 1.6, 0.35), ("impact", endStart + 0.1, 1.2, 0.4), ("ding", endStart + 0.3, 1.6, 0.35)]
sfx_html = "\n".join(f'      <audio id="sfx{k}" src="assets/sfx/{n}.wav" data-start="{t:.2f}" data-duration="{d}" data-volume="{v}"></audio>' for k,(n,t,d,v) in enumerate(sfx))
data = {"t": T, "lines": [{"id": l["id"], "s": l["s"], "e": l["e"]} for l in D["lines"]], "caps": [{"s": c["s"], "e": c["e"]} for c in D["caps"]], "dots": dots, "endStart": endStart}
s = open("tools/body.html").read()
for k, v in {"{{DUR}}": str(END), "{{CHARS}}": open("tools/chars.svg").read(), "{{RAYS}}": rays, "{{DASHES}}": dashes, "{{PILLARS}}": pillars, "{{DRUMS}}": drums,
             "{{CHECKS}}": checks, "{{HEADERS}}": headers, "{{DOTS}}": "<i></i>" * 12, "{{CAPS_HTML}}": caps, "{{A}}": str(D["A"]), "{{VODUR}}": str(D["vodur"]),
             "{{SFX}}": sfx_html, "{{DATA}}": json.dumps(data)}.items():
    s = s.replace(k, v)
assert "{{" not in s
open("index.html", "w").write(s); print("ok", END, len(D["caps"]))
