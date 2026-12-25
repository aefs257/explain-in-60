import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your leftovers are lava and ice."),
 (2.6,4.9,"h2","And the fix takes three minutes."),
 (5.0,14.0,"a","Microwaves bounce off the metal walls. The waves overlap and lock into a pattern of hot spots and dead spots."),
 (14.2,24.0,"b","Those hot spots are only a few centimeters apart. That's why the plate spins, dragging your food through them."),
 (24.2,34.0,"c","Frozen food is worse. Ice barely absorbs microwaves, but water does. Melted spots heat fast, while the ice next door stays frozen."),
 (34.2,44.5,"d","But wait. Cold spots aren't just annoying. Germs can survive there. That's why food safety experts say, stir halfway through."),
 (44.7,53.5,"e","Then the fix. Let it stand for at least three minutes. Heat spreads from the hot spots into the cold ones."),
 (53.7,60.0,"out","Stir, wait, then eat. Or keep eating lava and ice."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep40/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep40/vo/info.json","w"))
