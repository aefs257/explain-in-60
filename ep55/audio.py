import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(551)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig))
    if j>i: buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
bpm=124; beat=60/bpm
bassn=[130.81,130.81,164.81,146.83,174.61,174.61,196.0,146.83]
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
notes=[2093,2637,3136,2637,2349.3,2793.8,3520,2793.8]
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

def kpop():
    n=int(0.12*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.4)
    c=x*np.exp(-tt*60)+np.sin(2*np.pi*(700+900*np.exp(-tt*50))*tt)*np.exp(-tt*35)*0.8
    return c/np.max(np.abs(c))
def hiss(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; x=rng.standard_normal(n); x=x-lp(x,0.5)
    return x*(tt/d)*np.minimum(1,(d-tt)/0.1)*0.7
def popstorm(t0,t1,dens,g):
    tt=t0
    while tt<t1:
        add(sfx,kpop(),tt,g*(0.5+0.5*rng.random())); tt+=rng.exponential(1/dens(tt))
add(sfx,boomx(),0.0,0.55); add(sfx,kpop(),0.1,0.6); add(sfx,kpop(),0.5,0.4); add(sfx,kpop(),1.1,0.5)
for tb in [0.7,1.5]: add(sfx,heart(),tb,0.3)
add(sfx,riser(1.3),0.7,0.12)
add(sfx,boomx(1.2),2.0,0.45); add(sfx,kpop(),2.0,0.7); add(sfx,crack(),2.02,0.3)
popstorm(2.1,3.2,lambda x:14,0.35)
add(sfx,chime(),3.4,0.3)
for s_ in [5.0,14.2,24.2,34.2,45.8,54.4]: add(sfx,whoosh(),s_-0.3,0.12)
add(sfx,blip(1200),6.0,0.2); add(sfx,gulp(),8.0,0.3); add(sfx,clink(2200),10.5,0.25)
add(sfx,sizzle(2.5),15.0,0.2); add(sfx,hiss(4.0),18.0,0.18); add(sfx,riser(2.5),20.8,0.18); add(sfx,ding(),22.6,0.2)
add(sfx,boomx(1.0),25.0,0.45); add(sfx,kpop(),25.0,0.7); add(sfx,poof(0.7),25.6,0.3); add(sfx,boing(),29.6,0.25)
popstorm(30.5,34.0,lambda x:3,0.25)
add(sfx,wrong(),34.4,0.1); add(sfx,beep(800,0.15),37.0,0.2); add(sfx,kpop(),39.0,0.5); add(sfx,hiss(1.2),40.5,0.3); add(sfx,kpop(),42.0,0.5); add(sfx,hiss(1.0),42.1,0.25)
add(sfx,hiss(1.5),48.5,0.2); add(sfx,wrong(),50.5,0.12); add(sfx,thump(),52.0,0.3)
add(sfx,chord(2.5),56.0,0.2); add(sfx,kpop(),58.4,0.6)
popstorm(58.5,59.6,lambda x:10,0.3)
info=json.load(open("ep55/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep55/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep55/audio.wav",mix,SR)
