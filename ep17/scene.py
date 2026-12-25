import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/8b50a6ef-1fc5-4f53-bc01-c8bd7d6cccb3.m4a"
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
NAVY="#101A0E"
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

PUR="#A8457F"; PURL="#D58AB5"; INN="#F4E4EE"; GAS="#C8F26B"; TEAR="#6CC6FF"; YEL="#FFD34D"; RED="#FF4D5E"; GRN="#4ADE80"; CREAM="#F6EBD3"; STEEL="#D9E1EA"; WOOD="#8A5A36"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#35512F"},{"offset":1,"color":"#0B1309"}]}]}
layer("bg",bg,0,T)
random.seed(17)
for i in range(14):
    x=random.randint(20,1060); y=random.randint(300,1850); off=random.uniform(0,20)
    layer(f"bub{i}",shape(ell(14,14,GAS,(0,0),0.35)),0,T,{"position":{"expression":f"return Vec.v2({x}+16*math.sin(time*0.7+{i}), 1900-((time+{off:.2f})*40)%1650)"}},pos=(x,y))
def onion(sc=1.0):
    r=sc
    return (ell(420*r,440*r,PUR,(0,0))+path([(-50*r,-200*r),(0,-330*r),(50*r,-200*r)],PUR)+ell(120*r,200*r,PURL,(-110*r,-40*r),0.45)
            +line([(-150*r,-100*r),(-170*r,60*r),(-120*r,180*r)],"#8A3367",8*r)+line([(150*r,-100*r),(170*r,60*r),(120*r,180*r)],"#8A3367",8*r)
            +line([(-30*r,215*r),(-50*r,270*r)],CREAM,6*r)+line([(0,220*r),(0,280*r)],CREAM,6*r)+line([(30*r,215*r),(50*r,270*r)],CREAM,6*r))
def half(side,sc=1.0):
    items=[]
    for k,(rx,ry,c) in enumerate([(210,220,PUR),(185,195,INN),(150,160,PURL),(125,135,INN),(92,100,PURL),(66,72,INN),(36,40,PURL)]):
        pts=[(0,-ry*sc)]+[(side*rx*sc*math.sin(math.radians(a)),-ry*sc*math.cos(math.radians(a))) for a in range(10,180,10)]+[(0,ry*sc)]
        items+=path(pts,c)
    return items
def eye(sc=1.0):
    return ell(320*sc,190*sc,"#FFFFFF",(0,0))+ell(140*sc,140*sc,"#5C8A3E",(0,0))+ell(64*sc,64*sc,"#111111",(0,0))+ell(30*sc,30*sc,"#FFFFFF",(-22*sc,-22*sc))+ring(320*sc,190*sc,NAVY,12*sc,(0,0))+line([(-110*sc,-20*sc),(-80*sc,-10*sc)],RED,4)+line([(110*sc,20*sc),(80*sc,10*sc)],RED,4)
def tear(): return path([(0,-30),(20,6),(0,30),(-20,6)],TEAR)+ell(40,40,TEAR,(0,12))
def gas(): return ell(120,90,GAS,(0,0),0.45)+ell(80,70,GAS,(-50,20),0.45)+ell(90,70,GAS,(50,15),0.45)
def knife(): return rr(60,560,STEEL,26,(0,120))+rr(20,560,"#FFFFFF",10,(-14,120),0.5)+rr(76,220,WOOD,20,(0,-240))
SHK="local k=math.max(0,0.5-time)*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#6E2A55"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.28*math.min(1,h)"}})
layer("flash",{"kind":"color","color":"#FFFFFF"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
OP=(W/2,1250)
layer("honion",shape(onion()),0,0.33,{"opacity":fadeio(0.33,0.01,0.02),"scale":{"keyframes":[{"time":0,"value":[1.5,1.5],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(OP)}],"expression":SHK}},pos=OP)
layer("hknife",shape(knife()),0.0,0.6,{"opacity":fadeio(0.6,0.01,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,200],"easing":"ease_in"},{"time":0.3,"value":[W/2,1000]},{"time":0.6,"value":[W/2,1050]}]}},pos=(W/2,200))
for side in (-1,1):
    layer(f"hhalf{side}",shape(half(side)),0.3,5.0,{"opacity":fadeio(4.7,0.01),
        "position":{"keyframes":[{"time":0,"value":list(OP),"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.5,"value":[OP[0]+side*150,OP[1]+20]}],"expression":"local k=math.max(0,0.4-time)*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"},
        "rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.5,"value":side*12}]}},pos=OP)
for i in range(5):
    x=W/2-160+i*80; st=0.6+i*0.25
    layer(f"hgas{i}",shape(gas()),st,5.0,{"opacity":{"expression":"return math.min(1,time/0.3)*0.9"},"position":{"keyframes":[{"time":0,"value":[x,1150],"easing":"ease_out"},{"time":2.5,"value":[x+random.randint(-60,60),780]}]},"scale":{"keyframes":[{"time":0,"value":[0.4,0.4]},{"time":2.5,"value":[1.4,1.4]}]}},pos=(x,1150))
ck={"kind":"text","text":"CHOP!","font":{"family":"inter-variable","size":220,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.4}}]}
layer("hck",ck,0.05,2.3,{"opacity":fadeio(2.25,0.02,0.2),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-200,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.5,"value":-8}]}},pos=(W/2,450))
layer("heye",shape(eye(1.3)),2.2,5.0,{"opacity":fadeio(2.8,0.05),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.35,"value":[1,1]}],"expression":"local k=math.max(0,0.3-time)*0.4; return value*(1+k*math.sin(time*80))"}},pos=(W/2,470))
for i,(dx,t0) in enumerate([(-120,2.5),(130,3.1),(-90,3.7),(110,4.2)]):
    layer(f"htear{i}",shape(tear()),t0,5.0,{"opacity":fadeio(5.0-t0,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+dx,560],"easing":"ease_in"},{"time":0.8,"value":[W/2+dx,900]}]}},pos=(W/2+dx,560))
