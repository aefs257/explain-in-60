import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/2b3913df-746a-41b6-811f-56292a3e5eea.m4a"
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
NAVY="#062026"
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

WOOD="#C8793A"; WOODD="#8E4F22"; MUST="#F2B134"; PINK="#FF7FA8"; WHT="#FFFFFF"; MINT="#6FE0C8"; RED="#FF4D5E"; GRN="#4ADE80"; GRY="#8FA9AE"; DK="#0B2E34"; YEL="#FFD34D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#13505A"},{"offset":0.75,"color":"#0B323A"},{"offset":1,"color":"#3A2A1C"}]}]}
layer("bg",bg,0,T)
layer("floor",shape(rr(W,300,"#5A3C24",0,(0,0))+sum([rr(4,300,"#4A301C",0,(-480+k*120,0)) for k in range(9)],[])),0,T,pos=(W/2,H-150))
def doorframe(): return rr(400,700,DK,10,(0,0))+G([{"type":"rect","size":[420,720],"roundness":10},{"type":"stroke","color":WOODD,"width":24}])
def doorpanel(): return rr(380,680,WOOD,8,(190,0))+rr(300,250,WOODD,10,(190,-170),0.35)+rr(300,250,WOODD,10,(190,170),0.35)+ell(36,36,MUST,(340,20))
def person(c=MINT): return ell(110,110,c,(0,-210))+rr(120,200,c,50,(0,-60))+line([(-35,30),(-55,180)],c,34)+line([(35,30),(55,180)],c,34)+line([(-60,-120),(-110,-20)],c,28)+line([(60,-120),(110,-20)],c,28)
def bubble(c=WHT): return ell(380,240,c,(0,0))+ell(60,60,c,(-150,170))+ell(36,36,c,(-200,230))
def door(pfx,s,e,pos,sc=1.0,open_t=None,extra=None):
    an={"opacity":fadeio(snap(e)-snap(s),0.1),"scale":{"keyframes":[{"time":0,"value":[sc,sc]}]}}
    if extra: an.update(extra)
    layer(pfx+"fr",shape(doorframe()),s,e,an,pos=pos)
    hp=(pos[0]-190*sc,pos[1])
    pan={"opacity":fadeio(snap(e)-snap(s),0.1),"scale":{"keyframes":[{"time":0,"value":[sc,sc]}]}}
    if open_t is not None: pan["scale"]={"keyframes":[{"time":open_t,"value":[sc,sc],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":open_t+0.35,"value":[0.22*sc,sc]}]}
    if extra and "position" in extra: pan["position"]={"keyframes":[{"time":0,"value":list(hp)}],"expression":extra["position"]["expression"]}
    layer(pfx+"pn",shape(doorpanel()),s,e,pan,pos=hp)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#B8562A"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.25*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":PINK},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
DP=(W/2+150,1250)
door("hd",0,5.0,DP,1.0,0.05,{"position":{"keyframes":[{"time":0,"value":list(DP)}],"expression":SHK}})
layer("hp",shape(person()),0,5.0,{"opacity":fadeio(5.0,0.01),"position":{"keyframes":[{"time":0,"value":[W/2-330,1300],"easing":"ease_in_out"},{"time":2.4,"value":[W/2+150,1300]}],"expression":"return value+Vec.v2(0,-12*math.abs(math.sin(time*7)))"}},pos=(W/2-330,1300))
BB=(W/2-140,760)
layer("hbub",shape(bubble()),0.2,2.5,{"opacity":fadeio(2.3,0.05,0.02),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.35,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(BB)}],"expression":"return value+Vec.v2(6*math.sin(time*3),0)"}},pos=BB)
layer("hbt",{"kind":"text","text":"Get the…","font":{"family":"inter-variable","size":64,"weight":900},"color":DK,"alignment":"center","verticalAlign":"center"},0.5,2.5,{"opacity":fadeio(2.0,0.1,0.02)},pos=BB)
for i in range(9):
    a=math.radians(i*40); dx=math.cos(a)*380; dy=math.sin(a)*300
    layer(f"hsh{i}",shape(path([(0,-30),(26,14),(-20,22)],WHT,0.9)),2.5,3.7,{"opacity":fadeio(1.2,0.01,0.4),"position":{"keyframes":[{"time":0,"value":list(BB),"easing":"ease_out"},{"time":1.1,"value":[BB[0]+dx,BB[1]+dy]}]},"rotation":{"expression":f"return time*{300+i*50}"}},pos=BB)
wq={"kind":"text","text":"???","font":{"family":"inter-variable","size":240,"weight":900},"color":MUST,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.5}}]}
layer("hwq",wq,2.5,5.0,{"opacity":fadeio(2.5,0.02),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.6,"value":-6}]}},pos=BB)
T_("htop","WHY DID I COME IN HERE?",0.1,5.0,410,72,WHT,anim=[{"preset":"shake","params":{"intensity":0.2}}])
q=txt("Is the DOOR to blame?!",92,MUST,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1700))
# ---- A 5-14 Notre Dame experiment ----
T_("a0","THE EXPERIMENT",5.1,14.1,420,100,MUST)
T_("a0s","Radvansky et al. • Univ. of Notre Dame, 2011",5.6,14.1,530,40,MINT,800,pop=False,wrap=940)
for i,x in enumerate([W/2-300,W/2+300]):
    S_(f"aroom{i}",rr(460,420,DK,20,(0,0),0.9)+G([{"type":"rect","size":[460,420],"roundness":20},{"type":"stroke","color":GRY,"width":10}]),5.8+i*0.2,14.1,(x,950),{"scale":popin(8.3,0.3)})
