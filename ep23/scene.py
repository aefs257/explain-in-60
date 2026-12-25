import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/bb57d316-2f22-47e0-98a3-e5e3f541793a.m4a"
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
NAVY="#1F2A5A"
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

PNK="#FF7EB3"; MINT="#5ED6B4"; ICE="#9EDCFF"; INK="#1F2A5A"; CONE="#E7A85A"; CONED="#B97A35"; RED="#E5484D"; WHT="#FFFFFF"; YEL="#FFC93C"; GRN="#3FB47C"; SKIN="#F5C9A6"; LAV="#9C8CF0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#DFF3FF"},{"offset":1,"color":"#FBE3F0"}]}]}
layer("bg",bg,0,T)
random.seed(23)
for i in range(20):
    x=random.randint(10,1070); off=random.uniform(0,30); sz=random.choice([14,20,26]); c=random.choice([PNK,MINT,ICE,YEL])
    lay=layer(f"spr{i}",shape(rr(sz,sz*0.35,c,sz*0.17,(0,0),0.6)),0,T,{"position":{"expression":f"return Vec.v2({x}+20*math.sin(time*0.7+{i}), 240+((time+{off:.2f})*45)%1700)"},"rotation":{"expression":f"return time*{random.randint(30,90)}"}},pos=(x,300))
def ink(id,t,s,e,y,size=56,c=INK,x=W/2,wrap=920,weight=900,anim=None):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center"}
    if anim: cont["animations"]=anim
    return layer(id,cont,s,e,{"opacity":fadeio(d)},pos=(x,y))
def cone(): return path([(-120,0),(120,0),(0,320)],CONE)+line([(-80,40),(40,200)],CONED,6)+line([(80,40),(-40,200)],CONED,6)+ell(260,200,PNK,(0,-60))+ell(200,170,MINT,(-30,-170))+ell(70,70,RED,(40,-250))
def headside(): return ell(520,600,SKIN,(0,0))+rr(180,200,SKIN,60,(-30,320))+ell(80,120,SKIN,(250,40))+ell(30,30,INK,(160,-40))+line([(200,120),(250,130)],INK,8)
brain=ell(300,220,"#FF9CC2",(0,0))+ell(200,160,"#FF9CC2",(-90,-30))+ell(200,160,"#FF9CC2",(90,-30))+line([(0,-100),(10,-30),(-10,40),(0,100)],"#D9668C",8)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.5))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":ICE},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.10+0.30*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.9,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":ICE},2.5,3.1,{"opacity":{"keyframes":[{"time":0,"value":0.8,"easing":"ease_out"},{"time":0.6,"value":0}]}})
HP=(W/2+40,1180)
S_("hhead",headside(),0,5.0,HP,{"position":{"keyframes":[{"time":0,"value":list(HP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.4,1.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[0.9,0.9]}]}},fi=0.01)
layer("hcone",shape(cone()),0,5.0,{"opacity":fadeio(5.0,0.01),"position":{"keyframes":[{"time":0,"value":[W/2+420,1500],"easing":"ease_out"},{"time":0.3,"value":[W/2+330,1300]}],"expression":SHK},"rotation":{"keyframes":[{"time":0,"value":-40}]},"scale":{"keyframes":[{"time":0,"value":[0.7,0.7]}]}},pos=(W/2+330,1300))
cr=[[(0,-260),(-40,-180),(10,-110),(-30,-40)],[(0,-260),(60,-200),(40,-130),(90,-80)],[(-120,-220),(-160,-140),(-120,-60)]]
for i,pts in enumerate(cr):
    layer(f"hcr{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.25,"value":1}]}},{"type":"stroke","color":"#4AA8E8","width":10}]},2.5,5.0,{"opacity":fadeio(2.5,0.01),"position":{"keyframes":[{"time":0,"value":list(HP)}],"expression":"local k=math.max(0,0.45-time)*36; return value+Vec.v2(k*math.sin(time*90),0)"}},pos=HP)
layer("hice",shape(ell(520,600,ICE,(0,0),0.45)),2.5,5.0,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.3,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[0.9,0.9]}]}},pos=HP)
for i in range(10):
    a=math.radians(i*36); dx=math.cos(a)*420; dy=math.sin(a)*420
    layer(f"hsh{i}",shape(G([{"type":"polystar","starType":"star","points":6,"outerRadius":22,"innerRadius":8},{"type":"fill","color":"#4AA8E8"}])),2.5,3.8,{"opacity":fadeio(1.3,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[HP[0],HP[1]-150],"easing":"ease_out"},{"time":1.2,"value":[HP[0]+dx,HP[1]-150+dy]}]},"rotation":{"expression":f"return time*{200+i*40}"}},pos=HP)
cnt="local t=math.min(1,time/2.3); t=t*t; return tostring(math.floor(37*(1-t)+0.5))..'°C'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":200,"weight":900},"color":"#4AA8E8","alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":INK,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.2}}]},0.05,5.0,
    {"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":2.3,"value":[1,1],"easing":"ease_out"},{"time":2.45,"value":[1.25,1.25]},{"time":2.7,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,420))
q=txt("BRAIN FREEZE?!",110,PNK,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1760))
# ---- A 5-14 name ----
T_("a0","BRAIN FREEZE",5.1,14.1,420,110,ICE)
ink("a1","official name:",6.2,14.1,600,48,INK)
for i,part in enumerate(["SPHENO","PALATINE","GANGLIO","NEURALGIA"]):
    st=6.6+i*0.5
    T_(f"an{i}",part,st,14.1,740+i*130,96,[PNK,MINT,LAV,"#4AA8E8"][i])
