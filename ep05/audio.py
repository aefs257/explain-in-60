import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(41)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# space pad: E minor 9, slow filter sweep + shimmering arpeggio
for k,f in enumerate([82.41,123.47,164.81,196.0,246.94,369.99]):
    lfo=0.5+0.5*np.sin(2*np.pi*(0.03+0.01*k)*t+k)
    for det in (-0.4,0.4):
        ph=2*np.pi*(f+det)*t; music+=0.04*lfo*(np.sin(ph)+0.15*np.sin(2*ph))
arp=[659.25,783.99,987.77,1174.66,987.77,783.99]
def blip(f,d=0.25):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*14)
tb=0; k=0
while tb<T-0.5:
    add(music,blip(arp[k%6]),tb,0.03); tb+=0.25; k+=1
# tension pulse from 33s, ticking clock
for tb in np.arange(33.2,53.5,0.5): add(music,blip(1760,0.05),tb,0.05)
music*=np.minimum(1,t/1.5)*np.minimum(1,(T-t)/1.2)
def whoosh(d=0.7):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.08)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def alarm(d=1.6):
    n=int(d*SR); tt=np.arange(n)/SR; f=np.where((tt*3)%1<0.5,880,660)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*0.6*np.minimum(1,(d-tt)*5)
def rumble(d=4.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.02)
    return x/np.max(np.abs(x))*np.minimum(1,tt/1.5)*np.minimum(1,(d-tt)*1.5)
def boom(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(36+40*np.exp(-tt*5))*tt)*np.exp(-tt*1.8)
def radio(d=0.4):
    n=int(d*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*0.4*np.exp(-np.arange(n)/SR*4)
def dock():
    n=int(0.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*220*tt)+np.sin(2*np.pi*330*tt))*np.exp(-tt*10)
for s in [5.0,14.2,24.2,33.2,43.7,53.7]: add(sfx,whoosh(),s-0.35,0.16)
add(sfx,alarm(),0.3,0.08); add(sfx,boom(),0.3,0.4)
add(sfx,radio(),24.3,0.25); add(sfx,radio(),27.5,0.2)
add(sfx,dock(),38.8,0.25)
add(sfx,rumble(),45.5,0.35); add(sfx,boom(),49.3,0.6)
for s in [6.0,10.0]: add(sfx,blip(1568,0.4),s,0.1)
info=json.load(open("ep05/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep05/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep05/audio.wav",mix,SR)
