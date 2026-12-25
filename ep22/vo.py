import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Your phone just buzzed. You check. Nothing. Is your brain lying?"),
 (5.0,14.0,"a","It's called phantom vibration. In one study, eighty nine percent of college students said they'd felt it."),
 (14.2,24.0,"b","Your brain is constantly guessing. Is that tingle a notification, or just your clothes moving? It can't always tell."),
 (24.2,34.0,"c","Scientists think it's a false alarm. Expecting a message, or feeling anxious, might make your brain quicker to shout: buzz!"),
 (34.2,44.5,"d","But wait. It's not just students. In surveys of hospital workers who carry phones and pagers, it was just as common."),
 (44.7,53.5,"e","The good news: most people say it doesn't bother them. If it does, turning off vibrate for a while might help."),
 (53.7,60.0,"out","Did your phone fake buzz today? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep22/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep22/vo/info.json","w"))
