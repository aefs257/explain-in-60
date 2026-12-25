import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Hubble is falling out of the sky. And NASA is asking for help."),
 (5.0,14.0,"a","Since nineteen ninety, Hubble has circled Earth at twenty-seven thousand kilometers per hour. One lap every ninety-five minutes."),
 (14.2,24.0,"b","It's as long as a school bus. And even up there, a whisper of atmosphere slowly drags it down."),
 (24.2,33.0,"c","Astronauts used to boost and repair it. But the last visit was in two thousand nine, and the shuttle retired soon after."),
 (33.2,43.5,"d","NASA expects Hubble to fall around twenty thirty-three. So it's asking companies how to boost it, fix it, or bring it down safely."),
 (43.7,53.5,"e","But wait. Hubble is too big to fully burn up. If nobody saves it, NASA wants it steered into a remote ocean."),
 (53.7,60.0,"out","So, should we save Hubble? Tell me in the comments, and follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep05/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep05/vo/info.json","w"))
