import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(111)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=112; beat=60/bpm
arp=[329.63,392.0,493.88,587.33, 293.66,369.99,440.0,587.33, 261.63,329.63,392.0,523.25, 246.94,311.13,369.99,493.88]
bass=[82.41,73.42,65.41,61.74]
def pluck(f,d=0.35):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.3*np.sign(np.sin(2*np.pi*f*tt)))*np.exp(-tt*11)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(50+90*np.exp(-tt*35))*tt)*np.exp(-tt*10)
def hat():
    n=int(0.05*SR); x=rng.standard_normal(n); x=x-lp(x,0.4); return x*np.exp(-np.arange(n)/SR*60)
def bs(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.minimum(1,tt*40)*np.exp(-tt*1.2)
step=beat/2; k=0; tb=0.0
while tb<T-0.4:
    add(music,pluck(arp[k%16]),tb,0.07)
    if k%2==0: add(music,kick(),tb,0.32 if (k//2)%2==0 else 0.0)
    if k%2==1: add(music,hat(),tb,0.05)
    if k%4==0: add(music,bs(bass[(k//4)%4],beat*1.9),tb,0.16)
    tb+=step; k+=1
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
# hook
add(sfx,boomx(),0.05,0.55); add(sfx,crack(),0.05,0.6); add(sfx,crack(),0.12,0.4)
for tb in [0.95,1.85,2.75,3.65]: add(sfx,thump(),tb,0.5); add(sfx,thump(),tb+0.22,0.3)
add(sfx,riser(),2.4,0.25)
add(sfx,crack(),2.0,0.45); add(sfx,pop(),2.05,0.4)
add(sfx,boomx(1.2),4.6,0.3)
for s in [5.0,14.2,25.2,34.2,42.2,53.7]: add(sfx,whoosh(),s-0.3,0.12)
# body
add(sfx,crack(),19.6,0.5); add(sfx,pop(),19.65,0.45)
for i in range(10): add(sfx,beep() if i%3==0 else tick(),26.0+i*0.25,0.12)
add(sfx,pop(),29.0,0.4)
for i in range(16): add(sfx,tick(),35.0+i*0.45,0.12)
add(sfx,ding(),46.5,0.18); add(sfx,ding(),49.5,0.22)
info=json.load(open("ep11/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep11/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep11/audio.wav",mix,SR)
