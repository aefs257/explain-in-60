import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Summers used to last forever. Now a whole year just vanishes. Why?"),
 (5.0,14.0,"a","One old idea: at age five, one year is a fifth of your whole life. At fifty, it's just one fiftieth."),
 (14.2,24.0,"b","But psychologists think memory matters more. We judge how long a stretch of time felt by how many new memories it left behind."),
 (24.2,34.0,"c","Childhood is packed with firsts. As adults, routines repeat, days blur together, and the years leave fewer markers."),
 (34.2,44.5,"d","But wait. That's why a great holiday flies by, yet later feels long. Psychologist Claudia Hammond calls it the holiday paradox."),
 (44.7,53.5,"e","Want time to feel longer? Try new places, new skills, even a new route home. New memories might stretch your year."),
 (53.7,60.0,"out","Did this year fly by for you? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep19/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep19/vo/info.json","w"))
