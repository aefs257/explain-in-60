import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.5,"h1","You've never heard your real voice."),
 (2.6,4.9,"h2","Everyone else hears the recording."),
 (5.0,14.0,"a","When you speak, sound reaches your ears two ways: through the air, and through the bones of your skull."),
 (14.2,24.0,"b","Those bones boost the low tones. So inside your head, your voice sounds deeper and fuller than it really is."),
 (24.2,34.0,"c","A microphone only catches the air part. No bones. So the recording sounds higher and thinner, like a stranger."),
 (34.2,44.5,"d","But wait. In a 2013 study, people rated voice clips without knowing their own was included. They rated their own voice as more attractive."),
 (44.7,53.5,"e","So you don't really hate your voice. You're just not used to it. And that's the voice everyone else already knows."),
 (53.7,60.0,"out","So, have you ever heard your real voice? Tell me in the comments. Follow for more."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep28/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2))
json.dump(info,open("ep28/vo/info.json","w"))
