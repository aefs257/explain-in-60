import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","Your fan isn't cooling the air."),
 (2.6,4.9,"h2","So why do you feel cooler?"),
 (5.0,14.0,"a","Turn on a fan, and the room's temperature barely changes. The motor even adds a tiny bit of heat. Fans cool people, not rooms."),
 (14.2,24.0,"b","Your body wraps itself in a thin layer of warm, damp air. A fan blows that layer away, so fresher air touches your skin."),
 (24.2,34.0,"c","It also speeds up sweat evaporating. Turning sweat into vapor pulls heat out of your skin. That's the cool feeling."),
 (34.2,45.6,"d","But wait. Once the air is hotter than about thirty five degrees, it can be warmer than your skin. Then a fan might blow heat onto you, especially in dry heat."),
 (45.8,54.2,"e","So leaving the room? Switch the fan off. It was only cooling you, and you're gone."),
 (54.4,60.0,"out","Remember: your fan isn't cooling the air. It's cooling you."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep65/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep65/vo/info.json","w"))




