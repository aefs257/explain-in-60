import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your hiccups might come from the womb."),
 (2.6,4.9,"h2","And a weird trick might stop them."),
 (5.0,14.0,"a","Hic! Your diaphragm, the big muscle under your lungs, suddenly twitches. Air rushes in, and your vocal cords snap shut. That snap is the hic."),
 (14.2,24.0,"b","Common triggers? Eating too fast, fizzy drinks, swallowing air, or a sudden temperature change in your stomach. Most bouts end in minutes."),
 (24.2,34.0,"c","But not always. An American farmer, Charles Osborne, hiccuped for sixty eight years, from nineteen twenty two to nineteen ninety."),
 (34.2,45.6,"d","But wait. Why hiccup at all? Babies hiccup in the womb from about nine weeks. In one small study, newborn hiccups sparked brain activity that might help them learn to breathe."),
 (45.8,54.2,"e","Now the trick. Sucking water hard through a narrow straw might stop them. In one study, most users said it worked."),
 (54.4,60.0,"out","So, your hiccups might come from the womb. Hic!"),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep53/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep53/vo/info.json","w"))
