import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/08ad4068-dcf5-4f48-8af3-0ef1148abd34.m4a"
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
NAVY="#06182B"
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

ICE="#BDEBFF"; CYN="#4FD1FF"; GRN="#3EE08A"; RED="#FF4D5E"; YEL="#FFD34D"; ORG="#FF9F43"; WHT="#FFFFFF"; DK="#141A26"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#24608F"},{"offset":0.6,"color":"#0D2A47"},{"offset":1,"color":"#040D18"}]}]}
layer("bg",bg,0,T)
random.seed(15)
for i in range(26):
    x=random.randint(10,1070); off=random.uniform(0,30); sz=random.choice([14,20,28]); sp=random.uniform(50,110)
    layer(f"snow{i}",shape(G([{"type":"polystar","starType":"star","points":6,"outerRadius":sz/2,"innerRadius":sz/5},{"type":"fill","color":WHT,"opacity":0.7}])),0,T,
      {"position":{"expression":f"return Vec.v2({x}+20*math.sin(time*0.8+{i}), 240+((time+{off:.2f})*{sp:.0f})%1700)"},"rotation":{"expression":f"return time*{random.randint(20,60)}"}},pos=(x,300))
def phone(screen="#0E3B5C"):
    return rr(440,860,DK,64,(0,0))+rr(400,780,screen,44,(0,10))+rr(130,22,"#000000",11,(0,-378))
def batt(id,s,e,pos,sc=1.0,levels=None,c=GRN,fi=0.2):
    x,y=pos; w=220*sc; h=104*sc
    layer(id+"o",shape(G([{"type":"rect","size":[w,h],"roundness":18*sc},{"type":"stroke","color":WHT,"width":10*sc}])+rr(18*sc,40*sc,WHT,6*sc,(w/2+16*sc,0))),s,e,{"opacity":fadeio(snap(e)-snap(s),fi)},pos=pos)
    iw=w-28*sc
    kf=levels or [{"time":0,"value":[0.3,1]}]
    layer(id+"f",shape(rr(iw,h-28*sc,c,8*sc,(iw/2,0))),s,e,{"opacity":fadeio(snap(e)-snap(s),fi),"scale":{"keyframes":kf}},pos=(x-iw/2,y))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#1C6EA8"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.25*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":RED},2.45,2.95,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
PP=(W/2,1110)
layer("hph",shape(phone()),0,5.0,{"opacity":fadeio(5.0,0.01),"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[0.9,0.9]}]},
    "position":{"keyframes":[{"time":0,"value":list(PP)}],"expression":SHK}},pos=PP)
batt("hb",0.3,2.5,(W/2,1060),1.1,[{"time":0,"value":[0.3,1]}],GRN,0.05)
batt("hbr",2.5,5.0,(W/2,1060),1.1,[{"time":0,"value":[0.06,1]}],RED,0.01)
layer("hoff",shape(rr(360,700,"#000000",40,(0,10))),2.6,5.0,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.25,"value":0.92}]},"scale":{"keyframes":[{"time":0,"value":[1,1]}]}},pos=PP)
cracks=[[(0,0),(-60,-120),(-40,-220),(-130,-320)],[(0,0),(110,-60),(150,-170)],[(0,0),(50,140),(120,230),(100,330)],[(0,0),(-110,80),(-150,200)]]
for i,pts in enumerate(cracks):
    layer(f"hcr{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},
        {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.3,"value":1}]}},{"type":"stroke","color":ICE,"width":6}]},2.6,5.0,{"opacity":fadeio(2.4,0.01)},pos=(W/2+30,1060))
cnt="if time<2.4 then local t=math.min(1,time/0.9); t=1-(1-t)^3; return tostring(math.floor(30*t+0.5))..'%' else local t=math.min(1,(time-2.4)/0.25); return tostring(math.floor(30*(1-t)+0.5))..'%' end"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":220,"weight":900},"color":GRN,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.05,2.45,
    {"opacity":fadeio(2.4,0.02,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,430))
layer("hcnt2",{"kind":"text","text":{"expression":"local t=math.min(1,time/0.25); return tostring(math.floor(30*(1-t)+0.5))..'%'"},"font":{"family":"inter-variable","size":220,"weight":900},"color":RED,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.5}}]},2.45,5.0,
    {"opacity":fadeio(2.55,0.01),"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":"ease_out"},{"time":0.3,"value":[1,1]}]}},pos=(W/2,430))
