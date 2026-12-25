import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/16dc3611-f79f-454c-9e95-7579cbc87c29.m4a"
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
NAVY="#0B0820"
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

YEL="#FFE88A"; WHT="#FFFFFF"; CYN="#8FE3FF"; GRY="#B9B5DE"; GRN="#7BEFA0"; RED="#FF6B8A"; ORG="#FFB36B"; PUR="#B48CFF"; PNK="#FF9FD6"; SKIN="#F2B48C"; DRK="#0B0820"; MOON="#FFF2B8"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2A1C66"},{"offset":0.55,"color":"#140E3A"},{"offset":1,"color":"#07051A"}]}]}
layer("bg",bg,0,T)
random.seed(62)
for i in range(30):
    x=random.randint(20,1060); y=random.randint(260,1880); r=random.randint(4,10); ph=random.uniform(0,6)
    layer(f"st{i}",shape(ell(r*2,r*2,WHT)),0,T,{"opacity":{"expression":f"return 0.25+0.25*math.sin(time*2+{ph:.2f})"}},pos=(x,y))
def moon(s=1.0): return ell(200*s,200*s,MOON,(0,0))+ell(170*s,170*s,"#140E3A",(60*s,-40*s))
def bubble(s=1.0,c=PUR): return ell(520*s,360*s,c,(0,0),0.9)+ell(280*s,220*s,c,(-200*s,-60*s),0.9)+ell(280*s,220*s,c,(200*s,-60*s),0.9)+ell(70*s,70*s,c,(-170*s,240*s),0.9)+ell(40*s,40*s,c,(-220*s,320*s),0.9)
def sleeper(s=1.0): return rr(700*s,120*s,"#4A3A8C",50*s,(0,60*s))+rr(240*s,90*s,WHT,40*s,(-260*s,-10*s))+ell(170*s,150*s,SKIN,(-230*s,-60*s))+rr(60*s,10*s,DRK,5*s,(-200*s,-70*s))+rr(520*s,110*s,"#6B5BC4",50*s,(90*s,0))
def neuron(s=1.0,c=CYN): return ell(110*s,110*s,c,(0,0))+line([(0,0),(-150*s,-90*s),(-230*s,-80*s)],c,10*s)+line([(0,0),(-130*s,110*s),(-200*s,170*s)],c,10*s)+line([(0,0),(260*s,10*s),(330*s,-40*s)],c,10*s)+line([(260*s,10*s),(330*s,60*s)],c,10*s)
def brain(s=1.0): return ell(420*s,320*s,PNK,(0,0))+ell(240*s,200*s,"#FFB8E2",(-90*s,-40*s),0.6)+line([(-150*s,-20*s),(-60*s,40*s),(20*s,-30*s),(110*s,40*s),(170*s,-10*s)],"#D46AA8",10*s)
def notebook(s=1.0): return rr(300*s,380*s,WHT,20*s,(0,0))+rr(300*s,40*s,PUR,10*s,(0,-170*s))+rr(200*s,12*s,GRY,6*s,(0,-60*s))+rr(220*s,12*s,GRY,6*s,(0,0))+rr(160*s,12*s,GRY,6*s,(0,60*s))
def pen(s=1.0): return rr(30*s,260*s,ORG,10*s,(0,0))+path([(-15*s,130*s),(15*s,130*s),(0,175*s)],DRK)
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":PUR},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.35,"value":0}]}})
layer("hsleep",shape(sleeper(1.1)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1500]}],"expression":SHK}},pos=(W/2,1500))
layer("hbub",shape(bubble(1.2)),0,2.0,{"position":{"keyframes":[{"time":0,"value":[W/2+60,960]}],"expression":"return value+Vec.v2(0,14*math.sin(time*3))"},"scale":{"expression":"local s=1+0.04*math.sin(time*5); return Vec.v2(s,s)"}},pos=(W/2+60,960))
layer("hmoon",shape(moon(1.0)),0,2.0,{"rotation":{"expression":"return time*30"}},pos=(W/2-40,930))
layer("hstar",txt("★",120,YEL,900),0,2.0,{"rotation":{"expression":"return -time*60"}},pos=(W/2+200,930))
for k in range(10):
    a=k*math.pi/5
    layer(f"hfrag{k}",shape(ell(70,70,PUR,(0,0),0.9)),2.0,3.4,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.2,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2+60,960],"easing":"ease_out"},{"time":1.0,"value":[W/2+60+math.cos(a)*450,960+math.sin(a)*380]}]}},pos=(W/2+60,960))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","YOU DREAMED…",0,1.0,420,160,PUR)
