import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You might be carrying thousands of volts."),
 (2.6,4.9,"h2","The fix? One boring object."),
 (5.0,14.0,"a","Walk across a carpet, and your shoes scrape off electrons. Your body stores that extra charge, like a tiny battery with nowhere to go."),
 (14.2,24.0,"b","Then you touch a metal doorknob. Snap! The charge jumps across in a tiny spark. It lasts a split second, so it stings, but it's usually harmless."),
 (24.2,34.0,"c","How much? Static experts list walking on carpet in dry air at up to thirty five thousand volts. In humid air? About fifteen hundred."),
 (34.2,44.5,"d","But wait. Why winter? Cold air holds less moisture, and heaters dry it even more. Humid air leaves a thin water film that leaks charge away."),
 (44.7,53.5,"e","The fix: hold a key, and touch metal with it first. The spark hits the key, not your finger. A humidifier helps too."),
 (53.7,60.0,"out","So right now, you might be carrying thousands of volts. Grab your keys."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep34/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep34/vo/info.json","w"))
