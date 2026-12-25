import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/8052e9ac-d68a-4966-9564-679969860ea1.m4a"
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
NAVY="#10081F"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE8FF"; GRY="#B9B2D6"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; PNK="#FF8FB8"; SKIN="#F2B48C"; SKIN2="#D98E6A"; DRK="#10081F"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#4A2A7A"},{"offset":0.55,"color":"#1E1240"},{"offset":1,"color":"#0A0618"}]}]}
layer("bg",bg,0,T)
random.seed(59)
for i in range(7):
    y=random.randint(300,1800); ph=random.uniform(0,1200); sp=random.uniform(60,120)
    layer(f"cl{i}",shape(ell(260,70,"#FFFFFF",(0,0),1)+ell(160,80,"#FFFFFF",(-40,-25),1)),0,T,{"opacity":{"expression":"return 0.07"},"position":{"keyframes":[{"time":0,"value":[0,y]}],"expression":f"return Vec.v2(1300-((time*{sp:.0f}+{ph:.0f})%1600),{y})"}},pos=(0,y))
def plane(s=1.0):
    return (path([(-40*s,0),(60*s,0),(-60*s,170*s),(-130*s,170*s)],GRY)+path([(-40*s,0),(60*s,0),(-60*s,-170*s),(-130*s,-170*s)],GRY)
        +rr(560*s,100*s,WHT,50*s,(0,0))+path([(-230*s,-30*s),(-280*s,-130*s),(-200*s,-130*s),(-150*s,-30*s)],RED)
        +sum([ell(26*s,30*s,CYN,(140*s-k*55*s,-10*s)) for k in range(5)],[])+path([(255*s,-25*s),(285*s,0),(255*s,25*s)],CYN))
def mountain(s=1.0): return path([(-420*s,250*s),(-60*s,-250*s),(80*s,-60*s),(170*s,-160*s),(420*s,250*s)],"#6A5AA8")+path([(-60*s,-250*s),(-140*s,-140*s),(-90*s,-160*s),(-60*s,-120*s),(-20*s,-170*s),(20*s,-190*s)],WHT)
def arrow(dx,c,s=1.0):
    d=1 if dx>0 else -1
    return rr(90*s,22*s,c,6*s,(-d*20*s,0))+path([(d*25*s,-40*s),(d*75*s,0),(d*25*s,40*s)],c)
EC=(W/2,950)
def ear(pre,s,e,drum=None):
    d=snap(e)-snap(s)
    S_(pre+"o",ell(150,320,SKIN,(-400,0))+ell(80,200,SKIN2,(-390,0))+rr(300,100,SKIN2,45,(-230,0))+rr(300,60,"#8E4F3A",30,(-230,0))
        +line([(150,70),(280,340)],SKIN2,56)+line([(150,70),(280,340)],"#8E4F3A",22)+rr(300,130,"#B5536B",55,(350,420))
        +ell(270,250,CYN,(80,0),0.28)+ring(270,250,CYN,8,(80,0)),s,e,EC,{"scale":popin(d,0.6)})
    ex={"opacity":fadeio(d)}
    if drum: ex["position"]={"keyframes":[{"time":0,"value":[EC[0]-75,EC[1]]}],"expression":drum}
    layer(pre+"d",shape(ell(30,220,ORG)+ring(30,220,YEL,5)),s,e,ex,pos=(EC[0]-75,EC[1]))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK 0-5 ----
layer("flash",{"kind":"color","color":WHT},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.35,"value":0}]}})
layer("hplane",shape(plane(1.3)),0,5.0,{"rotation":{"expression":"return 10+2*math.sin(time*6)"},"position":{"keyframes":[{"time":0,"value":[W/2-40,980],"easing":"ease_in_out"},{"time":5.0,"value":[W/2+60,1180]}],"expression":SHK}},pos=(W/2,980))
layer("flash2",{"kind":"color","color":"#FFE3F0"},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
for k in range(3):
    layer(f"hring{k}",shape(ring(300,300,PNK,12)),2.0+k*0.15,3.4,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":0.9,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":"ease_out"},{"time":0.9,"value":[3.4,3.4]}]}},pos=(W/2,1480))
