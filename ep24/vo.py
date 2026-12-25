import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","Pay with a card, and you might spend twice as much. Seriously?"),
 (5.0,14.0,"a","In an MIT study, people bid on basketball tickets. Some were told they'd pay cash. Others, by credit card."),
 (14.2,24.0,"b","The card group bid more than twice as much, for the exact same tickets. And they didn't even know it was an experiment."),
 (24.2,34.0,"c","Researchers call it the pain of paying. Handing over cash feels like a loss. A card, or a tap of your phone, might hide that sting."),
 (34.2,44.5,"d","But wait. The study didn't prove why. The pain of paying is the leading explanation, but it's still an interpretation."),
 (44.7,53.5,"e","Holiday shopping tip: set a budget, and check your total before you tap. Seeing the number might bring the sting back."),
 (53.7,60.0,"out","Do you spend more with card or cash? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep24/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep24/vo/info.json","w"))
