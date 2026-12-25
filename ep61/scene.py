import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/94f3fa31-573f-4405-bc15-d8da2c405880.m4a"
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
NAVY="#0A1630"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#8FE3FF"; GRY="#B5C4DE"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; SKIN="#F2B48C"; SKIN2="#D98E6A"; DRK="#0A1630"; PUR="#C49BFF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2D6BC4"},{"offset":0.5,"color":"#173E7A"},{"offset":1,"color":"#081A38"}]}]}
layer("bg",bg,0,T)
def sun(s=1.0): return sum([rr(30*s,110*s,YEL,15*s,(math.cos(a)*230*s,math.sin(a)*230*s)) for a in []],[])+ell(320*s,320*s,ORG,(0,0))+ell(260*s,260*s,YEL,(0,0))
def rays(s=1.0): return [{"type":"group","contents":[{"type":"rect","size":[34*s,120*s],"roundness":17*s,"position":[0,-250*s]},{"type":"fill","color":YEL}],"rotation":k*30} for k in range(12)]
def face(s=1.0,closed=False):
    eyes=(rr(60*s,12*s,DRK,6*s,(-80*s,-40*s))+rr(60*s,12*s,DRK,6*s,(80*s,-40*s))) if closed else (ell(44*s,52*s,DRK,(-80*s,-40*s))+ell(44*s,52*s,DRK,(80*s,-40*s))+ell(14*s,14*s,WHT,(-72*s,-50*s))+ell(14*s,14*s,WHT,(88*s,-50*s)))
    return ell(380*s,420*s,SKIN,(0,0))+eyes+path([(0,-10*s),(30*s,60*s),(-30*s,60*s)],SKIN2)+rr(90*s,16*s,"#8E4F3A",8*s,(0,120*s))
def spray(s=1.0):
    random.seed(7); return sum([ell(r*s,r*s,CYN,(math.cos(a)*d*s,math.sin(a)*d*s),0.8) for a,d,r in [(random.uniform(-0.7,0.7)+math.pi/2,random.uniform(60,300),random.uniform(14,34)) for _ in range(22)]],[])
