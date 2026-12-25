import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Crack! That sound? It's not your bones breaking."),
 (5.0,14.0,"a","Each knuckle is a joint, wrapped in a capsule full of synovial fluid, a slippery liquid that keeps the bones gliding."),
 (14.2,25.0,"b","When you stretch or bend the joint, the pressure inside drops so fast that a gas bubble suddenly forms. That's the pop."),
 (25.2,34.0,"c","In 2015, scientists filmed it happening inside an MRI. The bubble appeared in less than a third of a second."),
 (34.2,42.0,"d","And the gas lingers. That's why you usually wait about twenty minutes to crack the same knuckle again."),
 (42.2,53.5,"e","But does it cause arthritis? One doctor cracked only his left hand for sixty years. Neither hand got arthritis. Bigger studies agree."),
 (53.7,60.0,"out","Are you a knuckle cracker? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep11/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep11/vo/info.json","w"))
