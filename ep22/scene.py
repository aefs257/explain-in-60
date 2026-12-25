import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f2117d92-b5d4-4868-9066-2b9f184cbe2e.m4a"
def snap(v): return round(v*30)/30
def G(x): return [{"type":"group","contents":x}]
def ell(w,h,c,pos=(0,0),op=1): return G([{"type":"ellipse","size":[w,h],"position":list(pos)},{"type":"fill","color":c,"opacity":op}])
def ring(w,h,c,wd,pos=(0,0),op=1): return G([{"type":"ellipse","size":[w,h],"position":list(pos)},{"type":"stroke","color":c,"width":wd,"opacity":op}])
def rr(w,h,c,r=0,pos=(0,0),op=1): return G([{"type":"rect","size":[w,h],"roundness":r,"position":list(pos)},{"type":"fill","color":c,"opacity":op}])
def path(pts,c,op=1): return G([{"type":"path","closed":True,"vertices":[{"point":list(p)} for p in pts]},{"type":"fill","color":c,"opacity":op}])
def line(pts,c,wd): return G([{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"stroke","color":c,"width":wd}])
def grp(items,pos=(0,0),rot=0,op=1): return [{"type":"group","contents":list(reversed(items)),"position":list(pos),"rotation":rot,"opacity":op}]
def shape(items): return {"kind":"shape","items":list(reversed(items)) if all(i.get("type")=="group" for i in items) else items}
def txt(t,size,color="#FFFFFF",weight=800,wrap=920,anim=None,ls=None):
    c={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":color,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":14,"color":NAVY,"order":"fill-over-stroke"}}
    if anim: c["animations"]=anim
    if ls: c["letterSpacing"]=ls
    return c
def layer(id,content,start,end,anims=None,pos=(W/2,H/2)):
    s=snap(start); e=snap(end)
    lay={"id":id,"start":s,"duration":round(e-s,6),"timeMode":"layer","transform":{"position":list(pos)},"content":content}
    if anims: lay["animations"]=anims
    L.append(lay); return lay
POP={"kind":"cubic_bezier","control":[0.34,1.7,0.64,1]}
def fadeio(d,fi=0.3,fo=0.35):
    return {"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":fi,"value":1},{"time":round(d-fo,3),"value":1,"easing":"ease_in"},{"time":round(d,3),"value":0}]}
def popin(d,f=0.3):
    return {"keyframes":[{"time":0,"value":[f,f],"easing":POP},{"time":0.5,"value":[1,1]}]}

# ---- background ----
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#06213F"},{"offset":0.5,"color":"#020D1F"},{"offset":1,"color":"#000207"}]}]}
pass
NAVY="#04140F"
def poly(n,r,c,pos=(0,0),rot=0): return G([{"type":"polystar","starType":"polygon","points":n,"outerRadius":r,"position":list(pos),"rotation":rot},{"type":"stroke","color":c,"width":10}])
def T_(id,t,start,end,y,size=70,color="#FFFFFF",weight=900,anim=None,pop=True,x=W/2,wrap=920):
    d=snap(end)-snap(start); an={"opacity":fadeio(d)}
    if pop: an["scale"]=popin(d,0.4)
    return layer(id,txt(t,size,color,weight,wrap=wrap,anim=anim),start,end,an,pos=(x,y))
def S_(id,items,start,end,pos,extra=None,fi=0.3):
    d=snap(end)-snap(start); an={"opacity":fadeio(d,fi)}
    if extra: an.update(extra)
    return layer(id,shape(items),start,end,an,pos=pos)
BOB="return value+Vec.v2(0,14*math.sin(time*2.2))"

