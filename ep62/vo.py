import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You dreamed last night. You forgot it."),
 (2.6,4.9,"h2","Your brain might do it on purpose."),
 (5.0,14.0,"a","You spend about two hours dreaming every night, mostly in REM sleep. But by breakfast, most of it is gone."),
 (14.2,24.0,"b","A twenty nineteen mouse study found brain cells called MCH neurons. They fire in REM sleep, and seem to weaken new memories."),
 (24.2,34.0,"c","Switch them off during REM, and memory got better. So while you dream, your brain might be busy forgetting."),
 (34.2,45.6,"d","But wait. Some people remember dreams five mornings a week. In a French study, their brains were more reactive, so they might wake briefly, just long enough to save the dream."),
 (45.8,54.2,"e","Want to keep yours? Put a notebook by your bed, and write the dream down the moment you wake up. Before your phone."),
 (54.4,60.0,"out","So, you dreamed last night. You just forgot it."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep62/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep62/vo/info.json","w"))




