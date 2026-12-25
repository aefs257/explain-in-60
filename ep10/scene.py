import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/2f3ebd17-1f20-47a2-b873-3ff00aa9eba4.m4a"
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
NAVY="#14100B"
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
PAPER="#E9DCC2"; AMB="#F2A541"; RED="#D7263D"; GRN="#4ADE80"; BONE="#D9C7A3"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#2E261C"},{"offset":1,"color":"#0E0B07"}]}]}
layer("bg",bg,0,T)
random.seed(41)
for i in range(16):
    x=random.randint(20,1060); y=random.randint(300,1800); per=random.uniform(10,18); off=random.uniform(0,per)
    layer(f"dust{i}",shape(ell(6,6,AMB,(0,0),0.5)),0,T,{"position":{"expression":f"return Vec.v2({x}+20*math.sin(time*0.4+{i}), {y}-((time+{off:.2f})*25)%300)"}},pos=(x,y))
def stamp(id,txt_,s,e,y,color=RED,rot=-8,size=64,w=640):
    st=layer(id+"s",{"kind":"shape","items":[{"type":"rect","size":[w,120],"roundness":14},{"type":"stroke","color":color,"width":10}]},s,e,{"opacity":fadeio(e-s,0.05),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_in"},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
    st["transform"]["rotation"]=rot
    tx=layer(id+"t",{"kind":"text","text":txt_,"font":{"family":"inter-variable","size":size,"weight":900},"color":color,"alignment":"center","verticalAlign":"center","letterSpacing":4},s,e,{"opacity":fadeio(e-s,0.05),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_in"},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
    tx["transform"]["rotation"]=rot
def dino(c="#6B8F4E"):
    return (path([(-60,-20),(-420,-120),(-60,40)],c)+ell(380,200,c,(0,0))+path([(150,-60),(240,-200),(330,-190),(360,-150),(250,-80)],c)+ell(30,30,"#14100B",(300,-170))
            +path([(-40,80),(-70,260),(-20,260),(10,90)],c)+path([(60,80),(90,260),(140,260),(110,80)],c)+path([(170,0),(220,60),(190,70)],c))
# ---- hook 0-5: bleeding fossil (stronger hook) ----
layer("pulse",{"kind":"color","color":"#8A0F1E"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.10+0.28*math.min(1,h)"}})
bonepts=(rr(640,120,BONE,60,(0,0))+ell(170,170,BONE,(-320,-55))+ell(170,170,BONE,(-320,55))+ell(170,170,BONE,(320,-55))+ell(170,170,BONE,(320,55))
         +rr(520,22,"#BFA77E",11,(0,30),0.8)+ell(30,20,"#A89068",(-120,-20))+ell(24,16,"#A89068",(140,10)))
layer("bone",shape(grp(bonepts,(0,0),-18)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.7,"value":1,"easing":"ease_in"},{"time":5.0,"value":0}]},
    "scale":{"keyframes":[{"time":0,"value":[1.7,1.7],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":4.8,"value":[1.12,1.12]}]},
    "position":{"keyframes":[{"time":0,"value":[W/2,760]}],"expression":"local k=math.max(0,0.5-time)*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"}},pos=(W/2,760))
crack={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-40,-70]},{"point":[0,-20]},{"point":[-25,15]},{"point":[20,60]},{"point":[5,95]}]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.3,"value":1}]}},{"type":"stroke","color":"#3A2A1A","width":12}]}
layer("crack",crack,1.8,5.0,{"opacity":fadeio(3.2,0.01,0.3),"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":3.0,"value":[1.12,1.12]}]}},pos=(W/2+10,770))
drop=path([(0,-34),(24,8),(0,34),(-24,8)],"#C1121F")+ell(48,48,"#C1121F",(0,12))
for n,t0 in enumerate([2.5,3.3,4.0]):
    layer(f"drop{n}",shape(drop),t0,5.0,{"opacity":fadeio(5.0-t0,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+15,860],"easing":"ease_in"},{"time":0.55,"value":[W/2+15,1120]}]},
        "scale":{"keyframes":[{"time":0,"value":[0.4,0.6],"easing":"ease_out"},{"time":0.2,"value":[1,1.15]}]}},pos=(W/2+15,860))
