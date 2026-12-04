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
    (r"\bsawid\b|\bsarawit\b", "sawit"), (r"\bberish\b", "bearish"), (r"\bleging\b", "lagging"),
    (r"\bswabian oil\b|\bsoal ?bint? oil\b|\bsoal miol\b|\bsoal bin( or)?\b|\bsoya bint oil\b|\bsoil soybean oil\b", "soybean oil"),
    (r"\bclued oil\b", "crude oil"), (r"\buntuk wit\b", "untuk wheat"), (r"\bwit\b", "wheat"),
    (r"\b(lannina|lah nina|el nina|lani)\b", "La Nina"), (r"\bbaca( dot |\.)com\b", "barchart.com"),
    (r"\bdalian (comedy|community) exchange\b", "Dalian Commodity Exchange"), (r"\bpalm olen\b", "palm olein"),
    (r"\bparm oil\b|\bpump oil\b", "palm oil"), (r"\b(goletai|boletail|moletai)\b", "volatile"), (r"\bvolataliti\b", "volatility"),
    (r"\bdonatram\b", "Donald Trump"), (r"\btonton pembuahan\b|\btuan-tuan bumbuan\b", "tuan-tuan puan-puan"),
    (r"\bsparrow\b", "separuh"), (r"\bkitingz\b", "earnings"), (r"\bpengen tahuan\b", "pengetahuan"),
    (r"\bfavorit\b", "Februari"), (r"\bdua pulimu\b", "2025"), (r"\bjizember\b|\bjenis\b(?= (dan|itu))", "Disember"),
    (r"\b(old|new) clock\b", r"\1 crop"), (r"\bseri pro trader\b", "Siri Pro Trader"), (r"\bdiman\b", "demand"),
    (r"\bkemalau\b", "kemarau"), (r"\bmalau\b", "kemarau"), (r"\bbanji\b", "banjir"), (r"\bproduktion\b|\bprodukasi\b", "production"),
    (r"\bCPU\b", "CPO"), (r"\bZLT1\b", "ZL1!"), (r"\bbusa malaysia\b", "Bursa Malaysia"), (r"\bBkC\b", "Black Sea"),
    (r"\byusah\b", "Rusia"), (r"\bdikoti\b|\bdikuti\b", "diikuti"), (r"\bjunam\b", "junam"), (r"\bsoibini\b|\bsobiasaannya\b", "soybean"),
    (r"\bhalga\b|\bhaaga\b", "harga"), (r"\bbul kuat\b", "bull kuat"),
    (r"\bconflaks\b|\bcontrack\b|\bconsek\b", "kontrak"), (r"\bhamaajin\b|\bharmajin\b", "half margin"), (r"\bmajin(nya)?\b", r"margin\1"),
    (r"\bjualai\b|\bjular\b", "Julai"), (r"\bberrepik(-repik)?\b", r"pelik\1"), (r"\bi ?tweet\b", "iTrade"),
    (r"\bwashlist\b|\bwasilis\b", "watchlist"), (r"\bovi\b|\bov\b", "overnight"), (r"\bskarping\b", "scalping"), (r"\bstali\b", "sesuai"),
    (r"\bQSD\b|\bQXT\b|\bKST\b", "QST"), (r"\btrig review\b|\btrade view\b", "TradingView"),
    (r"\btuan-tuan (bambuan|bumbuan)\b|\bpembombuhan\b|\bnombomkan\b|\bterbombuan\b", "tuan-tuan puan-puan"),
    (r"\bharamini?\b", "harami"), (r"\bkandal\b", "candle"), (r"\bhekin ashi\b", "Heikin Ashi"),
    (r"\bstock as stick\b|\bstokestik\b", "stochastic"), (r"\bfaker training\b", "paper trading"),
    (r"\bgood deal (cancel|date)\b", r"good till \1"), (r"\bvally titi\b", "validity"), (r"\bmoda\b", "modal"),
    (r"\bafal\b", "hafal"), (r"\bclosin kondame\b", "closing candle"), (r"\bair risk\b", "high risk"),
    (r"\bproanalysis\b", "Pro Analysis"), (r"\brungak\b", "rongak"), (r"\bNPC([NQU]25)\b", r"MPC\1"), (r"\bselentak\b", "serentak"),
    (r"\banalysties\b", "analysis"), (r"\bbermafakkan\b", "bermanfaat"), (r"\bbiasi signal\b", "buy signal"),
    (r"\bennambar\b", "enable"), (r"\bresistant\b", "resistance"), (r"\bkliar\b", "clear"), (r"\bfCP Oah margin\b", "FCPO half margin"),
    (r"\bFCP Oah\b", "FCPO half"), (r"\bmulti(plier)? time frame\b", "multiple timeframe"),
    (r"\bB rabbit tomatoes\b|波|Woneم", ""), (r"\bBAH\b|\bva h\b", "VAH"), (r"\bva hbl\b|\bvah vl\b|\bvah val\b", "VAH & VAL"), (r"\bvl\b", "VAL"),
    (r"\bfail option\b", "failed auction"), (r"\bfood ?print\b", "footprint"), (r"\blow (vno|vn|volume note)\b", "low volume node"),
    (r"\bhigh volume note\b", "high volume node"), (r"\bIRVG\b|\biFVG\b", "iFVG"), (r"\bAVG\b", "FVG"), (r"\bevigy\b", "FVG"),
    (r"\bresource resiwala\b|\bresiwala\b", "risk reward"), (r"\b(\d) disepar (\d)\b", r"\1:\2"), (r"\basl\b", "SL"), (r"\bponsel\b", "sell"),
    (r"\bncpu\b|\bsepo\b", "FCPO"), (r"\bbukul\b|\bbukum\b", "pukul"), (r"\bbukum pipe\b", "pukul lima"), (r"\bterit\b", "trade"),
    (r"\bkanda\b|\bkandel\b|\bcandelan\b", "candle"), (r"\btuan-tuan-tuan\b", "tuan-tuan"), (r"\bhin\b", "hint"), (r"\bmelemar\b", "melemah"),
    (r"\brezen\b", "reason"), (r"\bkeawasan\b", "kawasan"), (r"\bkeliar\b", "clear"), (r"\blucisan\b", "lukisan"), (r"\blucis\b", "lukis"),
    (r"\bkala\b", "warna"), (r"\btuka\b", "tukar"), (r"\bpelot(kan)?\b", r"plot\1"), (r"\bberbaya\b", "berbayar"), (r"\bresistent\b", "resistance"),
    (r"\b(OLB|OAB|op|oral B|poh|WRB)\b", "ORB"), (r"\b(EVG|FVT)\b", "FVG"), (r"\bfairly gap\b", "fair value gap"), (r"\bdireksin\b", "direction"),
    (r"\btraining (range|plan)\b", r"trading \1"), (r"\bcandel\b|\bscandal\b", "candle"), (r"\btipe\b|\btiff fair\b", "TP"),
    (r"\bpuluh bag\b", "pullback"), (r"\b(lower|mid|upper) ban\b", r"\1 band"), (r"\bkundangkan\b", "gunakan"), (r"\bconfluen\b", "confluence"),
    (r"\bhigh reach\b", "high risk"), (r"\bistin\b", "Isnin"), (r"\bbetang\b", "petang"), (r"\bdibek test\b|\bbad test\b|\bbetas\b", "back test"),
    (r"\bsaksas rate\b", "success rate"), (r"\bseminilam\b", "sembilan"), (r"\bchapai\b", "capai"), (r"\bx to x\b", "X-to-X"),
    (r"\bwind rate\b", "win rate"), (r"\bteren\b", "trend"), (r"\bkedabak\b", "gedabak"), (r"\bselong\b", "long"), (r"\bjumah\b|\bjumat\b", "Jumaat"),
    (r"\bmenit\b", "minit"), (r"\blima belakang\b|\blima belah\b", "lima belas"), (r"\bresisted\b", "resistance"),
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
