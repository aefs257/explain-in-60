import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/2f95ffec-d644-47e2-9cfa-22076f1d5685.m4a"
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
NAVY="#0C0A26"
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

MOON="#FFE9A3"; VIO="#7B6CF6"; LAV="#C9B8F0"; SKIN="#F2C29B"; BLK="#5B8DEF"; RED="#FF4D5E"; GRN="#4ADE80"; YEL="#FFD34D"; WHT="#FFFFFF"; BRN="#8A5A36"; LEAF="#3FA66B"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1B1550"},{"offset":0.6,"color":"#0F0C33"},{"offset":1,"color":"#06051A"}]}]}
layer("bg",bg,0,T)
random.seed(21)
for i in range(36):
    x=random.randint(10,1070); y=random.randint(240,1900); sz=random.choice([4,6,8]); ph=random.uniform(0,6)
    layer(f"st{i}",shape(ell(sz,sz,WHT)),0,T,{"opacity":{"expression":f"return 0.25+0.35*math.sin(time*1.6+{ph:.2f})"}},pos=(x,y))
layer("moon",shape(ell(170,170,MOON,(0,0))+ell(150,150,"#1B1550",(50,-30))),0,T,{"opacity":{"keyframes":[{"time":0,"value":0.85}]}},pos=(W-170,330))
def bed(): return rr(760,60,BRN,20,(0,120))+rr(40,220,BRN,14,(-360,60))+rr(40,160,BRN,14,(360,90))+rr(700,90,"#E8E4F4",30,(0,60))+rr(170,80,WHT,30,(-250,0))
def sleeper(): return ell(130,130,SKIN,(-250,-50))+rr(520,120,BLK,50,(60,-20))+line([(-280,-60),(-250,-50)],"#5A4030",6)
def person(c=SKIN,body=VIO): return ell(110,110,c,(0,-170))+rr(120,200,body,50,(0,-20))+line([(-40,60),(-60,200)],body,34)+line([(40,60),(60,200)],body,34)+line([(-60,-80),(-130,0)],body,30)+line([(60,-80),(130,0)],body,30)
def bolt(c=YEL): return path([(20,-140),(-60,20),(0,20),(-30,140),(70,-30),(10,-30),(40,-140)],c)
def zzz(id,s,e,x,y):
    d=snap(e)-snap(s)
    for i in range(3):
        layer(f"{id}{i}",{"kind":"text","text":"z","font":{"family":"inter-variable","size":50+i*18,"weight":900},"color":LAV,"alignment":"center","verticalAlign":"center"},s,e,
          {"opacity":{"expression":f"local u=((time*0.5)+{i/3:.2f})%1; return math.sin(u*3.14)*math.min(1,time/0.3)"},"position":{"expression":f"local u=((time*0.5)+{i/3:.2f})%1; return Vec.v2({x}+u*80+{i*20}, {y}-u*180)"}},pos=(x,y))
