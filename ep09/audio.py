import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(91)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# music-box waltz in E major, 3/4 at 90 bpm, celesta-like + soft pad
bpm=90; beat=60/bpm
mel=[659.25,830.61,987.77,1318.51,987.77,830.61, 740.0,880.0,1108.73,1479.98,1108.73,880.0, 622.25,739.99,987.77,1244.51,987.77,739.99, 659.25,830.61,987.77,1318.51,1244.51,987.77]
def bell(f,d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*f*2.0*tt)+0.2*np.sin(2*np.pi*f*3.01*tt))*np.exp(-tt*4)
tb=0; k=0
while tb<T-1: add(music,bell(mel[k%len(mel)]),tb,0.035); tb+=beat/2; k+=1
for kk,f in enumerate([164.81,207.65,246.94,329.63]):
    music+=0.03*(0.5+0.5*np.sin(2*np.pi*0.06*t+kk))*np.sin(2*np.pi*f*t)
music*=np.minimum(1,t/1.5)*np.minimum(1,(T-t)/1.5)
music*=np.where(t<4.6,0.3,1.0)
wind=lp(rng.standard_normal(N),0.02); wind=wind/np.max(np.abs(wind))*(0.5+0.5*np.sin(2*np.pi*0.07*t))
sfx+=0.06*wind
def sparkle():
    n=int(0.8*SR); tt=np.arange(n)/SR; out=np.zeros(n)
    for f in [2637,3136,3520,4186]: out+=np.sin(2*np.pi*f*tt)*np.exp(-tt*8)*rng.uniform(0.3,1)
    return out
def whoosh(d=0.7):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.08)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def crunch():
    n=int(0.5*SR); x=rng.standard_normal(n)*(rng.random(n)<0.2); x=lp(x,0.4); return x/np.max(np.abs(x))*np.exp(-np.arange(n)/SR*5)
for s in [4.8,15.2,24.2,35.2,45.2,54.7]: add(sfx,whoosh(),s-0.35,0.12)
for s in [7.5,9.5,27.0,30.0,47.5,48.5]: add(sfx,sparkle(),s,0.06)
def thump():
    n=int(0.35*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(55+40*np.exp(-tt*30))*tt)*np.exp(-tt*9)
def boomx(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(34+50*np.exp(-tt*5))*tt)*np.exp(-tt*1.6)
def stampx():
    n=int(0.4*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.3)*np.exp(-tt*25)
    return x/np.max(np.abs(x))+0.6*np.sin(2*np.pi*(70+60*np.exp(-tt*30))*tt)*np.exp(-tt*12)
def shatter():
    n=int(1.2*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.5)
    out=x*np.exp(-tt*9)*0.8
    for f in [3520,4186,4699,5274,3951]:
        st=rng.uniform(0,0.4); o=np.sin(2*np.pi*f*(tt-st))*np.exp(-np.maximum(0,tt-st)*10)*(tt>st)
        out+=0.4*o
    return out
add(sfx,boomx(),0.02,0.6)
for tb in [0.05,0.95,1.85,2.75,3.65]: add(sfx,thump(),tb,0.4); add(sfx,thump(),tb+0.22,0.25)
add(sfx,stampx(),1.6,0.35)
add(sfx,shatter(),2.2,0.3)
add(sfx,sparkle(),3.0,0.08)
add(sfx,crunch(),16.5,0.25); add(sfx,crunch(),17.3,0.2)
info=json.load(open("ep09/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep09/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep09/audio.wav",mix,SR)