LIME="#B8F24A"; PINK="#FF5FA2"; CYN="#4FE3FF"; WHT="#FFFFFF"; GRY="#5E7A70"; RED="#FF4D5E"; GRN="#4ADE80"; YEL="#FFD34D"; DK="#0E2620"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#0F3A2E"},{"offset":1,"color":"#020A07"}]}]}
layer("bg",bg,0,T)
gl=[]
for i in range(1,9): gl+=line([(i*120-W/2,-H/2),(i*120-W/2,H/2)],LIME,2)
for j in range(1,16): gl+=line([(-W/2,j*120-H/2),(W/2,j*120-H/2)],LIME,2)
layer("grid",{"kind":"shape","items":[{"type":"group","contents":list(reversed(gl)),"opacity":0.05}]},0,T)
def phone(scr="#123D33"): return rr(420,820,"#0A0F0D",60,(0,0))+rr(380,740,scr,40,(0,10))+rr(120,20,"#000000",10,(0,-370))
def notif(c=PINK): return rr(320,110,WHT,30,(0,0))+ell(64,64,c,(-110,0))+rr(160,16,"#C8D0CC",8,(30,-18))+rr(110,16,"#C8D0CC",8,(5,18))
def waves(): return ring(560,880,LIME,8,(0,0),0.6)+ring(660,980,LIME,6,(0,0),0.35)
def person(c=LIME): return ell(110,110,c,(0,-170))+rr(120,200,c,50,(0,-20))
brain=ell(300,240,"#FF8FB1",(0,0))+ell(200,170,"#FF8FB1",(-90,-40))+ell(200,170,"#FF8FB1",(90,-40))+ell(180,150,"#FF8FB1",(-80,60))+ell(180,150,"#FF8FB1",(80,60))+line([(0,-120),(10,-40),(-10,40),(0,110)],"#D9668C",8)
BUZZ="local k=(time<2.4 and 1 or 0)*8; return value+Vec.v2(k*math.sin(time*120),0)"
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#6B1F4A"},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.08+0.25*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":PINK},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.45,"easing":"ease_out"},{"time":0.5,"value":0}]}})
PP=(W/2,1130)
layer("hwav",shape(waves()),0.05,2.4,{"opacity":{"expression":"return 0.5+0.5*math.sin(time*30)"},"scale":{"expression":"local u=(time*2)%1; return Vec.v2(0.9+0.15*u,0.9+0.15*u)"}},pos=PP)
layer("hph",shape(phone()),0,5.0,{"opacity":fadeio(5.0,0.01),"scale":{"keyframes":[{"time":0,"value":[1.5,1.5],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(PP)}],"expression":"local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*30+(time<2.4 and 8 or 0); return value+Vec.v2(k*math.sin(time*110),k*math.cos(time*77)*0.3)"}},pos=PP)
layer("hnot",shape(notif()),0.9,2.5,{"opacity":fadeio(1.6,0.05,0.02),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=(PP[0],PP[1]-200))
for i in range(8):
    a=math.radians(i*45); dx=math.cos(a)*360; dy=math.sin(a)*300
    layer(f"hsh{i}",shape(path([(0,-26),(22,12),(-18,18)],WHT,0.9)),2.5,3.7,{"opacity":fadeio(1.2,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[PP[0],PP[1]-200],"easing":"ease_out"},{"time":1.1,"value":[PP[0]+dx,PP[1]-200+dy]}]},"rotation":{"expression":f"return time*{300+i*60}"}},pos=(PP[0],PP[1]-200))
layer("hzero",{"kind":"text","text":"0 notifications","font":{"family":"inter-variable","size":44,"weight":800},"color":"#9FB8AE","alignment":"center","verticalAlign":"center"},2.7,5.0,{"opacity":fadeio(2.3,0.2)},pos=(PP[0],PP[1]-150))
bz={"kind":"text","text":"BZZT!","font":{"family":"inter-variable","size":150,"weight":900},"color":LIME,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.6}}]}
layer("hbz",bz,0.05,2.4,{"opacity":fadeio(2.35,0.02,0.15),"rotation":{"keyframes":[{"time":0,"value":-12}]}},pos=(W/2+260,700))
cnt="local t=math.min(1,time/1.3); t=1-(1-t)^3; return tostring(math.floor(89*t+0.5))..'%'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":210,"weight":900},"color":PINK,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.3,"value":[1,1],"easing":"ease_out"},{"time":1.45,"value":[1.2,1.2]},{"time":1.7,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2-200,420))
T_("hlbl","felt a FAKE buzz",0.5,5.0,560,52,WHT,x=W/2-200,pop=False,wrap=500)
q=txt("Did it REALLY buzz?!",96,LIME,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1700))
# ---- A 5-14 phantom vibration ----
T_("a0","PHANTOM VIBRATION",5.1,14.1,420,92,LIME)
for i in range(10):
    r_,c_=divmod(i,5); x=W/2-400+c_*200; y=800+r_*300; st=6.0+i*0.15
    c=PINK if i<9 else GRY
    S_(f"ap{i}",person(c),st,14.1,(x,y),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.7,0.7]}]}})