HT("ht1","YOUR EARS…",0,1.0,440,170,YEL)
HT("ht2","HURT ON LANDING",1.0,2.0,440,140,WHT)
HT("ht3","POP!",2.0,3.4,440,230,PNK,0.6)
HT("ht4","WHY? + THE FIX",3.4,5.0,440,130,CYN,0.3)
# ---- A 5-14 anatomy ----
T_("a0","A TINY AIR POCKET",5.1,14.1,400,110,YEL,wrap=1000)
ear("ae",5.3,14.1)
T_("al1","eardrum",6.6,14.1,740,52,ORG,900,x=EC[0]-240,pop=False,wrap=400)
T_("al2","air pocket",7.6,14.1,760,52,CYN,900,x=EC[0]+150,pop=False,wrap=400)
T_("al3","Eustachian tube",10.0,14.1,1290,56,WHT,900,x=EC[0]+80,pop=False,wrap=600)
T_("al4","→ throat",10.6,14.1,1460,52,PNK,900,x=EC[0]+330,pop=False,wrap=400)
layer("aclosed",txt("USUALLY CLOSED",80,RED,900,wrap=1000),12.0,14.1,{"opacity":fadeio(2.1,0.1),"scale":popin(2.1,0.4)},pos=(W/2,1640))
# ---- B 14.2-24 mountain ----
T_("b0","UP HIGH = A MOUNTAIN",14.3,24.1,400,100,CYN,wrap=1000)
S_("bmtn",mountain(1.1),14.5,19.6,(W/2,1050),{"scale":popin(5.1,0.4)})
layer("bplane",shape(plane(0.5)),14.8,19.6,{"opacity":fadeio(4.8),"position":{"keyframes":[{"time":0,"value":[W/2-380,1100],"easing":"ease_out"},{"time":3.0,"value":[W/2+80,640]}]},"rotation":{"keyframes":[{"time":0,"value":-25},{"time":3.0,"value":-8}]}},pos=(W/2-380,1100))
layer("b2400",txt("2,400 m",180,YEL,900,wrap=1000),15.6,19.6,{"opacity":fadeio(4.0,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1430))
T_("b1","cabin air ≈ a ~2,400 m mountain",16.6,19.6,1600,52,WHT,900,pop=False,wrap=1000)
ear("be",19.6,24.1,"return value+Vec.v2(-math.min(1,math.max(0,time-0.8)/1.2)*45,0)")
for k in range(3):
    layer(f"bbub{k}",shape(ell(46,46,CYN,(0,0),0.8)),20.4+k*0.3,24.1,{"opacity":fadeio(3.7-k*0.3),"scale":{"expression":f"local s=0.8+0.25*math.sin(time*6+{k}); return Vec.v2(s,s)"}},pos=(EC[0]+30+k*55,EC[1]-50+k*45))
S_("barr",arrow(-1,ORG,1.2),21.0,24.1,(EC[0]-230,EC[1]-200),{"position":{"keyframes":[{"time":0,"value":[EC[0]-230,EC[1]-200]}],"expression":"return value+Vec.v2(-12*math.abs(math.sin(time*5)),0)"}})
T_("b2","air inside EXPANDS",21.2,24.1,1450,80,ORG,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- C 24.2-34 takeoff easy ----
T_("c0","TAKEOFF: EASY",24.3,34.1,400,120,GRN,wrap=1000)
ear("ce",24.5,34.1,"return value+Vec.v2(-45*math.max(0,1-math.max(0,time-2.6)*1.5),0)")
for k in range(5):
    layer(f"cbub{k}",shape(ell(40,40,CYN,(0,0),0.9)),25.6+k*0.25,34.1,{"opacity":{"expression":"return 0.9"},"position":{"keyframes":[{"time":0,"value":[EC[0]+80,EC[1]]}],"expression":f"local p=((time+{k*0.35})%1.8)/1.8; return Vec.v2({EC[0]}+150+p*130,{EC[1]}+70+p*270)"}},pos=(EC[0]+80,EC[1]))
layer("cpop",txt("POP!",170,PNK,900,wrap=800),27.2,29.6,{"opacity":fadeio(2.4,0.05),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.35,"value":[1.1,1.1]}]},"rotation":{"keyframes":[{"time":0,"value":-15},{"time":0.35,"value":-6}]}},pos=(W/2+250,700))
T_("c1","extra air slips OUT ↓",26.0,34.1,1500,70,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("c2","takeoff barely bothers most people",29.8,34.1,1640,52,WHT,900,pop=False,wrap=1000)
# ---- D 34.2-45.6 landing ----
T_("d0","But wait… LANDING",34.3,45.7,400,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
ear("de",34.6,45.7,"return value+Vec.v2(math.min(1,math.max(0,time-2.4)/1.4)*45+3*math.sin(time*30)*math.min(1,math.max(0,time-6)),0)")
for k in range(3):
    S_(f"darr{k}",arrow(1,RED,1.0),36.6+k*0.2,45.7,(EC[0]-300,EC[1]-110+k*110),{"position":{"keyframes":[{"time":0,"value":[EC[0]-300,EC[1]-110+k*110]}],"expression":"return value+Vec.v2(14*math.abs(math.sin(time*5)),0)"}})
T_("d1","pressure ↑ pushes eardrum IN",37.0,45.7,1430,62,RED,900,pop=False,wrap=1000)
T_("d2","air must get back IN… harder",39.8,45.7,1550,62,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
layer("dache",txt("THAT'S THE ACHE",96,YEL,900,wrap=1060,anim=[{"preset":"shake","params":{"intensity":0.4}}]),43.0,45.7,{"opacity":fadeio(2.7,0.05),"scale":popin(2.7,0.4)},pos=(W/2,1730))
layer("dred",shape(ell(300,300,RED,(0,0),0.25)),41.5,45.7,{"opacity":{"expression":"return 0.5+0.5*math.sin(time*8)"}},pos=(EC[0]-75,EC[1]))
# ---- E 45.8-54.2 fix ----
T_("e0","THE FIX",45.9,54.3,400,140,GRN,wrap=1000)
icons=[("SWALLOW",ell(150,150,CYN,(0,0),0.3)+path([(0,-60),(40,10),(0,50),(-40,10)],CYN)),("YAWN",ell(160,160,SKIN,(0,0))+ell(70,95,"#8E4F3A",(0,25))+ell(20,20,DRK,(-38,-30))+ell(20,20,DRK,(38,-30))),("CHEW",ell(160,160,PNK,(0,0),0.35)+rr(110,50,PNK,20,(0,0)))]
for k,(lab,ic) in enumerate(icons):
    x=W/2-330+k*330; st=47.0+k*1.0
    S_(f"ei{k}",ic,st,54.3,(x,820),{"scale":popin(54.3-st,0.3)})
    T_(f"el{k}",lab,st+0.1,54.3,970,56,WHT,900,x=x,wrap=320)
T_("e1","muscles pull the tube OPEN",50.0,54.3,1150,66,YEL,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
S_("ebot",rr(70,140,WHT,20,(0,30))+rr(50,40,ORG,12,(0,-55)),51.6,54.3,(W/2-300,1420),{"scale":popin(2.7,0.3)})
T_("e2","babies: bottle or pacifier on landing",51.8,54.3,1420,52,PNK,900,x=W/2+80,pop=False,wrap=700)
T_("e3","Mayo Clinic · KidsHealth · FAA",52.6,54.3,1700,38,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Ears hurt more…",54.5,60,430,100,WHT,wrap=1040)
T_("o2","WHEN YOU LAND.",55.6,60,660,150,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,930,48,CYN,800,pop=False)
layer("oplane",shape(plane(0.9)),54.6,60,{"opacity":fadeio(5.4),"position":{"keyframes":[{"time":0,"value":[W/2-420,1050],"easing":"ease_out"},{"time":4.0,"value":[W/2+40,1380]}]},"rotation":{"keyframes":[{"time":0,"value":14},{"time":4.0,"value":2}]}},pos=(W/2-420,1050))
S_("orw",rr(1000,24,GRY,12,(0,0))+rr(120,10,WHT,4,(-300,0))+rr(120,10,WHT,4,(0,0))+rr(120,10,WHT,4,(300,0)),55.0,60,(W/2,1500))
layer("opop",txt("POP!",150,PNK,900,wrap=800),59.2,60,{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=(W/2,1720))

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#1E1240"},"layers":L}
json.dump(scene,open("ep59/scene.json","w")); print(len(L))
