import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You can't tickle yourself. Try it."),
 (2.6,4.9,"h2","But a robot can fix that."),
 (5.0,14.0,"a","When you move, your brain predicts what the touch will feel like. A region called the cerebellum makes that forecast."),
 (14.2,24.0,"b","Then it uses the forecast to turn the feeling down. Brain scans show touch areas are less active when you tickle yourself."),
 (24.2,34.0,"c","Someone else's fingers? Your brain can't predict them. No warning, full tickle. That surprise is the whole trick."),
 (34.2,44.5,"d","But wait. Scientists built a robot that lets you tickle your own hand. Add a tiny delay, a fraction of a second, and it starts to tickle."),
 (44.7,53.5,"e","The longer the delay, the more tickly it felt. The prediction stops matching, so the touch feels like someone else's."),
 (53.7,60.0,"out","So no, you can't tickle yourself. Unless you bring a robot."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep37/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep37/vo/info.json","w"))
