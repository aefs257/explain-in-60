import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(171)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=116; beat=60/bpm
prog=[[196.0,246.94,293.66],[164.81,196.0,246.94],[174.61,220.0,261.63],[146.83,185.0,220.0]]
def kal(f,d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*5.4*f*tt)*np.exp(-tt*25))*np.exp(-tt*8)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def clap():
    n=int(0.15*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); env=np.exp(-np.arange(n)/SR*25); return x*env
def bs(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.minimum(1,tt*40)*np.exp(-tt*3)
bar=beat*4; tb=0.0; k=0
pat=[0,1,2,1,0,2,1,2]
while tb<T:
    ch=prog[k%4]
    for j in range(8): add(music,kal(ch[pat[j]]*2),tb+j*beat/2,0.05)
    for j in range(4):
        add(music,kick(),tb+j*beat,0.22 if j%2==0 else 0.0)
        if j%2==1: add(music,clap(),tb+j*beat,0.06)
        add(music,bs(ch[0]/2,beat*0.9),tb+j*beat,0.1)
    tb+=bar; k+=1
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
def chop():
    n=int(0.25*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.5)
    return x*np.exp(-tt*40)+0.8*np.sin(2*np.pi*(120+200*np.exp(-tt*40))*tt)*np.exp(-tt*18)
def hiss(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6); return x*np.sin(np.pi*tt/d)*0.6
def drip():
    n=int(0.25*SR); tt=np.arange(n)/SR; f=1800-1300*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*22)
def fanfare():
    out=np.zeros(int(1.6*SR))
    for i,f in enumerate([523.25,659.25,783.99,1046.5]):
        n=int(0.5*SR); tt=np.arange(n)/SR; sig=(np.sin(2*np.pi*f*tt)+0.4*np.sign(np.sin(2*np.pi*f*tt)))*np.exp(-tt*4)
        j=int(i*0.18*SR); out[j:j+n]+=sig[:len(out)-j]
    return out/3
add(sfx,boomx(),0.05,0.6); add(sfx,chop(),0.05,0.6); add(sfx,chop(),0.35,0.4)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,hiss(2.0),0.6,0.15); add(sfx,riser(1.8),0.8,0.15)
for d_ in [2.5,3.1,3.7,4.2]: add(sfx,drip(),d_,0.3)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,chop(),9.0,0.45)
for i in range(6): add(sfx,pop(),9.3+i*0.25,0.15)
for i in range(3): add(sfx,pop(),16.0+i*2.2,0.25)
add(sfx,hiss(3.0),20.5,0.12)
add(sfx,hiss(2.5),24.5,0.1)
for d_ in [28.0,28.6,29.2,29.9,30.5]: add(sfx,drip(),d_,0.3)
add(sfx,fanfare(),39.8,0.25)
add(sfx,boomx(0.6),45.0,0.2); add(sfx,ding(),49.5,0.15); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep17/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep17/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep17/audio.wav",mix,SR)
