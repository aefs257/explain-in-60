import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","It's not laziness. Your brain is dodging a feeling."),
 (5.0,14.0,"a","Psychologists like Tim Pychyl say procrastination is an emotion problem, not a time management problem."),
 (14.2,24.0,"b","A task feels boring, scary or frustrating. Putting it off gives instant relief, so your brain learns: avoid it, feel better."),
 (24.2,34.0,"c","Brain scans even suggest we think about our future self a bit like a stranger. So we let that stranger deal with it."),
 (34.2,44.5,"d","But wait. The relief doesn't last. The bad feelings about the task stay, and often grow, while the deadline gets closer."),
 (44.7,53.5,"e","So fix the feeling, not the schedule. Make the first step tiny, and go easy on yourself. It might make starting easier."),
 (53.7,60.0,"out","What are you putting off right now? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep20/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep20/vo/info.json","w"))
