import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.6,"hook","Does turkey really make you sleepy? It's mostly a myth."),
 (4.8,12.0,"a","Everyone blames tryptophan. Your brain turns it into serotonin, and melatonin, the sleep hormone."),
 (12.2,20.0,"b","But turkey has about the same tryptophan as chicken. And nobody naps after a chicken sandwich."),
 (20.2,32.0,"c","Here's the catch. To reach your brain, tryptophan has to squeeze through a gate, competing with all the other amino acids from that protein. Only a few make it in."),
 (32.2,42.0,"d","So what really knocks you out? Carbs. Pie, stuffing, and potatoes spike insulin, which clears out the competition, and lets tryptophan through."),
 (42.2,52.0,"e","But wait. The real culprit is the meal itself. A holiday plate can top three thousand calories, and your body slows down to digest."),
 (52.2,60.0,"out","So it's not the turkey. Blame the pie. Happy Thanksgiving, and follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep03/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep03/vo/info.json","w"))
