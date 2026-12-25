import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You sneeze when you see the sun?"),
 (2.6,4.9,"h2","Blame your family. Here's how."),
 (5.0,14.0,"a","Step into bright light, and some people just sneeze. Estimates say ten to thirty five percent of us do it."),
 (14.2,24.0,"b","Scientists gave it a funny name: ACHOO syndrome. Autosomal dominant compelling helio ophthalmic outburst."),
 (24.2,34.0,"c","The leading idea is crossed wires. A blast of light might spill over into the nerve that senses a tickle in your nose. Achoo!"),
 (34.2,45.6,"d","But wait. It runs in families. If one parent has it, each child has about a fifty percent chance. And the gene still hasn't been found."),
 (45.8,54.2,"e","It's harmless, but a sneeze closes your eyes, which is risky while driving. So in bright sun, sunglasses on."),
 (54.4,60.0,"out","So, you sneeze when you see the sun? Blame your family."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep61/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep61/vo/info.json","w"))



