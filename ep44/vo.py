import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your mouth's not burning. It's fooled."),
 (2.6,4.9,"h2","And water won't save you."),
 (5.0,14.0,"a","Chili peppers contain capsaicin. It sticks to the same sensor that detects real heat. It's called T R P V 1."),
 (14.2,24.0,"b","So your brain gets a heat alarm, with no real heat. You sweat to cool down, and your nose may start running."),
 (24.2,34.0,"c","Water won't help. Capsaicin doesn't dissolve in water, so a big gulp can just spread it around your mouth."),
 (34.2,44.5,"d","But wait. Milk works. A dairy protein called casein grabs the capsaicin and washes it away, a bit like soap on grease."),
 (44.7,53.5,"e","No milk? A sugary drink might help too. And the more spicy food you eat, the less it may burn over time."),
 (53.7,60.0,"out","So next time your mouth is burning, remember. It's not on fire. It's fooled."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep44/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep44/vo/info.json","w"))
