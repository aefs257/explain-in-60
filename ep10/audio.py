import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(101)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# detective: walking bass in G minor, brushed hats, vibraphone stabs
bpm=96; beat=60/bpm
walk=[98.0,116.54,130.81,146.83,155.56,146.83,130.81,116.54]
def pl(f,d,dec=4):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.25*np.sin(4*np.pi*f*tt))*np.exp(-tt*dec)
def vib(f,d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*2.5)*(1+0.3*np.sin(2*np.pi*6*tt))
def brush():
    n=int(0.12*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*20)
b=0; tb=0.0
while tb<T-0.4:
    add(music,pl(walk[b%8],beat*0.9),tb,0.22)
    add(music,brush(),tb+beat*0.66,0.04)
    if b%8==0:
        for f in [392.0,466.16,587.33]: add(music,vib(f),tb,0.035)
    if b%8==4:
        for f in [369.99,440.0,523.25]: add(music,vib(f),tb,0.035)
    tb+=beat; b+=1
music*=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
music*=np.where(t<4.8,0.25,1.0)
def whoosh(d=0.6):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.1)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def stamp():
    n=int(0.4*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.3)*np.exp(-tt*25)
    return x/np.max(np.abs(x))+0.6*np.sin(2*np.pi*(70+60*np.exp(-tt*30))*tt)*np.exp(-tt*12)
def scan(d=1.5):
    n=int(d*SR); tt=np.arange(n)/SR; f=600+900*tt/d
    return 0.5*np.sin(2*np.pi*np.cumsum(f)/SR)*(0.5+0.5*np.sign(np.sin(2*np.pi*12*tt)))*np.sin(np.pi*tt/d)
def zoom(d=0.8):
    n=int(d*SR); tt=np.arange(n)/SR; f=200+1200*(tt/d)**2
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d)
def dun():
    n=int(2.0*SR); tt=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*tt) for f in [98.0,116.54,146.83])*np.exp(-tt*1.5)/3
for s in [5.0,13.7,24.2,33.7,41.7,53.7]: add(sfx,whoosh(),s-0.3,0.12)
def thump():
    n=int(0.35*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(55+40*np.exp(-tt*30))*tt)*np.exp(-tt*9)
def drip():
    n=int(0.25*SR); tt=np.arange(n)/SR; f=1800-1300*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*22)
def boomx(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(34+50*np.exp(-tt*5))*tt)*np.exp(-tt*1.6)
for tb in [0.05,0.95,1.85,2.75,3.65]:
    add(sfx,thump(),tb,0.5); add(sfx,thump(),tb+0.22,0.3)
add(sfx,boomx(),0.05,0.55)
for d_ in [2.6,3.4,4.1]: add(sfx,drip(),d_,0.35)
add(sfx,dun(),3.1,0.3)
add(sfx,zoom(),9.5,0.12)
for s in [13.8,24.3,33.8]: add(sfx,stamp(),s,0.3)
add(sfx,scan(),26.5,0.08)
add(sfx,dun(),41.8,0.4)
info=json.load(open("ep10/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep10/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep10/audio.wav",mix,SR)
