import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
txt="Snow is not white. Every single flake is made of clear ice."
for sp in [1.0,1.06,1.12]:
    a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr; print(round(d,2),sp)
    if d<=4.4: break
sf.write("ep09/vo/hook.wav",a,sr)
info=json.load(open("ep09/vo/info.json"))
for r in info:
    if r[0]=="hook": r[1]=0.25; r[2]=round(d,2); r[3]=sp
json.dump(info,open("ep09/vo/info.json","w"))
