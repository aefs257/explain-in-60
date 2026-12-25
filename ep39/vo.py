import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You're not angry. You're hungry."),
 (2.6,4.9,"h2","And one sentence can calm it down."),
 (5.0,14.0,"a","Skip a meal and your blood sugar dips. Your body can release stress hormones, like cortisol, to push it back up."),
 (14.2,24.0,"b","Those hormones can put you on edge. A slow line, a loud chewer. Suddenly, tiny things feel huge."),
 (24.2,34.0,"c","In a 2022 study, people rated their mood five times a day for three weeks. Hunger was linked to more anger and irritability."),
 (34.2,44.5,"d","But wait. Hunger isn't the whole story. A study at UNC found hungry people got crankier when they weren't paying attention to their feelings."),
 (44.7,53.5,"e","So name it. Say: I'm not mad, I'm just hungry. Noticing it might take the edge off. Then grab a snack."),
 (53.7,60.0,"out","Next time you snap, check your stomach. You're not angry. You're hungry."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep39/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep39/vo/info.json","w"))
