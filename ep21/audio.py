import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(211)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=78; beat=60/bpm
prog=[[146.83,185.0,220.0,277.18],[123.47,146.83,185.0,220.0],[110.0,138.59,164.81,220.0],[130.81,164.81,196.0,246.94]]
def pad(fs,d):
    n=int(d*SR); tt=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*f*1.004*tt) for f in fs)/len(fs)
    return x*np.minimum(1,tt/0.8)*np.minimum(1,np.maximum(0,d-tt)/0.8)
def bell(f,d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*2.76*f*tt)*np.exp(-tt*6))*np.exp(-tt*3)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+70*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def hat():
    n=int(0.05*SR); x=rng.standard_normal(n); x=x-lp(x,0.5); return x*np.exp(-np.arange(n)/SR*60)
bar=beat*4; tb=0.0; k=0
pat=[3,1,2,0,3,2,1,2]
while tb<T:
    ch=prog[k%4]
    add(music,pad(ch,bar+0.6),max(0,tb-0.3),0.09)
    for j in range(8): add(music,bell(ch[pat[j]]*4),tb+j*beat/2,0.025)
    for j in range(4):
        add(music,kick(),tb+j*beat,0.18 if j in (0,2) else 0); add(music,hat(),tb+j*beat+beat/2,0.03)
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
def zap(d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; f=2400*np.exp(-tt*6)+200
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)
def fallw(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f=900*np.exp(-tt*2)+150; x=np.sin(2*np.pi*np.cumsum(f)/SR)*0.5+0.5*lp(rng.standard_normal(n),0.15)
    return x*np.sin(np.pi*tt/d)
def thud():
    n=int(0.4*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(60+60*np.exp(-tt*20))*tt)*np.exp(-tt*10)+0.3*lp(rng.standard_normal(n),0.2)*np.exp(-tt*20)
def ping(f=1568):
    n=int(0.6*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*6)
add(sfx,boomx(),0.05,0.65); add(sfx,zap(),0.05,0.4); add(sfx,thud(),0.1,0.5)
for i,tb in enumerate([0.6,1.05,1.45,1.8,2.1,2.4,2.7,3.0,3.3,3.6,3.9]): add(sfx,thump(),tb,0.45)
add(sfx,riser(1.8),0.6,0.15); add(sfx,fallw(),2.3,0.3); add(sfx,thud(),2.6,0.45); add(sfx,boomx(1.0),2.6,0.3)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
for i in range(7): add(sfx,ping(1046.5),8.0+i*0.25,0.08)
add(sfx,fallw(1.4),26.0,0.25); add(sfx,zap(),27.4,0.3); add(sfx,thud(),27.5,0.3)
add(sfx,whoosh(1.0),36.0,0.15)
for i in range(3): add(sfx,pop(),46.0+i*1.0,0.18)
add(sfx,ding(),50.5,0.15); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep21/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep21/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep21/audio.wav",mix,SR)
