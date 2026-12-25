import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
lines=[
 (0.1,2.55,"h1","You haven't restarted your phone in weeks."),
 (2.6,4.9,"h2","Even the NSA says you should."),
 (5.0,14.0,"a","Restarting ends every running process and wipes your phone's temporary memory, called RAM. Your photos and apps stay safe."),
 (14.2,24.0,"b","Over time, some apps leak memory, grabbing space and never giving it back. Leftover background tasks pile up. A restart clears them all."),
 (24.2,34.0,"c","And there's a security reason. America's National Security Agency suggests turning your phone off and on once a week."),
 (34.2,44.5,"d","But wait. It's not magic. Some malware hides only in memory, so a reboot can wipe it. But attackers can try again. So keep your phone updated too."),
 (44.7,53.5,"e","And swiping apps closed isn't the same thing. A full restart refreshes the whole system, not just one app."),
 (53.7,60.0,"out","So, you haven't restarted your phone in weeks? Maybe do it tonight."),
]
info=[]
for st,en,id,txt in lines:
    room=en-st-0.15
    for sp in [1.0,1.06,1.12]:
        a,sr=k.create(txt,voice="am_michael",speed=sp,lang="en-us"); d=len(a)/sr
        if d<=room: break
    sf.write(f"ep52/vo/{id}.wav",a,sr); info.append((id,st,round(d,2),sp,room)); print(id,st,round(d,2),sp,round(room,2), "OVER" if d>room else "")
json.dump(info,open("ep52/vo/info.json","w"))
