import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Just seeing someone yawn might make you yawn. Watch."),
 (5.0,14.0,"a","About half of adults yawn after seeing someone else yawn. Scientists call it contagious yawning."),
 (14.2,24.0,"b","A Duke University study tested hundreds of people. The only clear factor was age. Older people caught yawns less often."),
 (24.2,34.0,"c","What about empathy? Some studies link them, others don't. One major review called the evidence inconsistent."),
 (34.2,44.5,"d","But wait. Why do we yawn at all? One popular theory: a big yawn might help cool down the brain."),
 (44.7,53.5,"e","And catching yawns from others might help a group stay alert together. So, are you yawning yet?"),
 (53.7,60.0,"out","Did you yawn while watching this? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep26/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep26/vo/info.json","w"))