q=txt("30% → DEAD?!",110,RED,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1700))
# ---- battery cross-section helper ----
BP=(W/2,960)
def cell(pfx,s,e,speed,ionc=CYN):
    d=snap(e)-snap(s)
    S_(pfx+"box",G([{"type":"rect","size":[800,380],"roundness":40},{"type":"stroke","color":WHT,"width":10}])+rr(780,360,"#0A2238",36,(0,0),0.9),s,e,BP,{"scale":popin(d,0.4)})
    S_(pfx+"an",rr(80,320,"#8C96A8",14,(-330,0)),s+0.2,e,BP)
    S_(pfx+"ca",rr(80,320,ORG,14,(330,0)),s+0.2,e,BP)
    T_(pfx+"anl","−",s+0.3,e,BP[1]-240,60,"#8C96A8",x=BP[0]-330)
    T_(pfx+"cal","+",s+0.3,e,BP[1]-240,60,ORG,x=BP[0]+330)
    random.seed(len(pfx))
    for i in range(12):
        y=BP[1]-130+(i%6)*52; off=random.uniform(0,1); dirn=1 if i%2 else -1
        layer(f"{pfx}ion{i}",shape(ell(34,34,ionc,(0,0))+ell(56,56,ionc,(0,0),0.25)),s+0.4,e,{"opacity":fadeio(d-0.4,0.3),
            "position":{"keyframes":[{"time":0,"value":[BP[0],y]}],"expression":f"local u=(time*{speed}+{off:.2f})%2; if u>1 then u=2-u end; return Vec.v2({BP[0]}+(-250+500*u)*{dirn}, {y})"}},pos=(BP[0],y))
