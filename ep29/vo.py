import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","Mosquitoes have a favorite."),
 (2.6,4.9,"h2","It might be you. Here is why."),
 (5.0,14.0,"a","Researchers at Rockefeller University collected skin scent samples from volunteers, and let mosquitoes choose."),
 (14.2,24.0,"b","Some people were mosquito magnets, again and again. Their skin was loaded with fatty acids called carboxylic acids."),
 (24.2,34.0,"c","And it didn't fade. Those levels stayed stable for a year or more. Once a magnet, likely always a magnet."),
 (34.2,44.5,"d","But wait. It's a link, not proof. Other skin chemicals might matter too, and scientists are still testing."),
 (44.7,53.5,"e","The hope: if we know the scent mosquitoes love, we might learn to hide it, or design better repellents."),
 (53.7,60.0,"out","So, are you their favorite? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep29/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep29/vo/info.json","w"))
