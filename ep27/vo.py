import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","You walk into a room, and forget why. Is the doorway to blame?"),
 (5.0,14.0,"a","Psychologists at Notre Dame tested it. People carried objects through rooms, and their memory was quizzed along the way."),
 (14.2,24.0,"b","Walking through a doorway made people forget more than walking the same distance in one room. Real rooms and virtual ones."),
 (24.2,34.0,"c","The idea: a doorway acts like an event boundary. Your brain files the last room away, and starts a new chapter."),
 (34.2,44.5,"d","But wait. Going back to the first room didn't help. And a 2021 study couldn't find the effect at all. Scientists still disagree."),
 (44.7,53.5,"e","Try this: say your goal out loud before you walk through. It might keep it from getting filed away."),
 (53.7,60.0,"out","Has a doorway stolen your thoughts today? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep27/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep27/vo/info.json","w"))
