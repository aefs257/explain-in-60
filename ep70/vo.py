import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your resolution has a deadline."),
 (2.6,4.9,"h2","And it is sooner than you think."),
 (5.0,14.0,"a","January first feels like a clean slate. Scientists call it the fresh start effect. Gym visits jump after new beginnings."),
 (14.2,24.0,"b","But it fades. Strava looked at eight hundred million workouts and found many people quit in mid January. They called it Quitter's Day."),
 (24.2,34.0,"c","Why? Big, vague goals. Get fit. Be better. They give your brain no clear first step, so old habits win."),
 (34.2,45.6,"d","In a twenty twenty study of over a thousand people, goals to start something worked better than goals to quit something. About fifty nine percent, versus forty seven."),
 (45.8,54.2,"e","But wait. A slip isn't failure. Fresh starts come every Monday, every month, even on your birthday."),
 (54.4,60.0,"out","So make it small, make it a start, and beat the deadline."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep70/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep70/vo/info.json","w"))




