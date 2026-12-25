import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You beat your alarm. Again."),
 (2.6,4.9,"h2","Your body might have planned it."),
 (5.0,14.0,"a","Your body runs on an internal clock. Wake up at the same time every day, and it starts to learn your schedule."),
 (14.2,24.0,"b","Then it warms up the engine. Hormones like cortisol naturally rise in the early morning, getting you ready to get up."),
 (24.2,34.0,"c","In a 1999 study, people told they'd wake at six had a hormone surge about an hour before. People told nine didn't."),
 (34.2,44.5,"d","But wait. Scientists still aren't sure how precise this is. And waking early but groggy might mean poor sleep, not a perfect clock."),
 (44.7,53.5,"e","Want it to work for you? Keep the same wake time, even on weekends. Your body clock loves routine."),
 (53.7,60.0,"out","So if you beat your alarm tomorrow, maybe your body planned it."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep45/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep45/vo/info.json","w"))
