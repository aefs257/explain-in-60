import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your popcorn is a tiny pressure cooker."),
 (2.6,4.9,"h2","And the pop isn't the shell cracking."),
 (5.0,14.0,"a","Each kernel holds a little water, about fourteen percent of its weight, sealed inside a tough, waterproof shell."),
 (14.2,24.0,"b","Heat it, and that water turns to steam. The shell traps it, so pressure builds and builds, until about a hundred and eighty degrees Celsius."),
 (24.2,34.0,"c","Then, bang! The shell bursts. The soft starch inside puffs into foam and sets instantly. The kernel can even jump about a centimeter."),
 (34.2,45.6,"d","But wait. That pop sound? High speed cameras showed it isn't the shell breaking. Scientists think it comes right after, when the trapped steam rushes out."),
 (45.8,54.2,"e","And kernels that never pop? Their shells might have tiny cracks or weak spots, so the steam leaks out before pressure can build."),
 (54.4,60.0,"out","So, your popcorn is a tiny pressure cooker. Pop!"),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep55/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep55/vo/info.json","w"))
