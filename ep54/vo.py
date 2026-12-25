import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You've been here before. Haven't you?"),
 (2.6,4.9,"h2","That feeling might be lying to you."),
 (5.0,14.0,"a","That's deja vu, French for already seen. About two in three people have felt it, most often between ages fifteen and twenty five."),
 (14.2,24.0,"b","So scientists at Colorado State built virtual rooms. Later, people explored new rooms with the same layout as old ones they didn't remember."),
 (24.2,34.0,"c","That's when deja vu spiked. Your brain senses a match, but can't find the memory. All that's left is a strange feeling of familiarity."),
 (34.2,45.6,"d","But wait. Deja vu often feels like you know what happens next. So they tested it. People felt sure about the next turn. Their accuracy? No better than a guess."),
 (45.8,54.2,"e","Deja vu might show up more when you're tired, stressed, or somewhere new. It's usually just your memory double checking."),
 (54.4,60.0,"out","So, you've been here before? Your brain just thinks you have."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep54/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep54/vo/info.json","w"))
