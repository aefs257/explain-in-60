import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(71)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# upbeat pop: F major, 112 bpm, kick/clap/bass + bright plucks
bpm=112; beat=60/bpm
chords=[[349.23,440.0,523.25],[293.66,349.23,440.0],[233.08,293.66,349.23],[261.63,329.63,392.0]]
bass=[87.31,73.42,58.27,65.41]
def pl(f,d=0.25,dec=10):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*np.exp(-tt*dec)
def kick():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(50+90*np.exp(-tt*35))*tt)*np.exp(-tt*12)
def clap():
    n=int(0.12*SR); x=rng.standard_normal(n); x=x-lp(x,0.2); return x*np.exp(-np.arange(n)/SR*30)
b=0; tb=0.0
while tb<T-0.3:
    ci=(b//4)%4
    add(music,kick(),tb,0.22)
    if b%2==1: add(music,clap(),tb,0.07)
    add(music,pl(bass[ci],beat*0.9,4),tb,0.18)
    for k,f in enumerate(chords[ci]): add(music,pl(f*2,0.18,14),tb+beat/2+k*0.03,0.03)
    tb+=beat; b+=1
env=np.minimum(1,t/0.8)*np.minimum(1,(T-t)/1.2)
env*=np.where((t>39)&(t<51),0.55,1.0)   # dreamy dip for dopamine section
music*=env
for k,f in enumerate([261.63,329.63,392.0,493.88]):
    music+=np.where((t>39)&(t<51),0.03,0)*np.sin(2*np.pi*f*t)*(0.5+0.5*np.sin(2*np.pi*0.3*t+k))
def whoosh(d=0.6):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.1)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def ching():
    n=int(1.2*SR); tt=np.arange(n)/SR
    b_=(np.sin(2*np.pi*2093*tt)+0.6*np.sin(2*np.pi*2637*tt))*np.exp(-tt*5)
    c=lp(rng.standard_normal(int(0.06*SR)),0.5); o=b_.copy(); o[:len(c)]+=c*2; return o
def tick():
    n=int(0.04*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*2400*tt)*np.exp(-tt*120)
def pop(f=900):
    n=int(0.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*(1+3*tt)*tt)*np.exp(-tt*35)
def buzz(d=1.6):
    n=int(d*SR); tt=np.arange(n)/SR; f=300+500*tt/d
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d)*0.6
def scratch():
    n=int(0.35*SR); x=rng.standard_normal(n); x=x-lp(x,0.15); return x*np.sin(np.linspace(0,np.pi,n))
for s in [4.8,17.2,28.2,39.2,51.2]: add(sfx,whoosh(),s-0.3,0.15)
add(sfx,ching(),0.4,0.15)
add(sfx,pop(),8.0,0.15); add(sfx,ching(),10.5,0.12)
add(sfx,scratch(),20.5,0.2); add(sfx,ching(),22.5,0.12)
for s in np.arange(30.5,38.5,0.5): add(sfx,tick(),s,0.18)
add(sfx,buzz(),42.0,0.12); add(sfx,buzz(),45.5,0.1)
add(sfx,ching(),54.0,0.12)
info=json.load(open("ep07/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep07/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep07/audio.wav",mix,SR)
