import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/df52257d-0207-464d-93db-d99900441044.m4a"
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
NAVY="#1A0F24"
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

SEA="#1E88B4"; SEAD="#0E4F78"; SAND="#F3D9A4"; SALT="#FFFFFF"; LAND="#5FAE5A"; ROCK="#8C7B6B"; SUN="#FFB547"; YEL="#FFD34D"; RED="#FF4D5E"; GRN="#4ADE80"; RAIN="#9FD8FF"; LAV="#D7C4F2"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2B1840"},{"offset":0.45,"color":"#7A3B5E"},{"offset":0.7,"color":"#C76B5A"},{"offset":1,"color":"#2A1A2E"}]}]}
layer("bg",bg,0,T)
random.seed(16)
for i in range(14):
    x=random.randint(10,1070); y=random.randint(260,900); ph=random.uniform(0,6)
    layer(f"st{i}",shape(ell(6,6,"#FFFFFF")),0,T,{"opacity":{"expression":f"return 0.25+0.25*math.sin(time*1.5+{ph:.2f})"}},pos=(x,y))
def sea(y=1620,h=600,op=0.95):
    return rr(1200,h,SEAD,0,(0,h/2),op)+rr(1200,60,SEA,30,(0,10),op)
def seal(id,s,e,y=1600):
    layer(id,shape(sea()),s,e,{"opacity":fadeio(snap(e)-snap(s),0.3),"position":{"keyframes":[{"time":0,"value":[W/2,y]}],"expression":"return value+Vec.v2(0,8*math.sin(time*1.4))"}},pos=(W/2,y))
def cloud(c="#E8EEF7",op=1): return ell(260,160,c,(0,0),op)+ell(200,140,c,(-150,30),op)+ell(220,150,c,(150,25),op)+rr(520,100,c,50,(0,60),op)
def crystal(s=40): return rr(s,s,SALT,6,(0,0))+rr(s*0.6,s*0.6,"#DDEBFF",4,(s*0.1,-s*0.1),0.8)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-0.45))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#B04A2E"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.25*math.min(1,h)"}})
layer("flash",{"kind":"color","color":"#FFFFFF"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
land=path([(-520,0),(-470,-120),(-320,-200),(-150,-160),(0,-240),(170,-180),(330,-220),(500,-110),(540,0),(540,200),(-540,200)],LAND)
layer("hland",shape(land),0,5.0,{"opacity":fadeio(5.0,0.01),"position":{"keyframes":[{"time":0,"value":[W/2,1520]}],"expression":SHK}},pos=(W/2,1520))
for i,(x,hgt) in enumerate([(-300,140),(40,180),(330,150)]):
    pass
layer("hsalt",shape(rr(1120,330,SALT,20,(0,0))+rr(1120,40,"#DDEBFF",10,(0,-145))),0.0,5.0,{"opacity":fadeio(5.0,0.01),
    "position":{"keyframes":[{"time":0,"value":[W/2,-300],"easing":"ease_in"},{"time":0.42,"value":[W/2,1200],"easing":{"kind":"cubic_bezier","control":[0.3,1.6,0.6,1]}},{"time":0.7,"value":[W/2,1170]}],"expression":"local k=math.max(0,0.4-math.abs(time-0.45))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"}},pos=(W/2,1170))
for i in range(14):
    a=math.radians(180+i*13); dx=math.cos(a)*random.uniform(250,520); dy=math.sin(a)*random.uniform(200,420)
    layer(f"hgr{i}",shape(crystal(random.choice([20,28,36]))),0.42,2.2,{"opacity":fadeio(1.8,0.02,0.5),"position":{"keyframes":[{"time":0,"value":[W/2+(i-7)*60,1040],"easing":"ease_out"},{"time":1.4,"value":[W/2+(i-7)*60+dx*0.6,1040+dy]}]},"rotation":{"expression":f"return time*{200+i*20}"}},pos=(W/2,1040))
for i in range(6):
    x=W/2-450+i*180
    layer(f"hfl{i}",shape(G([{"type":"polystar","starType":"polygon","points":3,"outerRadius":40},{"type":"fill","color":LAND}])),0,0.42,{"opacity":fadeio(0.42,0.01,0.05)},pos=(x,1300))
cnt="local t=math.min(1,math.max(0,time-0.4)/1.2); t=1-(1-t)^3; return tostring(math.floor(500*t+0.5))..'+'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":230,"weight":900},"color":SALT,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.05,5.0,
    {"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.6,"value":[1,1],"easing":"ease_out"},{"time":1.75,"value":[1.2,1.2]},{"time":2.0,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,390))
T_("hlbl","FEET OF SALT ON ALL LAND",0.5,5.0,600,58,YEL,pop=False)
T_("hest","*by some estimates",0.8,5.0,670,36,LAV,800,pop=False)
q=txt("Where did it come from?!",88,"#FFFFFF",900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.4,5.0,{"opacity":fadeio(2.6,0.05),"scale":popin(2.6,0.3)},pos=(W/2,1780))
# ---- A 5-14 rain on rock ----
T_("a0","IT STARTS WITH RAIN",5.1,14.1,420,84,RAIN)
S_("acl",cloud("#C9D3E3"),5.2,14.1,(W/2,700),{"scale":popin(8.9,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,700]}],"expression":"return value+Vec.v2(20*math.sin(time*0.8),0)"}})
random.seed(3)
for i in range(16):
    x=W/2-260+random.randint(0,520); off=random.uniform(0,1)
    layer(f"ard{i}",shape(rr(8,46,RAIN,4,(0,0))),5.6,14.1,{"opacity":fadeio(8.5,0.3),"position":{"expression":f"return Vec.v2({x}, 790+((time+{off:.2f})*700)%520)"}},pos=(x,800))
