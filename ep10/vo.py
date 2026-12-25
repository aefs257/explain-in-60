import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Scientists may have just found dinosaur blood."),
 (5.0,13.5,"a","Meet Aratasaurus, a meat-eating dinosaur from Brazil. Researchers sliced into its leg bones and zoomed in."),
 (13.7,24.0,"b","Exhibit one. Inside tiny channels in the bone: oval shapes, just like the blood cells of birds and reptiles."),
 (24.2,33.5,"c","Exhibit two. They detected heme, the part of blood that carries oxygen. The rock around the bone had none."),
 (33.7,41.5,"d","Exhibit three. The dinosaur was buried fast, in mud with almost no oxygen."),
 (41.7,53.5,"e","But wait. This isn't liquid blood, and nobody is cloning dinosaurs. These are mineral traces, and some scientists still aren't convinced."),
 (53.7,60.0,"out","Real blood cells, or not? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep10/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep10/vo/info.json","w"))