layer("pool",shape(ell(220,40,"#8A0F1E")),3.0,5.0,{"opacity":fadeio(2.0,0.1,0.3),"scale":{"keyframes":[{"time":0,"value":[0.1,0.3],"easing":"ease_out"},{"time":1.8,"value":[1.4,1]}]}},pos=(W/2+15,1140))
cnt=("local t=math.min(1,time/1.1); t=1-(1-t)^3; local n=math.floor(115*t+0.5); return tostring(n)..',000,000'")
layer("yrs",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":150,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},0.2,5.0,
    {"opacity":fadeio(4.8,0.05),"scale":{"keyframes":[{"time":1.1,"value":[1,1],"easing":"ease_out"},{"time":1.25,"value":[1.15,1.15],"easing":"ease_in_out"},{"time":1.5,"value":[1,1]}]}},pos=(W/2,440))
T_("yrsl","YEARS OLD",0.6,5.0,570,56,AMB,pop=False)
q=txt("…and there's BLOOD inside?",84,"#FF3B4E",900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.9,5.0,{"opacity":fadeio(2.1,0.05),"scale":popin(2.1,0.3)},pos=(W/2,1340))
# ---- A 5-13.5: Aratasaurus ----
S_("dino",dino(),5.2,13.6,(W/2,800),{"scale":popin(8.4,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,800]}],"expression":"return value+Vec.v2(0,6*math.sin(time*2.5))"}})
T_("a0","ARATASAURUS",5.5,13.6,450,96,AMB)
T_("a1","Meat-eater • Brazil • 115 million years old",6.3,13.6,560,46,PAPER,800,pop=False)
mag=(ring(260,260,"#FFFFFF",14,(0,0))+ell(240,240,"#FFFFFF",(0,0),0.12)+rr(30,180,"#5A4630",15,(150,150)))
layer("mag",shape(grp(mag,(0,0),-45)),9.0,13.6,{"opacity":fadeio(4.6,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+300,1400],"easing":"ease_in_out"},{"time":1.0,"value":[W/2+60,1020]}]},
    "scale":{"keyframes":[{"time":1.0,"value":[1,1],"easing":"ease_in"},{"time":4.4,"value":[1.6,1.6]}]}},pos=(W/2+60,1020))
