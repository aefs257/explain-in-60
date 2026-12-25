import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your to-do list is haunting you."),
 (2.6,4.9,"h2","The famous reason might be wrong."),
 (5.0,14.0,"a","In the nineteen twenties, the story goes, a waiter remembered every unpaid order, then forgot them the moment they were paid."),
 (14.2,24.0,"b","Psychologist Bluma Zeigarnik tested it. Unfinished tasks seemed to stick in memory better. It's called the Zeigarnik effect."),
 (24.2,34.0,"c","And unfinished goals do nag. In a twenty eleven study, they caused intrusive thoughts and worse focus on other tasks."),
 (34.2,45.6,"d","But wait. A twenty twenty five review of fifty nine studies found no reliable memory boost. What held up was the urge to go back and finish."),
 (45.8,54.2,"e","The fix? Write a specific plan: what, when, and where. Just making the plan quieted those thoughts."),
 (54.4,60.0,"out","Make the plan, and your to-do list stops haunting you."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep66/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep66/vo/info.json","w"))




