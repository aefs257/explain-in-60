import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your ears hurt more when you land."),
 (2.6,4.9,"h2","There's a reason. And a quick fix."),
 (5.0,14.0,"a","Behind each eardrum is a tiny pocket of air. A thin tube links it to your throat. It's called the Eustachian tube, and it's usually closed."),
 (14.2,24.0,"b","Up high, the cabin is like a mountain about two thousand four hundred meters tall. As you climb, the air behind your eardrum expands."),
 (24.2,34.0,"c","Easy. The tube lets that extra air slip out. Pop! That's why takeoff barely bothers most people."),
 (34.2,45.6,"d","But wait. Landing is the hard part. The pressure rises and pushes your eardrum in. Now the tube has to let air back in, and that's much harder. That's the ache."),
 (45.8,54.2,"e","The fix? Swallow, yawn, or chew. Those muscles pull the tube open. For babies, a bottle or pacifier on landing helps."),
 (54.4,60.0,"out","So, your ears hurt more when you land. Now you know the fix."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep59/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep59/vo/info.json","w"))

