import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/b2ade386-2468-4b51-9783-832b82e9fd57.m4a"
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
NAVY="#021A1C"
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

COR="#FF6F59"; CORD="#D94E3B"; BLU="#3B9BFF"; TEAL="#2EE6C5"; RED="#FF3B4E"; GRN="#4ADE80"; YEL="#FFD34D"; SAND="#F4E3C1"; GRY="#7A8A8C"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0A4A55"},{"offset":0.55,"color":"#04262D"},{"offset":1,"color":"#010B0E"}]}]}
layer("bg",bg,0,T)
for i in range(5):
    x=120+i*210
    layer(f"ray{i}",shape(path([(-40,-1000),(40,-1000),(160,1000),(-160,1000)],"#BFF6FF",0.05)),0,T,{"rotation":{"expression":f"return 8*math.sin(time*0.3+{i})"}},pos=(x,900))
random.seed(13)
for i in range(18):
    x=random.randint(20,1060); y=random.randint(300,1900); off=random.uniform(0,20); sz=random.choice([10,16,24])
    layer(f"bub{i}",shape(ring(sz,sz,"#BFF6FF",3,(0,0),0.5)),0,T,{"position":{"expression":f"return Vec.v2({x}+14*math.sin(time*1.2+{i}), 1950-((time+{off:.2f})*70)%1700)"}},pos=(x,y))
def octo(c=COR,cd=CORD):
    items=[]
    for i in range(8):
        sx=(i-3.5)/3.5; x0=-120+i*34
        pts=[(x0,40),(x0+sx*70,170),(x0+sx*90-sx*40,270),(x0+sx*180,350),(x0+sx*250,320)]
        items+=line(pts,c,40)
    items+=ell(300,200,c,(0,20))+ell(340,400,c,(0,-170))+ell(120,80,cd,(60,-260),0.6)+ell(60,40,cd,(-80,-300),0.6)
    for ex in (-70,70):
        items+=ell(84,84,"#FFFFFF",(ex,-10))+rr(46,16,"#111111",8,(ex,-6))
    return items
def heart(c,sz):
    return ell(sz*0.62,sz*0.62,c,(-sz*0.24,-sz*0.12))+ell(sz*0.62,sz*0.62,c,(sz*0.24,-sz*0.12))+path([(-sz*0.53,-sz*0.02),(sz*0.53,-sz*0.02),(0,sz*0.55)],c)
BEAT="local p=(time%0.6)/0.6; return value*(1+0.16*math.exp(-p*8))"
def hrt(id,s,e,pos,sz,c=RED,beat=True,fi=0.2):
    an={"opacity":fadeio(snap(e)-snap(s),fi),"scale":{"keyframes":[{"time":0,"value":[1,1]}]}}
    if beat: an["scale"]["expression"]=BEAT
    layer(id,shape(heart(c,sz)),s,e,an,pos=pos)
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#7A0E1E"},0,5.0,{"opacity":{"expression":"local p=(time%0.6)/0.6; return 0.08+0.30*math.exp(-p*7)*(time<2.6 and 1 or 0.4)"}})
layer("flash",{"kind":"color","color":"#FFFFFF"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":"#3B9BFF"},2.6,3.1,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hoct",shape(octo()),0,5.0,{"opacity":fadeio(5.0,0.01),
    "scale":{"keyframes":[{"time":0,"value":[1.5,1.5],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[0.9,0.9]}]},
    "position":{"keyframes":[{"time":0,"value":[W/2,1260]}],"expression":"local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.7))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77)+10*math.sin(time*2))"}},pos=(W/2,1260))
hrt("hh0",0.3,5.0,(W/2-270,720),110,fi=0.05)
hrt("hh2",0.6,5.0,(W/2+270,720),110,fi=0.05)
layer("hh1",shape(heart(RED,190)),0.45,2.6,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.05,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":BEAT}},pos=(W/2,700))
layer("hh1g",shape(heart(GRY,190)),2.6,5.0,{"opacity":fadeio(2.4,0.01),"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":"ease_out"},{"time":0.3,"value":[1,1]}]},
    "position":{"keyframes":[{"time":0,"value":[W/2,700]}],"expression":"local k=math.max(0,0.4-time)*30; return value+Vec.v2(k*math.sin(time*90),0)"}},pos=(W/2,700))
