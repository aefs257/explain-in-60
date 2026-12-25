import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,5.0,"hook","Noise-cancelling headphones don't block sound. They fight it with more sound."),
 (5.2,15.0,"a","Sound is a wave of pressure. Tiny microphones on your headphones listen to the noise around you, thousands of times every second."),
 (15.2,24.0,"b","Then a chip creates the exact opposite wave. Where the noise pushes, the anti-noise pulls."),
 (24.2,33.5,"c","Push plus pull equals zero. The two waves cancel out, and the noise fades before it reaches your ear."),
 (33.7,44.0,"d","It works best on low, steady sounds, like airplane engines. Sudden sounds, like voices, are harder, so the ear cushions help block those."),
 (44.2,54.5,"e","But wait. The idea was patented back in the nineteen thirties. It took until nineteen eighty-six to reach pilots' ears."),
 (54.7,60.0,"out","So yes, your silence is actually sound. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep08/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep08/vo/info.json","w"))
