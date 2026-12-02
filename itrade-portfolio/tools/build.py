"""Build index.html: the cut phone recording (full screen, not zoomed) + topic cards, field
highlights, captions, censor label and end card.

Times in SECTIONS are on the SOURCE timeline; they are mapped through work/cuts.json and the
measured piece durations (work/durs.json) onto the edited timeline.
usage: python3 tools/build.py
"""
import json, re, html

cuts = json.load(open("work/cuts.json"))
durs = json.load(open("work/durs.json"))
words = json.load(open("work/words_out.json"))      # [w, s, e] on the PLANNED output timeline

ps, pa = [], []
a = b = 0.0
for (s, e), d in zip(cuts, durs):
    ps.append(a); pa.append(b); a += e - s; b += d
VID = b

def src2out(t):
    for (s, e), o in zip(cuts, pa):
        if t < s: return o
        if t <= e: return o + (t - s)
    return VID

def plan2out(t):
    i = max(k for k in range(len(ps)) if ps[k] <= t) if t >= 0 else 0
    return pa[i] + (t - ps[i])

# ---- phone geometry: proxy is 718x1560 (source 1206x2622 scaled by K) placed at (X0, Y0)
K, X0, Y0 = 718 / 1206, 181, 190
def box(x0, y0, x1, y1):
    return dict(l=round(X0 + x0 * K), t=round(Y0 + y0 * K), w=round((x1 - x0) * K), h=round((y1 - y0) * K))
C = {1: (18, 400), 2: (402, 800), 3: (800, 1192)}
R = {1: (345, 445), 2: (495, 595), 3: (645, 745), 4: (795, 895), 5: (945, 1045)}
def cell(c, r, r2=None):
    return box(C[c][0], R[r][0], C[c][1], R[r2 or r][1])
TABLE = box(8, 1500, 1198, 1622)
NAV = box(760, 2345, 925, 2525)
DROP = dict(l=488, t=565, w=104, h=64)   # collapsed drop-down arrow, measured on the output frame

# (src_start, src_end, highlight box or None, title, sub)
SECTIONS = [
    (10.9, 15.6, NAV, "Tekan <span>Portfolio</span>", "Menu bawah apps iTrade"),
    (15.9, 20.2, DROP, "Besarkan <span>drop down</span>", "Untuk nampak semua maklumat akaun"),
    (20.3, 41.2, cell(1, 1), "B/F <span>Cash Balance</span>", "Baki tunai dibawa dari semalam (mula 6 petang)"),
    (41.3, 57.5, cell(1, 2), "Realised <span>P/L</span>", "Untung/rugi yang dah nyata, posisi dah ditutup"),
    (57.6, 72.3, cell(3, 2), "Unrealised <span>P/L</span>", "Untung/rugi terapung, posisi masih terbuka"),
    (72.4, 96.9, cell(2, 2), "Current <span>Balance</span>", "B/F Cash Balance + Realised P/L"),
    (97.0, 134.5, cell(1, 3, 4), "Equity &amp; <span>Net Liquidation</span>", "Sama dengan Current Balance bila tiada posisi"),
    (134.6, 158.3, cell(2, 5), "Excess / <span>Shortfall</span>", "Lebihan atau kekurangan berbanding margin"),
    (158.4, 184.6, TABLE, "Nett <span>Position</span>", "“–” tiada posisi · +1 long · −1 short"),
    (192.2, 207.0, TABLE, "Contoh: <span>short 1 lot</span>", "Nett Pos. −1 bermaksud kita tengah short"),
    (207.1, 218.7, cell(1, 1), "B/F Cash <span>RM5,010</span>", "Baki tunai dibawa dari semalam"),
    (218.8, 228.0, cell(1, 2), "Realised <span>+RM650</span>", "Untung dari trade yang dah ditutup"),
    (228.1, 240.9, cell(2, 2), "Current <span>RM5,660</span>", "RM5,010 + RM650"),
    (241.0, 262.2, cell(3, 2), "Unrealised <span class=r>−RM475</span>", "Posisi short baru masih terapung"),
    (262.3, 276.7, cell(1, 3), "Equity <span>RM5,185</span>", "Current Balance − rugi terapung"),
    (276.8, 288.3, cell(1, 5), "Maintenance <span>RM8,000</span>", "Margin penuh untuk 1 lot FCPO"),
    (288.4, 309.5, cell(2, 5), "Shortfall <span class=r>−RM2,814</span>", "Equity lebih rendah daripada maintenance margin"),
    (309.6, 327.5, cell(1, 5), "Intraday <span>masih boleh</span>", "Half margin RM4,000 cukup · overnight perlu RM8,000"),
]
CENSOR_FROM = src2out(13.75)

