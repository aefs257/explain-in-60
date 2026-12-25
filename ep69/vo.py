import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You can't stay mad at a pretty face?"),
 (2.6,4.9,"h2","A brain glitch. It can backfire."),
 (5.0,14.0,"a","It's called the halo effect. One good trait, like good looks, makes us assume other good things. Kind. Smart. Honest."),
 (14.2,24.0,"b","In a classic nineteen seventy two study, people judged attractive strangers as happier and more successful, from just a photo."),
 (24.2,34.0,"c","Attractive faces can light up reward areas in your brain. So part of you might lean toward forgiving, before you even think."),
 (34.2,45.6,"d","It even reaches courtrooms. In a study of sixty seven real defendants, the more attractive ones tended to get lighter sentences."),
 (45.8,54.2,"e","But wait. When someone used their looks to con people, they were judged harsher. And newer studies find the effect is often small."),
 (54.4,60.0,"out","So next time you can't stay mad, ask: is it them, or their face?"),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep69/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep69/vo/info.json","w"))




