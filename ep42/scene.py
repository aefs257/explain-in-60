import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/e35f04a6-7e67-4ebb-aa4b-120e16b31eb6.m4a"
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
NAVY="#060C14"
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

LIM="#B8F04A"; GRN="#4ADE80"; RED="#FF4D5E"; ORG="#FF9A3C"; YEL="#FFE14D"; WHT="#FFFFFF"; GRY="#A9B8C9"; CYN="#4FE3FF"; PUR="#B79BFF"; DRK="#0B1520"; PHN="#22303F"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#1B2A3A"},{"offset":1,"color":"#05090F"}]}]}
layer("bg",bg,0,T)
random.seed(42)
for i in range(18):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"dot{i}",shape(ell(10,10,LIM,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def batt(w=520,h=240,c=WHT,wd=14):
    return G([{"type":"rect","size":[w,h],"roundness":36},{"type":"stroke","color":c,"width":wd}])+rr(30,h*0.4,c,10,(w/2+28,0))
def fill(id,s,e,pos,w,h,c,kfs,extra=None):
    d=snap(e)-snap(s)
    an={"opacity":fadeio(d,0.15),"scale":{"keyframes":kfs}}
    if extra: an.update(extra)
    return layer(id,shape([{"type":"rect","size":[w,h],"position":[w/2,0],"roundness":20},{"type":"fill","color":c}]),s,e,an,pos=(pos[0]-w/2,pos[1]))
def phone(s=1.0): return rr(400*s,800*s,PHN,60*s,(0,0))+rr(360*s,720*s,DRK,40*s,(0,0))+rr(120*s,20*s,PHN,10*s,(0,-330*s))
def flame(s=1.0): return path([(0,-200*s),(-110*s,40*s),(-80*s,140*s),(0,180*s),(80*s,140*s),(110*s,40*s)],ORG)+path([(0,-60*s),(-55*s,80*s),(0,150*s),(55*s,80*s)],YEL)
def moon(s=1.0): return ell(160*s,160*s,"#FFF3B0",(0,0))+ell(140*s,140*s,"#1B2A3A",(50*s,-30*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":RED},0,5.0,{"opacity":{"expression":"local p=(time%0.48)/0.48; return 0.05+0.15*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
BC=(W/2-20,1150)
layer("hbat",shape(batt(560,260,WHT,16)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(BC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=BC)
fill("hfill",0,5.0,BC,510,210,RED,[{"time":0,"value":[1,1]},{"time":2.0,"value":[1,1],"easing":"ease_out"},{"time":2.6,"value":[0.62,1]}],{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[BC[0]-255,BC[1]]}],"expression":SHK}})
layer("hpct",txt("100%",130,WHT,900,wrap=600),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.96,"value":1},{"time":2.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(BC)}],"expression":SHK}},pos=BC)
layer("hbolt",shape(path([(20,-120),(-60,10),(-5,10),(-30,120),(60,-20),(5,-20)],YEL)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"scale":{"expression":"local p=(time%0.4)/0.4; return Vec.v2(1+0.15*math.exp(-p*6),1+0.15*math.exp(-p*6))"}},pos=(BC[0],BC[1]-250))
layer("flash2",{"kind":"color","color":ORG},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i,pts in enumerate([[(0,0),(-60,-60),(-20,-110),(-80,-160)],[(0,0),(70,50),(40,110),(110,150)],[(0,0),(-90,40),(-160,10)]]):
    layer(f"hcr{i}",shape(line(pts,WHT,9)),2.0,5.0,{"opacity":fadeio(3.0,0.02,0.3),"scale":{"keyframes":[{"time":0,"value":[0,0],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]}},pos=(BC[0]+80,BC[1]))
layer("hwear",txt("WORN",110,WHT,900,wrap=600),2.1,5.0,{"opacity":fadeio(2.9,0.05,0.2),"rotation":{"keyframes":[{"time":0,"value":-10}]},"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]}},pos=(BC[0],BC[1]+260))
HT("ht1","STOP!",0,1.0,440,200,RED)
HT("ht2","NOT 100%",1.0,2.0,440,170,WHT)
HT("ht3","IT WEARS OUT",2.0,3.4,440,140,ORG)
HT("ht4","YOUR PHONE KNOWS →",3.4,5.0,440,116,LIM,0.3)
# ---- A 5-14 wears out ----
T_("a0","LITHIUM-ION",5.1,14.1,400,110,CYN)
S_("aph",phone(0.75),5.3,14.1,(W/2-260,980),{"scale":popin(8.8,0.3)})
S_("aphb",batt(170,80,LIM,8),5.6,14.1,(W/2-270,980),{"scale":popin(8.5,0.3)})
for i in range(5):
    w=300-i*40; y=760+i*130
    S_(f"ab{i}",batt(320,90,GRY,7),8.8+i*0.5,14.1,(W/2+250,y),{"scale":popin(5.3-i*0.5,0.3)})
    fill(f"abf{i}",8.9+i*0.5,14.1,(W/2+250-160+w/2+10,y),w-20,64,[LIM,LIM,YEL,ORG,RED][i],[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":0.4,"value":[1,1]}])
T_("a1","a little LESS every charge",10.4,14.1,1560,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 heat + full ----
T_("b0","2 THINGS SPEED IT UP",14.3,24.1,400,92,ORG)
layer("bfl",shape(flame(1.1)),14.8,24.1,{"opacity":fadeio(9.3,0.2),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}],"expression":"return value*(1+0.06*math.sin(time*14))"}},pos=(W/2-260,940))
T_("bl1","HEAT",15.2,24.1,1200,80,ORG,x=W/2-260,wrap=400)
S_("bb",batt(300,140,WHT,10),17.6,24.1,(W/2+240,920),{"scale":popin(6.5,0.3)})
fill("bbf",17.8,24.1,(W/2+240,920),270,110,LIM,[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":0.6,"value":[1,1]}])
layer("bbp",{"kind":"text","text":"100%","font":{"family":"inter-variable","size":60,"weight":900},"color":DRK,"alignment":"center","wrapWidth":300,"verticalAlign":"center"},17.9,24.1,{"opacity":fadeio(6.2,0.2)},pos=(W/2+240,920))
T_("bl2","FULL for hours",18.2,24.1,1200,64,LIM,x=W/2+240,wrap=440)
S_("bmoon",moon(1.0),20.0,24.1,(W/2+240,1480),{"scale":popin(4.1,0.3)})
T_("bl3","all night on the charger",20.6,24.1,1700,56,GRY,900,pop=False)
# ---- C 24.2-34 80% ----
T_("c0","CHARGE PARTWAY",24.3,34.1,400,104,LIM)
S_("cb",batt(620,280,WHT,16),24.6,34.1,(W/2-20,920),{"scale":popin(9.5,0.3)})
fill("cbf",24.9,34.1,(W/2-20-310+0.8*580/2+20,920),int(580*0.8),230,GRN,[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":1.8,"value":[1,1]}])
layer("c80",txt("80%",220,YEL,900,wrap=600),26.8,34.1,{"opacity":fadeio(7.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-300,"easing":"ease_out"},{"time":0.7,"value":0}]}},pos=(W/2,1300))
T_("c1","(around, when you can)",27.6,34.1,1450,46,GRY,800,pop=False)
T_("c2","less stress → slower aging",29.6,34.1,1620,66,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 phone already does it ----
T_("d0","But wait… YOUR PHONE MAY DO THIS",34.3,44.6,400,80,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=980)
S_("dax",line([(-420,0),(420,0)],GRY,6)+line([(-420,0),(-420,-460)],GRY,6),35.0,44.6,(W/2,1300),{"scale":popin(9.6,0.3)})
layer("dcurve",shape([{"type":"path","closed":False,"vertices":[{"point":[-420,-80]},{"point":[-220,-360]},{"point":[240,-360]},{"point":[420,-450]}]},{"type":"stroke","color":LIM,"width":14},{"type":"trim","start":0,"end":1}]),35.6,44.6,{"opacity":fadeio(9,0.2)},pos=(W/2,1300))
layer("dmask",shape([{"type":"rect","size":[900,520],"position":[450,0]},{"type":"fill","color":"#0E1824"}]),35.6,44.6,{"opacity":fadeio(9,0.05),"scale":{"keyframes":[{"time":0,"value":[1,1],"easing":"linear"},{"time":5.5,"value":[0,1]}]}},pos=(W/2+440-900,1060))
T_("d80","waits at 80%",37.0,44.6,830,56,YEL,900,pop=False)
S_("dmoon",moon(0.6),37.4,44.6,(W/2,1420),{"scale":popin(7.2,0.3)})
T_("dwake","→ 100% before you wake",40.2,44.6,1520,62,LIM,900,pop=False)
T_("dlearn","it learns your routine",41.6,44.6,1640,50,GRY,800,pop=False)
# ---- E 44.7-53.5 not a hard rule ----
T_("e0","NOT A HARD RULE",44.8,53.6,400,104,CYN)
S_("eck",line([(-60,0),(-15,45),(70,-50)],GRN,24),45.4,53.6,(W/2-330,760),{"scale":popin(8.2,0.3)})
T_("e1","full charge sometimes = FINE",45.6,53.6,760,56,WHT,900,x=W/2+90,pop=False,wrap=700)
S_("epil",rr(600,260,"#D9E2EC",120,(0,0)),48.0,53.6,(W/2,1200),{"scale":popin(5.6,0.3)})
S_("eph",phone(0.35),48.4,53.6,(W/2+40,1240),{"scale":popin(5.2,0.3),"rotation":{"keyframes":[{"time":0,"value":80}]}})
layer("ehot",shape(flame(0.5)),49.0,53.6,{"opacity":fadeio(4.6,0.2),"scale":{"expression":"return Vec.v2(1+0.08*math.sin(time*14),1+0.08*math.sin(time*14))"}},pos=(W/2+250,1080))
S_("ex",line([(-300,-160),(300,160)],RED,26)+line([(-300,160),(300,-160)],RED,26),50.4,53.6,(W/2,1200),{"scale":popin(3.2,0.3)})
T_("e2","keep it COOL",50.6,53.6,1560,90,CYN,anim=[{"preset":"shake","params":{"intensity":0.25}}])
# ---- OUT ----
T_("o1","Hit 100? That might be 20 too many.",53.8,60,500,68,WHT,wrap=1040)
layer("o2",txt("STOP AT 80.",130,LIM,900,wrap=1040),55.6,60,{"opacity":fadeio(4.4,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]}},pos=(W/2,700))
T_("o4","Follow Explain in 60",56.4,60,860,48,CYN,800,pop=False)
S_("ob",batt(520,240,WHT,14),54.2,60,(W/2-20,1300),{"scale":popin(5.8,0.3)})
fill("obf",54.4,60,(W/2-20-260+0.8*480/2+20,1300),int(480*0.8),190,GRN,[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":1.2,"value":[1,1]}])
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#05090F"},"layers":L}
json.dump(scene,open("ep42/scene.json","w")); print(len(L))
