import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You heard your name in a loud room."),
 (2.6,4.9,"h2","Your brain was spying for you."),
 (5.0,14.0,"a","It's called the cocktail party effect, named in 1953. Your brain locks onto one voice and turns the rest into noise."),
 (14.2,24.0,"b","But it never fully ignores that noise. It keeps scanning it in the background for important stuff, like your own name."),
 (24.2,34.0,"c","In classic tests, people repeated one voice and ignored another. About one in three noticed their name in the ignored voice."),
 (34.2,44.5,"d","But wait. In a 2001 study, people with stronger working memory noticed their name less often. Twenty percent, versus sixty five."),
 (44.7,53.5,"e","And your two ears help. Your brain uses where each sound comes from, and its pitch, to lock onto one voice."),
 (53.7,60.0,"out","So next time you hear your name across the room, your brain was spying for you."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep50/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep50/vo/info.json","w"))
