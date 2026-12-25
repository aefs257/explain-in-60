import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/1461223b-32f0-4312-ae4c-62d6e089b126.m4a"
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
NAVY="#3A2410"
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

SUN="#FFC83D"; ORG="#FF8A3D"; INK="#3A2410"; WHT="#FFFFFF"; TEAL="#1FA39A"; PLUM="#8C4FD1"; RED="#E5484D"; GRN="#3FB47C"; FACE="#FFD866"; MOUTH="#7A2E1E"; BLU="#4A90E2"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1400],
    "colorStops":[{"offset":0,"color":"#FFF1C9"},{"offset":1,"color":"#F4B860"}]}]}
layer("bg",bg,0,T)
random.seed(26)
for i in range(12):
    x=random.randint(30,1050); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"zz{i}",{"kind":"text","text":"z","font":{"family":"inter-variable","size":random.choice([40,56,70]),"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center"},0,T,
      {"opacity":{"expression":f"return 0.18+0.12*math.sin(time*1.3+{ph:.2f})"},"position":{"expression":f"return Vec.v2({x}+12*math.sin(time*0.6+{i}), {y}+14*math.cos(time*0.5+{i}))"}},pos=(x,y))
def ink(id,t,s,e,y,size=56,c=INK,x=W/2,wrap=920,weight=900):
    d=snap(e)-snap(s)
    return layer(id,{"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center"},s,e,{"opacity":fadeio(d)},pos=(x,y))
def facebase(c=FACE): return ell(420,420,c,(0,0))+line([(-120,-60),(-60,-50)],INK,12)+line([(60,-50),(120,-60)],INK,12)+ell(60,30,"#FF9C8A",(-140,30),0.6)+ell(60,30,"#FF9C8A",(140,30),0.6)
YAWN=lambda t0,dur: {"keyframes":[{"time":t0,"value":[1,0.15],"easing":"ease_in_out"},{"time":t0+dur*0.45,"value":[1,1]},{"time":t0+dur*0.8,"value":[1,1],"easing":"ease_in_out"},{"time":t0+dur,"value":[1,0.15]}]}
def yawnface(pfx,s,e,pos,sc=1.0,t0=0.2,dur=2.0,c=FACE,extra=None):
    an={"opacity":fadeio(snap(e)-snap(s),0.05),"scale":{"keyframes":[{"time":0,"value":[sc,sc]}]}}
    if extra: an.update(extra)
    layer(pfx+"f",shape(facebase(c)),s,e,an,pos=pos)
    mp=(pos[0],pos[1]+90*sc)
    man={"opacity":fadeio(snap(e)-snap(s),0.05),"scale":YAWN(t0,dur)}
    if extra and "position" in extra: man["position"]={"keyframes":[{"time":0,"value":list(mp)}],"expression":extra["position"].get("expression","return value")}
    layer(pfx+"m",shape(ell(150*sc,190*sc,MOUTH,(0,0))+ell(80*sc,50*sc,"#FF7A8A",(0,50*sc))),s,e,man,pos=mp)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":ORG},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.25*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.9,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":SUN},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.5,"value":0}]}})
FP=(W/2,1080)
yawnface("hy",0,5.0,FP,1.0,0.1,2.2,FACE,{"position":{"keyframes":[{"time":0,"value":list(FP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.5,1.5],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]}})
L[-1]["animations"]["scale"]=YAWN(0.1,2.2)
for i,(dx,dy,c) in enumerate([(-360,-330,"#FFB3C7"),(360,-330,"#B3E5FF"),(-380,360,"#C9F2C2"),(380,360,"#E3D1FF")]):
    st=2.5+i*0.25
    yawnface(f"hs{i}",st,5.0,(FP[0]+dx,FP[1]+dy),0.38,0.1,1.8,c,{"scale":{"keyframes":[{"time":0,"value":[0.1,0.1],"easing":POP},{"time":0.3,"value":[0.38,0.38]}]}})
cnt="local t=math.min(1,time/1.3); t=1-(1-t)^3; return tostring(math.floor(50*t+0.5))..'%'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":210,"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":INK,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.3,"value":[1,1],"easing":"ease_out"},{"time":1.45,"value":[1.2,1.2]},{"time":1.7,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,400))
T_("hlbl","of adults CATCH yawns",0.5,5.0,540,56,WHT,pop=False)
q=txt("Are you yawning YET?!",96,ORG,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1740))
# ---- A 5-14 contagious yawning ----
T_("a0","CONTAGIOUS YAWNING",5.1,14.1,420,84,ORG)
for i in range(10):
    r_,c_=divmod(i,5); x=W/2-400+c_*200; y=760+r_*300; st=5.8+i*0.15
    c=FACE if i<5 else "#E8DCC2"
    S_(f"ap{i}",facebase(c),st,14.1,(x,y),{"scale":{"keyframes":[{"time":0,"value":[0.1,0.1],"easing":POP},{"time":0.4,"value":[0.38,0.38]}]}})
    if i<5:
        layer(f"apm{i}",shape(ell(57,72,MOUTH,(0,0))),st+0.6+i*0.3,14.1,{"opacity":fadeio(14.1-st-0.6-i*0.3,0.1),"scale":YAWN(0,1.6)},pos=(x,y+34))
