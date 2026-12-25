import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Stop. The five second rule is fake."),
 (2.6,4.9,"h2","Scientists tested it. It's gross."),
 (5.0,14.0,"a","Rutgers scientists dropped four foods on steel, tile, wood, and carpet. Watermelon, bread, buttered bread, and gummy candy."),
 (14.2,24.0,"b","They left each one there for under one second, five, thirty, or three hundred seconds. Then they counted the bacteria that jumped on."),
 (24.2,34.0,"c","The result? Bacteria can move onto food in less than one second. Wet watermelon picked up the most. Gummy candy, the least."),
 (34.2,44.5,"d","But wait. Time still matters. Longer contact meant more bacteria. And carpet passed on less than tile or steel. Surprising, right?"),
 (44.7,53.5,"e","So the rule isn't totally wrong. It's just way too generous. Wetness and the floor matter more than the clock."),
 (53.7,60.0,"out","Five seconds? Bacteria need less than one. Would you still eat it? Comment below."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep31/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep31/vo/info.json","w"))
