import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,5.0,"hook","What lives at the bottom of the ocean? Meet five real deep-sea monsters."),
 (5.3,15.0,"c1","Number one: the barreleye fish. Its head is see-through, with glowing green eyes inside, looking straight up."),
 (15.3,25.0,"c2","Number two: the vampire squid. It doesn't drink blood. When threatened, it flips its cloak over its body, turning itself inside out."),
 (25.3,35.0,"c3","Number three: the giant isopod. A huge cousin of the pill bug. One in a Japanese aquarium went five years without eating."),
 (35.3,45.0,"c4","Number four: the dumbo octopus. It swims with ear-like fins, and it's been filmed nearly seven thousand meters down."),
 (45.3,53.0,"c5","Number five: the snailfish. At eight thousand three hundred meters, it's the deepest fish ever filmed."),
 (53.0,57.5,"tw","But wait... a thousand new sea species were found in one year."),
 (57.6,60.0,"out","Follow. The deep isn't done yet."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep02/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep02/vo/info.json","w"))
