import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","One bite of ice cream, and your head feels like it's splitting. Why?"),
 (5.0,14.0,"a","It's called brain freeze. The official name? Sphenopalatine ganglioneuralgia. Try saying that with a mouthful of ice cream."),
 (14.2,24.0,"b","Something icy hits the roof of your mouth. In a Harvard led study, a major artery in the brain suddenly widened."),
 (24.2,34.0,"c","That rush of blood may raise the pressure inside your skull. Researchers think that's what causes the pain."),
 (34.2,44.5,"d","But wait. As the artery narrows again, the pain fades. And that blood surge might even help keep your brain warm."),
 (44.7,53.5,"e","Quick fix? Slow down, and warm the roof of your mouth, like pressing your tongue up there. It might help."),
 (53.7,60.0,"out","What gives you the worst brain freeze? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep23/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep23/vo/info.json","w"))