HT("ht2","…AND FORGOT",1.0,2.0,420,160,WHT)
HT("ht3","DELETED!",2.0,3.4,420,200,RED,0.7)
HT("ht4","ON PURPOSE?",3.4,5.0,420,160,CYN,0.3)
# ---- A 5-14 ----
T_("a0","YOU DREAM EVERY NIGHT",5.1,14.1,400,96,YEL,wrap=1000)
S_("amoon",moon(1.2),5.3,14.1,(W/2+300,700),{"scale":popin(8.8,0.3)})
layer("a2h",txt("~2 HOURS",190,PUR,900,wrap=1000),5.8,14.1,{"opacity":fadeio(8.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2-60,900))
T_("a1","mostly in REM sleep",7.4,14.1,1080,66,WHT,900,pop=False,wrap=1000)
layer("abub",shape(bubble(0.9)),9.0,14.1,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1},{"time":2.2,"value":1,"easing":"ease_in"},{"time":4.0,"value":0.05},{"time":5.1,"value":0.05}]},"scale":popin(5.1,0.4)},pos=(W/2,1430))
T_("a2","by breakfast… GONE",11.4,14.1,1760,76,RED,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- B 14.2-24 MCH ----
T_("b0","A 2019 MOUSE STUDY",14.3,24.1,400,104,CYN,wrap=1000)
S_("bbrain",brain(1.4),14.5,24.1,(W/2,880),{"scale":popin(9.6,0.4)})
for k in range(3):
    layer(f"bn{k}",shape(neuron(0.55,[CYN,YEL,GRN][k])),15.8+k*0.4,24.1,{"opacity":{"expression":"return (math.floor(time*6)%2==0) and 1 or 0.55"},"scale":popin(8.3-k*0.4,0.3)},pos=(W/2-140+k*140,880+(k%2)*60))
layer("bmch",txt("MCH NEURONS",130,YEL,900,wrap=1000),17.0,24.1,{"opacity":fadeio(7.1,0.1),"scale":popin(7.1,0.4)},pos=(W/2,1240))
T_("b1","fire during REM sleep",19.0,24.1,1420,66,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("b2","→ weaken new memories",20.8,24.1,1560,66,RED,900,pop=False,wrap=1000)
T_("b3","Izawa et al., Science (2019)",21.6,24.1,1700,40,GRY,800,pop=False,wrap=1000)
# ---- C 24.2-34 switch ----
T_("c0","SWITCH THEM OFF…",24.3,34.1,400,110,ORG,wrap=1000)
S_("csw",rr(340,160,"#2A2060",80,(0,0))+ring(340,160,WHT,8),24.6,34.1,(W/2,820),{"scale":popin(9.5,0.3)})
layer("cknob",shape(ell(130,130,GRN)),24.6,34.1,{"opacity":fadeio(9.5),"position":{"keyframes":[{"time":0,"value":[W/2+90,820]},{"time":1.2,"value":[W/2+90,820],"easing":"ease_in_out"},{"time":1.6,"value":[W/2-90,820]}]}},pos=(W/2+90,820))
T_("c1","…during REM",25.8,34.1,1010,70,WHT,900,pop=False,wrap=1000)
layer("cmem",txt("MEMORY ↑",170,GRN,900,wrap=1000),27.2,34.1,{"opacity":fadeio(6.9,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]}},pos=(W/2,1250))
T_("c2","your brain might be BUSY FORGETTING",29.8,34.1,1520,70,PNK,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- D 34.2-45.6 recallers ----
T_("d0","But wait… SOME PEOPLE REMEMBER",34.3,45.7,400,86,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
for k in range(7):
    on=k<5
    S_(f"dday{k}",rr(110,130,PUR if on else "#2A2060",20,(0,0))+(ring(110,130,WHT,6) if on else []),35.0+k*0.15,45.7,(W/2-390+k*130,760),{"scale":popin(10.7-k*0.15,0.3)})
    T_(f"dck{k}","✓" if on else "·",35.2+k*0.15,45.7,760,70,WHT,900,x=W/2-390+k*130,pop=False,wrap=120)
layer("d5",txt("5 MORNINGS / WEEK",92,YEL,900,wrap=1000),36.4,45.7,{"opacity":fadeio(9.3,0.1),"scale":popin(9.3,0.4)},pos=(W/2,960))
S_("dbrain",brain(0.9),38.6,45.7,(W/2,1240),{"scale":popin(7.1,0.4),"opacity":{"expression":"return 0.7+0.3*math.sin(time*8)"}})
T_("d1","more reactive brains",39.0,45.7,1440,64,PNK,900,pop=False,wrap=1000)
T_("d2","wake briefly → SAVE the dream",41.0,45.7,1570,64,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("d3","Eichenlaub, Ruby et al. (2014), Lyon",42.6,45.7,1710,40,GRY,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 tip ----
T_("e0","WANT TO KEEP YOURS?",45.9,54.3,400,104,GRN,wrap=1000)
S_("ebook",notebook(1.4),46.4,54.3,(W/2-80,900),{"scale":popin(7.9,0.3)})
layer("epen",shape(pen(1.2)),47.2,54.3,{"opacity":fadeio(7.1),"position":{"keyframes":[{"time":0,"value":[W/2+120,860]}],"expression":"return value+Vec.v2(30*math.sin(time*9),12*math.sin(time*18))"},"rotation":{"keyframes":[{"time":0,"value":30}]}},pos=(W/2+120,860))
T_("e1","notebook by your bed",47.6,54.3,1260,70,WHT,900,pop=False,wrap=1000)
T_("e2","write it down the MOMENT you wake",49.2,54.3,1400,66,YEL,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
layer("e3",txt("BEFORE YOUR PHONE",100,RED,900,wrap=1000),51.6,54.3,{"opacity":fadeio(2.7,0.05),"scale":popin(2.7,0.4)},pos=(W/2,1620))
T_("e4","NINDS (NIH) · Science · Neuropsychopharmacology",52.6,54.3,1800,34,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","You dreamed last night…",54.5,60,420,76,WHT,wrap=1040)
T_("o2","YOU FORGOT IT.",55.6,60,620,130,PUR,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,880,48,CYN,800,pop=False)
S_("osleep",sleeper(1.0),54.8,60,(W/2,1500),{"scale":popin(5.2,0.3)})
layer("obub",shape(bubble(0.8)),55.4,59.1,{"opacity":fadeio(3.7,0.3,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+60,1150]}],"expression":"return value+Vec.v2(0,12*math.sin(time*3))"}},pos=(W/2+60,1150))
layer("oz",txt("Z z z",110,WHT,900,wrap=600),55.8,60,{"opacity":{"expression":"return 0.5+0.5*math.sin(time*3)"}},pos=(W/2+60,1150))

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#140E3A"},"layers":L}
json.dump(scene,open("ep62/scene.json","w")); print(len(L))
