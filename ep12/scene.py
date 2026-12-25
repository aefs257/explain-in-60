import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/fc908762-34b8-49c6-8eb7-4a6b38be8af3.m4a"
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
NAVY="#02060F"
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

GOLD="#FFC94A"; ORG="#FF8A3D"; LAS="#5CFFB0"; SIL="#E8EEF7"; RED="#FF4D5E"; GRN="#4ADE80"; SKY="#7FB8FF"; YEL="#FFD34D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-300],"endPoint":[0,1400],
    "colorStops":[{"offset":0,"color":"#0E1E3D"},{"offset":1,"color":"#01030A"}]}]}
layer("bg",bg,0,T)
random.seed(12)
for i in range(40):
    x=random.randint(10,1070); y=random.randint(260,1900); sz=random.choice([3,4,6]); ph=random.uniform(0,6)
    layer(f"star{i}",shape(ell(sz,sz,"#FFFFFF",(0,0))),0,T,{"opacity":{"expression":f"return 0.35+0.35*math.sin(time*1.7+{ph:.2f})"},"position":{"expression":f"return Vec.v2({x}, ({y}+time*18)%1920)"}},pos=(x,y))
SHK="local k=math.max(0,0.5-time)*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def sail(sc=1.0,c=SIL):
    r=260*sc
    return (path([(0,-r),(r,0),(0,r),(-r,0)],c,0.95)+line([(0,-r),(0,r)],"#9AA8BD",4*sc+2)+line([(-r,0),(r,0)],"#9AA8BD",4*sc+2)
            +line([(-r*0.5,-r*0.5),(r*0.5,r*0.5)],"#C8D2E0",3)+rr(56*sc,56*sc,GOLD,8*sc,(0,0)))
def photon(c=GOLD,s=26): return ell(s,s,c,(0,0))+ell(s*2,s*2,c,(0,0),0.25)
def beamL(id,s,e,x,y0,y1,c=LAS,w=26,fi=0.1):
    d=snap(e)-snap(s); h=y0-y1
    layer(id,shape(rr(w,h,c,w/2,(0,0),0.85)+rr(w*3,h,c,w,(0,0),0.2)),s,e,{"opacity":{"expression":f"return math.min(1,time/{fi})*math.min(1,({d}-time)/0.3)*(0.75+0.25*math.sin(time*40))"},
        "scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.3,"value":[1,1]}]}},pos=(x,(y0+y1)/2))
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#8A3B05"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.10+0.28*math.min(1,h)"}})
layer("flash",{"kind":"color","color":"#FFFFFF"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":RED},2.4,2.9,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i,x in enumerate([W/2-150,W/2,W/2+150]):
    beamL(f"hbm{i}",0.05,5.0,x,1920,1050,LAS if i!=1 else GOLD,22,0.05)
layer("hsail",shape(sail(1.0)),0,5.0,{"opacity":fadeio(5.0,0.01),
    "scale":{"keyframes":[{"time":0,"value":[1.7,1.7],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":2.4,"value":[1,1],"easing":"ease_out"},{"time":2.55,"value":[0.85,0.85],"easing":"ease_in_out"},{"time":3.0,"value":[0.92,0.92]}]},
    "position":{"keyframes":[{"time":0,"value":[W/2,1000],"easing":"ease_in_out"},{"time":2.4,"value":[W/2,820],"easing":"ease_out"},{"time":2.7,"value":[W/2,960]}],
      "expression":"local k=math.max(0,0.5-time)*40+math.max(0,0.5-math.abs(time-2.6))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"}},pos=(W/2,1000))
for i in range(5):
    layer(f"hrev{i}",shape(G([{"type":"polystar","starType":"polygon","points":3,"outerRadius":34,"rotation":180},{"type":"fill","color":RED}])),2.4+i*0.15,5.0,
      {"opacity":fadeio(2.6-i*0.15,0.05),"position":{"keyframes":[{"time":0,"value":[W/2-240+i*120,560],"easing":"ease_in"},{"time":0.6,"value":[W/2-240+i*120,700]}],"expression":"return Vec.v2(value.x,560+((time*260)%200))"}},pos=(W/2-240+i*120,560))
cnt="local t=math.min(1,time/1.6); t=1-(1-t)^3; return tostring(math.floor(75*t+0.5))..'%'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":200,"weight":900},"color":GOLD,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.6,"value":[1,1],"easing":"ease_out"},{"time":1.75,"value":[1.2,1.2]},{"time":2.0,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-180,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.6,"value":-6}]}},pos=(W/2,400))
T_("hlbl","OF LIGHT SPEED",0.5,5.0,530,56,SIL,pop=False)
q=txt("…and LIGHT starts to BRAKE?",84,RED,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.4,5.0,{"opacity":fadeio(2.6,0.05),"scale":popin(2.6,0.3)},pos=(W/2,1440))
# ---- A 5-14 photon momentum ----
T_("a0","LIGHT HAS NO MASS…",5.1,14.1,420,82,"#FFFFFF")
sun=ell(520,520,GOLD,(0,0),0.18)+ell(380,380,ORG,(0,0),0.5)+ell(300,300,GOLD,(0,0))
S_("asun",sun,5.2,14.1,(160,760),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}],"expression":"return value*(1+0.03*math.sin(time*3))"}})
S_("amir",rr(40,420,SKY,10,(0,0))+rr(16,420,"#FFFFFF",8,(-8,0),0.6),5.6,14.1,(860,1060),{"scale":popin(8.5,0.3),"rotation":{"keyframes":[{"time":0,"value":-20}]}})
T_("amirl","MIRROR",5.9,14.1,1330,44,SKY,800,x=860,pop=False)
for i in range(6):
    st=7.4+i*0.55
    layer(f"aph{i}",shape(photon()),st,st+1.6,{"opacity":fadeio(1.6,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[300,840],"easing":"linear"},{"time":0.8,"value":[830,1060],"easing":"linear"},{"time":1.6,"value":[620,1500]}]}},pos=(300,840))
