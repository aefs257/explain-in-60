import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(701)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=110; beat=60/bpm
bassn=[65.41,65.41,98.0,98.0,87.31,87.31,110.0,98.0]
def bsyn(f,d):
    n=int(d*SR); tt=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*f*tt))*0.5+np.sin(2*np.pi*f*tt); return lp(x*np.exp(-tt*5),0.1)
def kick():
    n=int(0.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(45+80*np.exp(-tt*35))*tt)*np.exp(-tt*9)
def clap():
    n=int(0.15*SR); x=rng.standard_normal(n); x=x-lp(x,0.3); return x*np.exp(-np.arange(n)/SR*25)
def hat():
    n=int(0.04*SR); x=rng.standard_normal(n); x=x-lp(x,0.5); return x*np.exp(-np.arange(n)/SR*70)
def arp(f,d=0.18):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*f*tt))*np.exp(-tt*14)*0.5
notes=[1046.5,1318.5,1568,2093,1568,1318.5,1760,1568]
bar=beat*4; tb=0.0; k=0
while tb<T:
    for j in range(8):
        add(music,bsyn(bassn[(k*2+j//4)%8],beat/2),tb+j*beat/2,0.08)
        add(music,hat(),tb+j*beat/2+beat/4,0.03)
        add(music,arp(notes[j]),tb+j*beat/2,0.02)
    for j in range(4):
        add(music,kick(),tb+j*beat,0.2)
        if j%2==1: add(music,clap(),tb+j*beat,0.06)
    tb+=bar; k+=1
music*=np.minimum(1,t/1.0)*np.minimum(1,(T-t)/1.2)
music*=np.where(t<4.9,0.2,1.0)
music*=np.where((t>34.2)&(t<35.6),0.3,1.0)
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
def zap(d=0.4):
    n=int(d*SR); tt=np.arange(n)/SR; f=2400*np.exp(-tt*8)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*6)
def glass():
    n=int(0.6*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.6)
    r=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,d in [(3100,9),(4700,12),(6200,14)])
    return (x*np.exp(-tt*14)*0.7+0.4*r)/1.5
def beep(f=1200,d=0.12):
    n=int(d*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*15)
def wrong():
    n=int(0.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*220*tt)+np.sin(2*np.pi*233*tt))*0.4*np.exp(-tt*3)
def splash(d=0.9):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.15)
    return x*np.exp(-tt*6)*(1-np.exp(-tt*200))
def boing(d=0.6):
    n=int(d*SR); tt=np.arange(n)/SR; f=200+400*np.exp(-tt*6)*(1+0.5*np.sin(2*np.pi*14*tt))
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)
def blip(f=1500):
    n=int(0.08*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*tt)*np.exp(-tt*30)
def breath(d=1.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=lp(x,0.25)-lp(x,0.03)
    return x*np.sin(np.pi*tt/d)**1.5/0.5
def poof(d=0.7):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.08)
    return x*np.exp(-tt*6)*(1-np.exp(-tt*300))*4
def wind(d=3.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.02+0.015*np.sin(2*np.pi*0.7*tt))
    return x*np.sin(np.pi*tt/d)*8
def sparkle():
    out=np.zeros(int(1.0*SR))
    for i in range(6):
        b=blip(2500+i*400)*0.6; j=int(i*0.08*SR); out[j:j+len(b)]+=b
    return out
def jet(d=3.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=lp(x,0.1)-lp(x,0.01)
    return x*np.sin(np.pi*tt/d)*3
def growl(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f=70+25*np.sin(2*np.pi*3*tt)+15*np.sin(2*np.pi*11*tt)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.6+lp(rng.standard_normal(n),0.05)*2
    return lp(x,0.15)*np.sin(np.pi*tt/d)*(0.6+0.4*np.sin(2*np.pi*5*tt))
def crunch(d=0.35):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)*(rng.random(n)<0.25); x=x-lp(x,0.4)
    return x*np.exp(-tt*8)
def heart():
    out=np.zeros(int(0.8*SR)); k=thump(); out[:len(k)]+=k; j=int(0.2*SR); out[j:j+len(k)]+=0.7*k; return out
def hum(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*120*tt))*0.3+np.sin(2*np.pi*60*tt)
    return lp(x,0.2)*np.minimum(1,tt/0.1)*np.minimum(1,(d-tt)/0.1)
def sizzle(d=1.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n)*(rng.random(n)<0.3); x=x-lp(x,0.6)
    return x*np.sin(np.pi*tt/d)*0.8
def mding():
    n=int(1.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1568*tt)+0.5*np.sin(2*np.pi*3136*tt))*np.exp(-tt*2.5)/1.5
def cash():
    out=np.zeros(int(1.2*SR)); b1=mding(); out[:len(b1)]+=0.6*b1[:len(out)]
    for i in range(6):
        c=blip(2000+i*300)*0.5; j=int((0.05+i*0.04)*SR); out[j:j+len(c)]+=c
    return out
def chargeup(d=1.0):
    n=int(d*SR); tt=np.arange(n)/SR; f=300+1500*(tt/d)**1.5
    return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.3*np.minimum(1,(d-tt)/0.05)
