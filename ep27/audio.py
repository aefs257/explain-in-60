import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(271)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=104; beat=60/bpm
prog=[[146.83,174.61,220.0],[130.81,164.81,196.0],[116.54,146.83,174.61],[110.0,138.59,164.81]]
def pizz(f,d=0.3):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.5*np.sin(4*np.pi*f*tt)+0.25*np.sin(6*np.pi*f*tt))*np.exp(-tt*14)
def tk(hi=True):
    n=int(0.04*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(2600 if hi else 1900)*tt)*np.exp(-tt*120)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def bs(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.minimum(1,tt*40)*np.exp(-tt*1.5)
bar=beat*4; tb=0.0; k=0
while tb<T:
    ch=prog[k%4]
    for j in range(8): add(music,pizz(ch[[0,1,2,1,0,2,1,2][j]]*2),tb+j*beat/2,0.06)
    for j in range(4): add(music,tk(j%2==0),tb+j*beat,0.09); 
    add(music,kick(),tb,0.25); add(music,kick(),tb+2*beat,0.2)
    add(music,bs(ch[0]/2,bar),tb,0.14)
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
def creak(d=0.9):
    n=int(d*SR); tt=np.arange(n)/SR; f=180+120*np.sin(2*np.pi*1.3*tt)+40*np.sin(2*np.pi*23*tt)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(0.5+0.5*np.sin(2*np.pi*31*tt)); return lp(x,0.2)*np.sin(np.pi*tt/d)
def slam():
    n=int(0.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*(70+90*np.exp(-tt*30))*tt)+0.6*lp(rng.standard_normal(n),0.25))*np.exp(-tt*10)
def glass():
    n=int(0.6*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6)
    r=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,d in [(3100,9),(4700,12),(6200,14)])
    return (x*np.exp(-tt*14)*0.7+0.4*r)/1.5
def step():
    n=int(0.12*SR); tt=np.arange(n)/SR; return lp(rng.standard_normal(n),0.15)*np.exp(-tt*35)*3
def drawer(d=0.6):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.5); out=x*0.3*np.minimum(1,tt*10)*(tt<d-0.1)
    k=int((d-0.1)*SR); out[k:]+=np.sin(2*np.pi*120*tt[:n-k])*np.exp(-tt[:n-k]*30); return out
def boing(d=0.6):
    n=int(d*SR); tt=np.arange(n)/SR; f=300+200*np.sin(2*np.pi*12*tt)*np.exp(-tt*4); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)
def ping(f=1568):
    n=int(0.6*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*6)
add(sfx,boomx(),0.05,0.6); add(sfx,slam(),0.05,0.5); add(sfx,creak(),0.3,0.2)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,riser(1.6),0.8,0.15); add(sfx,glass(),2.5,0.45); add(sfx,boomx(1.0),2.5,0.3)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
for i in range(8): add(sfx,step(),7.0+i*0.45,0.25)
for i in range(6): add(sfx,step(),16.0+i*0.45,0.25)
add(sfx,boing(),19.0,0.2)
add(sfx,drawer(),27.5,0.3); add(sfx,ping(784),29.0,0.12)
add(sfx,creak(),36.0,0.15); add(sfx,boing(),40.0,0.15)
add(sfx,ping(1046.5),47.0,0.12); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep27/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep27/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep27/audio.wav",mix,SR)
