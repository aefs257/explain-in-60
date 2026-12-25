import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You can measure a storm by counting."),
 (2.6,4.9,"h2","And one number means get inside."),
 (5.0,14.0,"a","Lightning heats the air around it to about thirty thousand degrees Celsius. That's five times hotter than the surface of the Sun."),
 (14.2,24.0,"b","That super hot air blasts outward, like a sonic boom. That's thunder. The crack comes from the closest part of the bolt, the rumble from farther away."),
 (24.2,34.0,"c","Light reaches you almost instantly, but sound is slow. So count the seconds from flash to boom. Every three seconds is about one kilometer."),
 (34.2,45.6,"d","But wait. Lightning can strike about sixteen kilometers away from a storm. So if you can hear thunder, you're close enough to be struck."),
 (45.8,54.2,"e","Here's the number. Count less than thirty? Go indoors. Then wait thirty minutes after the last thunder."),
 (54.4,60.0,"out","So, you can measure a storm by counting. One, two, three."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep58/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep58/vo/info.json","w"))
