import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(281)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=108; beat=60/bpm
riff=[587.33,698.46,880.0,698.46,587.33,698.46,1046.5,880.0]
bassn=[146.83,146.83,116.54,116.54,130.81,130.81,110.0,110.0]
def syn(f,d=0.22):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sign(np.sin(2*np.pi*f*tt))*0.4+np.sin(2*np.pi*f*tt))*np.exp(-tt*9)
def bsyn(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; return lp(np.sign(np.sin(2*np.pi*f*tt))*np.exp(-tt*4),0.12)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def clap():
    n=int(0.15*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*25)
def hat():
    n=int(0.04*SR); x=rng.standard_normal(n); x=x-lp(x,0.5); return x*np.exp(-np.arange(n)/SR*70)
bar=beat*4; tb=0.0; k=0
while tb<T:
    for j in range(8):
        add(music,syn(riff[j]),tb+j*beat/2,0.05)
        add(music,bsyn(bassn[j]/2,beat/2),tb+j*beat/2,0.08)
        add(music,hat(),tb+j*beat/2+beat/4,0.03)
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
def feedback(d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; f=2400+400*tt/d; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d)**2
def glass():
    n=int(0.6*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6)
    r=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,d in [(3100,9),(4700,12),(6200,14)])
    return (x*np.exp(-tt*14)*0.7+0.4*r)/1.5
def warp(d=0.9):
    n=int(d*SR); tt=np.arange(n)/SR; f=600*np.exp(-tt*3)+80; return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.4*np.sin(np.pi*tt/d)
def hum(d=3.0,f=70):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.5*np.sin(4*np.pi*f*tt))*np.sin(np.pi*tt/d)
def tap():
    n=int(0.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(120+300*np.exp(-tt*50))*tt)*np.exp(-tt*25)
def ping(f=1568):
    n=int(0.4*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*8)
add(sfx,boomx(),0.0,0.65); add(sfx,feedback(0.4),0.0,0.15)
for tb in [0.6,1.3,2.0,2.7,3.4,4.1]: add(sfx,thump(),tb,0.4); add(sfx,thump(),tb+0.18,0.25)
add(sfx,riser(1.4),0.6,0.15); add(sfx,glass(),2.0,0.5); add(sfx,boomx(1.0),2.0,0.35); add(sfx,warp(),2.05,0.25)
add(sfx,ping(1318.5),3.6,0.15)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,hum(3.0,65),15.0,0.2); add(sfx,tap(),24.6,0.4); add(sfx,tap(),25.0,0.35)
add(sfx,ping(880),38.0,0.12); add(sfx,ding(),41.2,0.16)
add(sfx,ding(),54.6,0.18)
info=json.load(open("ep28/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep28/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep28/audio.wav",mix,SR)