S_("adoor",rr(60,200,WOOD,6,(0,0)),6.2,14.1,(W/2,1060))
layer("apers",shape(person()),6.6,14.1,{"opacity":fadeio(7.5,0.2),"scale":{"keyframes":[{"time":0,"value":[0.45,0.45]}]},"position":{"keyframes":[{"time":0,"value":[W/2-380,1010],"easing":"ease_in_out"},{"time":3.6,"value":[W/2+380,1010]}],"expression":"return value+Vec.v2(0,-8*math.abs(math.sin(time*7)))"}},pos=(W/2-380,1010))
layer("abox",shape(rr(70,60,MUST,8,(0,0))),6.6,14.1,{"opacity":fadeio(7.5,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-340,970],"easing":"ease_in_out"},{"time":3.6,"value":[W/2+420,970]}]}},pos=(W/2-340,970))
S_("aqz",rr(380,90,WHT,45,(0,0),0.95),10.6,14.1,(W/2,1300),{"scale":popin(3.5,0.3)})
layer("aqzt",{"kind":"text","text":"MEMORY QUIZ!","font":{"family":"inter-variable","size":46,"weight":900},"color":DK,"alignment":"center","verticalAlign":"center"},10.6,14.1,{"opacity":fadeio(3.5),"scale":popin(3.5,0.3)},pos=(W/2,1300))
T_("a1","Carry objects • answer questions",11.2,14.1,1560,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 result ----
T_("b0","THE RESULT",14.3,24.1,420,110,PINK)
for i,(lbl,h,c,st) in enumerate([("SAME ROOM",280,GRN,15.4),("THROUGH A DOOR",500,RED,16.6)]):
    x=W/2-200+i*400
    layer(f"bbar{i}",shape(rr(240,h,c,24,(0,-h/2))),st,24.1,{"opacity":fadeio(24.1-st),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.9,"value":[1,1]}]}},pos=(x,1300))
    T_(f"bbl{i}",lbl,st,24.1,1370,44,c,900,x=x,pop=False,wrap=360)
T_("bax","forgetting",15.4,24.1,720,44,GRY,800,pop=False)
T_("b1","Doorway = MORE forgetting",19.0,24.1,1560,64,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","real rooms AND virtual ones",20.4,24.1,1660,44,MINT,800,pop=False)
# ---- C 24.2-34 event boundary ----
T_("c0","AN \"EVENT BOUNDARY\"",24.3,34.1,420,84,MUST)
door("cd",24.5,34.1,(W/2,1000),0.8,0.7)
for i,(lbl,c,x,st) in enumerate([("ROOM 1\nfiled away",GRY,W/2-330,26.6),("ROOM 2\nnew chapter",MINT,W/2+330,28.0)]):
    S_(f"cf{i}",rr(260,320,c,16,(0,0),0.9)+rr(120,40,c,10,(-60,-170),0.9)+rr(200,14,WHT,7,(0,-40),0.6)+rr(200,14,WHT,7,(0,0),0.6)+rr(140,14,WHT,7,(-30,40),0.6),st,34.1,(x,960),{"scale":popin(34.1-st,0.3)})
    T_(f"cfl{i}",lbl,st,34.1,1220,40,c,900,x=x,pop=False,wrap=300)
T_("c1","Your brain starts a NEW chapter",29.4,34.1,1580,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 twist ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
S_("dback",rr(800,110,DK,55,(0,0),0.95),35.4,44.6,(W/2,700),{"scale":popin(9.2,0.3)})
T_("dbt","Going BACK to room 1? Didn't help",35.4,44.6,700,46,PINK,900,pop=False)
S_("d21",rr(800,110,DK,55,(0,0),0.95),37.6,44.6,(W/2,860),{"scale":popin(7.0,0.3)})
T_("d21t","2021 study: NO doorway effect found",37.6,44.6,860,46,MUST,900,pop=False)
scale_=rr(20,260,GRY,10,(0,40))+rr(500,20,GRY,10,(0,-90))+rr(160,24,GRN,12,(-230,-30))+rr(160,24,RED,12,(230,-30))+rr(200,30,GRY,10,(0,180))
S_("dsc",scale_,39.4,44.6,(W/2,1200),{"scale":popin(5.2,0.3),"rotation":{"expression":"return 10*math.sin(time*2.5)"}})
T_("d1","Scientists still DISAGREE",40.4,44.6,1580,64,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 tip ----
T_("e0","TRY THIS",44.8,53.6,420,110,GRN)
layer("ep",shape(person()),45.0,53.6,{"opacity":fadeio(8.6,0.2),"scale":{"keyframes":[{"time":0,"value":[0.8,0.8]}]}},pos=(W/2-250,1100))
S_("eb",bubble(),45.6,53.6,(W/2+150,760),{"scale":popin(8.0,0.3)})
layer("ebt",{"kind":"text","text":"\"Get the CHARGER!\"","font":{"family":"inter-variable","size":46,"weight":900},"color":DK,"alignment":"center","verticalAlign":"center","wrapWidth":340},45.8,53.6,{"opacity":fadeio(7.8)},pos=(W/2+150,760))
door("ed",46.4,53.6,(W/2+250,1180),0.6)
T_("e1","Say your goal OUT LOUD before the door",48.4,53.6,1500,52,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("e2","It MIGHT not get filed away",50.0,53.6,1630,52,MUST,800,pop=False)
# ---- OUT ----
T_("o1","Has a doorway stolen your thoughts today?",53.8,60,620,80,WHT)
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,920),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,920,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1140,52,MUST,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0B323A"},"layers":L}
json.dump(scene,open("ep27/scene.json","w")); print(len(L))
