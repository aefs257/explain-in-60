import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.3,"hook","How deep is the ocean... really? Let's dive."),
 (4.3,"s0","Forty meters. Most scuba divers stop right here."),
 (8.3,"s1","Two hundred meters. Sunlight fades... the twilight zone begins."),
 (13.3,"s2","Three hundred thirty-two. The deepest scuba dive ever recorded."),
 (18.3,"s3","Eight hundred twenty-eight. The Burj Khalifa would disappear completely."),
 (23.3,"s4","One thousand meters. The midnight zone. No sunlight. Ever."),
 (28.3,"s5","Two thousand two hundred fifty. Sperm whales hunt giant squid down here."),
 (33.3,"s6","Three thousand seven hundred. The average depth of the ocean."),
 (38.3,"s7","Three thousand eight hundred. The wreck of the Titanic."),
 (43.3,"s8","Eight thousand eight hundred forty-nine. Even Mount Everest would vanish."),
 (49.3,"s9","Ten thousand nine hundred thirty-five. Challenger Deep. The deepest point on Earth."),
 (55.3,"out","But what lives... down here? Follow for part two."),
]
ends=[4,8,13,18,23,28,33,38,43,49,55,60]
info=[]
for (st,id,txt),en in zip(lines,ends):
    room=en-st-0.15
    for sp in [1.0,1.08,1.16,1.24,1.32,1.4]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us")
        d=len(a)/sr
        if d<=room: break
    sf.write(f"vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room))
    print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("vo/info.json","w"))
