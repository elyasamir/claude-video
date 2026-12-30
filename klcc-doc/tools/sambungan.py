"""Sambungan KLCC REIT (122.9 s -> 157 s): bunyi latar + adunan -> assets/final-mix.wav (157 s)"""
import os,subprocess,numpy as np,wave
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src=open('tools/sfx.py').read(); src=src[:src.index('for c in (4.55')].replace('128*SR','35*SR'); exec(src)
o=122
def at(t): return t-o
add(boom(2,50),at(122.95),.4)
amb(at(122.9),17.8,200,900,.03,.6,.6)
for t in (125.5,126.0): whoosh(at(t)+.3,.9,.2)
add(boom(2.2,46),at(126.9),.6)
for i in range(14): tick(at(126.9)+i*.07,1100+i*90,.05)
[tick(at(138.7)+i*.12,1500+i*250,.09) for i in range(4)]
whoosh(at(140.65)); amb(at(140.65),7.2,300,1600,.03)
for i in range(90): tick(at(141)+rng.random()**.8*6.4,2400+rng.random()*3000,.022+.02*rng.random())
whoosh(at(147.85)); gallop(at(147.9),4,1.9,.3,3); add(boom(1.8,52),at(150.55),.5)
whoosh(at(151.9),1,.3); add(boom(2.2,50),at(151.95),.5)
out/=max(1,np.abs(out).max()/.9)
w=wave.open('assets/sfx/bed2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
def load(f,ss=0,sr=8000):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-t','14','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,'f4')
# cari titik sambung lagu yang sama rentak: bandingkan irama + kunci di 55+122.4 dengan kedudukan baru
M='assets/music/At-Launch.mp3'; A=load(M,55+120.4)[:8000*4]
def feat(x): 
    n=800; k=len(x)//400-2; return np.array([np.log1p(np.abs(np.fft.rfft(x[i*400:i*400+n]*np.hanning(n)))[4:120]) for i in range(k)])
fa=feat(A); best=(-9,0)
for p in [31.8]:   # hasil carian 24-33 s (padanan terbaik)
    fb=feat(load(M,55+120.4-p)[:8000*4]); c=np.corrcoef(fa.ravel(),fb.ravel())[0,1]
    best=max(best,(c,p))
p=best[1]; print('undur lagu',round(p,2),'s, padanan',round(best[0],2),'| lagu tamat pada',round(185.13-55+p,1))
fc=f"""[0:a]atrim=0:122.94,apad=whole_dur=157[a0];
[1:a]atrim={55+122-p}:{55+157-p},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-19:LRA=14,aresample=48000,afade=t=in:d=0.9,afade=t=out:st=31.2:d=3.7[m];
[2:a]loudnorm=I=-16:TP=-2,aresample=48000,aformat=channel_layouts=stereo,adelay=1300:all=1,apad=whole_dur=35,asplit=3[v][k][k2];
[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=60:release=700[d];[3:a][k2]sidechaincompress=threshold=0.05:ratio=2.2:attack=40:release=400[x];
[v][d][x]amix=3:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5,aresample=48000,atrim=0:35,afade=t=in:d=0.7,adelay=122000:all=1[b];
[a0]afade=t=out:st=122.6:d=0.34[a1];[a1][b]amix=2:normalize=0:duration=longest,alimiter=limit=0.8:level=0[o]"""
subprocess.run(['ffmpeg','-v','error','-y','-i','assets/mix-128.wav','-i',M,'-i','assets/vo/vo-reit.mp3','-i','assets/sfx/bed2.wav','-filter_complex',fc,'-map','[o]','-t','157','-ar','48000','-c:a','pcm_s16le','assets/final-mix.wav'],check=True)
