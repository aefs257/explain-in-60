import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Thirty percent battery. Then dead. Your phone might be lying."),
 (5.0,14.0,"a","Inside your phone's lithium ion battery, tiny lithium ions shuttle through a liquid electrolyte to make power."),
 (14.2,24.0,"b","In the cold, that liquid gets sluggish and the ions slow down. Resistance goes up, and the voltage sags."),
 (24.2,34.0,"c","When the voltage drops below what the phone needs, it shuts down to protect itself, even with charge still left."),
 (34.2,44.5,"d","But wait. That energy isn't gone. Warm the phone back up and the battery returns. Apple recommends zero to thirty five degrees Celsius."),
 (44.7,53.5,"e","One tip: let a frozen phone warm up before you charge it. Charging a lithium battery below freezing can damage it."),
 (53.7,60.0,"out","Has your phone ever died in the cold? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep15/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep15/vo/info.json","w"))
