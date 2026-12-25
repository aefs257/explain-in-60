import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,4.8,"hook","That song from this morning? It's still playing in your head. Why?"),
 (5.0,14.0,"a","It's called an earworm. In a Finnish survey of nearly twelve thousand people, over ninety percent got one every week."),
 (14.2,24.0,"b","Scientists call it involuntary musical imagery. Your brain replays a song without asking. Some people can even change its tempo."),
 (24.2,34.0,"c","One clue: your inner voice, the silent voice you use to think and rehearse words, might help keep the loop going."),
 (34.2,44.5,"d","But wait. A University of Reading study found that chewing gum cut how often people heard a catchy song in their heads."),
 (44.7,53.5,"e","Chewing may keep the muscles of your silent speech busy. Finger tapping helped less. So, gum might be your off switch."),
 (53.7,60.0,"out","What song is stuck in your head right now? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12,1.18,1.24]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep25/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep25/vo/info.json","w"))
