import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","You're not sad. That onion is attacking your eyes."),
 (5.0,14.0,"a","Onions keep sulfur compounds and enzymes in separate parts of their cells. Cutting breaks the cells, and they mix."),
 (14.2,24.0,"b","An enzyme called alliinase makes a sulfenic acid. Then a second enzyme turns it into a gas, called the lachrymatory factor."),
 (24.2,34.0,"c","That gas drifts up to your eyes. Nerves detect the irritant, and your tear glands flood your eyes to wash it away."),
 (34.2,44.5,"d","But wait. That second enzyme was only discovered in 2002, by a team in Japan. Their work later won an Ig Nobel Prize."),
 (44.7,53.5,"e","Tip: chill the onion first, so less gas reaches your eyes. Japan even sells tearless onions."),
 (53.7,60.0,"out","Do onions make you cry? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep17/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep17/vo/info.json","w"))
