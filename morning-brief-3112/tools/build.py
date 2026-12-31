"""Morning Brief 31 Dis 2026, gaya surat khabar bercetak -> index.html
Satu helaian 2x3 petak (1080x1920 setiap satu); kamera bergerak dari petak ke petak."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
END=67
js=[]; J=js.append
def rise(sel,t,d=.45,st=.1): J(f'tl.from("{sel}",{{opacity:0,y:26,duration:{d},stagger:{st},ease:"power3.out"}},{t});')
def hl(sel,t,d=.5): J(f'tl.fromTo("{sel}",{{backgroundSize:"0% 100%"}},{{backgroundSize:"100% 100%",duration:{d},ease:"power1.inOut"}},{t});')
def draw(sel,t,d=.6,st=0): J(f'tl.fromTo("{sel}",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},stagger:{st},ease:"power2.inOut"}},{t});')
def cell(i,c,r,body): return f'<section class="cell" id="s{i}" style="left:{c*1080}px;top:{r*1920}px">{body}</section>'
def head(k,h): return f'<div class="kick">{k}</div><h2>{h}</h2><div class="dbl"></div>'
s1='''<div class="ear"><span>Khamis, 31 Disember 2026</span><span>Dagangan 30 Dis</span></div>
<div class="mast">Morning Brief</div><div class="ear b"><span>Edisi Pagi</span><span>Minyak Sawit &amp; Komoditi</span></div>
<h1>Sawit naik <u class="m" id="h1a">empat sesi</u> berturut-turut</h1>
<div class="lead"><div class="ph"><img src="assets/img/halftone.png" alt=""><i>Elyas Amir</i></div>
<div class="col"><p class="a1"><b class="drop">F</b>CPO ditutup kebanyakannya lebih tinggi pada hari Rabu.</p><div class="bx a1"><small>Mac'27 settle</small><strong>4,780</strong><em class="up">+7</em><svg viewBox="0 0 430 150" preserveAspectRatio="none"><path id="ci1" class="pen" pathLength="1" d="M40 92C20 30 120 2 226 4C350 8 418 40 408 84C396 134 270 148 170 140C80 134 14 104 46 52"/></svg></div><p class="a1">Dalian olein dan jangkaan pengeluaran rendah jadi sokongan.</p></div></div>'''
s2=head("Ulasan FCPO","Turun pagi, pulih petang")+'''<div class="big"><small>FCPO Mac'27 · settle</small><strong id="cnt">4,780</strong><em class="up">+7</em></div>
<svg class="rg" viewBox="0 0 952 300"><path class="ink" pathLength="1" id="rl" d="M20 150H932"/><g class="rp"><path class="tk" d="M20 118V182M932 118V182"/><text x="20" y="92">Low</text><text x="20" y="236" class="n">4,734</text><text x="932" y="92" text-anchor="end">High</text><text x="932" y="236" class="n" text-anchor="end">4,811</text></g>
<g class="rp"><circle cx="541" cy="150" r="13" fill="#1b1813"/><text x="530" y="92" text-anchor="end">Open 4,778</text></g><g class="rp"><circle cx="565" cy="150" r="20" fill="#c3271b"/><text x="580" y="236" class="n r" text-anchor="middle">4,780</text></g></svg>
<ul><li class="a2">Pagi: <u class="m" id="h2a">profit-taking</u> menekan harga.</li><li class="a2">Petang: harga pulih apabila <u class="m" id="h2b">minat beli baharu</u> masuk.</li><li class="a2">Kelemahan minyak sayuran lain mengehadkan kenaikan.</li></ul>
<div class="tri a2"><div><small>Volum Mac'27</small><b>32,415</b></div><div><small>Open interest</small><b>74,363</b></div></div>'''
def bar(n,a,b,p,i): 
    k=820/1388926
    return f'<div class="ex"><div class="exh"><b>{n}</b><em class="up">+{p}%</em></div><div class="br g" id="b{i}a" style="width:{a*k:.0f}px"><span>Nov {a:,}</span></div><div class="br" id="b{i}b" style="width:{b*k:.0f}px"><span>Dis {b:,}</span></div></div>'
s3=head("Fundamental · 1–25 Dis","Pengeluaran turun, eksport naik")+'''<div class="sp"><div><small>Pengeluaran (SPPOMA)</small><strong class="dn" id="spp">−23.61%</strong><p>berbanding 1–25 November</p></div>
<svg viewBox="0 0 300 300"><rect x="30" y="20" width="96" height="250" fill="#b9ae98"/><g id="fall"><rect x="170" y="20" width="96" height="250" fill="#c3271b"/></g><path class="tk" d="M10 270H290"/><text x="78" y="298" text-anchor="middle">Nov</text><text x="218" y="298" text-anchor="middle">Dis</text></svg></div>
<div class="sub">Eksport Malaysia (tan)</div>'''+bar("AmSpec",1205000,1342000,"11.38",1)+bar("ITS",1251509,1388926,"10.98",2)+'''<div class="note a3">Kedua-duanya menyokong jangkaan <u class="m" id="h3a">stok akhir Disember lebih rendah</u>.</div>'''
lv=[("R3",4929),("R2",4852),("R1",4816),("S1",4739),("S2",4698),("S3",4621)]
Y=lambda v:60+(4929-v)*860/308
g=""
for n,v in lv:
    c="#c3271b" if n[0]=="R" else "#1d6b3c"
    g+=f'<g class="lvg"><path d="M150 {Y(v):.0f}H690" stroke="{c}" stroke-width="5" stroke-dasharray="16 10"/><text x="20" y="{Y(v)+16:.0f}" class="l" fill="{c}">{n}</text><text x="718" y="{Y(v)+17:.0f}" class="v" fill="{c}">{v:,}</text></g>'
yc=Y(4780)
s4=head("Paras CGS · Mac'27","4,816 jadi resistance pertama")+f'''<svg class="lv" viewBox="0 0 952 1000"><rect x="150" y="{Y(4816):.0f}" width="540" height="{Y(4739)-Y(4816):.0f}" fill="#ffd42f" opacity=".4" id="zone"/>{g}
<g id="px"><path d="M150 {yc:.0f}H690" stroke="#1b1813" stroke-width="8"/><rect x="250" y="{yc-37:.0f}" width="330" height="74" fill="#1b1813"/><text x="415" y="{yc+17:.0f}" text-anchor="middle" class="pv">Settle 4,780</text></g>
<path id="ci4" class="pen" pathLength="1" d="M704 {Y(4816)+18:.0f}C690 {Y(4816)-42:.0f} 780 {Y(4816)-52:.0f} 830 {Y(4816)-48:.0f}C905 {Y(4816)-42:.0f} 925 {Y(4816)+2:.0f} 900 {Y(4816)+32:.0f}C868 {Y(4816)+56:.0f} 740 {Y(4816)+56:.0f} 700 {Y(4816)-4:.0f}"/></svg>
<div class="tri a4"><div><small>Ke resistance 4,816</small><b class="dn">36 mata</b></div><div><small>Ke support 4,739</small><b class="up">41 mata</b></div></div>'''
def row(a,b,c,d,u): return f'<div class="rw"><span><b>{a}</b><small>{b}</small></span><strong>{c}</strong><em class="{u}">{d}</em></div>'
s5=head("Pasaran berkaitan","Dalian naik, soyoil dan crude turun")+'<div class="tb">'+row("Dalian olein","Mei'27","9,407","+16","up")+row("Soyoil CBOT","Mac'27 · sen/lb","58.08","−0.95","dn")+row("Crude oil NYMEX","Feb'27 · USD/tong","76.36","−1.50","dn")+row("USD/MYR","3 bulan","4.1712","","")+row("Volum FCPO","semua kontrak · lot","90,819","","")+row("Open interest","semua kontrak · lot","351,863","−25","dn")+'</div>'
s6=head("Berita semalaman","Soya susut ke sekitar USD12.6")+'''<div class="two"><div class="c a6"><h3 class="dn">Menekan</h3><p>Serangan AS ke atas Cuba menimbulkan kebimbangan demand.</p><p>Sekatan eksport cip AI boleh menjejaskan <u class="m" id="h6a">pembelian China</u>.</p></div><div class="c a6"><h3 class="up">Menyokong</h3><p>China beli lebih <u class="m" id="h6b">700,000 tan</u> soya AS minggu ini.</p><p>Cuaca panas dan kering di Brazil.</p></div></div>
<div class="bz a6"><small>Unjuran soya Brazil 2026/27 · AgResource</small><div><s>179</s><svg viewBox="0 0 120 60"><path class="ar" d="M5 30H105M80 8L108 30L80 52"/></svg><strong>176.7</strong><span>juta tan</span></div></div>'''
S=[(s1,0,0),(s2,1,0),(s3,1,1),(s4,0,1),(s5,0,2),(s6,1,2)]
T=[2.0,8.8,18.3,28.6,38.2,46.2]          # masa kamera tiba
world="".join(cell(i+1,c,r,b) for i,(b,c,r) in enumerate(S))
# kamera
J('const cam=(t,d,cx,cy,s,e)=>tl.to("#w",{x:540-s*cx,y:960-s*cy,scale:s,duration:d,ease:e},t);')
J('gsap.set("#w",{x:540-.05*1080,y:960-.05*2880,scale:.05});gsap.set("#r",{rotation:-740});')
J('cam(0,1.05,1080,2880,.29,"power2.out");tl.to("#r",{rotation:-4,duration:1.05,ease:"power2.out"},0);')
J('cam(1.2,.8,540,960,1,"power3.inOut");tl.to("#r",{rotation:0,duration:.8,ease:"power3.inOut"},1.2);')
N=[*T[1:],56.6]
for i,(b,c,r) in enumerate(S):
    cx,cy=540+c*1080,960+r*1920; t=T[i]
    J(f'cam({t},{N[i]-.85-t:.2f},{cx},{cy-12},1.03,"none");')
    if i<5:
        c2,r2=S[i+1][1:]; nx,ny=540+c2*1080,960+r2*1920
        J(f'cam({N[i]-.85:.2f},.42,{(cx+nx)/2},{(cy+ny)/2},.8,"power2.in");cam({N[i]-.43:.2f},.43,{nx},{ny},1,"power2.out");tl.to("#r",{{rotation:{(-1)**i*1.6},duration:.42,ease:"power2.in"}},{N[i]-.85:.2f});tl.to("#r",{{rotation:0,duration:.43,ease:"power2.out"}},{N[i]-.43:.2f});')
J('cam(55.75,.9,1080,2880,.36,"power3.inOut");tl.to("#r",{rotation:-5,duration:.9,ease:"power3.inOut"},55.75);cam(56.65,5,1080,2880,.38,"none");')
J('tl.fromTo("#slip",{opacity:0,scale:1.7,rotation:9},{opacity:1,scale:1,rotation:2,duration:.32,ease:"power3.in"},56.75);'); 
J('tl.set("#shade",{opacity:0},0);tl.to("#shade",{opacity:1,duration:.4},56.5);')
# petak 1
hl("#h1a",2.5); rise(".a1",2.2,.45,.18); draw("#ci1",4.6,.7)
# petak 2
J('const n={v:4734};tl.to(n,{v:4780,duration:1.1,ease:"power2.out",onUpdate:()=>{document.getElementById("cnt").textContent=Math.round(n.v).toLocaleString("en-US")}},8.7);')
draw("#rl",9.6,.7); J('tl.from("#s2 .rp",{opacity:0,duration:.25,stagger:.28},10.1);'); rise(".a2",11.4,.45,.75); hl("#h2a",12.0); hl("#h2b",12.8)
# petak 3
J('tl.from("#spp",{opacity:0,scale:1.5,transformOrigin:"0 50%",duration:.3,ease:"power3.in"},18.4);tl.fromTo("#fall",{scaleY:1},{scaleY:.7639,svgOrigin:"218 270",duration:.9,ease:"power2.inOut"},18.9);')
for i,t in((1,20.6),(2,21.9)): J(f'tl.from("#b{i}a",{{scaleX:0,transformOrigin:"0 50%",duration:.5,ease:"power2.out"}},{t});tl.from("#b{i}b",{{scaleX:0,transformOrigin:"0 50%",duration:.7,ease:"power2.out"}},{t+.35});')
rise(".a3",23.6); hl("#h3a",24.3,.8)
# petak 4
J('tl.from(".lvg",{opacity:0,x:-40,duration:.35,stagger:.16,ease:"power2.out"},28.6);tl.from("#px",{opacity:0,duration:.25},30);tl.from("#zone",{scaleY:0,svgOrigin:"420 %d",duration:.5},30.4);'%yc); draw("#ci4",31.4,.7); rise(".a4",32.4)
# petak 5
rise(".rw",38.2,.4,.28)
# petak 6
rise(".a6",46.2,.45,.7); hl("#h6a",48); hl("#h6b",49)
J('tl.from("#s6 s",{textDecorationColor:"transparent",duration:.2},50.4);tl.from("#s6 .bz strong,#s6 .bz span,#s6 .bz svg",{opacity:0,x:-20,duration:.35,stagger:.12},49.9);')
# penutup
J('tl.fromTo("#end",{yPercent:101},{yPercent:0,duration:.6,ease:"power3.out"},61.6);tl.from("#pr",{y:260,duration:.7,ease:"power3.out"},61.85);tl.from(".ea",{opacity:0,y:30,duration:.4,stagger:.16},62.1);hlx=0;'.replace("hlx=0;","")); hl("#hz",62.9,.6)
J('tl.set("#r,#slip,#shade",{autoAlpha:0},62.25);')
J('tl.to("#pill,#av",{opacity:0,duration:.2},61.6);')
SF=[("print",0,1.2,.6),("slam",1.95,.6,.5),("marker",2.5,.5,.5),("marker",4.6,.7,.5)]+[("page",x-.85,.9,.6) for x in T[1:]]+[("tick",8.7,1.1,.4),("marker",12.0,.5,.45),("marker",12.8,.5,.45),("slam",18.4,.6,.5),("marker",24.3,.7,.45),("marker",31.4,.7,.5),("marker",48,.5,.45),("marker",49,.5,.45),("page",55.75,.9,.6),("slam",56.95,.6,.6),("page",61.5,.9,.6),("marker",62.9,.6,.45)]
aud="".join(f'<audio id="x{i}" src="assets/sfx/{n}.wav" data-start="{t:.2f}" data-duration="{d}" data-track-index="{10+i%4}" data-volume="{v}"></audio>' for i,(n,t,d,v) in enumerate(SF))
css='''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#3a1512}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(#6b2219,#2c0f0c);font-family:"Source Serif 4",Georgia,serif;color:#1b1813}
#r{position:absolute;inset:0;transform-origin:50% 50%}#w{position:absolute;left:0;top:0;width:2160px;height:5760px;transform-origin:0 0}
#paper{position:absolute;left:-60px;top:-60px;right:-60px;bottom:-60px;background:#f1e8d5 url(assets/img/paper.jpg);box-shadow:0 60px 160px rgba(0,0,0,.6)}
.cell{position:absolute;width:1080px;height:1920px;padding:262px 64px 0}.cell:after{content:"";position:absolute;left:32px;right:32px;bottom:24px;border-bottom:3px solid #1b1813;opacity:.5}
h1,h2,.mast{font-family:"Playfair Display",serif;font-weight:900;letter-spacing:-.018em}
.mast{font-size:134px;line-height:1.02;text-align:center;white-space:nowrap}.ear{display:flex;justify-content:space-between;font:700 34px "Libre Franklin",Arial;border-bottom:4px solid #1b1813;padding-bottom:12px}.ear.b{border-top:4px solid #1b1813;border-bottom:10px double #1b1813;padding:10px 0;margin-top:16px}
h1{font-size:106px;line-height:1;margin:26px 0 28px}h2{font-size:94px;line-height:1;margin-top:18px;text-wrap:balance}
.kick{display:inline-block;font:800 36px "Libre Franklin",Arial;background:#c3271b;color:#fff;padding:9px 20px}.dbl{border-top:8px solid #1b1813;border-bottom:3px solid #1b1813;height:17px;margin:32px 0 38px}
u.m{text-decoration:none;background:linear-gradient(transparent 12%,#ffd42f 12%,#ffd42f 92%,transparent 92%) no-repeat 0 0/100% 100%;padding:0 .08em;margin:0 -.08em}
.up{color:#1d6b3c}.dn{color:#c3271b}em{font-style:normal}small{display:block;font:700 34px "Libre Franklin",Arial;color:#4d463a}
.lead{display:flex;gap:36px}.ph{position:relative;width:500px;height:710px;border:4px solid #1b1813;background:#d9c9a4;overflow:hidden;flex:none}.ph img{position:absolute;width:622px;left:-66px;bottom:0}.ph i{position:absolute;left:0;bottom:0;background:#f7f0df;font-size:32px;padding:6px 16px;border-top:3px solid #1b1813;border-right:3px solid #1b1813}
.col{flex:1}.col p{font-size:45px;line-height:1.22}.drop{float:left;font:900 104px/.8 "Playfair Display";padding:8px 10px 0 0}.bx{position:relative;margin:30px 0;border-top:4px solid #1b1813;border-bottom:4px solid #1b1813;padding:14px 0;text-align:center}.bx svg{position:absolute;left:-6px;top:54px;width:412px;height:114px;overflow:visible}.bx strong{font:900 104px/1.1 "Playfair Display";display:block}.bx em{font:800 54px "Libre Franklin"}
.ov{position:absolute;left:0;top:0;width:1080px;height:1920px}.pen{fill:none;stroke:#c3271b;stroke-width:9;stroke-linecap:round;stroke-dasharray:1}.ink{fill:none;stroke:#1b1813;stroke-width:9;stroke-dasharray:1}.tk{stroke:#1b1813;stroke-width:6;fill:none}
.big{display:flex;align-items:baseline;gap:26px;flex-wrap:wrap}.big small{width:100%}.big strong{font:900 210px/.95 "Playfair Display";font-variant-numeric:lining-nums tabular-nums}.big em{font:800 92px "Libre Franklin"}
strong,b,h1,h2{font-variant-numeric:lining-nums!important}
.rg{width:952px;height:300px;margin:14px 0 20px}.rg text{font:700 34px "Libre Franklin",Arial;fill:#4d463a}.rg .n{font:800 46px "Libre Franklin",Arial;fill:#1b1813}.rg .r{fill:#c3271b}
ul{list-style:none}li{font-size:45px;line-height:1.2;padding:15px 0 15px 48px;position:relative;border-bottom:2px solid rgba(27,24,19,.35)}li:before{content:"";position:absolute;left:0;top:36px;width:22px;height:22px;background:#c3271b}
.tri{display:flex;margin-top:28px;border:4px solid #1b1813}.tri div{flex:1;padding:22px 26px}.tri div+div{border-left:4px solid #1b1813}.tri b{font:800 68px "Libre Franklin",Arial}
.sp{display:flex;justify-content:space-between;align-items:center}.sp strong{font:900 156px/1.05 "Playfair Display";white-space:nowrap}.sp p{font-size:40px}.sp svg{width:270px;height:270px;flex:none}.sp text{font:700 30px "Libre Franklin",Arial}
.sub{font:800 40px "Libre Franklin",Arial;border-top:4px solid #1b1813;padding-top:22px;margin:30px 0 8px}.exh{display:flex;justify-content:space-between;font:800 48px "Libre Franklin",Arial;margin:16px 0 8px}.br{height:66px;background:#1b1813;color:#fbf4e4;font:700 36px/66px "Libre Franklin",Arial;padding-left:20px;margin-bottom:6px;white-space:nowrap}.br.g{background:#b9ae98;color:#1b1813}
.note{font-size:48px;line-height:1.22;margin-top:32px;padding:26px 0;border-top:4px solid #1b1813}
.lv{width:952px;height:1000px;margin-top:-14px}.lv .l{font:800 48px "Libre Franklin",Arial}.lv .v{font:800 58px "Libre Franklin",Arial}.pv{font:800 48px "Libre Franklin",Arial;fill:#fbf4e4}#s4 .tri{margin-top:6px}
.rw{display:grid;grid-template-columns:1fr auto 190px;align-items:center;border-bottom:3px solid #1b1813;padding:24px 0}.rw b{font-size:52px;font-weight:800;line-height:1.1}.rw small{font-size:32px;margin-top:4px}.rw strong{font:800 66px "Libre Franklin",Arial}.rw em{font:800 50px "Libre Franklin",Arial;text-align:right}
.two{display:flex;gap:30px}.c{flex:1}.c+.c{border-left:3px solid #1b1813;padding-left:30px}h3{font:900 60px "Playfair Display";margin-bottom:14px}.c p{font-size:45px;line-height:1.24;margin-bottom:26px}
.bz{border:4px solid #1b1813;padding:28px 32px;margin-top:16px}.bz div{display:flex;align-items:center;gap:26px;margin-top:10px}.bz s{font:800 84px "Libre Franklin",Arial;color:#6b6353;text-decoration-color:#c3271b;text-decoration-thickness:8px}.bz svg{width:110px}.ar{fill:none;stroke:#1b1813;stroke-width:9}.bz strong{font:900 138px/1 "Playfair Display"}.bz span{font-size:46px}
#pill{position:absolute;left:60px;top:120px;background:#1b1813;color:#fbf4e4;font:700 36px "Libre Franklin",Arial;padding:14px 26px}#av{position:absolute;right:60px;top:88px;width:132px;height:132px;border-radius:50%;border:6px solid #c3271b;background:#f7f0df;object-fit:cover}
#shade{position:absolute;inset:0;background:rgba(30,10,8,.5)}#slip{position:absolute;left:90px;top:560px;width:900px;background:#fffaf0;padding:64px 60px 60px;box-shadow:0 30px 80px rgba(0,0,0,.55);opacity:0}#slip:before{content:"";position:absolute;left:330px;top:-34px;width:240px;height:68px;background:rgba(255,212,47,.85);transform:rotate(-2deg)}#slip h2{font-size:92px;margin:22px 0 30px}#slip p{font-size:47px;line-height:1.26;border-top:3px solid #1b1813;padding-top:26px}
#end{position:absolute;inset:0;background:#f1e8d5 url(assets/img/paper.jpg)}#end .t{position:absolute;left:60px;right:60px;top:250px;text-align:center}#end .t p{font-size:50px}#end .t b{display:block;font:900 128px/1.1 "Playfair Display";letter-spacing:-.02em;margin:10px 0 20px}#pr{position:absolute;left:90px;bottom:330px;width:900px}#dc{position:absolute;left:0;right:0;bottom:0;height:340px;background:#1b1813;color:#fbf4e4;text-align:center;padding:34px 60px;font:600 34px/1.4 "Libre Franklin",Arial}#dc b{font-size:37px;white-space:nowrap}'''
open("index.html","w").write(f'''<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<!-- GENERATED by tools/build.py -->
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@900&family=Source+Serif+4:wght@400;500;800&family=Libre+Franklin:wght@600;700;800&display=block" rel="stylesheet" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<div id="r"><div id="w"><div id="paper"></div>{world}</div></div>
<div id="shade"></div><div id="slip"><div class="kick">Perhatian hari ini</div><h2>Mampukah harga tembusi <u class="m">4,816</u>?</h2><p>Sesi terakhir 2026. Soyoil dan crude yang lemah semalam berpotensi mengehadkan kenaikan.</p></div>
<div id="pill">tradersawit.com</div><img id="av" src="assets/img/avatar.png" alt="" />
<div id="end"><div class="t"><p class="ea">Morning brief setiap hari di</p><b class="ea"><u class="m" id="hz">tradersawit.com</u></b></div><img id="pr" src="assets/img/halftone.png" alt="" /><div id="dc"><b>Pendidikan sahaja, bukan cadangan beli atau jual.</b><br>Sumber: CGS, Bloomberg, Trading Economics,<br>SPPOMA, AmSpec, ITS</div></div>
<audio id="bed" src="assets/sfx/bed.wav" data-start="0" data-duration="{END}" data-track-index="9" data-volume="0.5"></audio>{aud}</div>
<script>const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>''')
