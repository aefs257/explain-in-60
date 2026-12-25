import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your belly growl? Not just your stomach."),
 (2.6,4.9,"h2","And it's growling right now, too."),
 (5.0,14.0,"a","Your gut walls squeeze in waves, pushing food, liquid, and gas along. That sloshing gas makes the rumble. It's called borborygmi."),
 (14.2,24.0,"b","And a lot of that noise can come from your small intestine, not just your stomach. Think of a long pipe full of air and water."),
 (24.2,34.0,"c","When you're empty, your gut runs a cleanup crew. Every one to two hours, strong waves sweep leftovers through. With nothing to muffle them, they're loud."),
 (34.2,44.5,"d","But wait. After a meal, your gut still rumbles. Food just muffles the sound. So it's working all day. You only notice when you're empty."),
 (44.7,53.5,"e","In fact, doctors worry more when a belly goes silent. Gurgling usually means your gut is doing its job."),
 (53.7,60.0,"out","So that growl? It's happening right now. You just can't hear it."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep33/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep33/vo/info.json","w"))
