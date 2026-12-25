import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","This animal has three hearts. And one of them stops when it swims."),
 (5.0,14.0,"a","Meet the octopus. Two small hearts pump blood through its gills. The third, bigger heart sends it to the rest of the body."),
 (14.2,24.0,"b","And that blood is blue. Instead of iron, it uses a copper based molecule called hemocyanin to carry oxygen."),
 (24.2,34.0,"c","Hemocyanin works well in cold, low oxygen water. But it carries less oxygen than the hemoglobin in your blood."),
 (34.2,44.5,"d","But wait. When an octopus swims, that main heart stops beating. That's why octopuses tire quickly, and usually prefer to crawl."),
 (44.7,53.5,"e","Even stranger, about two thirds of its neurons are in its arms. Each arm can taste, touch and react on its own."),
 (53.7,60.0,"out","Which octopus fact surprised you most? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep13/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep13/vo/info.json","w"))
