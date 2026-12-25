import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your dark mode might not save battery."),
 (2.6,4.9,"h2","It depends on two things."),
 (5.0,14.0,"a","On OLED screens, every pixel makes its own light. Show black, and those pixels switch off. That saves power."),
 (14.2,24.0,"b","But LCD screens use one backlight behind everything. Black pixels just block it, so dark mode saves very little."),
 (24.2,34.0,"c","A twenty twenty one Purdue study tested OLED phones. At thirty to fifty percent brightness, dark mode saved only about three to nine percent."),
 (34.2,45.6,"d","But wait. At full brightness, dark mode cut power use by up to forty seven percent. The brighter your screen, the bigger the win."),
 (45.8,54.2,"e","So the real trick? Dark mode on an OLED phone, and dim the screen too. Brightness matters a lot."),
 (54.4,60.0,"out","So yes, your dark mode can save battery. Just not always."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep67/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep67/vo/info.json","w"))




