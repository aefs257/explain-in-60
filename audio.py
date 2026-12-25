import numpy as np, soundfile as sf, json
SR=24000; T=60; N=SR*T
t=np.arange(N)/SR
rng=np.random.default_rng(5)
def env_adsr(n,a,r):
    e=np.ones(n); na=int(a*SR); nr=int(r*SR)
    if na: e[:na]=np.linspace(0,1,na)
    if nr: e[-nr:]*=np.linspace(1,0,nr)
    return e
def lp(x,a):  # one-pole lowpass, a in (0,1)
    y=np.empty_like(x); acc=0.0
    for i in range(len(x)):
        acc+=a*(x[i]-acc); y[i]=acc
    return y
def add(buf,sig,at,g=1.0):
    i=int(at*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=g*sig[:j-i]
music=np.zeros(N); sfx=np.zeros(N); vo=np.zeros(N)
depth=np.clip(t/56,0,1)
# --- pad: D minor add9 drone, brightness falls with depth ---
notes=[73.42,110.0,146.83,174.61,220.0,329.63]  # D2 A2 D3 F3 A3 E4
for k,f in enumerate(notes):
    hi = 1.0 if f<150 else (1-0.75*depth)          # high notes fade as we sink
    lfo=0.6+0.4*np.sin(2*np.pi*(0.05+0.013*k)*t+k)
    for det in (-0.3,0.3):
        ph=2*np.pi*(f+det)*t
        tone=np.sin(ph)+0.25*np.sin(2*ph)*(1-depth)+0.1*np.sin(3*ph)*(1-depth)
        music+=0.05*hi*lfo*tone
# sub rumble grows with depth
music+=0.10*depth**1.5*np.sin(2*np.pi*36.7*t)*(0.7+0.3*np.sin(2*np.pi*0.1*t))
# fade in/out
music*=np.minimum(1,t/1.5)*np.minimum(1,(T-t)/1.5)
# --- heartbeat pulse from 23s, faster from 49s ---
def thump(f0=55,d=0.35):
    n=int(d*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*(f0+40*np.exp(-tt*30))*tt)*np.exp(-tt*9)
tb=23.0
while tb<55:
    g=0.35 if tb<49 else 0.5
    add(music,thump(),tb,g); add(music,thump(),tb+0.22,g*0.6)
    tb+= 1.4 if tb<49 else 0.8
# --- sonar ping at each new depth ---
slots=[4,8,13,18,23,28,33,38,43,49]
def ping():
    n=int(2.2*SR); tt=np.arange(n)/SR
    s=np.sin(2*np.pi*1180*tt)*np.exp(-tt*3.2)+0.4*np.sin(2*np.pi*2360*tt)*np.exp(-tt*6)
    out=s.copy()
    for dly,g in [(0.35,0.35),(0.7,0.15)]:
        k=int(dly*SR); out[k:]+=g*s[:n-k]
    return out
for s in slots: add(sfx,ping(),s+1.1,0.10)
# --- whoosh before each slot (things rush past) ---
def whoosh(d=0.9):
    n=int(d*SR); x=rng.standard_normal(n)
    y=lp(x,0.08)*np.sin(np.linspace(0,np.pi,n))**2
    return y/np.max(np.abs(y))
for s in slots+[55]: add(sfx,whoosh(),s-0.35,0.22)
# --- splash / dive at 3.6s ---
n=int(1.4*SR); x=rng.standard_normal(n); sp=lp(x,0.35)*np.exp(-np.arange(n)/SR*3)
add(sfx,sp/np.max(np.abs(sp)),3.5,0.45)
# --- bubbles: little upward chirps, denser near surface ---
def bubble():
    n=int(0.05*SR); tt=np.arange(n)/SR; f=500+2500*tt/0.05
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*60)
tb=3.6
while tb<58:
    add(sfx,bubble(),tb,0.12*(1-0.6*tb/60))
    tb+=rng.uniform(0.08,0.25) if tb<5 else rng.uniform(0.4,1.6)
# --- deep boom at outro ---
n=int(3*SR); tt=np.arange(n)/SR
add(sfx,np.sin(2*np.pi*(32+30*np.exp(-tt*4))*tt)*np.exp(-tt*1.2),55.0,0.6)
# --- voice-over ---
info=json.load(open("vo/info.json"))
for id,st,d,sp,room in info:
    a,sr=sf.read(f"vo/{id}.wav"); assert sr==SR
    add(vo,a/np.max(np.abs(a))*0.9,st,1.0)
# duck music under voice
venv=lp(np.abs(vo),0.0008); venv=venv/venv.max()
duck=1-0.55*np.clip(venv*4,0,1)
mix=music*duck+sfx+vo
mix=mix/np.max(np.abs(mix))*0.95
sf.write("ocean_audio.wav",mix,SR)
print("peak ok", round(float(np.sqrt(np.mean(mix**2))),3))