# ---- A 5-14 ions ----
T_("a0","INSIDE THE BATTERY",5.1,14.1,420,88,CYN)
cell("a",5.3,14.1,0.9)
T_("al1","LITHIUM IONS",7.2,14.1,1260,56,CYN,900)
T_("al2","shuttling through liquid electrolyte",8.4,14.1,1340,44,ICE,800,pop=False)
T_("a1","Ions moving = POWER ⚡",10.6,14.1,1580,64,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 cold ----
T_("b0","IN THE COLD…",14.3,24.1,420,100,ICE,anim=[{"preset":"shake","params":{"intensity":0.2}}])
cell("b",14.4,24.1,0.12,"#9BC4E8")
layer("bfrost",shape(G([{"type":"rect","size":[800,380],"roundness":40},{"type":"fill","color":ICE,"opacity":0.18}])),14.6,24.1,{"opacity":fadeio(9.5,1.0)},pos=BP)
for i,(lbl,c,st) in enumerate([("RESISTANCE ↑",RED,17.6),("VOLTAGE ↓",ORG,19.6)]):
    x=W/2-230+i*460
    S_(f"bch{i}",rr(420,110,"#0A2238",55,(0,0),0.95),st,24.1,(x,1330),{"scale":popin(24.1-st,0.3)})
    T_(f"bcht{i}",lbl,st,24.1,1330,54,c,900,x=x)
T_("b1","The ions slow to a CRAWL",16.0,24.1,1580,62,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 shutdown ----
T_("c0","VOLTAGE TOO LOW",24.3,34.1,420,92,ORG)
S_("cmet",G([{"type":"rect","size":[200,660],"roundness":30},{"type":"stroke","color":WHT,"width":10}]),24.5,34.1,(W/2-230,1000),{"scale":popin(9.6,0.3)})
layer("cfill",shape(rr(160,620,GRN,20,(0,-310))),24.6,34.1,{"opacity":fadeio(9.5),"scale":{"keyframes":[{"time":0,"value":[1,0.9],"easing":"ease_in_out"},{"time":5.0,"value":[1,0.32]}]}},pos=(W/2-230,1310))
layer("cmin",shape(rr(300,10,RED,5,(0,0))),25.4,34.1,{"opacity":fadeio(8.7)},pos=(W/2-230,1100))
T_("cminl","MIN",25.4,34.1,1100,40,RED,900,x=W/2-450,pop=False)
S_("cph",phone("#000000"),29.4,34.1,(W/2+230,1000),{"scale":{"keyframes":[{"time":0,"value":[0.55,0.55]}]}})
pw=G([{"type":"ellipse","size":[120,120]},{"type":"trim","start":0.08,"end":0.92},{"type":"stroke","color":RED,"width":14}])+rr(14,70,RED,7,(0,-50))
S_("cpw",pw,29.6,34.1,(W/2+230,1000),{"scale":popin(4.5,0.3)})
T_("cpwl","SHUTDOWN",29.8,34.1,1310,52,RED,900,x=W/2+230)
S_("cleft",rr(700,100,"#0A2238",50,(0,0),0.95),31.0,34.1,(W/2,1560),{"scale":popin(3.1,0.3)})
T_("clt","…with charge still LEFT 🔋",31.0,34.1,1560,52,YEL,900)
# ---- D 34.2-44.5 warm back ----
T_("d0","But wait…",34.3,44.6,420,110,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d0s","The energy isn't gone",35.0,44.6,540,58,GRN,800,pop=False)
sun=G([{"type":"polystar","starType":"star","points":12,"outerRadius":150,"innerRadius":105},{"type":"fill","color":ORG}])+ell(190,190,YEL,(0,0))
S_("dsun",sun,35.4,44.6,(W/2+300,760),{"scale":popin(9.2,0.3),"rotation":{"expression":"return time*20"}})
S_("dph",phone(),35.6,44.6,(W/2-80,1000),{"scale":{"keyframes":[{"time":0,"value":[0.6,0.6]}]}})
batt("db",36.0,44.6,(W/2-80,980),0.9,[{"time":1.0,"value":[0.04,1],"easing":"ease_in_out"},{"time":2.6,"value":[0.3,1]}],GRN)
dct="local t=math.min(1,math.max(0,time-1.0)/1.6); t=t*t*(3-2*t); return tostring(math.floor(30*t+0.5))..'%'"
layer("dcnt",{"kind":"text","text":{"expression":dct},"font":{"family":"inter-variable","size":90,"weight":900},"color":GRN,"alignment":"center","verticalAlign":"center","stroke":{"width":12,"color":NAVY,"order":"fill-over-stroke"}},36.0,44.6,{"opacity":fadeio(8.6)},pos=(W/2-80,1140))
S_("drng",rr(820,120,"#0A2238",60,(0,0),0.95),39.6,44.6,(W/2,1520),{"scale":popin(5.0,0.3)})
T_("drngt","Apple's range: 0°C – 35°C",39.6,44.6,1520,56,"#FFFFFF",900)
# ---- E 44.7-53.5 charging tip ----
T_("e0","PRO TIP",44.8,53.6,420,110,YEL)
plug=rr(160,200,"#E8EDF5",30,(0,0))+rr(30,90,"#E8EDF5",10,(-40,-130))+rr(30,90,"#E8EDF5",10,(40,-130))+rr(40,220,"#E8EDF5",20,(0,200))
S_("eplug",plug,45.0,53.6,(W/2-200,900),{"scale":popin(8.6,0.3)})
S_("esnow",G([{"type":"polystar","starType":"star","points":6,"outerRadius":110,"innerRadius":40},{"type":"fill","color":ICE}]),45.2,53.6,(W/2+220,880),{"scale":popin(8.4,0.3),"rotation":{"expression":"return time*30"}})
xx=line([(-280,-260),(280,260)],RED,30)+line([(-280,260),(280,-260)],RED,30)
S_("ex",xx,46.6,49.6,(W/2,900),{"scale":{"keyframes":[{"time":0,"value":[2,2],"easing":"ease_in"},{"time":0.2,"value":[1,1]}]}},fi=0.05)
T_("e1","Don't charge it FROZEN",46.6,49.6,1300,70,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("e2","It can DAMAGE the battery",47.4,49.6,1420,52,"#FFFFFF",800,pop=False)
S_("eok",rr(760,140,GRN,70,(0,0),0.95),49.8,53.6,(W/2,1360),{"scale":popin(3.8,0.3)})
layer("eokt",{"kind":"text","text":"WARM UP FIRST ✓","font":{"family":"inter-variable","size":68,"weight":900},"color":"#06182B","alignment":"center","verticalAlign":"center"},49.8,53.6,{"opacity":fadeio(3.8),"scale":popin(3.8,0.3)},pos=(W/2,1360))
# ---- OUT ----
T_("o1","Has your phone died in the cold?",53.8,60,600,88,"#FFFFFF")
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,"#FFFFFF",x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,YEL,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#040D18"},"layers":L}
json.dump(scene,open("ep15/scene.json","w")); print(len(L))
