import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.6,"hook","Stores are hacking your brain right now. Here are three tricks."),
 (4.8,17.0,"a","Trick one: the nine. Nineteen ninety-nine feels way cheaper than twenty. Your brain grabs the first digit and moves on. That's why so many prices end in nine."),
 (17.2,28.0,"b","Trick two: the anchor. Was two hundred, now ninety-nine. That crossed-out price isn't there to inform you. It makes the deal feel huge."),
 (28.2,39.0,"c","Trick three: the countdown. Only three left. Ends in two hours. Scarcity pushes you to decide fast, before your logic catches up."),
 (39.2,51.0,"d","But wait. The biggest trick is inside you. Dopamine is more about wanting than having. Your brain often gets its biggest buzz before you even buy."),
 (51.2,60.0,"out","So next time you see point ninety-nine, smile. You know the game. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep07/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep07/vo/info.json","w"))
