import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You can smell the rain coming."),
 (2.6,4.9,"h2","But that smell isn't the rain."),
 (5.0,14.0,"a","That earthy smell has a name: petrichor. Scientists coined it in 1964. It means the blood of the stone."),
 (14.2,24.0,"b","A big part of it is geosmin, made by tiny soil bacteria. Some noses can detect just five parts per trillion."),
 (24.2,34.0,"c","How does it reach you? MIT filmed raindrops hitting soil. They trap tiny bubbles that pop like champagne, and that mist might carry the scent."),
 (34.2,44.5,"d","But wait. That sharp smell before a storm? That's often ozone, made by lightning and pushed ahead by the wind."),
 (44.7,53.5,"e","And gentle rain might smell stronger than a downpour. Heavy drops hit too fast to make many bubbles."),
 (53.7,60.0,"out","So next time you smell the rain coming, remember: it's not the rain."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep46/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep46/vo/info.json","w"))