T_("a1","9 in 10 college students",8.2,14.1,1320,66,PINK)
S_("ach",rr(700,90,DK,45,(0,0),0.95),9.6,14.1,(W/2,1450),{"scale":popin(4.5,0.3)})
T_("acht","Drouin, 2012 • 290 students",9.6,14.1,1450,42,CYN,800,pop=False)
T_("a2","\"I felt my phone buzz… it didn't\"",10.8,14.1,1620,52,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 brain guessing ----
T_("b0","YOUR BRAIN GUESSES",14.3,24.1,420,88,CYN)
S_("bbr",brain,14.5,24.1,(W/2,1000),{"scale":popin(9.6,0.3)})
for i,(lbl,c,x,st) in enumerate([("CLOTHES\nMOVING?",GRY,W/2-300,15.8),("NOTIFICATION?",PINK,W/2+300,17.2)]):
    S_(f"bb{i}",rr(330,150,DK,40,(0,0),0.95)+G([{"type":"rect","size":[330,150],"roundness":40},{"type":"stroke","color":c,"width":6}]),st,24.1,(x,700),{"scale":popin(24.1-st,0.3)})
    T_(f"bbt{i}",lbl,st,24.1,700,40,c if c!=GRY else WHT,900,x=x,wrap=300,pop=False)
for i,x in enumerate([W/2-300,W/2+300]):
    layer(f"bln{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[x-W/2,780-960]},{"point":[(x-W/2)*0.3,880-960]}]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.4,"value":1}]}},{"type":"stroke","color":WHT,"width":6}]},16.4+i*1.4,24.1,{"opacity":fadeio(7.7-i*1.4,0.1)},pos=(W/2,960))
T_("bq","??",18.5,24.1,1000,120,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("b1","It can't always tell the difference",19.8,24.1,1560,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 false alarm ----
T_("c0","A FALSE ALARM",24.3,34.1,420,100,RED)
bell=path([(-110,60),(-80,-60),(0,-110),(80,-60),(110,60)],YEL)+rr(260,30,YEL,14,(0,70))+ell(50,50,YEL,(0,105))
S_("cbell",bell,24.5,34.1,(W/2,800),{"scale":popin(9.6,0.3),"rotation":{"expression":"return 15*math.sin(time*25)*math.max(0,1-time*0.3)"}})
for i,(lbl,st) in enumerate([("EXPECTING a message",26.0),("Feeling ANXIOUS",27.0)]):
    S_(f"cc{i}",rr(620,100,DK,50,(0,0),0.95),st,34.1,(W/2,1060+i*130),{"scale":popin(34.1-st,0.3)})
    T_(f"cct{i}",lbl+"  ↑",st,34.1,1060+i*130,48,PINK,900,pop=False)
T_("c1","→ brain MIGHT shout \"BUZZ!\" faster",28.8,34.1,1420,56,LIME,900)
T_("c2","Scientists' best explanation",30.4,34.1,1600,44,CYN,800,pop=False)
# ---- D 34.2-44.5 hospital workers ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
cross=rr(80,240,RED,10,(0,0))+rr(240,80,RED,10,(0,0))
S_("dcr",ell(320,320,WHT,(0,0))+cross,35.2,44.6,(W/2-220,880),{"scale":popin(9.4,0.3)})
pager=rr(240,150,"#2A3A35",24,(0,0))+rr(180,70,"#9FE6A0",10,(0,-15))+ell(26,26,LIME,(80,45))
S_("dpg",pager,36.0,44.6,(W/2+220,880),{"scale":popin(8.6,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+220,880]}],"expression":"return value+Vec.v2(6*math.sin(time*90)*(math.floor(time*2)%2),0)"}})
T_("d1","HOSPITAL WORKERS",37.2,44.6,1150,72,WHT)
T_("d2","…just as common",38.6,44.6,1260,56,PINK,900,pop=False)
T_("d3","It's not just a student thing",40.4,44.6,1580,56,LIME,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 good news ----
T_("e0","GOOD NEWS",44.8,53.6,420,110,GRN)
face=ell(260,260,YEL,(0,0))+ell(30,40,NAVY,(-55,-30))+ell(30,40,NAVY,(55,-30))+line([(-65,40),(0,85),(65,40)],NAVY,12)
S_("eface",face,45.0,53.6,(W/2,800),{"scale":popin(8.6,0.3)})
T_("e1","Most people aren't BOTHERED by it",46.2,53.6,1040,56,WHT,900)
S_("etog",rr(240,120,GRY,60,(0,0)),48.6,53.6,(W/2-150,1300),{"scale":popin(5.0,0.3)})
layer("eknob",shape(ell(100,100,WHT,(0,0))),48.6,53.6,{"opacity":fadeio(5.0),"position":{"keyframes":[{"time":0,"value":[W/2-90,1300],"easing":"ease_in_out"},{"time":0.8,"value":[W/2-210,1300]}]}},pos=(W/2-90,1300))
T_("etl","VIBRATE: OFF",48.8,53.6,1300,52,LIME,900,x=W/2+170,pop=False)
T_("e2","…might help if it bugs you",49.8,53.6,1560,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Did your phone FAKE buzz today?",53.8,60,600,84,WHT)
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,LIME,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#020A07"},"layers":L}
json.dump(scene,open("ep22/scene.json","w")); print(len(L))