layer("amirpush",shape(path([(-40,-30),(30,-30),(30,-60),(90,0),(30,60),(30,30),(-40,30)],GRN)),8.4,14.1,{"opacity":fadeio(5.7,0.2),"position":{"keyframes":[{"time":0,"value":[920,880]}],"expression":"return value+Vec.v2(12*math.abs(math.sin(time*5)),0)"}},pos=(920,880))
T_("a1","…but it has MOMENTUM",8.0,14.1,560,76,GOLD)
T_("a2","Every bounce = a tiny PUSH",10.4,14.1,1600,60,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 IKAROS ----
T_("b0","IKAROS • 2010",14.3,24.1,420,96,GOLD)
T_("b0s","JAPAN (JAXA)",14.7,24.1,530,48,SIL,800,pop=False)
venus=ell(200,200,"#E8B86A",(0,0))+ell(200,200,"#FFFFFF",(-30,-30),0.15)
S_("bven",venus,17.5,24.1,(860,720),{"scale":popin(6.6,0.3)})
T_("bvenl","VENUS",17.8,24.1,860,42,"#E8B86A",800,x=860,pop=False)
layer("bsail",shape(sail(0.8)),14.6,24.1,{"opacity":fadeio(9.5,0.3),"scale":popin(9.5,0.3),"rotation":{"expression":"return time*12"},
    "position":{"keyframes":[{"time":0,"value":[300,1250],"easing":"ease_in_out"},{"time":9.0,"value":[560,1000]}]}},pos=(300,1250))
for i,(lbl,y,s) in enumerate([("Thinner than a HAIR",1430,16.6),("SUNLIGHT only",1540,18.0),("Flew past Venus ✓",1650,20.5)]):
    S_(f"bch{i}",rr(620,90,"#0E1E3D",45,(0,0),0.95),s,24.1,(W/2,y),{"scale":popin(24.1-s,0.3)})
    T_(f"bcht{i}",lbl,s,24.1,y,48,[SIL,GOLD,GRN][i],900)
# ---- C 24.2-34 Starshot ----
T_("c0","BREAKTHROUGH STARSHOT",24.3,34.1,420,62,LAS)
for i,x in enumerate([W/2-260,W/2-130,W/2,W/2+130,W/2+260]):
    S_(f"clas{i}",rr(80,120,"#5B6B85",14,(0,0))+rr(40,30,LAS,6,(0,-60)),24.5+i*0.1,34.1,(x,1780),{"scale":popin(9.6,0.3)})
for i,x in enumerate([W/2-260,W/2-130,W/2,W/2+130,W/2+260]):
    beamL(f"cbm{i}",25.4,34.1,x,1720,1000,LAS,10,0.2)
layer("cchip",shape(sail(0.42)),25.0,34.1,{"opacity":fadeio(9.1,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1100],"easing":"ease_in"},{"time":9.1,"value":[W/2,860]}],"expression":"return value+Vec.v2(4*math.sin(time*30),0)"}},pos=(W/2,1100))
c2="local t=math.min(1,math.max(0,time)/2.0); t=1-(1-t)^3; return tostring(math.floor(20*t+0.5))..'%'"
layer("ccnt",{"kind":"text","text":{"expression":c2},"font":{"family":"inter-variable","size":170,"weight":900},"color":GOLD,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},26.0,34.1,
    {"opacity":fadeio(8.1,0.1),"scale":popin(8.1,0.4)},pos=(W/2,640))