SHK="local k=math.max(0,0.6-time)*46+math.max(0,0.4-math.abs(time-2.6))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#5B2BCB"},0,5.0,{"opacity":{"expression":"local p=(time%0.45)/0.45; return 0.08+0.25*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.45,{"opacity":{"keyframes":[{"time":0,"value":0.9,"easing":"ease_out"},{"time":0.45,"value":0}]}})
layer("flash2",{"kind":"color","color":YEL},2.6,3.1,{"opacity":{"keyframes":[{"time":0,"value":0.45,"easing":"ease_out"},{"time":0.5,"value":0}]}})
BP=(W/2,1250)
S_("hbed",bed(),0,5.0,BP,{"position":{"keyframes":[{"time":0,"value":list(BP)}],"expression":SHK}},fi=0.01)
layer("hsl",shape(sleeper()),0,5.0,{"opacity":fadeio(5.0,0.01),"position":{"keyframes":[{"time":0,"value":[BP[0],BP[1]-75],"easing":"ease_out"},{"time":0.15,"value":[BP[0],BP[1]-215],"easing":"ease_in"},{"time":0.45,"value":[BP[0],BP[1]-75]},
    {"time":2.4,"value":[BP[0],BP[1]-75],"easing":"ease_out"},{"time":2.55,"value":[BP[0],BP[1]-185],"easing":"ease_in"},{"time":2.85,"value":[BP[0],BP[1]-75]}],"expression":"local k=math.max(0,0.6-time)*30+math.max(0,0.4-math.abs(time-2.6))*26; return value+Vec.v2(k*math.sin(time*90),0)"},
    "rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.15,"value":-8,"easing":"ease_in"},{"time":0.45,"value":0},{"time":2.4,"value":0,"easing":"ease_out"},{"time":2.55,"value":6,"easing":"ease_in"},{"time":2.85,"value":0}]}},pos=(BP[0],BP[1]-75))
for i,(dx,dy,r) in enumerate([(-420,-420,-20),(300,-460,15),(-120,-560,0)]):
    layer(f"hbolt{i}",shape(bolt()),0.02+i*0.05,1.0,{"opacity":fadeio(0.95,0.01,0.3),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":r}]}},pos=(BP[0]+dx,BP[1]+dy))
for i,(dx,dy,r) in enumerate([(-400,-400,20),(360,-420,-15)]):
    layer(f"hbolt2{i}",shape(bolt()),2.6+i*0.05,3.6,{"opacity":fadeio(1.0,0.01,0.3),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":r}]}},pos=(BP[0]+dx,BP[1]+dy))
zzz("hz",0.8,2.4,BP[0]-180,BP[1]-330)
cnt="local t=math.min(1,time/1.3); t=1-(1-t)^3; return tostring(math.floor(70*t+0.5))..'%'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":220,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.3,"value":[1,1],"easing":"ease_out"},{"time":1.45,"value":[1.2,1.2]},{"time":1.7,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,430))
T_("hlbl","of people get this JOLT",0.5,5.0,580,56,LAV,pop=False)
q=txt("WHY does this happen?!",92,YEL,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1700))
# ---- A 5-14 hypnic jerk ----
T_("a0","THE HYPNIC JERK",5.1,14.1,420,100,VIO)
for i in range(10):
    r_,c_=divmod(i,5); x=W/2-400+c_*200; y=780+r_*330; st=6.0+i*0.15
    c=YEL if i<7 else "#4A4680"
    S_(f"ap{i}",person(SKIN if i<7 else "#6E6A9E",c),st,14.1,(x,y),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.7,0.7]}]}})
T_("a1","up to 7 in 10 people",8.0,14.1,1340,66,YEL)
T_("a2","A sudden twitch… right as you fall asleep",10.0,14.1,1560,52,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 theory: relax -> misread ----
T_("b0","ONE THEORY…",14.3,24.1,420,100,LAV)
T_("b0s","(nobody knows the exact cause)",14.8,24.1,530,40,LAV,800,pop=False)
S_("bmbox",G([{"type":"rect","size":[200,560],"roundness":26},{"type":"stroke","color":WHT,"width":8}]),15.0,24.1,(W/2-260,1000),{"scale":popin(9.1,0.3)})
layer("bmfill",shape(rr(160,520,GRN,20,(0,-260))),15.2,24.1,{"opacity":fadeio(8.9),"scale":{"keyframes":[{"time":0.4,"value":[1,1],"easing":"ease_in_out"},{"time":3.4,"value":[1,0.15]}]}},pos=(W/2-260,1260))
T_("bml","MUSCLES relax",15.2,24.1,1340,44,GRN,900,x=W/2-260,pop=False)
brain=ell(300,240,"#FF8FB1",(0,0))+ell(200,170,"#FF8FB1",(-90,-40))+ell(200,170,"#FF8FB1",(90,-40))+ell(180,150,"#FF8FB1",(-80,60))+ell(180,150,"#FF8FB1",(80,60))+line([(0,-120),(10,-40),(-10,40),(0,110)],"#D9668C",8)
S_("bbr",brain,18.6,24.1,(W/2+230,920),{"scale":popin(5.5,0.3)})
T_("bq","\"Am I FALLING?!\"",19.8,24.1,1150,56,YEL,x=W/2+230,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=480)
T_("b1","Brain MIGHT misread relaxing as falling",20.6,24.1,1580,52,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 jolt / falling feeling ----
T_("c0","…SO IT JOLTS YOU",24.3,34.1,420,96,YEL)
cliff=path([(-540,-60),(-120,-60),(-120,700),(-540,700)],"#2E2A66")
S_("ccl",cliff,24.4,34.1,(W/2,1200))
layer("cfall",shape(person()),25.0,34.1,{"opacity":fadeio(9.1,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-260,950]},{"time":1.0,"value":[W/2-260,950],"easing":"ease_in"},{"time":2.4,"value":[W/2+40,1500],"easing":{"kind":"cubic_bezier","control":[0.3,1.6,0.6,1]}},{"time":2.8,"value":[W/2-260,950]}]},
    "rotation":{"keyframes":[{"time":1.0,"value":0,"easing":"ease_in"},{"time":2.4,"value":70},{"time":2.8,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.8,0.8]}]}},pos=(W/2-260,950))
