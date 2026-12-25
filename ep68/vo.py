import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your trip home feels shorter. Why?"),
 (2.6,4.9,"h2","It's not the familiar road."),
 (5.0,14.0,"a","Same road, same distance. Yet the ride back feels quicker. Scientists call it the return trip effect."),
 (14.2,24.0,"b","In a twenty eleven study, people rated the trip back as up to twenty two percent shorter. Even on a different route home."),
 (24.2,34.0,"c","The likely reason: we're too optimistic on the way there. It takes longer than we expected, so it feels long."),
 (34.2,45.6,"d","But wait. So we expect the way back to be just as long, and it beats our guess. When people were told to expect a long trip, the effect vanished."),
 (45.8,54.2,"e","And a twenty fifteen study found it shows up afterward, when you look back. Not during the ride."),
 (54.4,60.0,"out","Now you know why your trip home feels shorter."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep68/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep68/vo/info.json","w"))




