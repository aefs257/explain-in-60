import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your foot's asleep? Not your blood."),
 (2.6,4.9,"h2","And the fix takes seconds."),
 (5.0,14.0,"a","Most people think sitting on your foot cuts off the blood supply. But doctors say your nerves are mostly to blame."),
 (14.2,24.0,"b","Nerves are like wires, carrying messages to your brain. Squash them, and the messages get blocked. Your foot goes numb."),
 (24.2,34.0,"c","Then you move. The pressure lifts, and the nerves wake up. That buzzing has a name: paresthesia. Pins and needles."),
 (34.2,44.5,"d","But wait. Blood can play a part too. Squeezed arteries feed those nerves less. And if tingling keeps happening for no reason, see a doctor."),
 (44.7,53.5,"e","The fix? Move it. Shift position, wiggle and roll your foot. The feeling usually comes back in a minute or two."),
 (53.7,60.0,"out","So next time your foot falls asleep, don't blame your blood."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep48/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep48/vo/info.json","w"))
