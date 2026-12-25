import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your pruney fingers aren't soggy skin."),
 (2.6,4.9,"h2","Your nerves did that. On purpose."),
 (5.0,14.0,"a","For years, people thought skin just soaked up water and swelled. But since the nineteen thirties, doctors noticed something weird."),
 (14.2,24.0,"b","Fingers with damaged nerves don't wrinkle. So it's a reflex. Your nerves tighten the blood vessels under your skin, and the skin folds into wrinkles."),
 (24.2,34.0,"c","But why? One idea: they're rain treads. In a twenty thirteen study, people moved wet marbles about twelve percent faster with wrinkly fingers."),
 (34.2,44.5,"d","But wait. With dry objects, no difference. And a later study found no grip boost at all. So scientists are still testing it."),
 (44.7,53.5,"e","Either way, it's not just soggy skin. It's your body reacting to water, then smoothing out once you dry off."),
 (53.7,60.0,"out","So next time your fingers wrinkle, remember: your nerves did that. On purpose."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep32/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep32/vo/info.json","w"))