FIX = [(r"\bFCBO\b", "FCPO"), (r"\bRealize\b", "realised"), (r"\bunrealize\b", "unrealised"), (r"\baccess\b", "excess"),
       (r"\bBF\b", "B/F"), (r"\bIPO\b", "iTrade")]
def fix(t):
    for p, r in FIX: t = re.sub(p, r, t, flags=re.I)
    return re.sub(r"(\d) ([,.]\d)", r"\1\2", t)
lines, cur = [], []
for w, s, e in words:
    if cur:
        txt = " ".join(x[0] for x in cur + [[w]])
        if s - cur[-1][2] > 0.55 or len(txt) > 40 or len(cur) >= 7 or cur[-1][0].endswith((".", "?", "!", ",")):
            lines.append(cur); cur = []
    cur.append([w.strip(), s, e])
if cur: lines.append(cur)
caps = []
for i, ln in enumerate(lines):
    st, en = plan2out(ln[0][1]), plan2out(ln[-1][2]) + 0.25
    if i + 1 < len(lines): en = min(en, plan2out(lines[i + 1][0][1]) - 0.02)
    en = max(en, st + 0.5)
    txt = fix(" ".join(x[0] for x in ln)).strip().rstrip(",")
    caps.append([round(st, 2), round(en, 2), html.escape(txt)])

secs = []
for k, (s0, s1, bx, title, sub) in enumerate(SECTIONS):
    t0, t1 = src2out(s0), src2out(s1)
    secs.append(dict(t0=round(t0, 2), t1=round(t1, 2), box=bx, title=title, sub=sub))

END = 5.0
TOTAL = round(VID + END, 2)
tpl = open("tools/template.html").read()
out = (tpl.replace("{{TOTAL}}", str(TOTAL)).replace("{{VID}}", str(round(VID, 3)))
          .replace("{{SECS}}", json.dumps(secs, ensure_ascii=False)).replace("{{CAPS}}", json.dumps(caps, ensure_ascii=False))
          .replace("{{CENSOR}}", str(round(CENSOR_FROM, 2))))
# sound effects: a pop as each highlight lands, sting at the top, impact + ding on the end card
sfx = ['<audio id="sx-sting" src="assets/sfx/sting.wav" data-start="0" data-duration="2.6" data-volume="0.55"></audio>',
       '<audio id="sx-wh0" src="assets/sfx/whoosh.wav" data-start="0.25" data-duration="0.55" data-volume="0.4"></audio>']
for k, s in enumerate(secs):
    sfx.append(f'<audio id="sx-p{k}" src="assets/sfx/pop.wav" data-start="{s["t0"] + 0.1:.2f}" data-duration="0.16" data-volume="0.35"></audio>')
    sfx.append(f'<audio id="sx-s{k}" src="assets/sfx/swipe.wav" data-start="{s["t0"]:.2f}" data-duration="0.28" data-volume="0.25"></audio>')
sfx += [f'<audio id="sx-wh1" src="assets/sfx/whoosh.wav" data-start="{VID - 0.2:.2f}" data-duration="0.55" data-volume="0.45"></audio>',
        f'<audio id="sx-imp" src="assets/sfx/impact.wav" data-start="{VID + 0.2:.2f}" data-duration="1.2" data-volume="0.45"></audio>',
        f'<audio id="sx-ding" src="assets/sfx/ding.wav" data-start="{VID + 0.6:.2f}" data-duration="1.6" data-volume="0.35"></audio>']
out = out.replace("{{SFX}}", "\n      ".join(sfx))
open("index.html", "w").write(out)
print("video", round(VID, 2), "total", TOTAL, "captions", len(caps), "sections", len(secs), "censor from", round(CENSOR_FROM, 2))
