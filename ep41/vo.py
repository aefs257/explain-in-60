import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You picked the large. That was the plan."),
 (2.6,4.9,"h2","And one question breaks the trick."),
 (5.0,14.0,"a","Picture a menu. Small, three dollars. Medium, six fifty. Large, seven. That medium isn't really for you. It's a decoy."),
 (14.2,24.0,"b","Next to the medium, the large looks like a steal. Just fifty cents more. Your brain compares, and the big one wins."),
 (24.2,34.0,"c","In one class test with two magazine deals, sixty eight percent took the cheap one. Add a useless third option, and eighty four percent went pricey."),
 (34.2,44.5,"d","But wait. Nobody picked the decoy. Zero percent. It only existed to make another deal look good. And it doesn't always work."),
 (44.7,53.5,"e","So ask one question. Would I still buy this if the middle option wasn't there? Cover the decoy, then decide."),
 (53.7,60.0,"out","Next time you pick the large, ask yourself. Was that the plan?"),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep41/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep41/vo/info.json","w"))
