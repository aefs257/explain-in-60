import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You think four ninety-nine is four."),
 (2.6,4.9,"h2","And that trick can even sell more."),
 (5.0,14.0,"a","It's called the left digit effect. Your brain judges a price by its first digit, maybe before you even finish reading it."),
 (14.2,24.0,"b","In a 2005 study, prices ending in ninety-nine felt smaller, but only when the first digit changed. Like two ninety-nine versus three."),
 (24.2,34.0,"c","Then it gets weird. A catalog sold the same dress at 44, 49, and 54 dollars. The 49 dollar price sold the most."),
 (34.2,44.5,"d","But wait. It doesn't always work. In a 2020 study, two ninety-nine looked cheaper only next to a higher price. Alone, it felt just like three."),
 (44.7,53.5,"e","The fix takes two seconds. Round every price up in your head. Four ninety-nine is five."),
 (53.7,60.0,"out","So next time you see four ninety-nine, don't think four."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep47/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep47/vo/info.json","w"))
