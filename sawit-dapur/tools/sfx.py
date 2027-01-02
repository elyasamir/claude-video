"""Muzik dan bunyi dijana sepenuhnya (tiada rakaman luar). Masa babak dari work/mula.json -> assets/sfx/{muzik,bunyi}.wav"""
import numpy as np,wave,os,json
from numpy.fft import rfft,irfft,rfftfreq
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J=json.load(open("work/mula.json"));S=J["mula"];D=J["tamat"];SR=48000;N=int(D*SR);R=np.random.default_rng(21)
mu=np.zeros((N,2));fx=np.zeros((N,2));T=lambda d:np.arange(int(d*SR))/SR;f=lambda m:440*2**((m-69)/12)
def band(n,lo,hi):
    q=rfftfreq(n,1/SR);X=rfft(R.standard_normal(n))/(1+(lo/np.maximum(q,1))**6)/(1+(q/hi)**6);x=irfft(X,n);return x/np.abs(x).max()
def env(n,a,r):t=np.arange(n)/SR;return np.clip(t/a,0,1)*np.clip((n/SR-t)/r,0,1)
def add(B,x,t,g,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:N-i];B[i:i+len(x),0]+=x*g*(1-max(0,pan));B[i:i+len(x),1]+=x*g*(1+min(0,pan))
# ---- alat muzik
def kal(m,d=2.2):u=T(d);return (np.sin(2*np.pi*f(m)*u)*np.exp(-u*2.6)+.35*np.sin(2*np.pi*f(m)*5.4*u)*np.exp(-u*16)+.2*np.sin(4*np.pi*f(m)*u)*np.exp(-u*5))*np.clip(u/.003,0,1)
def pad(ms,d):
    u=T(d);x=0
    for m in ms:
        for c in(-.06,.05):
            p=2*np.pi*f(m+c)*u+.6*np.sin(2*np.pi*.17*u+m);x=x+sum(np.sin(k*p)/k**2.1 for k in range(1,7))
    return x*env(len(u),min(1.4,d/3),min(1.6,d/3))/len(ms)
