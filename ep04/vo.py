import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.7,"hook","Black Friday has nothing to do with profits. The truth is darker."),
 (4.9,14.6,"a","Eighteen sixty-nine. Two investors try to corner the gold market. Prices crash, Wall Street panics. The first Black Friday."),
 (14.8,26.6,"b","The nineteen sixties, Philadelphia. After Thanksgiving, crowds flood the city. Traffic jams, shoplifting, chaos. Police called it Black Friday, and not nicely."),
 (26.8,35.5,"c","Stores hated the name. They even tried calling it Big Friday. It never caught on."),
 (35.7,46.3,"d","So in the late eighties, a new story spread. This is the day stores finally go from red ink, to black ink. Profit!"),
 (46.5,55.0,"e","But wait. That profit story showed up decades after the name. It's basically marketing."),
 (55.2,60.0,"out","And Cyber Monday? Invented in 2005. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep04/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep04/vo/info.json","w"))