S_("acone",cone(),10.4,14.1,(W/2+340,1480),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.55,0.55]}]},"rotation":{"keyframes":[{"time":0,"value":-20}]}})
ink("a2","…try saying that with a mouthful 😅".replace(" 😅",""),10.8,14.1,1520,46,INK,x=W/2-120,wrap=640)
# ---- B 14.2-24 artery widens ----
T_("b0","WHAT HAPPENS",14.3,24.1,420,104,PNK)
HP2=(W/2-60,1080)
S_("bhead",headside(),14.4,24.1,HP2,{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]}})
S_("bbr",brain,14.6,24.1,(HP2[0]-20,HP2[1]-120))
S_("bpal",rr(220,24,ICE,12,(0,0)),15.4,24.1,(HP2[0]+120,HP2[1]+90))
ink("bpl","roof of mouth",15.6,24.1,HP2[1]+150,34,INK,x=HP2[0]+150,wrap=280)
layer("bart",shape(rr(26,300,RED,13,(0,-150))),17.2,24.1,{"opacity":fadeio(6.9,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":1.0,"value":[2.6,1]},{"time":5.0,"value":[2.6,1]}]}},pos=(HP2[0]-40,HP2[1]+240))
S_("bst",rr(780,100,WHT,50,(0,0),0.95),19.0,24.1,(W/2,1600),{"scale":popin(5.1,0.3)})
ink("bstt","Harvard-led study: brain artery WIDENS",19.0,24.1,1600,42,RED)
# ---- C 24.2-34 pressure ----
T_("c0","PRESSURE ↑",24.3,34.1,420,120,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}])
layer("cskull",shape(ring(560,620,INK,16,(0,0))),24.5,34.1,{"opacity":fadeio(9.6),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"local p=(time%0.8)/0.8; return value*(1+0.04*math.exp(-p*8))"}},pos=(W/2,1000))
S_("cbr",brain,24.6,34.1,(W/2,980))
for i in range(6):
    a=math.radians(i*60); x=W/2+math.cos(a)*200; y=1000+math.sin(a)*230
    layer(f"carr{i}",shape(G([{"type":"polystar","starType":"polygon","points":3,"outerRadius":30,"rotation":i*60+90},{"type":"fill","color":RED}])),25.6+i*0.15,34.1,{"opacity":fadeio(8.5-i*0.15,0.2),
        "position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"local p=(time%0.8)/0.8; return value+Vec.v2({math.cos(a)*20:.1f}*math.exp(-p*6),{math.sin(a)*20:.1f}*math.exp(-p*6))"}},pos=(x,y))
ink("c1","Rush of blood in a CLOSED skull",27.8,34.1,1420,52,INK)
T_("c2","= the OUCH (researchers think)",29.4,34.1,1580,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 fades + warm ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
layer("dart",shape(rr(26,420,RED,13,(0,-210))),35.0,44.6,{"opacity":fadeio(9.6,0.2),"scale":{"keyframes":[{"time":0,"value":[2.6,1],"easing":"ease_in_out"},{"time":2.0,"value":[1,1]}]}},pos=(W/2-260,1150))
ink("dal","artery narrows",35.4,44.6,1220,40,INK,x=W/2-260,wrap=300)
pain=ell(200,200,RED,(0,0))
layer("dpain",shape(pain),35.2,44.6,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":0.9,"easing":"ease_in_out"},{"time":2.4,"value":0}]},"scale":{"keyframes":[{"time":0.3,"value":[1,1],"easing":"ease_in_out"},{"time":2.4,"value":[0.2,0.2]}]}},pos=(W/2+220,880))
ink("dpl","pain FADES",36.4,44.6,1060,52,GRN,x=W/2+220,wrap=360)
therm=rr(60,320,WHT,30,(0,0))+ell(120,120,WHT,(0,180))+rr(30,220,RED,15,(0,20))+ell(80,80,RED,(0,180))
S_("dth",therm,39.4,44.6,(W/2+220,1300),{"scale":popin(5.2,0.3)})
T_("d1","Might even keep your brain WARM",40.0,44.6,1620,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 quick fix ----
T_("e0","QUICK FIX",44.8,53.6,420,120,MINT)
for i,(lbl,ic,st) in enumerate([("SLOW DOWN",ring(150,150,INK,12,(0,0))+rr(10,60,INK,5,(0,-25))+rr(10,40,PNK,5,(18,0)),45.4),("TONGUE UP",path([(-80,0),(80,0),(60,60),(-60,60)],PNK)+ell(160,80,PNK,(0,0)),47.2)]):
    x=W/2-240+i*480
    S_(f"eic{i}",ell(280,280,WHT,(0,0),0.95)+ring(280,280,INK,6,(0,0))+ic,st,53.6,(x,860),{"scale":popin(53.6-st,0.3)})
    ink(f"eil{i}",lbl,st,53.6,1060,48,INK,x=x,wrap=400)
ink("e1","warm the roof of your mouth",48.6,53.6,1250,48,INK)
T_("e2","It MIGHT help it pass faster",49.6,53.6,1560,62,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Worst brain freeze?",53.8,60,600,100,WHT)
for i,(lbl,c) in enumerate([("ICE CREAM",PNK),("SLUSHIE",ICE),("ICE WATER",MINT)]):
    y=820+i*160
    S_(f"oc{i}",rr(560,120,c,40,(0,0),0.95),54.5+i*0.35,60,(W/2,y),{"scale":popin(5.5-i*0.35,0.3)})
    T_(f"oct{i}",lbl,54.5+i*0.35,60,y,58,WHT,x=W/2)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1360,52,PNK,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.35}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#FBE3F0"},"layers":L}
json.dump(scene,open("ep23/scene.json","w")); print(len(L))
