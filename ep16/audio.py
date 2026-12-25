import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(161)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=90; beat=60/bpm
prog=[[130.81,164.81,196.0,246.94],[110.0,130.81,164.81,196.0],[87.31,130.81,174.61,220.0],[98.0,123.47,146.83,196.0]]
def gtr(f,d=0.8):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.5*np.sin(4*np.pi*f*tt)*np.exp(-tt*5)+0.2*np.sin(6*np.pi*f*tt)*np.exp(-tt*8))*np.exp(-tt*4)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+70*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def shk():
    n=int(0.08*SR); x=rng.standard_normal(n); x=x-lp(x,0.5); return x*np.exp(-np.arange(n)/SR*40)
waves=lp(rng.standard_normal(N),0.03); waves=waves/np.max(np.abs(waves))*(0.6+0.4*np.sin(2*np.pi*t/7.0)**2)
music+=waves*0.05
bar=beat*4; tb=0.0; k=0
pat=[0,2,1,3,2,1,3,2]
while tb<T:
    ch=prog[k%4]
    for j in range(8): add(music,gtr(ch[pat[j]]*2),tb+j*beat/2,0.05)
    add(music,gtr(ch[0]/2,1.6),tb,0.08)
    for j in range(4):
        add(music,kick(),tb+j*beat,0.2 if j%2==0 else 0.0); add(music,shk(),tb+j*beat+beat/2,0.04)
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
def crunch(d=1.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)*(rng.random(n)<0.08); x=x-lp(x,0.3); return x*np.exp(-tt*2)*3
def rain(d=5.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.2); return x*np.minimum(1,tt)*np.minimum(1,(d-tt))*0.6
def river(d=4.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.08); return x/np.max(np.abs(x))*np.sin(np.pi*tt/d)
def sizzle(d=2.5):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.7); return x*np.sin(np.pi*tt/d)*0.5
def rumble(d=3.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.004); return x/np.max(np.abs(x))*np.sin(np.pi*tt/d)
add(sfx,boomx(),0.05,0.6); add(sfx,crunch(1.4),0.05,0.35)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,riser(2.0),1.0,0.18); add(sfx,boomx(1.2),2.6,0.35); add(sfx,crunch(1.0),2.6,0.3)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,rain(6.0),5.2,0.1); add(sfx,crunch(1.0),10.5,0.2)
add(sfx,river(5.0),14.5,0.12)
add(sfx,sizzle(3.0),25.0,0.06)
add(sfx,river(3.5),38.0,0.08); add(sfx,rain(3.0),36.0,0.06)
add(sfx,rumble(3.0),45.0,0.35); add(sfx,boomx(1.0),45.5,0.25)
add(sfx,ding(),50.0,0.14); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep16/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep16/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep16/audio.wav",mix,SR)
