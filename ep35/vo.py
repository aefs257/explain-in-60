import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Your snooze button might not be evil."),
 (2.6,4.9,"h2","But there's one big catch."),
 (5.0,14.0,"a","That groggy feeling after waking is called sleep inertia. It usually fades within fifteen to sixty minutes."),
 (14.2,24.0,"b","In a twenty twenty-three Swedish survey of about seventeen hundred people, sixty nine percent said they snooze or set extra alarms, at least sometimes."),
 (24.2,34.0,"c","Then scientists put thirty one regular snoozers in a sleep lab. After thirty minutes of snoozing, they lost a bit of sleep, but weren't sleepier."),
 (34.2,44.5,"d","But wait. On some tests, the snoozers were a little sharper right after waking, maybe because no one got yanked out of deep sleep."),
 (44.7,53.5,"e","The catch: everyone tested was a habitual snoozer who falls back asleep easily. If that's not you, just get up."),
 (53.7,60.0,"out","So your snooze button might not be evil. Just remember the catch."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep35/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep35/vo/info.json","w"))