crack={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-10,-70]},{"point":[15,-30]},{"point":[-15,0]},{"point":[12,40]},{"point":[0,80]}]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.25,"value":1}]}},{"type":"stroke","color":"#1A1A1A","width":10}]}
layer("hcrk",crack,2.65,5.0,{"opacity":fadeio(2.35,0.01)},pos=(W/2,690))
flat={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-480,0]},{"point":[-200,0]},{"point":[-160,-90]},{"point":[-120,80]},{"point":[-80,0]},{"point":[480,0]}]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"linear"},{"time":0.8,"value":1}]}},{"type":"stroke","color":TEAL,"width":10}]}
layer("hecg",flat,2.4,5.0,{"opacity":fadeio(2.6,0.05)},pos=(W/2,900))
cnt="local t=math.min(1,time/0.9); return tostring(math.max(1,math.floor(3*t+0.5)))"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":230,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.05,5.0,
    {"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":0.9,"value":[1,1],"easing":"ease_out"},{"time":1.05,"value":[1.25,1.25]},{"time":1.3,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2-210,410))
T_("hlbl","HEARTS",0.4,5.0,420,96,"#FFFFFF",x=W/2+110,pop=False)
q=txt("…and one STOPS?!",96,RED,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1700))
# ---- A 5-14 three hearts ----
T_("a0","MEET THE OCTOPUS",5.1,14.1,420,88,COR)
S_("aoct",octo(),5.2,14.1,(W/2,1130),{"scale":popin(8.9,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1130]}],"expression":"return value+Vec.v2(0,10*math.sin(time*2))"}})
hrt("ah0",6.3,14.1,(W/2-105,1010),70,BLU)
hrt("ah2",6.5,14.1,(W/2+105,1010),70,BLU)
hrt("ah1",9.2,14.1,(W/2,900),120,RED)
S_("ac0",rr(640,90,"#03262B",45,(0,0),0.95),6.6,14.1,(W/2,580),{"scale":popin(7.5,0.3)})
T_("ac0t","2× GILL HEARTS → gills",6.6,14.1,580,48,BLU,900)
S_("ac1",rr(640,90,"#03262B",45,(0,0),0.95),9.4,14.1,(W/2,690),{"scale":popin(4.7,0.3)})
T_("ac1t","1× MAIN HEART → body",9.4,14.1,690,48,RED,900)
# ---- B 14.2-24 blue blood ----
T_("b0","BLUE BLOOD",14.3,24.1,420,120,BLU,anim=[{"preset":"shake","params":{"intensity":0.2}}])
drop=path([(0,-90),(64,20),(0,90),(-64,20)],BLU)+ell(130,130,BLU,(0,30))+ell(30,44,"#BFE0FF",(-25,0),0.7)
S_("bdrop",drop,14.5,24.1,(W/2,720),{"scale":popin(9.6,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,720]}],"expression":"return value+Vec.v2(0,8*math.sin(time*3))"}})
for n,t0 in enumerate([15.0,15.8,16.6,17.4]):
    layer(f"bdd{n}",shape(path([(0,-26),(18,6),(0,26),(-18,6)],BLU)+ell(36,36,BLU,(0,10))),t0,t0+0.8,{"opacity":fadeio(0.8,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,860],"easing":"ease_in"},{"time":0.8,"value":[W/2,1060]}]}},pos=(W/2,860))
for i,(sym,name,who,c,st) in enumerate([("Fe","IRON","you",RED,17.2),("Cu","COPPER","octopus",BLU,18.6)]):
    x=W/2-230+i*460
    S_(f"bt{i}",rr(380,300,"#03262B",30,(0,0),0.95)+ring(380,300,c,8,(0,0)) if False else rr(380,300,"#03262B",30,(0,0),0.95),st,24.1,(x,1260),{"scale":popin(24.1-st,0.3)})
    T_(f"bts{i}",sym,st,24.1,1210,120,c,x=x)
    T_(f"btn{i}",f"{name} • {who}",st,24.1,1340,40,"#FFFFFF",800,x=x,pop=False)
T_("b1","HEMOCYANIN carries the oxygen",20.2,24.1,1560,58,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 trade-off ----
T_("c0","THE TRADE-OFF",24.3,34.1,420,100,TEAL)
for i,(lbl,st) in enumerate([("Cold water ✓",25.6),("Low oxygen ✓",26.4)]):
    S_(f"cc{i}",rr(440,96,"#03262B",48,(0,0),0.95),st,34.1,(W/2-230+i*460,600),{"scale":popin(34.1-st,0.3)})
    T_(f"cct{i}",lbl,st,34.1,600,46,GRN,900,x=W/2-230+i*460)
for i,(lbl,h,c,st) in enumerate([("Hemoglobin\n(you)",560,RED,28.6),("Hemocyanin\n(octopus)",330,BLU,29.6)]):
    x=W/2-200+i*400
    layer(f"cb{i}",shape(rr(220,h,c,24,(0,-h/2))),st,34.1,{"opacity":fadeio(34.1-st,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.7,"value":[1,1]}]}},pos=(x,1400))
    T_(f"cbl{i}",lbl,st,34.1,1490,42,"#FFFFFF",800,x=x,pop=False)
