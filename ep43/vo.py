import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You got goosebumps from a song. Why?"),
 (2.6,4.9,"h2","And why doesn't everyone?"),
 (5.0,14.0,"a","Goosebumps are an ancient reflex. Tiny muscles pull each hair upright. Furry animals puff up to stay warm, or to look bigger."),
 (14.2,24.0,"b","We lost most of the fur, but kept the reflex. Cold can trigger it. Fear can trigger it. And, strangely, so can music."),
 (24.2,34.0,"c","Brain scans show that at a song's most emotional moment, your brain can release dopamine, a chemical tied to reward and pleasure."),
 (34.2,44.5,"d","But wait. Not everyone gets music chills. A small study found people who do had more connections between hearing areas and emotion areas."),
 (44.7,53.5,"e","Even the wait matters. A different brain area becomes active in the seconds before the big moment hits."),
 (53.7,60.0,"out","So next time a song gives you goosebumps, that's your brain, and your furry past."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep43/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep43/vo/info.json","w"))
