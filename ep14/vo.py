import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Why sixty seconds, not a hundred? Blame the Babylonians."),
 (5.0,14.0,"a","The Sumerians, and later the Babylonians, counted in base sixty. Their astronomers used it to track the sky."),
 (14.2,24.0,"b","Why sixty? It splits cleanly into halves, thirds, quarters, fifths, sixths, tenths and twelfths. A hundred can't even make a clean third."),
 (24.2,34.0,"c","Greek astronomers borrowed it. In Latin, the first small part became the minute. The second small part became, well, the second."),
 (34.2,44.5,"d","But wait. In 1793, revolutionary France tried decimal time. Ten hours a day, a hundred minutes an hour. It didn't last."),
 (44.7,53.5,"e","Today, one second is defined by an atom. Over nine billion ticks of a cesium atom, every single second."),
 (53.7,60.0,"out","Should we switch to decimal time? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep14/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep14/vo/info.json","w"))
