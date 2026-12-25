import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/253eac7f-6f43-4a7c-a10b-d558103eaca0.m4a"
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
NAVY="#0A1F3D"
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

YEL="#FFE066"; WHT="#FFFFFF"; CYN="#9BEBFF"; GRY="#C8D8F0"; GRN="#7BEFA0"; RED="#FF5A6E"; ORG="#FFA24D"; PUR="#C9A0FF"; PNK="#FF9FB8"; SKIN="#F2B48C"; DRK="#0A1F3D"; MINT="#6FF0D2"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2D6BC0"},{"offset":0.55,"color":"#1C4E8A"},{"offset":1,"color":"#0A1F3D"}]}]}
layer("bg",bg,0,T)
for i in range(7):
    y=320+i*230
    layer(f"bw{i}",shape(rr(260,10,WHT,5,(0,0),0.10)),0,T,{"position":{"keyframes":[{"time":0,"value":[-200,y]}],"expression":f"return value+Vec.v2((time*{300+i*40}+{i*170})%1500,0)"}},pos=(-200,y))
def blades(s=1.0,c=WHT): return ell(90*s,260*s,c,(0,-130*s),0.95)
def fanbase(s=1.0): return rr(24*s,330*s,GRY,12*s,(0,330*s))+rr(260*s,40*s,GRY,20*s,(0,500*s))+ring(620*s,620*s,GRY,14*s)
def person(s=1.0): return ell(150*s,150*s,SKIN,(0,-260*s))+rr(170*s,320*s,SKIN,70*s,(0,-20*s))+rr(60*s,280*s,SKIN,30*s,(-45*s,260*s))+rr(60*s,280*s,SKIN,30*s,(45*s,260*s))
def thermo(s=1.0,c=RED,lvl=0.5): return rr(70*s,420*s,WHT,35*s,(0,0))+ell(130*s,130*s,WHT,(0,230*s))+ell(100*s,100*s,c,(0,230*s))+rr(36*s,380*lvl*s,c,18*s,(0,190*s-190*lvl*s))
def drop(s=1.0,c=CYN): return path([(0,-40*s),(22*s,10*s),(0,30*s),(-22*s,10*s)],c)+ell(44*s,44*s,c,(0,12*s))
def sun(s=1.0):
    r=[]
    for k in range(8):
        a=k*math.pi/4; r+=ell(50*s,50*s,ORG,(170*s*math.cos(a),170*s*math.sin(a)))
    return ell(220*s,220*s,YEL)+r