def bas(m,d):u=T(d);return (np.sin(2*np.pi*f(m)*u)+.35*np.sin(4*np.pi*f(m)*u))*env(len(u),.02,.12)*np.exp(-u*1.1)
def drum(a=92,k=9):u=T(.55);return np.sin(2*np.pi*(a*u+14*(1-np.exp(-u*22))/22*3))*np.exp(-u*k)+band(len(u),300,2500)*np.exp(-u*70)*.35
def tap():u=T(.16);return np.sin(2*np.pi*330*u)*np.exp(-u*42)+band(len(u),800,4000)*np.exp(-u*75)*.5
def shk():u=T(.09);return band(len(u),4500,11000)*np.sin(np.pi*np.clip(u/.09,0,1))**2
def boom(d=2.4,a=46):u=T(d);return np.sin(2*np.pi*(a*u+2*(1-np.exp(-u*9))))*np.exp(-u*2)+band(len(u),30,280)*np.exp(-u*5)*.6
b=60/92;CH=[[53,57,60,65],[48,55,60,64],[50,57,62,65],[46,53,58,62]];L=[41,36,38,34]
# aras tenaga setiap babak
E={"q1":.25,"q2":.45,"q3":.6,"q4":.8,"q5":.5,"q6":.5,"q7":.45,"q8":.7,"q9":.7,"q10":1,"q11":.3}
ids=list(S);eg=lambda t:([.25]+[E[i] for i in ids if S[i]<=t+.05])[-1]
nb=int(D/b)
for i in range(0,nb,8):
    c=(i//8)%4;t=i*b;add(mu,pad(CH[c],8*b+1.2),t,.16+.12*eg(t))
    if eg(t)>.4:add(mu,pad([m+12 for m in CH[c][1:]],8*b+1),t,.1*eg(t))
for i in range(nb):
    t=i*b;e=eg(t);c=CH[(i//8)%4];l=L[(i//8)%4]
    if S["q6"]<=t<S["q6"]+2.2 or t>S["q11"]:continue
    if e>=.45:
        if i%4 in(0,):add(mu,drum(78,7),t,.30*e)
        if i%4==2:add(mu,drum(104,11),t+b*.5,.2*e,.25)
        add(mu,shk(),t+b/2,.05*e,.4);add(mu,tap(),t+b*.75,.08*e,-.4)
    if e>=.6:add(mu,bas(l,b*.95),t,.2*e);add(mu,drum(130,14),t+b*.5,.1*e,-.3)
    if e>=.8:
        add(mu,drum(60,6),t if i%2==0 else t+b*.5,.22*e);[add(mu,shk(),t+b*k/4,.035,.3) for k in range(4)]
    if e>=.45:
        for k in(0,.5):
            add(mu,kal(c[(i*2+int(k*2)*3)%4]+12,1.3),t+k*b,.075*e,(-.45 if k else .45))
mot=[72,69,65,77]
for j,m in enumerate(mot):add(mu,kal(m,3),S["q6"]+.35+j*.45,.34,-.4+j*.27)
for j,m in enumerate(mot):add(mu,kal(m,3.2),S["q11"]+.3+j*.62,.32,-.4+j*.27)
for j,m in enumerate(mot[::-1]+[62]):add(mu,kal(m,3.6),J["kad"]+.3+j*.5,.22,.3-j*.15)
for k in("q4","q10"):add(mu,boom(),S[k],.38)
# gema ringkas
w=np.zeros_like(mu)
for d,g in((.031,.32),(.047,.28),(.083,.24),(.127,.2),(.191,.16),(.283,.12),(.409,.09),(.563,.06)):
    k=int(d*SR);w[k:,0]+=mu[:-k,1]*g;w[k:,1]+=mu[:-k,0]*g
mu=mu+w*.8;z=np.ones(N);n=int(2.4*SR);z[-n:]=np.linspace(1,0,n)**1.4;z[:int(.5*SR)]=np.linspace(0,1,int(.5*SR));mu*=z[:,None]
# ---- bunyi babak
seq=ids+["_"];S["_"]=J["kad"]
def dur(k):return S[seq[seq.index(k)+1]]-S[k]
def amb(k,lo,hi,g,mod=0):
    n=int((dur(k)+.5)*SR);x=band(n,lo,hi)
    if mod:x*=.55+.45*np.sin(2*np.pi*mod*np.arange(n)/SR)
    x*=env(n,.35,.5);add(fx,x,S[k]-.2 if S[k]>.3 else 0,g,R.random()*.6-.3)
def birds(k,m,g=.03):
    for i in range(m):
        t=S[k]+.4+R.random()*(dur(k)-.9);p=R.random()*1.4-.7;a=2400+R.random()*1800
        for j in range(R.integers(2,5)):u=T(.08);add(fx,np.sin(2*np.pi*(a*u+260*np.sin(2*np.pi*9*u)/9))*np.sin(np.pi*u/.08)**2,t+j*.11,g,p)
def crick(k,g=.018):
    t=S[k]
    while t<S[k]+dur(k)-.2:u=T(.16);add(fx,np.sin(2*np.pi*4300*u)*(np.sin(2*np.pi*42*u)>0)*np.sin(np.pi*u/.16),t,g,.5);t+=.52
def whoosh(t,g=.16):n=int(.8*SR);add(fx,band(n,250,3200)*np.sin(np.pi*np.linspace(0,1,n)**1.6)**2,t-.55,g)
for k in ids[1:]:whoosh(S[k])
def thud(t,g=.3,a=70,pan=0):u=T(.5);add(fx,np.sin(2*np.pi*(a*u+3*(1-np.exp(-u*20))))*np.exp(-u*9)+band(len(u),60,900)*np.exp(-u*22)*.6,t,g,pan)
def ping(t,hz,g=.05,pan=0):u=T(1.2);add(fx,(np.sin(2*np.pi*hz*u)+.3*np.sin(2*np.pi*hz*2.76*u)*np.exp(-u*9))*np.exp(-u*4.5),t,g,pan)
def metal(t,g=.1,pan=0):u=T(.9);add(fx,sum(np.sin(2*np.pi*q*u)*np.exp(-u*(5+i*2)) for i,q in enumerate((196,311,523,811)))*.4+band(len(u),200,1500)*np.exp(-u*30),t,g,pan)
def bub(t,g,a=420):u=T(.09);add(fx,np.sin(2*np.pi*(a*u+a*3*u*u))*np.sin(np.pi*u/.09),t,g,R.random()*1.2-.6)
birds("q1",6,.025);amb("q1",150,900,.03)
amb("q2",300,2600,.05);birds("q2",9,.035);crick("q2",.01)
amb("q3",300,2400,.04);birds("q3",3,.025);u=T(.3);add(fx,band(len(u),1500,7000)*np.exp(-u*16),S["q3"]+1.45,.14,-.1);thud(S["q3"]+2.72,.4,58)
n=int(dur("q4")*SR);u=np.arange(n)/SR;add(fx,(sum(np.sin(2*np.pi*(46*k*u+.5*np.sin(5*u)))/k for k in range(1,7))*(.7+.3*np.sin(2*np.pi*11.5*u))+band(n,60,500)*1.2)*env(n,.5,.7),S["q4"],.07)
for i in range(int(dur("q4")/.5)):u=T(.03);add(fx,np.sin(2*np.pi*(2300 if i%2 else 1900)*u)*np.exp(-u*160),S["q4"]+.2+i*.5,.07,.3)
amb("q5",1800,9000,.07,.4);amb("q5",50,260,.1);metal(S["q5"]+.5,.13,-.3);metal(S["q5"]+5.3,.16,.2)
amb("q6",250,1100,.07,3.1);amb("q6",50,170,.11,1.4)
for i in range(44):bub(S["q6"]+.1+i*(dur("q6")-.3)/44+R.random()*.06,.022,260+R.random()*260)
thud(S["q7"]+.15,.42,50,-.4);thud(S["q7"]+2.4,.2,110,.4);ping(S["q7"]+2.45,880,.04,.4)
for i in range(46):bub(S["q8"]+.1+i*(dur("q8")-.4)/46,.024,300+i*9)
for i,z in enumerate((523,659,784)):ping(S["q8"]+.5+i*1.1,z,.05,-.5+i*.5)
for z,hz,p in((.45,784,-.4),(2.45,880,.4),(3.35,988,-.4),(4.05,1175,.4)):ping(S["q9"]+z,hz,.06,p)
for i in range(7):u=T(.05);add(fx,np.sin(2*np.pi*1500*u)*np.exp(-u*120),S["q10"]+2.95+i*.08,.06,-.3+i*.1)
add(fx,boom(2,50),S["q10"]+3.35,.3);crick("q10",.008)
n=int((J["kad"]-S["q11"]+1)*SR);x=band(n,2500,9500)*(.55+.45*np.abs(band(n,2,14)))*env(n,.1,3);add(fx,x,S["q11"],.09)
for i in range(60):u=T(.012);add(fx,band(len(u),1500,8000)*np.exp(-u*350),S["q11"]+R.random()*4,.06*R.random(),R.random()-.5)
birds("q11",5,.022);whoosh(J["kad"],.12)
for nme,B in(("muzik",mu),("bunyi",fx)):
    x=B/max(1e-9,np.abs(B).max())*(.8 if nme=="muzik" else .7);w_=wave.open(f"assets/sfx/{nme}.wav","wb");w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((x*32767).astype("<i2").tobytes())
print("siap",D)
