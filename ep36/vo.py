import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your coffee can wake your gut. Fast."),
 (2.6,4.9,"h2","And it's not just the caffeine."),
 (5.0,14.0,"a","In a nineteen ninety study, scientists asked young adults about coffee. About three in ten said it sent them to the bathroom."),
 (14.2,24.0,"b","Then they measured the colon directly. In people who felt it, colon activity jumped within about four minutes. Way too fast for coffee to get there."),
 (24.2,34.0,"c","So it's a signal. Coffee in your stomach seems to tell your colon to get moving. And plain hot water? It didn't do that."),
 (34.2,44.5,"d","But wait. Decaf worked too. So it's not just caffeine. A later study found regular coffee was stronger, but decaf still had a kick."),
 (44.7,53.5,"e","Scientists still aren't sure exactly why. Coffee is a complex mix of chemicals, and your gut may react to more than one."),
 (53.7,60.0,"out","So that morning rush? Your coffee can wake up your gut in minutes."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep36/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep36/vo/info.json","w"))