T_("a2","Researchers sliced into its leg bones",10.0,13.6,1450,56,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- B 13.7-24: microscope ----
stamp("st1","EXHIBIT #1",13.7,24.1,430,AMB,rot=-4,size=56,w=480)
scope={"kind":"shape","items":list(reversed(G([{"type":"ellipse","size":[760,760]},{"type":"fill","color":"#E3CFA5"}])
     +sum([rr(60,700,"#B48A55",30,(x,0),0.8) for x in (-180,40,240)],[])
     +sum([ell(70,46,"#B5243A",(x,y)) for (x,y) in [(-180,-220),(-180,-60),(-175,90),(-185,240),(40,-160),(45,10),(38,180),(240,-250),(245,-90),(238,80),(242,230)]],[])
     +sum([ell(70,46,"#E0566B",(x-8,y-6),0.6) for (x,y) in [(-180,-60),(45,10),(245,-90)]],[])
     +G([{"type":"ellipse","size":[760,760]},{"type":"stroke","color":"#1A1410","width":40}])))}
layer("scope",scope,14.2,24.1,{"opacity":fadeio(9.9,0.3),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]},"rotation":{"expression":"return time*3"}},pos=(W/2,920))
T_("b1","OVAL shapes in tiny blood channels",16.0,24.1,1400,58,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
S_("bchip",rr(300,70,"#2A2118",35,(0,0),0.95),17.5,24.1,(W/2+300,620),{"scale":popin(6.6,0.2)})
T_("bch","≈ 20 µm",17.5,24.1,620,44,AMB,x=W/2+300)
T_("b2","Like the oval blood cells of birds & reptiles",19.0,24.1,1540,48,PAPER,800,pop=False)
# ---- C 24.2-33.5: heme ----
stamp("st2","EXHIBIT #2: HEME",24.2,33.6,430,AMB,rot=4,size=56,w=640)
heme=(G([{"type":"polystar","starType":"polygon","points":8,"outerRadius":170},{"type":"stroke","color":RED,"width":14}])+ell(110,110,RED,(0,0)))
for k in range(4):
    a=math.radians(k*90+45); heme+=G([{"type":"polystar","starType":"polygon","points":5,"outerRadius":60,"position":[170*math.cos(a),170*math.sin(a)]},{"type":"stroke","color":"#F08A8A","width":10}])
S_("heme",heme,24.6,33.6,(W/2,780),{"scale":popin(9.0,0.3),"rotation":{"expression":"return time*10"}})
T_("fe","Fe",24.8,33.6,780,56,"#FFFFFF",x=W/2)
T_("c1","The part of blood that carries OXYGEN",26.0,33.6,1060,54,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
for i,(lbl,mark,c) in enumerate([("Inside the bone","✓ HEME",GRN),("Rock around it","✗ NONE",RED)]):
    x=W/2-230+i*460
    S_(f"tube{i}",rr(400,230,"#2A2118",30,(0,0),0.95),27.8+i*1.2,33.6,(x,1330),{"scale":popin(5.8-i*1.2,0.3)})
    T_(f"tl{i}",lbl,27.8+i*1.2,33.6,1280,40,PAPER,800,x=x,pop=False)
    T_(f"tm{i}",mark,28.0+i*1.2,33.6,1370,62,c,x=x)
# ---- D 33.7-41.5: burial ----
stamp("st3","EXHIBIT #3: FAST BURIAL",33.7,41.6,430,AMB,rot=-4,size=50,w=720)
for i,(c,y) in enumerate([("#6E5536",1500),("#5A4429",1640),("#463420",1780)]):
    layer(f"mud{i}",shape(rr(1100,160,c,0,(0,0))),34.0+i*0.2,41.6,{"opacity":fadeio(7.6-i*0.2),"position":{"keyframes":[{"time":0,"value":[W/2,y+200],"easing":"ease_out"},{"time":1.5,"value":[W/2,y-400]}]}},pos=(W/2,y))
S_("dino2",grp(dino("#4E6A39"),(0,0),-10),34.0,41.6,(W/2,900),{"position":{"keyframes":[{"time":0,"value":[W/2,800],"easing":"ease_in"},{"time":2.5,"value":[W/2,1180]}]},"scale":{"keyframes":[{"time":0,"value":[0.8,0.8]}]}})
T_("d1","Buried FAST",36.0,41.6,680,96,"#FFFFFF")
T_("d2","in mud with almost NO oxygen",37.2,41.6,800,58,AMB,800,pop=False)
# ---- E 41.7-53.5: verdict / caveat ----
T_("e0","But wait…",41.8,53.6,430,96,"#FFFFFF")
items=[("Liquid blood","✗",RED),("Cloning dinosaurs","✗",RED),("Mineral traces","✓",GRN),("Scientists agree?","?",AMB)]
for i,(lbl,m,c) in enumerate(items):
    y=640+i*190
    S_(f"vi{i}",rr(820,150,"#241C14",30,(0,0),0.95),43.0+i*0.9,53.6,(W/2,y),{"scale":popin(10.6-i*0.9,0.3)})
    T_(f"vm{i}",m,43.0+i*0.9,53.6,y,80,c,x=W/2-320)
    T_(f"vl{i}",lbl,43.0+i*0.9,53.6,y,56,"#FFFFFF",x=W/2+60,pop=False)
T_("e1","The debate isn't over",48.5,53.6,1460,64,AMB,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","REAL blood cells?",53.8,60,620,100,"#FFFFFF")
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,880),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,880,80,"#FFFFFF",x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1110,52,AMB,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0E0B07"},"layers":L}
json.dump(scene,open("ep10/scene.json","w")); print(len(L))