T_("cl","OF LIGHT SPEED",26.3,34.1,760,50,SIL,800,pop=False)
S_("cac",G([{"type":"polystar","starType":"star","points":4,"outerRadius":60,"innerRadius":16},{"type":"fill","color":"#FFFFFF"}]),29.0,34.1,(880,300+0),{"scale":popin(5.1,0.2),"rotation":{"expression":"return time*30"}})
T_("cacl","Alpha Centauri ≈ 20 years",29.5,34.1,1460,64,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 brake ----
T_("d0","But wait…",34.3,44.6,420,110,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d0s","2026 STUDY",35.0,44.6,540,52,RED,900,pop=False)
gauge={"kind":"shape","items":[{"type":"ellipse","size":[560,560]},{"type":"stroke","color":"#FFFFFF","width":34,"opacity":0.15}]}
layer("dg",gauge,34.4,44.6,{"opacity":fadeio(10.2)},pos=(W/2,960))
gp={"kind":"shape","items":[{"type":"ellipse","size":[560,560]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0.5,"value":0,"easing":"ease_in_out"},{"time":3.0,"value":0.75}]}},{"type":"stroke","color":ORG,"width":34}]}
layer("dgp",gp,34.4,44.6,{"opacity":fadeio(10.2),"rotation":{"keyframes":[{"time":0,"value":-90}]}},pos=(W/2,960))
d3="local t=math.min(1,math.max(0,time-0.5)/2.5); t=t*t*(3-2*t); return tostring(math.floor(75*t+0.5))..'%'"
layer("dcnt",{"kind":"text","text":{"expression":d3},"font":{"family":"inter-variable","size":150,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},34.4,44.6,{"opacity":fadeio(10.2)},pos=(W/2,930))
T_("dcl","of light speed",34.6,44.6,1050,44,SIL,800,pop=False)
layer("dsail",shape(sail(0.35)),37.5,44.6,{"opacity":fadeio(7.1,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1420]}],"expression":"return value+Vec.v2(0,6*math.sin(time*6))"}},pos=(W/2,1420))
for i in range(3):
    x=W/2-120+i*120
    layer(f"dup{i}",shape(G([{"type":"polystar","starType":"polygon","points":3,"outerRadius":30},{"type":"fill","color":GRN}])),38.0,44.6,{"opacity":fadeio(6.6,0.2),"position":{"keyframes":[{"time":0,"value":[x,1560]}],"expression":f"return Vec.v2({x},1640-((time*160)%100))"}},pos=(x,1640))
    layer(f"ddn{i}",shape(G([{"type":"polystar","starType":"polygon","points":3,"outerRadius":30,"rotation":180},{"type":"fill","color":RED}])),39.3+i*0.3,44.6,{"opacity":fadeio(5.3-i*0.3,0.2),"position":{"keyframes":[{"time":0,"value":[x,1160]}],"expression":f"return Vec.v2({x},1275+((time*120)%45))"}},pos=(x,1275))
T_("dbr","Scattered light → BRAKE",40.0,44.6,1760,62,RED,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 efficiency ----
T_("e0","STILL PUSHING…",44.8,53.6,420,96,GRN)
T_("e0s","…just far LESS efficiently",45.6,53.6,540,58,"#FFFFFF",800,pop=False)
for i,(lbl,h) in enumerate([("10%",620),("40%",470),("75%",260),("90%",120)]):
    x=W/2-330+i*220
    c=[GRN,YEL,ORG,RED][i]
    layer(f"eb{i}",shape(rr(150,h,c,18,(0,-h/2))),46.0+i*0.5,53.6,{"opacity":fadeio(7.6-i*0.5,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.6,"value":[1,1]}]}},pos=(x,1360))
    T_(f"ebl{i}",lbl,46.0+i*0.5,53.6,1420,48,"#FFFFFF",x=x,pop=False)
T_("eax","speed →   push per photon ↓",48.2,53.6,1520,44,SIL,800,pop=False)
T_("e1","The faster you go, the harder it gets",49.5,53.6,1660,58,GOLD,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Ride a light sail to another star?",53.8,60,600,88,"#FFFFFF")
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
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#01030A"},"layers":L}
json.dump(scene,open("ep12/scene.json","w")); print(len(L))