T_("cax","O₂ carried",28.6,34.1,780,50,SAND,800,pop=False)
T_("c1","Less oxygen per drop",30.8,34.1,1650,60,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 heart stops when swimming ----
T_("d0","But wait…",34.3,44.6,420,110,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.3}}])
layer("doct",shape(octo()),34.4,44.6,{"opacity":fadeio(10.2,0.3),"scale":{"keyframes":[{"time":0,"value":[0.55,0.55]}]},
    "position":{"keyframes":[{"time":0,"value":[W/2,1500]},{"time":3.4,"value":[W/2,1500],"easing":"ease_out"},{"time":4.4,"value":[W/2,1150]},{"time":10.2,"value":[W/2,1100]}],"expression":"return value+Vec.v2(0,10*math.sin(time*3))"}},pos=(W/2,1500))
ecg={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[p[0],p[1]]} for p in
    [(-480,0),(-420,0),(-400,-80),(-380,70),(-360,0),(-260,0),(-240,-80),(-220,70),(-200,0),(-100,0),(-80,-80),(-60,70),(-40,0),(480,0)]]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0.6,"value":0,"easing":"linear"},{"time":4.4,"value":1}]}},{"type":"stroke","color":TEAL,"width":10}]}
layer("decg",ecg,34.4,44.6,{"opacity":fadeio(10.2)},pos=(W/2,700))
hrt("dh",34.4,37.8,(W/2-380,560),80,RED)
layer("dhg",shape(heart(GRY,80)),37.8,44.6,{"opacity":fadeio(6.8,0.05),"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":"ease_out"},{"time":0.3,"value":[1,1]}]}},pos=(W/2-380,560))
T_("dst","MAIN HEART: STOPPED",37.8,44.6,560,56,RED,900,x=W/2+60)
T_("dsw","while SWIMMING",38.4,44.6,840,52,SAND,800,pop=False)
T_("d1","Tires fast… so it prefers to CRAWL",40.6,44.6,1720,56,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 arms ----
T_("e0","SMART ARMS",44.8,53.6,420,110,TEAL)
S_("ering",ring(560,560,"#FFFFFF",44,(0,0),0.15),45.0,53.6,(W/2,900),{"scale":popin(8.6,0.3)})
pie={"kind":"shape","items":[{"type":"ellipse","size":[560,560]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0.6,"value":0,"easing":"ease_in_out"},{"time":2.2,"value":0.667}]}},{"type":"stroke","color":COR,"width":44}]}
layer("epie",pie,45.0,53.6,{"opacity":fadeio(8.6),"rotation":{"keyframes":[{"time":0,"value":-90}]}},pos=(W/2,900))
T_("efrac","2/3",45.6,53.6,880,190,"#FFFFFF")
T_("e1","of its neurons are in its ARMS",47.2,53.6,1290,58,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
for i,(lbl,st) in enumerate([("TASTE ✓",48.8),("TOUCH ✓",49.4),("REACT ✓",50.0)]):
    x=W/2-310+i*310
    S_(f"ech{i}",rr(280,96,"#03262B",48,(0,0),0.95),st,53.6,(x,1480),{"scale":popin(53.6-st,0.3)})
    T_(f"echt{i}",lbl,st,53.6,1480,44,GRN,900,x=x)
T_("e2","…each arm, on its own",50.6,53.6,1640,58,COR,800,pop=False)
# ---- OUT ----
T_("o1","Which fact got you?",53.8,60,560,96,"#FFFFFF")
for i,(lbl,c) in enumerate([("3 HEARTS",RED),("BLUE BLOOD",BLU),("SMART ARMS",TEAL)]):
    y=760+i*170
    S_(f"oc{i}",rr(640,130,c,40,(0,0),0.95),54.5+i*0.35,60,(W/2,y),{"scale":popin(5.5-i*0.35,0.3)})
    T_(f"oct{i}",lbl,54.5+i*0.35,60,y,64,"#FFFFFF",x=W/2)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1320,52,YEL,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#010B0E"},"layers":L}
json.dump(scene,open("ep13/scene.json","w")); print(len(L))
