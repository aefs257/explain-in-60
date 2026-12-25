import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(61)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# cinematic: low ostinato in C minor (8th notes), pad swells; softer, sadder after 44s
bpm=76; e8=60/bpm/2
seq=[65.41,65.41,77.78,65.41,98.0,65.41,77.78,87.31]
def pl(f,d=0.35,dec=6):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.4*np.sin(4*np.pi*f*tt))*np.exp(-tt*dec)
tb=0; k=0
while tb<44: add(music,pl(seq[k%8]),tb,0.12); tb+=e8; k+=1
for k2,f in enumerate([130.81,155.56,196.0,233.08]):
    lfo=0.5+0.5*np.sin(2*np.pi*0.05*t+k2)
    music+=0.035*lfo*np.sin(2*np.pi*f*t)
# sad piano-ish notes after twist
for i,(f,s) in enumerate([(523.25,44.5),(466.16,46.0),(392.0,47.5),(311.13,49.0),(349.23,51.0),(261.63,53.0),(392.0,55.0),(261.63,57.0)]):
    add(music,pl(f,2.0,1.6),s,0.08)
music*=np.minimum(1,t/1.2)*np.minimum(1,(T-t)/1.5)
def rumble(d=3.0):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.015); tt=np.arange(n)/SR
    return x/np.max(np.abs(x))*np.minimum(1,tt/0.8)*np.minimum(1,(d-tt)*1.2)
def boom(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(34+45*np.exp(-tt*5))*tt)*np.exp(-tt*1.8)
def whoosh(d=0.7):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.08)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def ping():
    n=int(2*SR); tt=np.arange(n)/SR; s=np.sin(2*np.pi*1100*tt)*np.exp(-tt*3.5)
    o=s.copy(); k=int(0.3*SR); o[k:]+=0.35*s[:n-k]; return o
def creak(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f=90+30*np.sin(2*np.pi*3*tt)
    return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.3*np.sin(np.pi*tt/d)
def crinkle(d=1.5):
    n=int(d*SR); x=rng.standard_normal(n)*(rng.random(n)<0.04); x=x-lp(x,0.4); return x*np.sin(np.pi*np.arange(n)/n)
for s in [4.8,15.2,24.2,35.2,44.2,54.7]: add(sfx,whoosh(),s-0.35,0.15)
add(sfx,boom(),0.3,0.45)
add(sfx,rumble(),7.0,0.35); add(sfx,boom(),11.5,0.5)
add(sfx,ping(),16.5,0.09); add(sfx,ping(),20.5,0.08)
add(sfx,creak(),26.5,0.1); add(sfx,ping(),29.0,0.07)
add(sfx,creak(),37.5,0.1); add(sfx,ping(),40.0,0.07)
add(sfx,crinkle(),46.5,0.25); add(sfx,crinkle(),49.0,0.2)
info=json.load(open("ep06/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep06/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep06/audio.wav",mix,SR)
