import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(301)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=116; beat=60/bpm
bassn=[73.42,73.42,87.31,65.41,73.42,98.0,87.31,65.41]
def bsyn(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*f*tt))*0.5+np.sin(2*np.pi*f*tt); return lp(x*np.exp(-tt*5),0.1)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def clap():
    n=int(0.15*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*25)
def hat():
    n=int(0.04*SR); x=rng.standard_normal(n); x=x-lp(x,0.5); return x*np.exp(-np.arange(n)/SR*70)
def arp(f,d=0.18):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*f*tt))*np.exp(-tt*14)*0.5
notes=[659.25,783.99,987.77,783.99,659.25,987.77,1318.5,987.77]
bar=beat*4; tb=0.0; k=0
while tb<T:
    for j in range(8):
        add(music,bsyn(bassn[(k*2+j//4)%8],beat/2),tb+j*beat/2,0.08)
        add(music,hat(),tb+j*beat/2+beat/4,0.03)
        add(music,arp(notes[j]),tb+j*beat/2,0.02)
    for j in range(4):
        add(music,kick(),tb+j*beat,0.2)
        if j%2==1: add(music,clap(),tb+j*beat,0.06)
    tb+=bar; k+=1
music*=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
music*=np.where(t<4.9,0.2,1.0)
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
def zap(d=0.4):
    n=int(d*SR); tt=np.arange(n)/SR; f=2400*np.exp(-tt*8)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*6)
def glass():
    n=int(0.6*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6)
    r=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,d in [(3100,9),(4700,12),(6200,14)])
    return (x*np.exp(-tt*14)*0.7+0.4*r)/1.5
def beep(f=1200,d=0.12):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*15)
def wrong():
    n=int(0.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*220*tt)+np.sin(2*np.pi*233*tt))*0.4*np.exp(-tt*3)
add(sfx,boomx(),0.0,0.65); add(sfx,zap(),0.0,0.3); add(sfx,wrong(),1.6,0.25)
for tb in [0.6,1.3,2.0,2.7,3.4,4.1]: add(sfx,thump(),tb,0.4); add(sfx,thump(),tb+0.18,0.25)
add(sfx,riser(1.4),0.6,0.15); add(sfx,glass(),2.0,0.55); add(sfx,boomx(1.0),2.0,0.35)
for i in range(6): add(sfx,zap(0.25),2.4+i*0.3,0.12)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
for i in range(12): add(sfx,beep(1000+i*60),6.0+i*0.25,0.08)
for i in range(8): add(sfx,zap(0.2),9.5+i*0.4,0.08)
add(sfx,wrong(),27.0,0.15)
for i in range(10): add(sfx,zap(0.2),37.0+i*0.5,0.07)
add(sfx,ding(),48.5,0.15); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep30/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep30/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep30/audio.wav",mix,SR)
