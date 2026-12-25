import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Stop charging to 100 percent."),
 (2.6,4.9,"h2","Your phone already knows why."),
 (5.0,14.0,"a","Your phone runs on a lithium-ion battery. And every battery slowly wears out, a little with every charge."),
 (14.2,24.0,"b","Two things speed that up. Heat, and sitting at full charge for hours. Like all night, on the charger."),
 (24.2,34.0,"c","That's why battery researchers suggest charging partway, around 80 percent, when you can. Less stress, slower aging."),
 (34.2,44.5,"d","But wait. Your phone may already do this. Some phones learn your routine, wait at 80 percent overnight, and finish right before you wake up."),
 (44.7,53.5,"e","And it's not a hard rule. A full charge now and then is fine. Just keep it cool. Not under a pillow."),
 (53.7,60.0,"out","So next time it hits 100, that might be 20 too many. Stop at 80."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep42/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep42/vo/info.json","w"))
