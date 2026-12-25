import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T; t=np.arange(N)/SR; rng=np.random.default_rng(21)
def lp(x,a):
    y=np.empty_like(x); acc=0.0; av=np.broadcast_to(np.asarray(a,dtype=float),x.shape)
    for i in range(len(x)): acc+=av[i]*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
# warm, playful pluck loop: I-vi-IV-V in C, 96 bpm
bpm=96; beat=60/bpm
chords=[[261.63,329.63,392.0],[220.0,261.63,329.63],[174.61,220.0,261.63],[196.0,246.94,293.66]]
bass=[65.41,55.0,43.65,49.0]
def pluck(f,d=0.45):
    n=int(d*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*f*tt)+0.35*np.sin(4*np.pi*f*tt)+0.12*np.sin(6*np.pi*f*tt))*np.exp(-tt*7)
def soft_bass(f,d):
    n=int(d*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*f*tt)*np.minimum(1,tt*20)*np.exp(-tt*1.2)
b=0; tb=0.0
while tb<T-0.5:
    ci=(b//4)%4; ch=chords[ci]
    if b%4==0: add(music,soft_bass(bass[ci],4*beat),tb,0.22)
    pat=[0,2,1,2]; add(music,pluck(ch[pat[b%4]]*(2 if b%2 else 1)),tb,0.07)
    add(music,pluck(ch[(pat[b%4]+1)%3]*2,0.3),tb+beat/2,0.035)
    tb+=beat; b+=1
# lighter in hook, dreamy slow-down at the end (sleepy)
env=np.ones(N); env*=np.minimum(1,t/1.0); env*=np.where(t>52,np.clip(1-(t-52)/10,0.35,1),1); env*=np.minimum(1,(T-t)/1.2)
music*=env
# SFX
def pop(f=900):
    n=int(0.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*f*(1+3*tt)*tt)*np.exp(-tt*35)
def whoosh(d=0.6):
    n=int(d*SR); x=lp(rng.standard_normal(n),0.1)*np.sin(np.linspace(0,np.pi,n))**2; return x/np.max(np.abs(x))
def ding(f=1318.5):
    n=int(1.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*f*tt)+0.4*np.sin(2*np.pi*f*2*tt))*np.exp(-tt*4)
def buzz():
    n=int(0.5*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*110*tt))*0.5*np.exp(-tt*4)
def yawn():
    n=int(1.6*SR); tt=np.arange(n)/SR; f=320-140*tt/1.6
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/1.6)
def snore():
    n=int(1.4*SR); tt=np.arange(n)/SR; x=lp(rng.standard_normal(n),0.04)*np.sin(np.pi*tt/1.4)
    return x/np.max(np.abs(x))
for s in [4.8,12.2,20.2,32.2,42.2,52.2]: add(sfx,whoosh(),s-0.3,0.18)
for s in [5.2,6.2,7.2]: add(sfx,pop(1100),s,0.12)
add(sfx,ding(),14.5,0.1); add(sfx,ding(1568),15.3,0.1)
for s in [24.0,25.2,26.4]: add(sfx,buzz(),s,0.05)
for s in [28.6,29.8]: add(sfx,ding(1760),s,0.08)
add(sfx,ding(1046.5),35.0,0.1); add(sfx,pop(700),36.0,0.15)
add(sfx,yawn(),1.6,0.12); add(sfx,yawn(),49.5,0.12)
add(sfx,snore(),56.5,0.2); add(sfx,snore(),58.2,0.18)
info=json.load(open("ep03/vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"ep03/vo/{id}.wav"); add(vo,a/np.max(np.abs(a))*0.9,st)
venv=lp(np.abs(vo),0.0008); venv/=venv.max()
mix=music*(1-0.5*np.clip(venv*4,0,1))+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ep03/audio.wav",mix,SR)
