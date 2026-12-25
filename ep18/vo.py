import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Seventy two percent of people get new ideas in the shower. Why there?"),
 (5.0,14.0,"a","When you focus hard on a problem, your brain tends to circle the same obvious answers. You get stuck."),
 (14.2,24.0,"b","In the shower, there's no screen and no task. Your mind starts to wander, linking memories and ideas in new ways."),
 (24.2,34.0,"c","A 2022 study found mind wandering boosted creative ideas, but only during a mildly engaging activity. Not a boring one."),
 (34.2,44.5,"d","But wait. Too boring doesn't help, and too demanding doesn't either. A shower sits in the sweet spot, just engaging enough."),
 (44.7,53.5,"e","So a walk, washing dishes, or folding laundry might spark ideas too. Just leave your phone behind."),
 (53.7,60.0,"out","Where do you get your best ideas? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep18/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep18/vo/info.json","w"))
