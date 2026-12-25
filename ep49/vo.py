import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your ice cubes are hiding air."),
 (2.6,4.9,"h2","And boiling won't fix it."),
 (5.0,14.0,"a","Tap water holds dissolved air. In the freezer, your cube freezes from the outside in, building a shell of clear ice first."),
 (14.2,24.0,"b","But ice can't hold that air. It gets pushed toward the middle, and with nowhere to escape, it's trapped as tiny bubbles."),
 (24.2,34.0,"c","Those bubbles scatter light, so the center looks white and cloudy. It's mostly air, not dirt. Some minerals might gather there too."),
 (34.2,44.5,"d","But wait. What about boiling the water first? It removes some air, but tests found the center still turns hazy. The real problem is direction."),
 (44.7,53.5,"e","The fix: freeze water in a small cooler with the lid off. It freezes from the top down, and the top part comes out crystal clear."),
 (53.7,60.0,"out","So next time your ice looks cloudy, it's just hiding air."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep49/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep49/vo/info.json","w"))
