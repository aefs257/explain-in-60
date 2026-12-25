import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Light can push a spaceship. Until it starts slowing it down."),
 (5.0,14.0,"a","Light has no mass, but it does carry momentum. Every photon that bounces off a mirror gives it a tiny push."),
 (14.2,24.0,"b","In 2010, Japan's IKAROS proved it. A sail thinner than a human hair, pushed by sunlight alone, flew past Venus."),
 (24.2,34.0,"c","Breakthrough Starshot wants to go further. Giant lasers pushing tiny chips to twenty percent of light speed, reaching Alpha Centauri in about twenty years."),
 (34.2,44.5,"d","But wait. A 2026 study found that near seventy-five percent of light speed, some of the scattered light starts acting like a brake."),
 (44.7,53.5,"e","The laser still pushes forward, just far less efficiently. The faster you go, the harder it gets."),
 (53.7,60.0,"out","Would you ride a light sail to another star? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep12/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep12/vo/info.json","w"))
