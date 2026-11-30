"""Build work/captions.ass from work/words_out.json (words on the edited timeline).

Groups words into short single-line captions, fixes common whisper mishearings of
trading terms, and offsets everything by the intro length.
usage: python3 -I tools/captions.py <intro_seconds>
"""
import json, re, sys
OFF = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
words = json.load(open("work/words_out.json"))

FIX = [  # (regex, replacement) applied to each caption line, case-insensitive
    (r"\bcandle ?sti[ck]k?s?\b|\bkandestik\b|\bcandlestik\b", "candlestick"),
    (r"\bbar ?chat\b", "bar chart"), (r"\bline ?chat\b", "line chart"), (r"\bchat\b", "chart"),
    (r"\bmaket\b", "market"), (r"\bbayar\b", "buyer"),
    (r"\benggaw ?feng\b|\benggafing\b|\bengga ?fing\b", "engulfing"),
    (r"\btradi ?m?view\b|\bradio view\b|\b3D View\b|\btrading view\b", "TradingView"),
    (r"\bdah club cover\b|\bdark club cover\b", "dark cloud cover"),
    (r"\bsharami\b", "harami"), (r"\bbulish\b", "bullish"), (r"\bbi signal\b", "buy signal"),
    (r"\bsele signal\b|\bsaddle signal\b", "sell signal"), (r"\bfebruary gap\b", "fair value gap"),
    (r"\bslutcher\b", "structure"), (r"\bautobre\b", "Oktober"), (r"\bmunih hissa homa\b", "Munehisa Homma"),
    (r"\b(echo|week)\b", "wick"), (r"\bkala (hijau|merah|putih|hitam)\b", r"warna \1"),
    (r"\btantang ?-?tantang\b|\btuang-tang\b", "tuan-tuan"), (r"\bFBG\b", "FVG"), (r"\bsnr\b", "SNR"), (r"\bmarket s(lo|l)?ucher\b|\bmarket such a\b", "market structure"), (r"\bfibreli gap\b|\bvalue gap\b", "fair value gap"), (r"\bresistant\b", "resistance"), (r"\bichi boku\b", "Ichimoku"), (r"\bscpo\b", "FCPO"), (r"\bmakadown\b", "markdown"), (r"\bsidae\b", "sidai"), (r"\bi-tread\b", "iTrade"), (r"\bfcpu\b", "FCPO"), (r"\bfcpo\b", "FCPO"), (r"\bcasing\b", "piercing"),
    (r"\bover ?bo(ard|rt|ught|t)\b", "overbought"), (r"\bover ?sole?d?\b", "oversold"),
    (r"\bbul(l)?is\b|\bbullies\b", "bullish"), (r"\bberis\b|\bbaris\b|\bbarrage\b", "bearish"),
    (r"\bcili pro trader\b", "Siri Pro Trader"),
    (r"\bpergelakan\b", "pergerakan"), (r"\banker\b", "angka"), (r"\bwycoff\b", "Wyckoff"),
    (r"\buprous\b", "upthrust"), (r"\bpadautat\b", "UTAD"), (r"\bair (low|high)\b", r"higher \1"),
    (r"\bkat loss\b", "cut loss"), (r"\b(LSI|RIS)\b", "RSI"), (r"\b30 view\b", "TradingView"),
    (r"\bdividence\b", "divergence"), (r"\bterlan\b", "trend"), (r"\bup plan\b", "uptrend"),
    (r"\bdabletop\b", "double top"), (r"\btig\b", "tick"), (r"\bmanit\b", "minit"),
    (r"\bforce breakout\b", "false breakout"), (r"\bmovie average\b", "moving average"),
    (r"\btanda mambuan\b|\bterbambuan\b", "tuan-tuan puan-puan"), (r"\bmomentan\b", "momentum"),
    (r"\bkanekan\b", "kenaikan"), (r"\bquad\b", "kuat"), (r"\bshot\b", "short"), (r"\bhofeli\b", "hopefully"),
    (r"\btuiting\b", "trading"), (r"\bkendemang\b", "kena-mengena"), (r"\baverage to range\b", "Average True Range"),
    (r"\btipi\b", "TP"), (r"\bpengujung\b", "penghujung"), (r"\bberi (atas|dah|lagi)\b", r"break \1"),
    (r"\bconformation\b", "confirmation"), (r"\bkegal\b", "gagal"), (r"\bbergitu\b", "begitu"),
    (r"\bFBO\b", "FCPO"), (r"\blucu\b", "lukis"), (r"\bperbuah\b|\bpricet\b", "price"),
    (r"\bdekontinuation\b", "continuation"), (r"\btikirkan\b", "dikira"),
    (r"\bchainer\b|\bsina\b|\bcena\b", "channel"), (r"\b(card|cut|cat|kek|kak) ?(and )?hander\b|\bcard handle\b|\bchart handle\b", "cup & handle"),
    (r"\bhander\b|\bhenda\b", "handle"), (r"\bresistan\b|\bresistent\b", "resistance"), (r"\bsapot\b", "support"),
    (r"\bweak\b", "wick"), (r"\b(train|trail|trelin) ?line\b|\btrelin\b", "trendline"),
    (r"\b(falling|rising) wa(i)?st\b", r"\1 wedge"), (r"\biliak waist\b|\bwish\b", "wedge"),
    (r"\bnak kaman\b", "rakaman"), (r"\bpegarkan\b|\bpergakkan\b", "pergerakan"), (r"\bsahaam\b", "saham"),
    (r"\bpatterna\b", "pattern dia"), (r"\btifri\b", "timeframe"), (r"\bbajar\b", "belajar"), (r"\bkelah\b", "kelas"),
    (r"\btrade goal, forehand\b", "Gold, forex"), (r"\bpernah line\b", "trendline"), (r"\bmenyerung\b", "menyerong"),
    (r"\bbelaku\b", "berlaku"), (r"\bthrow fly\b", "throwback"), (r"\bmenit\b", "minit"), (r"\btopi\b", "topik"),
]
def fix(t):
    for a, b in FIX: t = re.sub(a, b, t, flags=re.I)
    return t

# group: break on long gaps, sentence ends, or length
lines, cur = [], []
for w, s, e in words:
    if cur:
        txt = " ".join(x[0] for x in cur + [[w]])
        gap = s - cur[-1][2]
        if gap > 0.55 or len(txt) > 46 or len(cur) >= 8 or cur[-1][0].endswith((".", "?", "!")):
            lines.append(cur); cur = []
    cur.append([w, s, e])
if cur: lines.append(cur)

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

out = []
for i, ln in enumerate(lines):
    st = ln[0][1]; en = ln[-1][2] + 0.25
    if i + 1 < len(lines): en = min(en, lines[i + 1][0][1] - 0.02)
    if en - st < 0.5: en = st + 0.5
    txt = fix(" ".join(x[0] for x in ln)).strip()
    txt = re.sub(r"\s+([,.?!])", r"\1", txt)
    prev_end = fix(" ".join(x[0] for x in lines[i - 1])).strip() if i else "."
    if txt and prev_end.endswith((".", "?", "!")): txt = txt[0].upper() + txt[1:]
    out.append(f"Dialogue: 0,{ts(st + OFF)},{ts(en + OFF)},Cap,,0,0,0,,{txt}")

head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter,46,&H00FFFFFF,&H00FFFFFF,&H00190B06,&H00190B06,-1,0,0,0,100,100,0,0,3,14,0,2,330,330,106,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open("work/captions.ass", "w").write(head + "\n".join(out) + "\n")
print(len(out), "captions")
