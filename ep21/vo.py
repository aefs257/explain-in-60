import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","You're drifting off, then BAM. Your whole body jolts. Why?"),
 (5.0,14.0,"a","It's called a hypnic jerk. Up to seventy percent of people get one at some point, right as they fall asleep."),
 (14.2,24.0,"b","Nobody knows the exact cause. One theory: as you drift off, your muscles relax, and your brain might misread it as falling."),
 (24.2,34.0,"c","So it fires a sudden jolt, as if to catch you. That's why it often comes with a falling feeling."),
 (34.2,44.5,"d","But wait. Some scientists think it might be an ancient reflex, from ancestors who slept in trees. It's still just a theory."),
 (44.7,53.5,"e","What makes them more likely? Caffeine, stress, and not enough sleep. The good news: they're usually harmless."),
 (53.7,60.0,"out","When did you last jolt awake? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep21/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep21/vo/info.json","w"))
