import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(201)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=108; beat=60/bpm
bassn=[110.0,110.0,130.81,98.0,87.31,87.31,98.0,82.41]
def bsyn(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*f*tt))*0.6+np.sin(2*np.pi*f*tt); return lp(x*np.exp(-tt*4),0.08)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def snr():
    n=int(0.2*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*18)
def tk(hi=True):
    n=int(0.03*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(2400 if hi else 1800)*tt)*np.exp(-tt*150)
def stab(fs,d=0.25):
    n=int(d*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt) for f in fs)/len(fs)*np.exp(-tt*10)
bar=beat*4; tb=0.0; k=0
while tb<T:
    for j in range(8):
        add(music,bsyn(bassn[(k*8+j)%8]/2*2,beat/2),tb+j*beat/2,0.08)
        add(music,tk(j%2==0),tb+j*beat/2,0.04)
    add(music,kick(),tb,0.22); add(music,kick(),tb+2.5*beat,0.18)
    add(music,snr(),tb+beat,0.06); add(music,snr(),tb+3*beat,0.06)
    if k%2==0: add(music,stab([440.0,523.25,659.25]),tb+1.5*beat,0.05)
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
def alarm(d=1.4):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*2000*tt)*(np.sin(2*np.pi*22*tt)>0)+0.5*np.sin(2*np.pi*2600*tt)*(np.sin(2*np.pi*22*tt)<0))*np.minimum(1,(d-tt)*5)*0.5
def rip(d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)*(rng.random(n)<0.3); x=x-lp(x,0.4); return x*np.sin(np.pi*tt/d)
def ping(f=1568):
    n=int(0.4*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*8)
def ahh(d=1.5):
    n=int(d*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt) for f in [523.25,659.25,783.99])/3*np.sin(np.pi*tt/d)
def drone(d=4.0):
    n=int(d*SR); tt=np.arange(n)/SR; f=80+60*tt/d; return np.sin(2*np.pi*np.cumsum(f)/SR)*(tt/d)*np.minimum(1,(d-tt)*4)
add(sfx,boomx(),0.05,0.6); add(sfx,alarm(2.2),0.05,0.18)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,riser(1.8),0.6,0.15); add(sfx,rip(),2.5,0.5); add(sfx,boomx(1.0),2.5,0.35)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
for i in range(4): add(sfx,ping(1318.5),17.0+i*0.5,0.15)
add(sfx,ahh(),19.2,0.12)
add(sfx,ping(659.25),27.0,0.12); add(sfx,ping(523.25),28.6,0.12)
add(sfx,ahh(1.0),35.0,0.1); add(sfx,drone(5.0),37.0,0.15); add(sfx,alarm(0.8),42.5,0.1)
for i in range(4): add(sfx,pop(),46.0+i*0.5,0.18)
add(sfx,ding(),49.5,0.15); add(sfx,ding(),54.6,0.18)
info=json.load(open("ep20/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep20/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep20/audio.wav",mix,SR)