ink("a1","about HALF of adults",8.6,14.1,1360,64,INK)
T_("a2","see a yawn → catch a yawn",10.2,14.1,1560,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 Duke study: age ----
T_("b0","DUKE UNIVERSITY STUDY",14.3,24.1,410,62,TEAL)
ink("b0s","hundreds of volunteers",14.8,24.1,520,44,INK,weight=800)
ages=[("YOUNGER",520,GRN),("OLDER",260,PLUM)]
for i,(lbl,h,c) in enumerate(ages):
    x=W/2-200+i*400; st=16.0+i*0.8
    layer(f"bbar{i}",shape(rr(240,h,c,24,(0,-h/2))),st,24.1,{"opacity":fadeio(24.1-st),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.9,"value":[1,1]}]}},pos=(x,1300))
    ink(f"bbl{i}",lbl,st,24.1,1370,48,c,x=x)
ink("bax","contagious yawns",16.0,24.1,720,40,INK,weight=800)
T_("b1","The only clear factor: AGE",19.4,24.1,1560,62,WHT,anim=[{"preset":"word_lift"}],pop=False)
ink("b2","(and even age explained only a little)",20.8,24.1,1660,38,INK,weight=800)
# ---- C 24.2-34 empathy? ----
T_("c0","…EMPATHY?",24.3,34.1,420,120,PLUM)
heart=ell(160,160,RED,(-55,-30))+ell(160,160,RED,(55,-30))+path([(-130,0),(130,0),(0,150)],RED)
S_("cht",heart,24.6,34.1,(W/2,820),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}],"expression":"local p=(time%0.8)/0.8; return value*(1+0.08*math.exp(-p*8))"}})
T_("cq","?",25.4,34.1,800,130,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
for i,(lbl,c,st) in enumerate([("Some studies: YES",GRN,26.6),("Others: NO",RED,27.6)]):
    S_(f"cc{i}",rr(400,100,WHT,50,(0,0),0.95),st,34.1,(W/2-220+i*440,1110),{"scale":popin(34.1-st,0.3)})
    ink(f"cct{i}",lbl,st,34.1,1110,38,c,x=W/2-220+i*440,wrap=380)
S_("crev",rr(820,110,INK,55,(0,0),0.95),29.2,34.1,(W/2,1330),{"scale":popin(4.9,0.3)})
T_("crevt","Major review: \"INCONSISTENT\"",29.2,34.1,1330,50,SUN,900,pop=False)
T_("c1","The link is still debated",30.6,34.1,1580,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 why yawn: brain cooling ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
ink("d0s","Why do we yawn at ALL?",35.0,44.6,540,56,INK)
brain=ell(320,240,"#FF9CC2",(0,0))+ell(210,170,"#FF9CC2",(-95,-35))+ell(210,170,"#FF9CC2",(95,-35))+line([(0,-110),(10,-30),(-10,40),(0,110)],"#D9668C",8)
S_("dbr",brain,35.6,44.6,(W/2,900),{"scale":popin(9.0,0.3)})
for i in range(6):
    x=W/2-200+i*80
    layer(f"dcool{i}",shape(G([{"type":"polystar","starType":"star","points":6,"outerRadius":22,"innerRadius":8},{"type":"fill","color":BLU}])),37.0+i*0.15,44.6,{"opacity":{"expression":f"local u=((time*0.6)+{i/6:.2f})%1; return math.sin(u*3.14)"},"position":{"expression":f"local u=((time*0.6)+{i/6:.2f})%1; return Vec.v2({x}, 1200-u*400)"}},pos=(x,1200))
therm=rr(60,300,WHT,30,(0,0))+ell(110,110,WHT,(0,170))+rr(30,120,BLU,15,(0,80))+ell(76,76,BLU,(0,170))
S_("dth",therm,37.6,44.6,(W/2+330,1000),{"scale":popin(7.0,0.3)})
T_("d1","Theory: yawning MIGHT cool the brain",39.6,44.6,1500,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
ink("d2","(Andrew Gallup's brain-cooling idea)",40.8,44.6,1610,38,INK,weight=800)
# ---- E 44.7-53.5 group alertness ----
T_("e0","ALERT TOGETHER?",44.8,53.6,420,84,TEAL)
for i in range(5):
    x=W/2-400+i*200; st=45.4+i*0.35
    yawnface(f"eg{i}",st,53.6,(x,900),0.4,0.2+i*0.35,1.6,["#FFD866","#FFB3C7","#B3E5FF","#C9F2C2","#E3D1FF"][i])
ink("e1","Catching yawns MIGHT help a group stay alert",47.8,53.6,1180,50,INK)
T_("e2","So… are you yawning yet?",49.6,53.6,1560,72,ORG,anim=[{"preset":"shake","params":{"intensity":0.3}}])
# ---- OUT ----
T_("o1","Did you yawn watching this?",53.8,60,600,92,WHT)
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,ORG,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.35}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#F4B860"},"layers":L}
json.dump(scene,open("ep26/scene.json","w")); print(len(L))
