import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
for txt in ["This bone is a hundred fifteen million years old... and there might be blood inside.",
            "This bone is a hundred fifteen million years old. And there's blood inside?"]:
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        print(round(d,2),sp,txt)
        if d<=4.5: break
    if d<=4.5: break
sf.write("ep10/vo/hook.wav",a,sr)
info=json.load(open("ep10/vo/info.json"))
for r in info:
    if r[0]=="hook": r[2]=round(d,2); r[3]=sp
json.dump(info,open("ep10/vo/info.json","w"))
