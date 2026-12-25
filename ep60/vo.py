import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your apple slice isn't going bad."),
 (2.6,4.9,"h2","And there's an apple that never browns."),
 (5.0,14.0,"a","Cut an apple, and you break open its cells. An enzyme called polyphenol oxidase spills out and meets compounds called phenols."),
 (14.2,24.0,"b","Add oxygen from the air, and they react. The result is brown pigment, a kind of melanin. Yes, a cousin of the pigment in your skin."),
 (24.2,34.0,"c","That's why it starts within minutes. It's not rot. A browned slice is still safe to eat. It just looks sad."),
 (34.2,45.6,"d","But wait. In twenty fifteen, the US approved an apple that barely browns. Scientists switched off the browning enzyme genes. It's called the Arctic apple."),
 (45.8,54.2,"e","No special apple? Squeeze some lemon on it. The acid slows the enzyme. Or keep slices in cold water, away from air."),
 (54.4,60.0,"out","So, your apple slice isn't going bad. It's just meeting the air."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep60/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep60/vo/info.json","w"))


