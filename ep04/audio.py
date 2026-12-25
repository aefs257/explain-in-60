import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(31)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# noir-ish minor groove: D minor, 88 bpm, walking bass + soft stabs + hats
bpm=88; beat=60/bpm
bassline=[73.42,87.31,98.0,110.0, 116.54,110.0,98.0,87.31]
stab=[[293.66,349.23,440.0],[261.63,329.63,392.0],[233.08,293.66,349.23],[220.0,277.18,329.63]]
def pluck(f,d=0.4,dec=8):
    n=int(d*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*np.exp(-tt*dec)
def hat():
    n=int(0.05*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*80)
b=0; tb=0.0
while tb<T-0.4:
    add(music,pluck(bassline[b%8],beat*0.95,3),tb,0.25)
    if b%2==1: add(music,hat(),tb+beat/2,0.05)
    add(music,hat(),tb,0.03)
    if b%4==0:
        for f in stab[(b//4)%4]: add(music,pluck(f,0.6,4),tb,0.04)
    tb+=beat; b+=1
env=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
music*=env
def lp_noise(d,a): 
    n=int(d*SR); return lp(rng.standard_normal(n),a)
def boom(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(38+45*np.exp(-tt*5))*tt)*np.exp(-tt*2)
def whoosh(d=0.6):
    x=lp_noise(d,0.1)*np.sin(np.linspace(0,np.pi,int(d*SR)))**2; return x/np.max(np.abs(x))
def siren(d=2.4):
    n=int(d*SR); tt=np.arange(n)/SR; f=750+250*np.sin(2*np.pi*1.2*tt)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,tt*4)*np.minimum(1,(d-tt)*4)
def horn(f=330,d=0.35):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*f*tt))*0.4*np.exp(-tt*3)
def ching():
    n=int(1.2*SR); tt=np.arange(n)/SR
    bell=(np.sin(2*np.pi*2093*tt)+0.6*np.sin(2*np.pi*2637*tt))*np.exp(-tt*5)
    clk=lp_noise(0.06,0.5); out=bell.copy(); out[:len(clk)]+=clk*2; return out
def coin():
    n=int(0.35*SR); tt=np.arange(n)/SR; f=np.where(tt<0.08,988,1319)
    return np.sin(2*np.pi*f*tt)*np.exp(-tt*6)
def drop(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f=900*np.exp(-tt*2.2)+80
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*1.5)
for s in [4.9,14.8,26.8,35.7,46.5,55.2]: add(sfx,whoosh(),s-0.3,0.17)
add(sfx,boom(),0.4,0.5)
add(sfx,drop(),9.6,0.12); add(sfx,boom(),10.6,0.55)          # gold crash
add(sfx,siren(),17.0,0.07); add(sfx,horn(),19.6,0.08); add(sfx,horn(392),20.0,0.07); add(sfx,horn(294),21.8,0.08)
add(sfx,coin(),29.5,0.12)                                       # "Big Friday" fizzle
add(sfx,ching(),41.0,0.14); add(sfx,coin(),41.5,0.1)           # red->black ink
add(sfx,boom(),46.5,0.6)                                        # twist
add(sfx,ching(),56.5,0.12)
info=json.load(open("ep04/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep04/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep04/audio.wav",mix,SR)
