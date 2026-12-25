import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your lunch isn't what's making you sleepy."),
 (2.6,4.9,"h2","And the fix takes twenty six minutes."),
 (5.0,14.0,"a","That afternoon crash is called the post lunch dip. It hits in the early afternoon, and it can happen even if you skip lunch."),
 (14.2,24.0,"b","Blame your body clock. All day, sleep pressure builds up. In the early afternoon, your clock's wake up signal briefly drops, so the pressure wins."),
 (24.2,34.0,"c","Your clock actually has two sleepy windows. A big one in the middle of the night, and a smaller one in the early afternoon."),
 (34.2,45.6,"d","But wait. Food still matters. In a driving study, a heavy lunch made drivers drift out of their lane more. And a bad night's sleep makes the dip even worse."),
 (45.8,54.2,"e","The fix? A short nap. In a NASA study, pilots who napped about twenty six minutes were up to fifty four percent more alert."),
 (54.4,60.0,"out","So, your lunch isn't what's making you sleepy. Your clock is."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep56/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep56/vo/info.json","w"))