def person(s=1.0,c=GRN): return ell(110*s,110*s,SKIN,(0,-130*s))+rr(140*s,190*s,c,60*s,(0,30*s))
def car(s=1.0): return rr(520*s,140*s,RED,40*s,(0,30*s))+rr(300*s,120*s,RED,40*s,(-20*s,-60*s))+rr(110*s,80*s,CYN,14*s,(-90*s,-60*s))+rr(110*s,80*s,CYN,14*s,(50*s,-60*s))+ell(120*s,120*s,DRK,(-160*s,100*s))+ell(120*s,120*s,DRK,(160*s,100*s))
def shades(s=1.0): return rr(150*s,90*s,DRK,30*s,(-90*s,0))+rr(150*s,90*s,DRK,30*s,(90*s,0))+rr(60*s,14*s,DRK,7*s,(0,-20*s))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":"#FFF6C0"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("hrays",shape(rays(1.0)),0,5.0,{"rotation":{"expression":"return time*40"}},pos=(W/2+260,760))
layer("hsun",shape(ell(320,320,ORG)+ell(260,260,YEL)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2+260,760]}],"expression":SHK}},pos=(W/2+260,760))
layer("hface",shape(face(1.2)),0,1.5,{"position":{"keyframes":[{"time":0,"value":[W/2-120,1300]}],"expression":"return value+Vec.v2(0,-math.min(time,1.4)*20)"}},pos=(W/2-120,1300))
layer("hface2",shape(face(1.2,True)),1.5,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2-120,1272]},{"time":0.45,"value":[W/2-120,1250],"easing":POP},{"time":0.6,"value":[W/2-120,1330]}],"expression":SHK},"rotation":{"keyframes":[{"time":0,"value":0},{"time":0.45,"value":-10,"easing":POP},{"time":0.6,"value":8}]}},pos=(W/2-120,1272))
layer("hspray",shape(spray(1.4)),2.0,3.6,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.2,"value":1},{"time":1.6,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.5,"value":[1.2,1.2]}]}},pos=(W/2-120,1420))
layer("flash2",{"kind":"color","color":CYN},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.45},{"time":0.5,"value":0}]}})
HT("ht1","SUN…",0,1.0,420,220,YEL)
HT("ht2","…NOSE TICKLE?",1.0,2.0,420,150,WHT)
HT("ht3","ACHOO!",2.0,3.4,420,220,CYN,0.7)
HT("ht4","BLAME YOUR FAMILY",3.4,5.0,420,120,ORG,0.3)
# ---- A 5-14 percent ----
T_("a0","BRIGHT LIGHT = SNEEZE",5.1,14.1,400,100,YEL,wrap=1000)
S_("asun",ell(150,150,ORG)+ell(120,120,YEL),5.3,14.1,(W/2+420,600),{"scale":popin(8.8,0.3)})
for i in range(20):
    cx=W/2-360+(i%5)*180; cy=1050+(i//5)*170; hit=i in (2,7,11,14,18)
    S_(f"ap{i}",person(0.7,ORG if hit else GRY),5.6+i*0.04,14.1,(cx,cy),{"scale":popin(8.5,0.3)})
    if hit: S_(f"aps{i}",spray(0.35),7.2,14.1,(cx,cy-40),{"scale":popin(6.9,0.2)})
layer("apct",txt("10–35%",180,YEL,900,wrap=1000),9.2,14.1,{"opacity":fadeio(4.9,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2-40,780))
T_("a1","of people, by estimates",10.4,14.1,1760,56,WHT,900,pop=False,wrap=1000)
# ---- B 14.2-24 ACHOO ----
T_("b0","IT HAS A NAME:",14.3,24.1,400,110,WHT,wrap=1000)
layer("bachoo",txt("A·C·H·O·O",170,CYN,900,wrap=1060,anim=[{"preset":"shake","params":{"intensity":0.2}}]),14.8,24.1,{"opacity":fadeio(9.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]}},pos=(W/2,700))
for k,(L1,w) in enumerate([("A","utosomal dominant"),("C","ompelling"),("H","elio-"),("O","phthalmic"),("O","utburst")]):
    T_(f"bw{k}",f"{L1}{w}",16.2+k*0.6,24.1,950+k*130,72,[YEL,ORG,RED,PUR,GRN][k],900,pop=True,wrap=1000)
T_("b1","= ACHOO syndrome",20.4,24.1,1700,70,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- C 24.2-34 crossed wires ----
T_("c0","CROSSED WIRES?",24.3,34.1,400,120,ORG,wrap=1000)
S_("cface",face(1.5),24.5,34.1,(W/2,1050),{"scale":popin(9.6,0.4)})
S_("csun",ell(200,200,ORG)+ell(160,160,YEL),25.0,34.1,(W/2+360,650),{"scale":popin(9.1,0.3)})
layer("cbeam",shape(line([(W/2+300,700),(W/2+60,960)],YEL,22)),25.6,34.1,{"opacity":{"expression":"return 0.6+0.4*math.sin(time*12)"}},pos=(0,0))
T_("cl1","eye nerve",26.2,34.1,820,56,YEL,900,x=W/2-300,pop=False,wrap=400)
layer("cwire1",shape(line([(-120,-90),(-40,-30),(-80,20),(0,90)],YEL,12)),26.8,34.1,{"opacity":{"expression":"return (math.floor(time*8)%2==0) and 1 or 0.4"}},pos=(W/2,1050))
layer("cwire2",shape(line([(120,-90),(40,-30),(80,20),(0,90)],CYN,12)),28.0,34.1,{"opacity":{"expression":"return (math.floor(time*8+1)%2==0) and 1 or 0.4"}},pos=(W/2,1050))
T_("cl2","nose-tickle nerve",28.2,34.1,1340,56,CYN,900,pop=False,wrap=600)
T_("c1","light might SPILL OVER",29.4,34.1,1500,76,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
S_("cspr",spray(1.0),31.6,34.1,(W/2,1260),{"scale":popin(2.5,0.2)})
T_("c2","ACHOO!",31.6,34.1,1680,110,CYN,900,pop=True,wrap=1000)
# ---- D 34.2-45.6 family ----
T_("d0","But wait… IT RUNS IN FAMILIES",34.3,45.7,400,86,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dpar",person(1.3,ORG),35.0,45.7,(W/2,800),{"scale":popin(10.7,0.3)})
S_("dpars",spray(0.5),35.6,45.7,(W/2,700),{"scale":popin(10.1,0.2)})
S_("dline",line([(0,-60),(0,0),(-260,0),(-260,60)],WHT,10)+line([(0,0),(260,0),(260,60)],WHT,10),36.0,45.7,(W/2,1010))
S_("dk1",person(1.0,ORG),36.4,45.7,(W/2-260,1230),{"scale":popin(9.3,0.3)})
S_("dk2",person(1.0,GRY),36.6,45.7,(W/2+260,1230),{"scale":popin(9.1,0.3)})
layer("d50",txt("50%",190,YEL,900,wrap=1000),37.8,45.7,{"opacity":fadeio(7.9,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1480))
T_("d1","chance for each child",38.8,45.7,1620,60,WHT,900,pop=False,wrap=1000)
T_("d2","the gene? still not found",41.6,45.7,1740,60,PUR,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- E 45.8-54.2 safety ----
T_("e0","HARMLESS… BUT",45.9,54.3,400,120,GRN,wrap=1000)
S_("ecar",car(1.4),46.4,54.3,(W/2,900),{"scale":popin(7.9,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,900]}],"expression":"return value+Vec.v2(8*math.sin(time*20)*((time>2.2 and time<3.0) and 1 or 0),0)"}})
T_("e1","a sneeze closes your eyes",47.4,54.3,1180,66,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
layer("erisk",txt("RISKY WHILE DRIVING",90,RED,900,wrap=1000),48.6,54.3,{"opacity":fadeio(5.7,0.1),"scale":popin(5.7,0.4)},pos=(W/2,1310))
S_("eshade",shades(1.5),51.0,54.3,(W/2,1520),{"scale":popin(3.3,0.3),"rotation":{"keyframes":[{"time":0,"value":-12,"easing":"ease_out"},{"time":0.5,"value":0}]}})
T_("e2","bright sun? sunglasses on",51.4,54.3,1680,60,YEL,900,pop=False,wrap=1000)
T_("e3","NCBI MedGen · Scientific American · PBS",52.6,54.3,1810,36,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Sneeze at the sun?",54.5,60,430,100,WHT,wrap=1040)
T_("o2","BLAME YOUR FAMILY.",55.6,60,660,130,ORG,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,930,48,CYN,800,pop=False)
layer("orays",shape(rays(0.8)),54.8,60,{"opacity":fadeio(5.2),"rotation":{"expression":"return time*40"}},pos=(W/2,1350))
S_("osun",ell(260,260,ORG)+ell(210,210,YEL)+shades(0.7),54.8,60,(W/2,1350),{"scale":popin(5.2,0.3)})
layer("oachoo",txt("ACHOO!",150,CYN,900,wrap=900),58.9,60,{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=(W/2,1740))

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#173E7A"},"layers":L}
json.dump(scene,open("ep61/scene.json","w")); print(len(L))
