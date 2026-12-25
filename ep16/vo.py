import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Enough salt to bury every continent. Where did it come from?"),
 (5.0,14.0,"a","It starts with rain. Rain is slightly acidic, and over millions of years it slowly breaks down rocks on land."),
 (14.2,24.0,"b","Rivers carry those dissolved minerals to the sea. Sodium and chloride, the ingredients of table salt, keep piling up."),
 (24.2,34.0,"c","The sun evaporates seawater, but the salt stays behind. Fresh water rises into clouds, and the salt is trapped."),
 (34.2,44.5,"d","But wait. Rivers carry salt too, so why aren't they salty? Constant rain keeps diluting them, and they pass it all to the ocean."),
 (44.7,53.5,"e","Underwater volcanoes add minerals too. Today, scientists think salt going in and out is roughly balanced."),
 (53.7,60.0,"out","Did you know rain made the ocean salty? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep16/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep16/vo/info.json","w"))
