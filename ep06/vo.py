import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.6,"hook","You asked: what about the Mariana Trench? Here's how Earth made it."),
 (4.8,15.0,"a","Under the Pacific, two giant plates collide. The older, heavier Pacific plate dives beneath the Philippine Sea plate, and drags the seafloor down."),
 (15.2,24.0,"b","The result? A crescent-shaped scar, two thousand five hundred kilometers long, and nearly eleven kilometers deep."),
 (24.2,35.0,"c","Nineteen sixty. Jacques Piccard and Don Walsh reach the bottom in the Trieste. They stay just twenty minutes, in a cloud of silt."),
 (35.2,44.0,"d","The next visit took fifty-two years. In twenty twelve, James Cameron dove down there, alone."),
 (44.2,54.5,"e","But wait. One of the strangest things ever spotted down there? A plastic bag. Nearly eleven kilometers deep."),
 (54.7,60.0,"out","Even the deepest place on Earth isn't safe from us. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep06/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep06/vo/info.json","w"))