S_("cbolt",bolt(),27.3,34.1,(W/2+230,1000),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.3,"value":[1.3,1.3]}]}})
T_("cjolt","JOLT!",27.4,34.1,1220,110,YEL,x=W/2+230,anim=[{"preset":"shake","params":{"intensity":0.4}}])
T_("c1","…often with a FALLING feeling",29.0,34.1,1620,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 ancient reflex ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
tree=rr(90,800,BRN,30,(0,200))+line([(0,-60),(300,-180)],BRN,40)+ell(520,320,LEAF,(0,-260))+ell(360,240,LEAF,(220,-170))+ell(320,220,LEAF,(-200,-150))
S_("dtree",tree,34.6,44.6,(W/2-120,1100),{"scale":popin(10.0,0.3)})
ape=ell(100,100,"#8B6B4A",(0,-60))+rr(160,80,"#8B6B4A",40,(0,10))+ell(56,50,"#D9B58C",(0,-50))
S_("dape",ape,35.4,44.6,(W/2+150,880),{"scale":popin(9.2,0.3),"rotation":{"expression":"return 5*math.sin(time*1.5)"}})
zzz("dz",36.0,44.6,W/2+180,800)
T_("d1","Ancient tree-sleeper reflex?",38.0,44.6,640,64,YEL)
S_("dth",rr(660,100,"#1B1550",50,(0,0),0.95),40.0,44.6,(W/2,1620),{"scale":popin(4.6,0.3)})
T_("dtht","It's still just a THEORY",40.0,44.6,1620,54,LAV,900)
# ---- E 44.7-53.5 triggers ----
T_("e0","MORE LIKELY WITH…",44.8,53.6,420,84,RED)
cup=rr(170,180,WHT,24,(0,20))+ring(80,80,WHT,18,(110,10))+rr(140,30,"#6B4226",10,(0,-50))+line([(-30,-110),(-20,-150)],LAV,6)+line([(20,-110),(30,-150)],LAV,6)
storm=ell(200,120,"#9AA3C0",(0,0))+ell(140,110,"#9AA3C0",(-70,20))+ell(140,110,"#9AA3C0",(70,20))+path([(10,40),(-30,110),(0,110),(-20,170),(40,90),(10,90),(30,40)],YEL)
clk=ring(180,180,WHT,14,(0,0))+rr(12,70,WHT,6,(0,-30))+rr(10,50,RED,5,(20,0))
for i,(it,lbl,st) in enumerate([(cup,"CAFFEINE",45.4),(storm,"STRESS",46.4),(clk,"LITTLE SLEEP",47.4)]):
    x=W/2-320+i*320
    S_(f"eic{i}",ell(250,250,"#1B1550",(0,0),0.95)+it,st,53.6,(x,820),{"scale":popin(53.6-st,0.3)})
    T_(f"eil{i}",lbl,st,53.6,1010,42,WHT,900,x=x,pop=False,wrap=300)
S_("eok",rr(760,140,GRN,70,(0,0),0.95),50.4,53.6,(W/2,1330),{"scale":popin(3.2,0.3)})
layer("eokt",{"kind":"text","text":"Usually HARMLESS ✓","font":{"family":"inter-variable","size":70,"weight":900},"color":NAVY,"alignment":"center","verticalAlign":"center"},50.4,53.6,{"opacity":fadeio(3.2),"scale":popin(3.2,0.3)},pos=(W/2,1330))
# ---- OUT ----
T_("o1","When did YOU last jolt awake?",53.8,60,600,88,WHT)
for i,(lbl,c) in enumerate([("LAST NIGHT",VIO),("THIS WEEK",BLK),("NEVER",RED)]):
    y=820+i*160
    S_(f"oc{i}",rr(560,120,c,40,(0,0),0.95),54.5+i*0.35,60,(W/2,y),{"scale":popin(5.5-i*0.35,0.3)})
    T_(f"oct{i}",lbl,54.5+i*0.35,60,y,58,WHT,x=W/2)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1360,52,YEL,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#06051A"},"layers":L}
json.dump(scene,open("ep21/scene.json","w")); print(len(L))
