"""Bunyi latar dijana sepenuhnya (tiada rakaman luar) -> assets/sfx/bed.wav. Masa ikut suara."""
import numpy as np, wave
from numpy.fft import rfft,irfft,rfftfreq
SR=48000; N=128*SR; out=np.zeros((N,2)); rng=np.random.default_rng(4)
def band(n,lo,hi):
    f=rfftfreq(n,1/SR); X=rfft(rng.standard_normal(n)); X*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6); x=irfft(X,n); return x/np.abs(x).max()
def env(n,a,r): t=np.arange(n)/SR; d=n/SR; return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def add(x,t,g=1,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; out[i:i+len(x),0]+=x*g*(1-max(0,pan)); out[i:i+len(x),1]+=x*g*(1+min(0,pan))
def amb(t,d,lo,hi,g,a=.4,r=.6): n=int(d*SR); add(band(n,lo,hi)*env(n,a,r),t,g)
def thud(f=90,d=.14,k=30): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*t*(1-.8*t))*np.exp(-t*k)+band(len(t),200,1200)*np.exp(-t*70)*.5
def boom(d=2.2,f=48): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t-8*t*t*np.exp(-t)))*np.exp(-t*2.1)+band(len(t),30,300)*np.exp(-t*5)*.7
def gallop(t,d,rate,g,many=1):
    for m in range(many):
        s=t+rng.random()*.3
        while s<t+d:
            k=np.clip((s-t)/.6,0,1)*np.clip((t+d-s)/.8,0,1)
            for j,o in enumerate((0,.1,.2,.34)): add(thud(70+rng.random()*50),s+o/rate*1.7+rng.random()*.01,g*k*(.6+.4*rng.random()),rng.random()*1.2-.6)
            s+=1/rate
def whoosh(t,d=.7,g=.3): n=int(d*SR); x=band(n,300,3500); e=np.sin(np.pi*np.linspace(0,1,n)**1.6)**2; add(x*e,t-d*.7,g)
def tick(t,f=1800,g=.12): u=np.arange(int(.12*SR))/SR; add(np.sin(2*np.pi*f*u)*np.exp(-u*45),t,g)
def crowd(t,d,g): n=int(d*SR); x=band(n,350,1500)*(1+.35*band(n,.6,4)); add(x*env(n,.5,1),t,g)
def horn(t,g): u=np.arange(int(.28*SR))/SR; [add(np.sign(np.sin(2*np.pi*1150*u))*.3*env(len(u),.01,.03),t+k*.6,g) for k in range(3)]
for c in (4.55,15.3,20.8,28.35,38.6,51.1,57.5,68.3,87.1,98.2,107.2,112.85): whoosh(c)
amb(0,4.6,150,900,.05); gallop(0,4.6,1.7,.3,3)
amb(4.5,11,300,1800,.03); gallop(5,10,1.9,.06,3)
for i in range(9): u=np.arange(int(.09*SR))/SR; add(np.sin(2*np.pi*(3200+900*np.sin(u*90))*u)*np.exp(-u*25),5+i*1.1+rng.random()*.5,.035,rng.random()-.5)
crowd(15.1,6.4,.17); gallop(15.6,4.6,2,.32,4)
amb(20.8,7.6,120,600,.11,1,1); gallop(21,3.4,1.5,.24,1); [tick(26.1+i*.13,700,.1) for i in range(9)]
[tick(28.35+x,1300+i*140,.13) for i,x in enumerate((.6,2.5,4.2,5))]; [tick(34.55+i*.14,1500+i*120,.09) for i in range(8)]; [add(thud(80,.25,16),36.7+i*.3,.4) for i in range(4)]
amb(38.6,12.5,30,140,.24,2,1); add(boom(),40.9,.55)
for i in range(16): add(band(int(.12*SR),500,4000)*np.exp(-np.arange(int(.12*SR))/SR*50),41+rng.random()*4.5,.12,rng.random()-.5)
amb(47.9,1.9,50,500,.3,.2,.5); add(boom(1.6,60),49.8,.45)
t=np.arange(int(6.6*SR))/SR; eng=sum(np.sin(2*np.pi*(f+2*np.sin(t*.8+f))*t)/k for k,f in enumerate((52,57,104,111),1)); add(eng*env(len(t),.4,.6),51,.075); amb(51,6.6,80,900,.08); horn(53,.1)
for i in range(15): add(thud(58,.3,14),57.7+i*.24,.34)
amb(62.4,5.6,60,420,.18,.4,.8); [add(thud(48,.35,12),62.6+i*.55,.3) for i in range(9)]
for i in range(int(11/.34)): add(thud(105 if i%2 else 78,.2,20),68.4+i*.34,.12+.008*i,(-.5 if i%2 else .5))
amb(68.3,11.2,900,3200,.03)
add(boom(2.6,42),81.5,.8); u=np.arange(int(3.6*SR))/SR; add(np.sin(2*np.pi*(620*u-90/2.4*np.cos(2*np.pi*1.0*u)))*env(len(u),.1,.8),81.9,.05)
add(boom(2,55),85.15,.7); [add(thud(60+rng.random()*90,.2,20),85.3+rng.random()*1.3,.25,rng.random()-.5) for _ in range(26)]; add(boom(1,75),86.8,.4)
t=np.arange(int(8*SR))/SR; add((np.sin(2*np.pi*(70+t*4)*t)+.4*np.sin(2*np.pi*(141+t*8)*t))*env(len(t),1,.4),87.3,.045); amb(87.1,11,300,1500,.045)
add(boom(1.8,58),95.2,.6); [tick(95.2,2400,.1),tick(95.24,3100,.08)]
amb(98.2,9,250,1200,.09,.6,.8); add(boom(2,52),100.9,.7); add(boom(1.4,62),105.3,.3)
for i in range(22): tick(107.35+i*.105,900+i*70,.045)
add(boom(2.6,46),109,.45)
amb(112.85,10,400,2000,.035); gallop(119,3.2,1.8,.24,2)
for i in range(26): tick(121.5+rng.random()*1.8,2600+rng.random()*3200,.03)
whoosh(122.9,1,.3); add(boom(2,50),122.95,.4)
out/=max(1,np.abs(out).max()/.9)
w=wave.open('assets/sfx/bed.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
