import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(11)
def lp(x,a):
    y=np.empty_like(x); acc=0.0
    av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# dark pad: A minor with a tense minor 2nd shimmer, very low & wide
for k,f in enumerate([55.0,82.41,110.0,130.81,164.81,233.08]):
    lfo=0.55+0.45*np.sin(2*np.pi*(0.04+0.011*k)*t+k*1.7)
    for det in (-0.25,0.25):
        ph=2*np.pi*(f+det)*t
        music+=0.045*lfo*(np.sin(ph)+0.2*np.sin(2*ph))
# slow "whale" glide motif every 10 s
for s0 in [6,16,26,36,46]:
    n=int(3.5*SR); tt=np.arange(n)/SR; f=220*2**(np.sin(np.pi*tt/3.5)*0.42)
    sig=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/3.5)**2
    add(music,sig,s0,0.05)
music*=np.minimum(1,t/1.5)*np.minimum(1,(T-t)/1.2)
# reveal sting per creature: riser then soft boom + glassy chime
reveals=[5,15,25,35,45]
def riser(d=1.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.05+0.3*tt/d)
    return x/np.max(np.abs(x))*(tt/d)**2
def boom():
    n=int(2*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(40+50*np.exp(-tt*6))*tt)*np.exp(-tt*2.2)
def chime(f=880):
    n=int(2.5*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+0.5*np.sin(2*np.pi*f*2.76*tt))*np.exp(-tt*2.5)
for r,f in zip(reveals,[880,740,660,988,587]):
    add(sfx,riser(),r-1.0,0.18); add(sfx,boom(),r,0.5); add(sfx,chime(f),r+0.05,0.07)
# twist hit and outro tail
add(sfx,riser(1.4),51.6,0.25); add(sfx,boom(),53.0,0.7); add(sfx,chime(1046),53.05,0.09)
# hook: deep heartbeat
def thump():
    n=int(0.35*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(55+40*np.exp(-tt*30))*tt)*np.exp(-tt*9)
for tb in [0.4,1.6,2.8,3.9]:
    add(sfx,thump(),tb,0.45); add(sfx,thump(),tb+0.22,0.28)
# sparse bubbles
def bubble():
    n=int(0.05*SR); tt=np.arange(n)/SR; f=500+2500*tt/0.05
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*60)
tb=0.5
while tb<59: add(sfx,bubble(),tb,0.06); tb+=rng.uniform(0.6,2.2)
info=json.load(open("ep02/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep02/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep02/audio.wav",mix,SR)
