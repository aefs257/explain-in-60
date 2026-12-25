import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your shower curtain is attacking you."),
 (2.6,4.9,"h2","Scientists argued for years."),
 (5.0,14.0,"a","Turn on the shower, and the curtain swoops in and sticks to your legs. Idea one: hot air rises. But it happens with cold water too."),
 (14.2,24.0,"b","Idea two: Bernoulli. Moving air means lower pressure. Close, but one engineer said it misses the water drops."),
 (24.2,34.0,"c","In twenty oh one, engineer David Schmidt simulated a whole bathroom on his home computer. It ran for about two weeks."),
 (34.2,45.6,"d","His answer: the falling spray drags air along and spins up a sideways whirlpool, like a tiny tornado. Its center has low pressure, so the curtain gets pulled in."),
 (45.8,54.2,"e","But wait. It won him an Ig Nobel Prize, and it's still a simulation. The fix? A heavier curtain might help."),
 (54.4,60.0,"out","So your shower curtain isn't attacking you. It's caught in a tornado."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep63/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep63/vo/info.json","w"))




