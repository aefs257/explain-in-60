import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Ten percent of your brain? Wrong."),
 (2.6,4.9,"h2","You use way more. Here is proof."),
 (5.0,14.0,"a","Brain scans tell the story. PET and fMRI show activity spread across the whole brain, even while you rest."),
 (14.2,24.0,"b","Your brain is only a few percent of your body weight, yet it burns about twenty percent of your energy. An idle ninety percent would be a huge waste."),
 (24.2,34.0,"c","And damage to even a small area can cause serious problems. If ninety percent were unused, that wouldn't happen."),
 (34.2,44.5,"d","But wait. At any one moment, only part of your brain may be busy. Over a whole day, you use pretty much all of it."),
 (44.7,53.5,"e","So where did the myth come from? Early nineteen hundreds self help books turned untapped potential into a fake number."),
 (53.7,60.0,"out","Ten percent? Not even close. Which myth should I bust next? Comment below."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep30/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep30/vo/info.json","w"))