rocks=[(-260,1360,150),(0,1340,190),(250,1370,140)]
for i,(dx,y,r) in enumerate(rocks):
    S_(f"ark{i}",G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":r/2,"rotation":15*i},{"type":"fill","color":ROCK}]),5.4,14.1,(W/2+dx,y),{"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":4.5,"value":[1,1],"easing":"ease_in"},{"time":8.0,"value":[0.75,0.75]}]}})
for i in range(10):
    dx=random.randint(-320,320)
    layer(f"abit{i}",shape(G([{"type":"polystar","starType":"polygon","points":5,"outerRadius":12},{"type":"fill","color":ROCK}])),10.4+i*0.15,14.1,{"opacity":fadeio(3.7-i*0.15,0.1),
        "position":{"keyframes":[{"time":0,"value":[W/2+dx,1360],"easing":"ease_out"},{"time":1.2,"value":[W/2+dx+random.randint(-60,60),1480]}]}},pos=(W/2+dx,1360))
S_("ach",rr(560,90,"#2B1840",45,(0,0),0.95),7.0,14.1,(W/2,540),{"scale":popin(7.1,0.3)})
T_("acht","slightly ACIDIC rain",7.0,14.1,540,46,RAIN,900)
T_("a1","Rocks slowly break down",10.2,14.1,1580,62,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
T_("a2","…over MILLIONS of years",11.4,14.1,1680,50,YEL,800,pop=False)
# ---- B 14.2-24 rivers ----
T_("b0","RIVERS CARRY IT",14.3,24.1,420,96,SEA)
S_("bmt",path([(-300,140),(-120,-200),(40,40),(160,-80),(320,140)],ROCK)+path([(-160,-140),(-120,-200),(-80,-140)],"#FFFFFF"),14.4,24.1,(W/2-160,760),{"scale":popin(9.7,0.3)})
riv=[(-260,640),(-120,820),(60,900),(-40,1060),(140,1180),(60,1330),(220,1450)]
layer("briv",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[x,y-960]} for x,y in riv]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":1.4,"value":1}]}},{"type":"stroke","color":SEA,"width":44}]},14.6,24.1,{"opacity":fadeio(9.5)},pos=(W/2,960))
seal("bsea",14.6,24.1,1560)
for i in range(8):
    c=YEL if i%2 else "#FF8FB1"
    off=i/8
    layer(f"bmin{i}",shape(ell(28,28,c,(0,0))),16.0,24.1,{"opacity":fadeio(8.1,0.3),"position":{"expression":
        f"local u=((time*0.35)+{off:.3f})%1; local px={{{','.join(str(W/2+x) for x,y in riv)}}}; local py={{{','.join(str(y) for x,y in riv)}}}; local f=u*{len(riv)-1}; local i=math.floor(f); local r=f-i; i=i+1; local j=math.min(i+1,{len(riv)}); return Vec.v2(px[i]+(px[j]-px[i])*r, py[i]+(py[j]-py[i])*r)"}},pos=(W/2,960))
for i,(lbl,c,x,st) in enumerate([("Na⁺",YEL,W/2+300,17.6),("Cl⁻","#FF8FB1",W/2+300,18.4)]):
    S_(f"bion{i}",ell(150,150,"#2B1840",(0,0),0.95)+ring(150,150,c,8,(0,0)),st,24.1,(x,620+i*190),{"scale":popin(24.1-st,0.3)})
    T_(f"biont{i}",lbl,st,24.1,620+i*190,60,c,x=x)
S_("bnacl",rr(500,96,SALT,48,(0,0),0.95),20.6,24.1,(W/2-250,1250),{"scale":popin(3.5,0.3)})
layer("bnaclt",{"kind":"text","text":"NaCl = TABLE SALT","font":{"family":"inter-variable","size":46,"weight":900},"color":NAVY,"alignment":"center","verticalAlign":"center"},20.6,24.1,{"opacity":fadeio(3.5),"scale":popin(3.5,0.3)},pos=(W/2-250,1250))
# ---- C 24.2-34 evaporation ----
T_("c0","WATER LEAVES…",24.3,34.1,420,96,RAIN)
S_("csun",G([{"type":"polystar","starType":"star","points":12,"outerRadius":130,"innerRadius":95},{"type":"fill","color":SUN}])+ell(170,170,YEL,(0,0)),24.4,34.1,(W/2+330,640),{"scale":popin(9.7,0.3),"rotation":{"expression":"return time*15"}})
S_("ccl",cloud(),25.6,34.1,(W/2-200,640),{"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":"ease_out"},{"time":4.0,"value":[1,1]}]}})
seal("csea",24.4,34.1,1380)
for i in range(10):
    x=W/2-420+i*95; off=i*0.13
    layer(f"cvap{i}",shape(path([(0,-24),(16,6),(0,24),(-16,6)],RAIN,0.85)),24.8,34.1,{"opacity":{"expression":f"local u=((time*0.6)+{off})%1; return (1-u)*math.min(1,time/0.5)"},
        "position":{"expression":f"local u=((time*0.6)+{off})%1; return Vec.v2({x}, 1330-u*560)"}},pos=(x,1330))
