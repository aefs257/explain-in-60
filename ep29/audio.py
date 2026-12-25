import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(291)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=100; beat=60/bpm
chords=[[146.83,174.61,220.0,261.63],[116.54,146.83,174.61,220.0],[130.81,164.81,196.0,246.94],[110.0,138.59,164.81,220.0]]
def pad(fs,d):
    n=int(d*SR); tt=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*f*1.004*tt) for f in fs)/len(fs)
    return x*np.minimum(1,tt/0.8)*np.minimum(1,np.maximum(0,d-tt)/0.8)*(0.8+0.2*np.sin(2*np.pi*0.3*tt))
def mar(f,d=0.45):
    n=int(d*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*30))*np.exp(-tt*9)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+70*np.exp(-tt*35))*tt)*np.exp(-tt*9)
pat=[0,2,1,3,2,0,3,1]
bar=beat*4; tb=0.0; k=0
while tb<T:
    add(music,pad(chords[k%4],bar+0.8),max(0,tb-0.4),0.11)
    for j in range(8): add(music,mar(chords[k%4][pat[j]]*2),tb+j*beat/2,0.05)
    for j in (0,2): add(music,kick(),tb+j*beat,0.2)
    tb+=bar; k+=1
music*=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
music*=np.where(t<4.9,0.2,1.0)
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
def whine(d=2.0,f0=620):
    n=int(d*SR); tt=np.arange(n)/SR; f=f0+40*np.sin(2*np.pi*7*tt)+60*np.sin(2*np.pi*0.7*tt)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5+np.sin(2*np.pi*np.cumsum(2*f)/SR)*0.3
    return lp(x,0.4)*(0.6+0.4*np.sin(2*np.pi*1.3*tt))*np.minimum(1,tt*8)*np.minimum(1,(d-tt)*8)
def slap():
    n=int(0.3*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-tt*30)+0.6*np.sin(2*np.pi*(150+200*np.exp(-tt*40))*tt)*np.exp(-tt*15)
def ping(f=1568):
    n=int(0.4*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*8)
add(sfx,boomx(),0.0,0.65); add(sfx,whine(2.0),0.0,0.22)
for tb in [0.6,1.3,2.0,2.7,3.4,4.1]: add(sfx,thump(),tb,0.4); add(sfx,thump(),tb+0.18,0.25)
add(sfx,riser(1.4),0.6,0.15); add(sfx,slap(),2.0,0.6); add(sfx,boomx(1.0),2.0,0.35)
add(sfx,whine(1.6,700),2.6,0.15)
for s_ in [5.0,14.2,24.2,34.2,44.7,53.7]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,whine(3.0),8.5,0.1)
for i in range(6): add(sfx,ping(1046.5),16.0+i*0.35,0.08)
add(sfx,whine(2.5,560),17.5,0.1)
add(sfx,ping(784),28.0,0.12); add(sfx,ding(),30.0,0.14)
add(sfx,ping(523.25),38.0,0.12)
add(sfx,whine(1.5),47.0,0.08); add(sfx,slap(),48.6,0.4); add(sfx,ding(),50.0,0.15)
add(sfx,whine(1.2),58.6,0.12)
info=json.load(open("ep29/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep29/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep29/audio.wav",mix,SR)