def plug(s=1.0): return rr(160*s,120*s,WHT,24*s,(0,0))+rr(24*s,70*s,GRY,6*s,(-40*s,-90*s))+rr(24*s,70*s,GRY,6*s,(40*s,-90*s))+line([(0,60*s),(0,200*s),(120*s,260*s)],GRY,20*s)
SPIN="return time*900"
def fan(id,s,e,pos,sc=1.0,extra=None):
    layer(id+"b",shape(fanbase(sc)),s,e,extra or {},pos=pos)
    for k in range(3):
        ex=dict(extra or {}); ex["rotation"]={"expression":f"return time*900+{k*120}"}
        layer(id+f"bl{k}",shape(blades(sc)),s,e,ex,pos=pos)
    layer(id+"hub",shape(ell(90*sc,90*sc,DRK)),s,e,extra or {},pos=pos)
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":CYN},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.33,"value":0}]}})
fan("hf",0,5.0,(W/2,1050),1.15,{"position":{"keyframes":[{"time":0,"value":[W/2,1050]}],"expression":SHK}})
layer("hth",shape(thermo(0.8,ORG,0.7)),2.0,5.0,{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.3,"value":[1,1]}]},"rotation":{"expression":"return 8*math.sin(time*12)*math.max(0,1-time)"}},pos=(W/2+380,1000))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","YOUR FAN…",0,1.0,420,170,CYN)
HT("ht2","COOLS THE AIR?",1.0,2.0,420,140,WHT)
HT("ht3","NOPE!",2.0,3.4,420,220,RED,0.7)
HT("ht4","SO WHY COOL?!",3.4,5.0,420,150,YEL,0.3)
# ---- A 5-14 ----
T_("a0","ROOM TEMP: BARELY CHANGES",5.1,14.1,400,88,YEL,wrap=1000)
fan("af",5.3,14.1,(W/2-200,960),0.7,{"opacity":fadeio(8.8)})
S_("ath",thermo(1.0,ORG,0.6),5.6,14.1,(W/2+260,920),{"scale":popin(8.5,0.3)})
T_("a1","the motor even adds a little heat",8.6,14.1,1400,60,WHT,900,pop=False,wrap=1000)
layer("a2",txt("FANS COOL PEOPLE,\nNOT ROOMS",92,MINT,900,wrap=1000),11.0,14.1,{"opacity":fadeio(3.1,0.05),"scale":popin(3.1,0.4)},pos=(W/2,1650))
# ---- B 14.2-24 air layer ----
T_("b0","YOUR INVISIBLE AIR BLANKET",14.3,24.1,400,90,ORG,wrap=1000)
S_("bper",person(1.1),14.5,24.1,(W/2+150,1050),{"scale":popin(9.6,0.3)})
layer("bglow",shape(ell(420,900,ORG,(0,0),0.28)),15.0,24.1,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.5,"value":1},{"time":4.2,"value":1,"easing":"ease_in"},{"time":5.5,"value":0.1},{"time":9.1,"value":0.1}]},"scale":{"expression":"local s=1+0.03*math.sin(time*4); return Vec.v2(s,s)"}},pos=(W/2+150,1050))
T_("b1","warm, damp air hugs your skin",16.0,24.1,1560,62,WHT,900,pop=False,wrap=1000)
fan("bf",18.5,24.1,(W/2-330,1000),0.45,{"opacity":fadeio(5.6)})
T_("b2","fan BLOWS IT AWAY",19.8,24.1,1700,82,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- C 24.2-34 sweat ----
T_("c0","+ SWEAT EVAPORATES FASTER",24.3,34.1,400,90,CYN,wrap=1000)
S_("cper",person(1.0),24.5,34.1,(W/2,1050),{"scale":popin(9.6,0.3)})
for k in range(5):
    layer(f"cd{k}",shape(drop(0.7)),25.2+k*0.3,34.1,{"opacity":{"expression":"return 1-((time*0.6)%1)"},"position":{"keyframes":[{"time":0,"value":[W/2-120+k*60,950+(k%2)*80]}],"expression":"return value-Vec.v2(0,((time*0.6)%1)*260)"}},pos=(W/2-120+k*60,950))
layer("cheat",txt("HEAT OUT ↑",140,ORG,900,wrap=1000),28.0,34.1,{"opacity":fadeio(6.1,0.1),"scale":popin(6.1,0.4)},pos=(W/2,1560))
T_("c1","that's the COOL feeling",30.5,34.1,1720,70,MINT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- D 34.2-45.6 35C ----
T_("d0","BUT WAIT…",34.3,45.7,400,130,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("d35",txt("35°C",250,ORG,900,wrap=1000),35.0,45.7,{"opacity":fadeio(10.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,700))
T_("d1","air can be hotter than your skin",37.0,45.7,920,62,WHT,900,pop=False,wrap=1000)
S_("dsun",sun(0.9),38.0,45.7,(W/2+300,1150),{"scale":popin(7.7,0.3),"rotation":{"expression":"return time*30"}})
fan("df",39.0,45.7,(W/2-250,1130),0.45,{"opacity":fadeio(6.7)})
T_("d2","fan might blow HEAT onto you",41.0,45.7,1520,64,RED,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("d3","especially in dry heat",42.5,45.7,1680,56,GRY,800,pop=False,wrap=1000)
T_("d4","Lancet Planetary Health (2024) · Annals of Internal Medicine (2019)",43.2,45.7,1800,34,GRY,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 ----
T_("e0","LEAVING THE ROOM?",45.9,54.3,400,110,GRN,wrap=1000)
fan("ef",46.2,54.3,(W/2,960),0.8,{"opacity":fadeio(8.1)})
layer("eoff",txt("OFF",200,RED,900,wrap=1000),48.0,54.3,{"opacity":fadeio(6.3,0.05),"scale":popin(6.3,0.3)},pos=(W/2,960))
T_("e1","it was only cooling YOU",49.5,54.3,1440,76,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e2","fans cool people, not rooms (US EPA)",51.2,54.3,1600,52,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Your fan isn't cooling the air…",54.5,60,420,72,WHT,wrap=1040)
T_("o2","IT'S COOLING YOU.",55.6,60,640,120,MINT,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,880,48,YEL,800,pop=False)
fan("of",54.8,60,(W/2-200,1350),0.6,{"opacity":fadeio(5.2,0.2)})
S_("oper",person(0.8),55.2,60,(W/2+230,1350),{"scale":popin(4.8,0.3)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#1C4E8A"},"layers":L}
json.dump(scene,open("ep65/scene.json","w")); print(len(L))
