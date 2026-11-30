"""Build index.html from tools/template.html + tools/clips.txt; captions hand-timed to the cut audio."""
import json, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
END = 32.77
# [[word, t, cls]...], end   (k = keyword, r = negative, g = positive)
CAPS = [
 [[["Nak",0.0],["guna",0.38],["1",0.6,"k"],["minit",0.86,"k"],["pun",1.12],["boleh",1.26],["lah,",1.6],["tapi",1.8]], 2.45],
 [[["kadang-kadang",3.0],["boleh",3.98],["nampak",4.24]], 5.08],
 [[["chart",5.1],["dia",5.32],["kurang",5.6,"r"],["likuiditi",5.98,"r"],["lah",6.6]], 6.82],
 [[["nampak",6.84],["dash-dash",7.16,"r"],["kat",7.78],["sini",7.98],["kan",8.24]], 8.62],
 [[["nampak",8.64],["macam",9.2],["tak",9.46],["elok",9.6],["sikit,",9.94],["dash",10.84,"r"]], 11.26],
 [[["Jadi",11.28],["chart",11.78],["1",12.0,"k"],["minit",12.26,"k"],["dia",12.54],["tak",12.72],["ada",12.86],["lah",12.98]], 13.32],
 [[["Crude",13.34,"k"],["oil",13.48,"k"],["punya",13.72],["1",13.98],["minit",14.16]], 15.06],
 [[["chart",15.08],["dia",15.3],["masih",15.44],["lagi",15.7],["cantik",16.52,"g"],["lah",17.12]], 17.72],
 [[["Tengok",17.74],["keadaan",18.48],["kalau",19.0],["FCPO",19.2,"k"],["punya",19.68],["1",19.9],["minit",20.1]], 20.62],
 [[["So",20.64],["technical",20.96,"k"],["sama",21.26,"k"],["je",21.56],["kan,",22.08]], 22.6],
 [[["mana-mana",22.62],["asal",23.52],["ada",23.98],["harga,",24.18,"g"]], 25.2],
 [[["ada",25.22],["volume,",25.42,"g"],["ada",26.6],["likuiditi,",27.1,"g"]], 28.44],
 [[["ada",28.46],["orang",28.54],["buy-sell",28.76,"g"]], 29.34],
 [[["So",29.36],["kita",29.8],["boleh",30.42],["gunakan",30.62],["technical",31.82,"k"]], END],
]
caps = [[[[w[0], w[1], w[2] if len(w) > 2 else ""] for w in c[0]], c[1]] for c in CAPS]
tpl = open(os.path.join(H, "tools/template.html")).read()
out = (tpl.replace("{{CLIPS}}", open(os.path.join(H, "tools/clips.txt")).read().rstrip())
          .replace("{{CAPS}}", json.dumps(caps, ensure_ascii=False))
          .replace("{{END}}", str(END)).replace("{{TOTAL}}", str(round(END + 4.8, 2)))
          .replace("{{OUT}}", str(round(END - 0.1, 2))).replace("{{OUT2}}", str(round(END + 0.2, 2))))
open(os.path.join(H, "index.html"), "w").write(out)
print("ok")