for i in range(18):
    x=W/2-450+(i%9)*112; y=1560+(i//9)*70; st=27.0+i*0.15
    S_(f"cxt{i}",crystal(34),st,34.1,(x,y),{"scale":popin(34.1-st,0.3)})
T_("c1","…SALT STAYS",28.0,34.1,1230,110,SALT,anim=[{"preset":"shake","params":{"intensity":0.2}}])
# ---- D 34.2-44.5 rivers fresh ----
T_("d0","But wait…",34.3,44.6,420,110,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d0s","Rivers carry salt too. Why aren't THEY salty?",35.0,44.6,560,50,YEL,800,pop=False,wrap=900)
for i,(lbl,lvl,c,x) in enumerate([("RIVER",0.08,SEA,W/2-220),("OCEAN",0.85,SEAD,W/2+220)]):
    S_(f"dbox{i}",G([{"type":"rect","size":[260,600],"roundness":30},{"type":"stroke","color":"#FFFFFF","width":10}]),35.6+i*0.4,44.6,(x,1080),{"scale":popin(9.0-i*0.4,0.3)})
    layer(f"dfil{i}",shape(rr(220,560,c,22,(0,-280))),36.4+i*0.4,44.6,{"opacity":fadeio(8.2-i*0.4),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":1.2,"value":[1,1]}]}},pos=(x,1360))
    for k in range(int(lvl*10)):
        S_(f"dsx{i}{k}",crystal(26),37.6+k*0.1,44.6,(x-60+(k%3)*60,1320-(k//3)*90),{"scale":popin(7.0-k*0.1,0.3)})
    T_(f"dl{i}",lbl,35.6+i*0.4,44.6,1440,48,"#FFFFFF",900,x=x)
for i in range(10):
    x=W/2-320+random.randint(0,200); off=random.uniform(0,1)
    layer(f"drd{i}",shape(rr(8,40,RAIN,4,(0,0))),38.0,44.6,{"opacity":fadeio(6.6,0.3),"position":{"expression":f"return Vec.v2({x}, 640+((time+{off:.2f})*700)%120)"}},pos=(x,650))
T_("d1","Rain keeps diluting rivers…",40.0,44.6,1580,58,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
T_("d2","…and they hand the salt to the ocean",41.6,44.6,1680,48,YEL,800,pop=False)
# ---- E 44.7-53.5 volcanoes + balance ----
T_("e0","DEEP-SEA VOLCANOES",44.8,53.6,420,84,"#FF8A5B")
seal("esea",44.8,53.6,560)
S_("evol",path([(-260,200),(-60,-160),(60,-160),(260,200)],"#4A3A44")+rr(120,40,"#FF5A36",20,(0,-160)),45.0,53.6,(W/2-220,1080),{"scale":popin(8.6,0.3)})
for i in range(6):
    off=i/6
    layer(f"epl{i}",shape(ell(60,60,"#A9B4C2",(0,0),0.6)),45.4,53.6,{"opacity":{"expression":f"local u=((time*0.5)+{off:.2f})%1; return (1-u)*0.8*math.min(1,time/0.5)"},
        "position":{"expression":f"local u=((time*0.5)+{off:.2f})%1; return Vec.v2({W/2-220}+30*math.sin(u*6), 900-u*260)"},"scale":{"expression":"return Vec.v2(1,1)"}},pos=(W/2-220,900))
T_("e1","add minerals too",45.8,53.6,1340,52,"#FFFFFF",800,x=W/2-220,pop=False,wrap=440)
bal=rr(20,260,"#E8E0D0",10,(0,40))+rr(420,20,"#E8E0D0",10,(0,-90))+line([(-200,-80),(-240,40)],"#E8E0D0",6)+line([(-200,-80),(-160,40)],"#E8E0D0",6)+rr(140,20,GRN,10,(-200,50))+line([(200,-80),(160,40)],"#E8E0D0",6)+line([(200,-80),(240,40)],"#E8E0D0",6)+rr(140,20,GRN,10,(200,50))+rr(180,30,"#E8E0D0",10,(0,180))
S_("ebal",bal,48.6,53.6,(W/2+250,1040),{"scale":popin(5.0,0.3),"rotation":{"expression":"return 6*math.sin(time*3)*math.exp(-time*0.6)"}})
T_("ebl","IN = OUT",48.8,53.6,1300,52,GRN,900,x=W/2+250)
T_("e2","Today: roughly BALANCED",50.0,53.6,1580,64,GRN,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Did you know RAIN made the ocean salty?",53.8,60,600,78,"#FFFFFF")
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
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#2A1A2E"},"layers":L}
json.dump(scene,open("ep16/scene.json","w")); print(len(L))
