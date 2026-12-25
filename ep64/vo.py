import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You get a stitch when you run. Why?"),
 (2.6,4.9,"h2","Scientists still aren't sure."),
 (5.0,14.0,"a","That sharp pain under your ribs is called a side stitch. About seven in ten runners got one in the past year."),
 (14.2,24.0,"b","The old idea: your diaphragm cramps from hard breathing. But newer research doesn't really back that up."),
 (24.2,34.0,"c","The leading idea now: the thin lining around your belly might get rubbed and irritated as everything bounces."),
 (34.2,45.6,"d","But wait. That might explain a weird one. Some people feel it in the tip of their shoulder. Part of that lining shares a nerve with your shoulder."),
 (45.8,54.2,"e","The fix? Slow down, breathe deep, press the spot and bend forward. And skip big meals two hours before."),
 (54.4,60.0,"out","Now you know why you get a stitch when you run."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep64/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep64/vo/info.json","w"))