q=txt("Why are you CRYING?!",92,TEAR,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.4,5.0,{"opacity":fadeio(2.6,0.05),"scale":popin(2.6,0.3)},pos=(W/2,1720))
# ---- A 5-14 cells ----
T_("a0","INSIDE ONION CELLS",5.1,14.1,420,84,PURL)
cells=[]
for r_ in range(3):
    for c_ in range(3):
        cells.append((W/2-260+c_*260+(r_%2)*0, 760+r_*250))
for i,(x,y) in enumerate(cells):
    st=5.4+i*0.12
    S_(f"acell{i}",G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":130,"rotation":30},{"type":"fill","color":"#E7C8DA","opacity":0.9}])+G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":130,"rotation":30},{"type":"stroke","color":PUR,"width":8}]),st,14.1,(x,y),{"scale":popin(14.1-st,0.3)})
    layer(f"asul{i}",shape(ell(40,40,YEL,(0,0))),st+0.8,14.1,{"opacity":fadeio(14.1-st-0.8),"position":{"keyframes":[{"time":0,"value":[x-40,y]},{"time":3.4,"value":[x-40,y],"easing":"ease_in_out"},{"time":4.4,"value":[x-5,y]}],"expression":"return value+Vec.v2(4*math.sin(time*5),0)"}},pos=(x-40,y))
    layer(f"aenz{i}",shape(G([{"type":"polystar","starType":"star","points":5,"outerRadius":26,"innerRadius":12},{"type":"fill","color":GRN}])),st+0.8,14.1,{"opacity":fadeio(14.1-st-0.8),"position":{"keyframes":[{"time":0,"value":[x+45,y]},{"time":3.4,"value":[x+45,y],"easing":"ease_in_out"},{"time":4.4,"value":[x+10,y]}]},"rotation":{"expression":"return time*60"}},pos=(x+45,y))
slash={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-480,-380]},{"point":[480,380]}]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.25,"value":1}]}},{"type":"stroke","color":"#FFFFFF","width":16}]}
layer("aslash",slash,9.0,10.0,{"opacity":fadeio(1.0,0.01,0.3)},pos=(W/2,1010))
S_("ak1",rr(300,80,"#1A2A17",40,(0,0),0.95),6.6,14.1,(W/2-200,1400),{"scale":popin(7.5,0.3)})
T_("ak1t","● SULFUR",6.6,14.1,1400,40,YEL,900,x=W/2-200)
S_("ak2",rr(300,80,"#1A2A17",40,(0,0),0.95),7.0,14.1,(W/2+200,1400),{"scale":popin(7.1,0.3)})
T_("ak2t","★ ENZYMES",7.0,14.1,1400,40,GRN,900,x=W/2+200)
T_("a1","CUT → they MIX",9.4,14.1,1570,84,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.2}}])
# ---- B 14.2-24 reaction chain ----
T_("b0","THE CHAIN REACTION",14.3,24.1,420,84,GAS)
steps=[("Sulfur compound",YEL,15.0,620),("Sulfenic acid",PURL,17.0,960),("TEAR GAS",GAS,20.2,1300)]
for i,(lbl,c,st,y) in enumerate(steps):
    S_(f"bs{i}",rr(720,130,"#1A2A17",65,(0,0),0.95)+G([{"type":"rect","size":[720,130],"roundness":65},{"type":"stroke","color":c,"width":8}]),st,24.1,(W/2,y),{"scale":popin(24.1-st,0.3)})
    T_(f"bst{i}",lbl,st,24.1,y,58,c,900)
for i,(lbl,st,y) in enumerate([("+ alliinase",16.2,790),("+ LF synthase",19.0,1130)]):
    layer(f"barr{i}",shape(path([(-20,-50),(20,-50),(20,10),(46,10),(0,60),(-46,10),(-20,10)],"#FFFFFF")),st,24.1,{"opacity":fadeio(24.1-st,0.2),"scale":popin(24.1-st,0.3)},pos=(W/2-220,y))
    T_(f"bat{i}",lbl,st,24.1,y,48,GRN,900,x=W/2+90,pop=False)
