import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your bread isn't drying out."),
 (2.6,4.9,"h2","And your fridge makes it worse."),
 (5.0,14.0,"a","Stale bread feels dry, but staling is mostly about starch. When bread bakes, starch soaks up water and goes soft and loose."),
 (14.2,24.0,"b","As it cools, those starch molecules slowly line up again into hard crystals. It's called retrogradation. It even happens in a sealed bag."),
 (24.2,34.0,"c","And it's fastest at fridge temperature. One test kitchen found bread in the fridge went stale about twice as fast as on the counter."),
 (34.2,44.5,"d","But wait. The fridge does slow mold. The freezer is even better. Frozen water locks the starch in place, so staling nearly stops."),
 (44.7,53.5,"e","Already stale? Warm it in the oven. Heat loosens those crystals and softens the bread again, at least until it cools."),
 (53.7,60.0,"out","So next time your bread goes hard, it's not drying out. It's crystals."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep51/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep51/vo/info.json","w"))
