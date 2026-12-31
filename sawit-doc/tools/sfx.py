"""Muzik dan bunyi dijana sepenuhnya (tiada rakaman luar). Masa babak dari work/mula.json -> assets/sfx/{muzik,bunyi}.wav"""
import numpy as np,wave,os,json
from numpy.fft import rfft,irfft,rfftfreq
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J=json.load(open("work/mula.json"));S=J["mula"];D=J["tamat"];SR=48000;N=int(D*SR);R=np.random.default_rng(8)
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
b=60/88;CH=[[50,57,62,65],[46,53,58,65],[53,57,60,65],[48,55,60,64]];L=[38,34,41,36]
# aras tenaga setiap babak
E={"w1":.25,"w2":.5,"w5":.45,"w3":.15,"w4":.25,"w6":.6,"w7":.85,"w8":.5,"w9":1,"w10":.8,"w11":.3}
ids=list(S);eg=lambda t:([.25]+[E[i] for i in ids if S[i]<=t+.05])[-1]
nb=int(D/b)
for i in range(0,nb,8):
    c=(i//8)%4;t=i*b;add(mu,pad(CH[c],8*b+1.2),t,.16+.12*eg(t))
    if eg(t)>.4:add(mu,pad([m+12 for m in CH[c][1:]],8*b+1),t,.1*eg(t))
for i in range(nb):
    t=i*b;e=eg(t);c=CH[(i//8)%4];l=L[(i//8)%4]
    if S["w3"]<=t<S["w3"]+3.2 or t>S["w11"]:continue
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
mot=[69,72,74,77]
for j,m in enumerate(mot):add(mu,kal(m,3),S["w3"]+.35+j*.45,.34,-.4+j*.27)
for j,m in enumerate(mot):add(mu,kal(m,3.2),S["w11"]+.3+j*.62,.32,-.4+j*.27)
for j,m in enumerate(mot[::-1]+[62]):add(mu,kal(m,3.6),J["kad"]+.3+j*.5,.22,.3-j*.15)
for k in("w6","w9"):add(mu,boom(),S[k],.38)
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
amb("w1",120,900,.06);birds("w1",6);amb("w2",300,2600,.05);birds("w2",9,.035);crick("w2",.01)
amb("w5",60,700,.24,.23);amb("w5",700,3500,.05,.31)
for i in range(3):u=T(.5);add(fx,np.sin(2*np.pi*(170*u+18*np.sin(2*np.pi*3*u)))*band(len(u),100,900)*env(len(u),.1,.2),S["w5"]+.8+i*1.5,.14,.4-i*.3)
birds("w3",4,.025);crick("w4");amb("w4",150,700,.04)
for i in range(int(dur("w4")/.62)):u=T(.12);add(fx,band(len(u),250,1800)*np.exp(-u*38),S["w4"]+.3+i*.62,.06,(-.2 if i%2 else .2))
amb("w6",150,1200,.04)
for i in range(int(dur("w6")/1.15)):u=T(.2);add(fx,band(len(u),150,1400)*np.exp(-u*30)+.5*np.sin(2*np.pi*88*u)*np.exp(-u*22),S["w6"]+.5+i*1.15,.13,-.4+(i%3)*.4)
birds("w7",5,.025);n=int(dur("w7")*SR);add(fx,band(n,300,1100)*(1+.5*band(n,1,5))*env(n,.6,.8),S["w7"],.045)
for i in range(int(dur("w8")/.13)):u=T(.02);add(fx,band(len(u),2500,9000)*np.exp(-u*220),S["w8"]+.2+i*.13+R.random()*.03,.055*(.4+R.random()),R.random()-.5)
for i in range(8):u=T(1.1);add(fx,np.sin(2*np.pi*(2093+R.integers(0,5)*262)*u)*np.exp(-u*5),S["w8"]+.8+i*(dur("w8")-1.5)/8,.022,R.random()*1.2-.6)
u=T(dur("w9"));add(fx,sum(np.sin(2*np.pi*(q+1.5*np.sin(u*.8+q))*u)/k for k,q in enumerate((50,56,101,109),1))*env(len(u),.3,1.6)*np.exp(-u*.18),S["w9"],.075)
add(fx,boom(2,52),S["w10"]+.1,.32)
for i in range(7):u=T(.05);add(fx,np.sin(2*np.pi*1500*u)*np.exp(-u*120),S["w10"]+.7+i*.12,.06,-.6+i*.2)
crick("w11",.013);whoosh(J["kad"],.12)
for nme,B in(("muzik",mu),("bunyi",fx)):
    x=B/max(1e-9,np.abs(B).max())*(.8 if nme=="muzik" else .7);w_=wave.open(f"assets/sfx/{nme}.wav","wb");w_.setnchannels(2);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((x*32767).astype("<i2").tobytes())
print("siap",D)
