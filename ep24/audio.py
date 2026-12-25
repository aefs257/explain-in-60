import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(241)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=124; beat=60/bpm
walk=[98.0,123.47,146.83,164.81,174.61,164.81,146.83,123.47,110.0,138.59,164.81,196.0,220.0,196.0,164.81,138.59]
chords=[[392.0,493.88,587.33,698.46],[440.0,554.37,659.25,783.99]]
def pl(f,d,dec=4):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.25*np.sin(4*np.pi*f*tt))*np.exp(-tt*dec)
def stab(fs,d=0.25):
    n=int(d*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt) for f in fs)/len(fs)*np.exp(-tt*9)
def sleigh():
    n=int(0.12*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6); return (x*0.6+0.4*np.sin(2*np.pi*5200*tt))*np.exp(-tt*30)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
b_=0; tb=0.0
while tb<T-0.4:
    add(music,pl(walk[b_%16],beat*0.9),tb,0.2)
    add(music,sleigh(),tb,0.04); add(music,sleigh(),tb+beat*0.66,0.05)
    if b_%2==0: add(music,kick(),tb,0.15)
    if b_%4==1: add(music,stab(chords[(b_//8)%2]),tb+beat*0.5,0.06)
    tb+=beat; b_+=1
music*=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
music*=np.where(t<4.8,0.25,1.0)
def whoosh(d=0.6):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.1)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def crack():
    n=int(0.18*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.5)
    c=x*np.exp(-tt*45); c[:60]+=np.linspace(1,0,60)*3; return c/np.max(np.abs(c))
def pop():
    n=int(0.2*SR); tt=np.arange(n)/SR; f=300+900*np.exp(-tt*40)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*25)
def thump():
    n=int(0.35*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(55+40*np.exp(-tt*30))*tt)*np.exp(-tt*9)
def boomx(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(34+50*np.exp(-tt*5))*tt)*np.exp(-tt*1.6)
def riser(d=2.2):
    n=int(d*SR); tt=np.arange(n)/SR; f=200+800*(tt/d)**2
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*0.5+0.5*lp(rng.standard_normal(n),0.2))*(tt/d)**2
def beep():
    n=int(0.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*1200*tt)*np.exp(-tt*20)
def tick():
    n=int(0.03*SR); return rng.standard_normal(n)*np.exp(-np.arange(n)/SR*150)
def ding():
    n=int(1.5*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt) for f in [1046.5,1318.5,1568])*np.exp(-tt*3)/3
def kaching():
    n=int(1.0*SR); tt=np.arange(n)/SR; bell=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,d in [(2093,4),(2637,5),(3136,6)])/3
    x=rng.standard_normal(int(0.08*SR)); x=x-lp(x,0.4); out=bell.copy(); out[:len(x)]+=x*np.exp(-np.arange(len(x))/SR*40)*0.8; return out
def beep2():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*1800*tt)*(tt<0.1)+np.sin(2*np.pi*2400*tt)*(tt>=0.12)*np.exp(-(tt-0.12).clip(0)*20)
def coins(d=0.8):
    out=np.zeros(int(d*SR))
    for i in range(10):
        n=int(0.15*SR); tt=np.arange(n)/SR; f=rng.uniform(3000,5000); sig=np.sin(2*np.pi*f*tt)*np.exp(-tt*30)
        j=int(rng.uniform(0,d-0.15)*SR); out[j:j+n]+=sig
    return out/3
def gavel():
    n=int(0.3*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*(180+200*np.exp(-tt*40))*tt)+0.5*lp(rng.standard_normal(n),0.3))*np.exp(-tt*18)
def ping(f=1568):
    n=int(0.6*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*6)
add(sfx,boomx(),0.05,0.6); add(sfx,beep2(),0.05,0.3); add(sfx,kaching(),0.3,0.35)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,riser(1.8),0.6,0.15); add(sfx,coins(1.0),2.5,0.4); add(sfx,boomx(1.0),2.5,0.35)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,gavel(),9.0,0.4); add(sfx,gavel(),9.4,0.35)
add(sfx,coins(0.6),11.0,0.2); add(sfx,beep2(),12.5,0.2)
add(sfx,kaching(),18.0,0.25); add(sfx,gavel(),20.0,0.35)
add(sfx,coins(1.0),27.0,0.25); add(sfx,beep2(),30.0,0.25)
add(sfx,ping(784),38.0,0.15)
add(sfx,ding(),49.5,0.15); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep24/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep24/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep24/audio.wav",mix,SR)
