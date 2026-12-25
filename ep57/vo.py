import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your mirror doesn't flip left and right."),
 (2.6,4.9,"h2","And two mirrors show the real you."),
 (5.0,14.0,"a","Raise your right hand. Your reflection raises the hand on the same side. Nothing swapped. Left stays left, and up stays up."),
 (14.2,24.0,"b","What a mirror really flips is front and back. Your nose points at the mirror, your reflection's nose points back at you."),
 (24.2,34.0,"c","Your brain imagines turning around to stand where the reflection is. That imaginary turn is what makes left and right feel swapped."),
 (34.2,45.6,"d","But wait. Lay a mirror flat, like a calm lake. Now it flips up and down! Same rule every time: it only flips the direction pointing into it."),
 (45.8,54.2,"e","Want the real you? Put two mirrors at exactly ninety degrees. The double bounce undoes the flip, so you see yourself like others do."),
 (54.4,60.0,"out","So, your mirror doesn't flip left and right. Your brain does."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep57/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep57/vo/info.json","w"))
