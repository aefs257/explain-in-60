import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.6,"hook","Snow isn't actually white. Every single flake is clear ice."),
 (4.8,15.0,"a","So why does it look white? Each flake has dozens of tiny surfaces. Light bounces off them in every direction, and all colors mixed look white."),
 (15.2,24.0,"b","Pack snow tight, and light travels deeper. Ice soaks up a little red, so the snow starts to glow blue."),
 (24.2,35.0,"c","And why six sides? Water molecules lock together in a hexagon. Every snowflake grows outward from that six-sided core."),
 (35.2,45.0,"d","As it falls, tiny changes in temperature and humidity shape each arm. That's why we say no two are alike."),
 (45.2,54.5,"e","But wait. In nineteen eighty-eight, a scientist found two that looked identical. They were tiny, simple crystals."),
 (54.7,60.0,"out","So, maybe not so unique after all. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep09/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep09/vo/info.json","w"))
