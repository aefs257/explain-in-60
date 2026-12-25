import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(261)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=84; beat=60/bpm
prog=[[174.61,220.0,261.63,329.63],[146.83,174.61,220.0,261.63],[164.81,196.0,246.94,293.66],[130.81,164.81,196.0,246.94]]
def ep(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*3))*np.exp(-tt*1.4)*(1+0.15*np.sin(2*np.pi*4*tt))
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+70*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def snr():
    n=int(0.2*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*18)
def hat():
    n=int(0.05*SR); x=rng.standard_normal(n); x=x-lp(x,0.5); return x*np.exp(-np.arange(n)/SR*60)
bar=beat*4; tb=0.0; k=0
while tb<T:
    ch=prog[k%4]
    for f in ch: add(music,ep(f,bar),tb,0.04)
    add(music,ep(ch[0]/2,bar),tb,0.06)
    for j in range(4):
        add(music,kick(),tb+j*beat,0.18 if j in (0,2) else 0)
        if j in (1,3): add(music,snr(),tb+j*beat,0.05)
        add(music,hat(),tb+j*beat+beat*0.66,0.03)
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
def yawn(d=1.8):
    n=int(d*SR); tt=np.arange(n)/SR; f0=220-90*(tt/d)
    src=sum(np.sin(2*np.pi*np.cumsum(f0*h)/SR)/h for h in range(1,8))
    nz=lp(rng.standard_normal(n),0.3)*0.4
    env=np.sin(np.pi*tt/d)**1.5
    return lp(src*0.6+nz,0.25)*env
def pop2():
    n=int(0.2*SR); tt=np.arange(n)/SR; f=300+900*np.exp(-tt*40); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*25)
def ping(f=1568):
    n=int(0.6*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*6)
def wind(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.05); return x/np.max(np.abs(x))*np.sin(np.pi*tt/d)
add(sfx,boomx(),0.05,0.6); add(sfx,yawn(2.2),0.2,0.35)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,riser(1.6),0.8,0.15); add(sfx,pop2(),2.5,0.4); add(sfx,boomx(1.0),2.5,0.3); add(sfx,yawn(1.5),2.7,0.2)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
for i in range(5): add(sfx,ping(1046.5),7.0+i*0.3,0.08)
add(sfx,yawn(1.4),9.5,0.15)
add(sfx,ping(784),20.0,0.12)
add(sfx,ping(659.25),28.0,0.12); add(sfx,ping(523.25),29.0,0.12)
add(sfx,wind(2.0),38.0,0.15)
for i in range(4): add(sfx,yawn(1.0),46.0+i*0.7,0.08)
add(sfx,ding(),54.6,0.18)
info=json.load(open("ep26/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep26/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep26/audio.wav",mix,SR)
