import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your breath is a tiny cloud machine."),
 (2.6,4.9,"h2","And it doesn't even need freezing air."),
 (5.0,14.0,"a","Every breath you let out is warm, close to body temperature, and packed with invisible water vapor."),
 (14.2,24.0,"b","Cold air can't hold much water. When your warm breath mixes with it, it cools fast, below its dew point."),
 (24.2,34.0,"c","The extra vapor condenses into millions of tiny droplets. That white puff is a real, mini cloud."),
 (34.2,44.5,"d","But wait. Cold alone isn't enough. On a very dry day, you might see nothing. On a damp, chilly day, you can see it even above freezing."),
 (44.7,53.5,"e","Jet contrails work the same way. Hot, wet exhaust meets icy air, and turns into a cloud in the sky."),
 (53.7,60.0,"out","So next cold morning, breathe out. You just made a cloud."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep38/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep38/vo/info.json","w"))