T_("b1","\"lachrymatory factor\" = makes you cry",21.4,24.1,1560,46,"#FFFFFF",800,pop=False)
# ---- C 24.2-34 gas to eyes ----
T_("c0","IT FLOATS UP…",24.3,34.1,420,96,GAS)
layer("ceye",shape(eye(1.5)),24.5,34.1,{"opacity":fadeio(9.6,0.3),"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":POP},{"time":0.5,"value":[1,1]}],"expression":"local b=math.max(0,1-math.abs((time%3.0)-0.1)*8); return Vec.v2(value.x, value.y*(1-0.85*b))"}},pos=(W/2,700))
for side in (-1,1):
    S_(f"chalf{side}",half(side,0.55),24.6,34.1,(W/2+side*90,1520))
for i in range(5):
    x=W/2-160+i*80; off=i*0.2
    layer(f"cgas{i}",shape(gas()),24.8,34.1,{"opacity":{"expression":f"local u=((time*0.35)+{off})%1; return math.sin(u*3.14)*0.9"},"position":{"expression":f"local u=((time*0.35)+{off})%1; return Vec.v2({x}+30*math.sin(u*6), 1400-u*560)"}},pos=(x,1400))
for i,(dx,t0) in enumerate([(-150,27.8),(150,28.4),(-120,29.0),(140,29.7),(-160,30.4)]):
    layer(f"ctear{i}",shape(tear()),t0,t0+1.2,{"opacity":fadeio(1.2,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+dx,820],"easing":"ease_in"},{"time":1.2,"value":[W/2+dx,1150]}]}},pos=(W/2+dx,820))
T_("c1","Nerves sense it → TEAR GLANDS flush it out",28.0,34.1,1730,48,TEAR,900,wrap=900,pop=False)
# ---- D 34.2-44.5 discovery ----
T_("d0","But wait…",34.3,44.6,420,110,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d1","That 2nd enzyme was found in…",35.2,44.6,580,56,CREAM,800,pop=False)
cnt="local t=math.min(1,math.max(0,time)/1.5); t=1-(1-t)^3; return tostring(math.floor(1900+102*t+0.5))"
layer("dcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":220,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},36.2,44.6,
    {"opacity":fadeio(8.4,0.1),"scale":{"keyframes":[{"time":1.5,"value":[1,1],"easing":"ease_out"},{"time":1.65,"value":[1.2,1.2],"easing":"ease_in_out"},{"time":1.9,"value":[1,1]}]}},pos=(W/2,860))
T_("d2","by a team in JAPAN",37.6,44.6,1040,64,"#FFFFFF")
S_("dtro",rr(160,140,YEL,30,(0,-40))+rr(40,80,YEL,10,(0,60))+rr(140,30,YEL,10,(0,110))+ring(90,90,YEL,14,(-90,-50))+ring(90,90,YEL,14,(90,-50)),39.8,44.6,(W/2,1300),{"scale":popin(4.8,0.3)})
S_("dig",rr(760,110,"#1A2A17",55,(0,0),0.95),40.0,44.6,(W/2,1560),{"scale":popin(4.6,0.3)})
T_("digt","IG NOBEL PRIZE • 2013",40.0,44.6,1560,54,YEL,900)
# ---- E 44.7-53.5 tips ----
T_("e0","PRO TIP",44.8,53.6,420,110,GRN)
S_("efr",rr(420,620,"#E8F1F8",40,(0,0))+rr(420,12,"#B8C6D3",6,(0,-90))+rr(16,120,"#B8C6D3",8,(170,-200))+rr(16,160,"#B8C6D3",8,(170,80)),45.0,53.6,(W/2-200,960),{"scale":popin(8.6,0.3)})
S_("efon",onion(0.4),45.6,53.6,(W/2-200,1080),{"scale":popin(8.0,0.3)})
S_("esn",G([{"type":"polystar","starType":"star","points":6,"outerRadius":60,"innerRadius":22},{"type":"fill","color":TEAR}]),45.8,53.6,(W/2-200,800),{"scale":popin(7.8,0.3),"rotation":{"expression":"return time*40"}})
T_("et1","CHILL it first",45.6,53.6,780,58,"#FFFFFF",900,x=W/2+250,wrap=420)
T_("et2","= less gas",46.4,53.6,880,50,GAS,800,x=W/2+250,pop=False)
S_("eto",rr(800,130,PUR,65,(0,0),0.95),49.4,53.6,(W/2,1420),{"scale":popin(4.2,0.3)})
T_("etot","Japan sells TEARLESS onions",49.4,53.6,1420,54,"#FFFFFF",900)
# ---- OUT ----
T_("o1","Do onions make YOU cry?",53.8,60,600,92,"#FFFFFF")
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
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0B1309"},"layers":L}
json.dump(scene,open("ep17/scene.json","w")); print(len(L))