def shiver(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR
    x=sum(np.sin(2*np.pi*f*tt) for f in [1046.5,1318.5,1568,2093])/4*(0.5+0.5*np.sin(2*np.pi*18*tt))
    return x*np.sin(np.pi*tt/d)
def swell(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.3)
    return x*(tt/d)**2*np.exp(-np.maximum(0,tt-d*0.9)*30)
def chord(d=2.5):
    n=int(d*SR); tt=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*tt) for f in [261.63,329.63,392.0,523.25])/4*np.minimum(1,tt/0.4)*np.exp(-tt*0.8)
def fire(d=1.5):
    n=int(d*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.08)*3+rng.standard_normal(n)*(rng.random(n)<0.02)*2
    return x*np.sin(np.pi*tt/d)
def gulp():
    n=int(0.3*SR); tt=np.arange(n)/SR; f=180+300*np.exp(-tt*12); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*10)
def alarm(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; f=np.where((tt*4)%1<0.5,880,660); return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.3
def ring(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*2400*tt)*0.5+np.sin(2*np.pi*3100*tt)*0.3
    return x*(0.5+0.5*np.sign(np.sin(2*np.pi*12*tt)))*np.minimum(1,(d-tt)/0.05)
def clock(n=8,gap=0.5):
    out=np.zeros(int((n*gap+0.1)*SR))
    for i in range(n):
        c=blip(1800 if i%2 else 1400)*0.6; j=int(i*gap*SR); out[j:j+len(c)]+=c
    return out
def clink(f=2600):
    n=int(0.5*SR); tt=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*m*tt)*np.exp(-tt*(8+m*4)) for m in [1,1.5,2.3])/3
def chime():
    n=int(1.2*SR); tt=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*3)*(tt>=o) for f,o in [(880,0),(1318.5,0.15),(1760,0.3)])/3
def powerdown(d=0.8):
    n=int(d*SR); tt=np.arange(n)/SR; f=900*np.exp(-tt*4)+80
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*2)

def hic():
    n=int(0.22*SR); tt=np.arange(n)/SR; f=520+380*np.exp(-tt*30)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.35+np.sin(2*np.pi*np.cumsum(f)/SR)
    c=lp(x,0.25)*np.exp(-tt*22)*(1-np.exp(-tt*900)); c[:40]+=np.linspace(1,0,40)*1.5
    return c/np.max(np.abs(c))
def suck(d=1.2):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=lp(x,0.35)-lp(x,0.08)
    return x*np.sin(np.pi*tt/d)*(0.7+0.3*np.sin(2*np.pi*9*tt))*3

def glitch(d=0.5):
    n=int(d*SR); tt=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*np.cumsum(300+900*rng.random(n)*(np.floor(tt*30)%2))/SR))*0.4
    return x*np.exp(-tt*4)
def firework(d=1.6):
    n=int(d*SR); tt=np.arange(n)/SR; w=int(0.5*SR); x=np.zeros(n)
    x[:w]=np.sin(2*np.pi*np.cumsum(np.linspace(900,2600,w))/SR)*0.25*np.linspace(0.2,1,w)
    b=rng.standard_normal(n-w); bt=np.arange(n-w)/SR; x[w:]=(lp(b,0.3)*np.exp(-bt*4)*1.2+np.sin(2*np.pi*60*bt)*np.exp(-bt*12))
    return x
def crackle(d=1.0):
    n=int(d*SR); x=np.zeros(n); idx=rng.integers(0,n,int(60*d)); x[idx]=rng.uniform(-1,1,len(idx)); return lp(x,0.6)*np.exp(-np.arange(n)/SR*2)*3
def paper(d=0.35):
    n=int(d*SR); x=rng.standard_normal(n); x=x-lp(x,0.2); return x*np.sin(np.linspace(0,np.pi,n))*0.6
add(sfx,boomx(),0.0,0.5); add(sfx,firework(1.6),0.0,0.35); add(sfx,clock(4,0.25),0.5,0.2); add(sfx,riser(1.3),0.7,0.12)
add(sfx,thump(),2.0,0.5); add(sfx,alarm(0.8),2.0,0.25); add(sfx,whoosh(),2.1,0.3)
add(sfx,wrong(),3.8,0.15)
for s_ in [5.0,14.2,24.2,34.2,45.8,54.4]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,firework(),5.6,0.3); add(sfx,crackle(),6.8,0.25); add(sfx,chargeup(1.0),10.5,0.2); add(sfx,ding(),12.0,0.15)
add(sfx,powerdown(0.8),14.4,0.3); add(sfx,tick(),16.0,0.3); add(sfx,paper(),19.0,0.4); add(sfx,paper(),19.4,0.4); add(sfx,wrong(),21.5,0.12)
add(sfx,poof(),25.0,0.25); add(sfx,glitch(),28.0,0.25); add(sfx,thump(),31.5,0.4)
add(sfx,pop(),36.0,0.3); add(sfx,chargeup(1.0),39.0,0.25); add(sfx,ding(),41.0,0.2); add(sfx,pop(),42.0,0.25)
add(sfx,chime(),46.5,0.2); add(sfx,paper(),48.5,0.35); add(sfx,paper(),50.0,0.35); add(sfx,sparkle(),52.0,0.2)
add(sfx,firework(1.6),55.5,0.3); add(sfx,crackle(),57.2,0.25); add(sfx,chord(2.5),57.0,0.18)
info=json.load(open("ep70/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep70/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep70/audio.wav",mix,SR)
