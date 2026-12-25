import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(81)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# synthwave-ish: A minor, 100 bpm, arpeggio + sub + soft snare
bpm=100; s16=60/bpm/4
arp=[220.0,261.63,329.63,440.0,329.63,261.63,220.0,261.63]
chords=[[220.0,261.63,329.63],[174.61,220.0,261.63],[196.0,246.94,293.66],[164.81,196.0,246.94]]
def pl(f,d=0.12,dec=18):
    n=int(d*SR); tt=np.arange(n)/SR; ph=2*np.pi*f*tt; return (np.sin(ph)+0.3*np.sign(np.sin(ph)))*np.exp(-tt*dec)
k=0; tb=0.0
while tb<T-0.2:
    bar=int(tb/(s16*16))%4; ch=chords[bar]
    add(music,pl(ch[k%3]*2),tb,0.03)
    if k%16==0:
        n=int(s16*16*SR); tt=np.arange(n)/SR; add(music,np.sin(2*np.pi*ch[0]/2*tt)*np.minimum(1,tt*8)*np.exp(-tt*0.5),tb,0.12)
    if k%8==4:
        n=int(0.15*SR); x=rng.standard_normal(n); x=x-lp(x,0.25); add(music,x*np.exp(-np.arange(n)/SR*25),tb,0.05)
    tb+=s16; k+=1
music*=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
# demo: engine drone 0-5 loud; 24.2-33.5 drone + its inverse fading in -> silence
eng=lp(rng.standard_normal(N),0.03)*0.6+0.4*np.sin(2*np.pi*95*t)+0.2*np.sin(2*np.pi*190*t)
eng/=np.max(np.abs(eng))
envE=np.zeros(N)
envE+=np.where(t<5,np.minimum(1,t/0.4)*np.clip((5-t)/0.6,0,1),0)
envE+=np.where((t>24.2)&(t<33.5),np.clip((t-24.2)/0.5,0,1)*np.clip((33.5-t)/0.5,0,1),0)
cancel=np.where((t>26.0)&(t<33.5),np.clip((t-26.0)/2.5,0,1),0)   # ANC ramps in
sfx+=0.32*eng*envE*(1-0.95*cancel)
# duck music during cancel demo to emphasise silence
music*=1-0.7*np.where((t>28.5)&(t<33.5),1,0)
def whoosh(d=0.6):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.1)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def blip(f,d=0.15):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*25)
def chime():
    n=int(1.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1318.5*tt)+0.5*np.sin(2*np.pi*1975.5*tt))*np.exp(-tt*3)
for s in [5.2,15.2,24.2,33.7,44.2,54.7]: add(sfx,whoosh(),s-0.3,0.14)
for s in np.arange(7.5,11.0,0.25): add(sfx,blip(1600+rng.integers(0,600)),s,0.05)
add(sfx,chime(),31.0,0.12)
# voices babble short burst for "sudden sounds"
bab=lp(rng.standard_normal(int(1.2*SR)),0.25)*(0.5+0.5*np.sin(2*np.pi*6*np.arange(int(1.2*SR))/SR))
add(sfx,bab/np.max(np.abs(bab)),38.5,0.12)
add(sfx,chime(),47.5,0.1)
info=json.load(open("ep08/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep08/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep08/audio.wav",mix,SR)
