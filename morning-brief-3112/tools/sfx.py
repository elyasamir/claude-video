"""Bunyi dan muzik latar dijana sendiri (tiada rakaman luar)."""
import numpy as np,wave,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR=48000; R=np.random.default_rng(5)
def bp(n,lo,hi):
    f=np.fft.rfftfreq(n,1/SR);X=np.fft.rfft(R.standard_normal(n))/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6);x=np.fft.irfft(X,n);return x/np.abs(x).max()
def save(n,x,g=.8):
    x=x/np.abs(x).max()*g;w=wave.open(f'assets/sfx/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
T=lambda d:np.arange(int(d*SR))/SR
t=T(.9);save('page',bp(len(t),500,5200)*np.sin(np.pi*np.clip(t/.85,0,1))**2*(.55+.45*np.abs(bp(len(t),5,26))))
t=T(.7);save('marker',bp(len(t),1800,6500)*(.35+.65*np.abs(np.sin(2*np.pi*4.3*t)))*np.clip(t/.03,0,1)*np.clip((.7-t)/.1,0,1),.5)
t=T(.6);save('slam',np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-t*13)+.6*bp(len(t),200,2500)*np.exp(-t*45))
x=np.zeros(int(1.2*SR))
for i in range(9):
    a=int((i*.118)*SR);u=T(.1);x[a:a+len(u)]+=(bp(len(u),300,3000)*np.exp(-u*55)+np.sin(2*np.pi*120*u)*np.exp(-u*40))[:len(x)-a]*(.5+i*.05)
save('print',x)
x=np.zeros(int(1.1*SR))
for i in range(12):
    a=int((i/12)**1.4*1.0*SR);u=T(.03);x[a:a+len(u)]+=(bp(len(u),1500,7000)*np.exp(-u*150))[:len(x)-a]
save('tick',x,.6)
# muzik: walking bass + piano pendek + berus, 116 bpm, D minor
D=67;b=60/116;out=np.zeros(D*SR+SR);f=lambda m:440*2**((m-69)/12)
def put(x,s,g):
    a=int(s*SR)
    if a<len(out): x=x[:len(out)-a];out[a:a+len(x)]+=x*g
def bass(m,d): u=T(d);return sum(np.sin(2*np.pi*f(m)*k*u)/k**1.6 for k in(1,2,3,4))*np.exp(-u*3.4)*np.clip(u/.006,0,1)*np.clip((d-u)/.03,0,1)
def pno(ms): u=T(.9);return sum(np.sin(2*np.pi*f(m)*k*u)*np.exp(-u*(5+2*k))/k**1.4 for m in ms for k in(1,2,3,4,5))*np.clip(u/.004,0,1)
W=[[38,41,45,47],[43,46,50,47],[45,49,52,49],[38,45,41,40]];C=[[62,65,69,72],[58,62,65,67],[61,64,67,70],[60,65,69,74]]
n=int(62/b)
for i in range(n):
    s=i*b;m=(i//4)%4
    if i>=2: put(bass(W[m][i%4],b*.95),s,.34)
    u=T(.12);put(bp(len(u),5000,12000)*np.exp(-u*(38 if i%2 else 22)),s,.05); put(bp(len(u),6000,12000)*np.exp(-u*60),s+b*.66,.03)
    if i%4==1 and i>4: put(pno(C[m]),s+b*.66,.055)
    if i%8==6 and i>8: put(pno([x+12 for x in C[m][1:3]]),s,.035)
put(pno([50,57,62,65,69])*1,62,.12);put(bass(38,2.5),62,.4)
e=np.ones(len(out));e[-int(2.6*SR):]=np.linspace(1,0,int(2.6*SR));save('bed',(out*e)[:D*SR],.7)
