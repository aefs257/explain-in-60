import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(121)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=100; beat=60/bpm
chords=[[110.0,164.81,220.0,261.63],[87.31,130.81,174.61,220.0],[130.81,196.0,261.63,329.63],[98.0,146.83,196.0,246.94]]
def pad(fs,d):
    n=int(d*SR); tt=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*f*1.003*tt) for f in fs)/len(fs)
    return x*np.minimum(1,tt/0.8)*np.minimum(1,(d-tt)/0.8)
def pluck(f,d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*7)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
bar=beat*4; tb=0.0; k=0
while tb<T:
    add(music,pad(chords[k%4],bar+0.8),max(0,tb-0.4),0.12)
    for j in range(8): add(music,pluck(chords[k%4][j%4]*4),tb+j*beat/2,0.035)
    for j in range(4): add(music,kick(),tb+j*beat,0.22)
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
def beam(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*440*tt)+0.5*np.sin(2*np.pi*880.7*tt))*np.minimum(1,tt*8)*np.minimum(1,(d-tt)*4)*(0.7+0.3*np.sin(2*np.pi*9*tt))
def alarm(d=1.6):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*(660+220*(np.sin(2*np.pi*2.5*tt)>0))*tt))*0.4*np.exp(-tt*0.8)
add(sfx,boomx(),0.05,0.6); add(sfx,zap(),0.05,0.35)
for tb in [0.95,1.85,2.75,3.65]: add(sfx,thump(),tb,0.5); add(sfx,thump(),tb+0.22,0.3)
add(sfx,riser(),0.4,0.25); add(sfx,boomx(1.2),2.4,0.45); add(sfx,crack(),2.4,0.3); add(sfx,beep(),2.5,0.2)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
for i in range(8): add(sfx,pop(),8.0+i*0.6,0.18)
add(sfx,whoosh(1.2),16.0,0.12)
add(sfx,beam(2.5),25.5,0.12); add(sfx,zap(),28.0,0.2)
add(sfx,alarm(),36.5,0.08); add(sfx,boomx(1.2),34.3,0.3)
add(sfx,ding(),54.6,0.18)
info=json.load(open("ep12/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep12/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep12/audio.wav",mix,SR)
