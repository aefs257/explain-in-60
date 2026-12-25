import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(191)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=96; beat=60/bpm
prog=[[130.81,164.81,196.0],[110.0,130.81,164.81],[87.31,110.0,130.81],[98.0,123.47,146.83]]
mel=[659.25,587.33,523.25,587.33,659.25,783.99,659.25,587.33,523.25,493.88,440.0,493.88]
def mbox(f,d=0.9):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.35*np.sin(2*np.pi*3.01*f*tt)*np.exp(-tt*6))*np.exp(-tt*3.5)
def pno(f,d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.4*np.sin(4*np.pi*f*tt))*np.exp(-tt*2.5)
def tk(hi=True):
    n=int(0.03*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(2400 if hi else 1800)*tt)*np.exp(-tt*150)
bar=beat*3; tb=0.0; k=0; m=0
while tb<T:
    ch=prog[k%4]
    add(music,pno(ch[0]/2,bar),tb,0.09)
    for j in (1,2):
        for f in ch[1:]: add(music,pno(f,beat),tb+j*beat,0.035)
    for j in range(3):
        add(music,mbox(mel[m%len(mel)]),tb+j*beat,0.05); m+=1
        add(music,tk(j%2==0),tb+j*beat,0.05)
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
def glass():
    n=int(0.6*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6)
    r=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,d in [(3100,9),(4700,12),(6200,14)])
    return (x*np.exp(-tt*14)*0.7+0.4*r)/1.5
def sand(d):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.4); return x*np.minimum(1,tt/0.2)*np.minimum(1,(d-tt)/0.3)*0.5
def ping(f=1568):
    n=int(0.6*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*6)
add(sfx,boomx(),0.05,0.6); add(sfx,glass(),0.05,0.3)
for i in range(24): add(sfx,tk(i%2==0),0.1+i*0.12*(1-i/40),0.3)
for tb in [0.9,1.8,2.7,3.6]: add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.2,0.28)
add(sfx,sand(4.5),0.4,0.12); add(sfx,riser(1.8),0.8,0.15)
add(sfx,glass(),2.5,0.45); add(sfx,boomx(1.0),2.5,0.35)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,ping(1046.5),7.5,0.12); add(sfx,ping(784),10.5,0.12)
for i in range(6): add(sfx,ping(1318.5),16.5+i*0.5,0.07)
for i in range(8): add(sfx,ping(1046.5*2**(i/12*3)),25.2+i*0.35,0.07)
for i in range(6): add(sfx,tk(),29.5+i*0.5,0.15)
add(sfx,whoosh(1.2),36.5,0.15); add(sfx,ding(),40.0,0.14)
for i in range(3): add(sfx,ping(1568),46.0+i*1.0,0.1)
add(sfx,ding(),54.6,0.18)
info=json.load(open("ep19/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep19/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep19/audio.wav",mix,SR)
