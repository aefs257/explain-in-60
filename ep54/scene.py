import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/166a0af1-0bd5-4b55-b04b-108fa6a82950.m4a"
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
NAVY="#020812"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#6FF0E0"; GRY="#AFC3DA"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; DRK="#020812"; MAG="#FF5ACD"; LBL="#8FB8FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0A2348"},{"offset":0.55,"color":"#05132A"},{"offset":1,"color":"#020812"}]}]}
layer("bg",bg,0,T)
random.seed(54)
for i in range(14):
    x=random.randint(40,1040); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"dot{i}",shape(ell(10,10,LBL,(0,0))+ell(10,10,MAG,(14,0),0.6)),0,T,{"opacity":{"expression":f"return 0.1+0.2*math.max(0,math.sin(time*1.4+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(6*math.sin(time*0.8+{ph:.2f}),(time*18+{ph*40:.0f})%140)"}},pos=(x,y))
def room(s=1.0,wall="#1C3A66",acc=YEL):
    return (rr(620*s,520*s,wall,30*s,(0,0))+rr(620*s,120*s,"#0F2445",0,(0,200*s))
      +rr(150*s,300*s,"#3A2A1A",10*s,(-170*s,60*s))+ell(18*s,18*s,acc,(-120*s,70*s))
      +rr(190*s,150*s,"#9FD8FF",8*s,(140*s,-90*s),0.8)+rr(8*s,150*s,"#1C3A66",0,(140*s,-90*s))+rr(190*s,8*s,"#1C3A66",0,(140*s,-90*s))
      +line([(220*s,140*s),(220*s,-10*s)],GRY,8*s)+path([(180*s,-10*s),(260*s,-10*s),(240*s,-60*s),(200*s,-60*s)],acc))
def plan(s=1.0,c=CYN):
    return (G([{"type":"rect","size":[300*s,300*s]},{"type":"stroke","color":c,"width":10*s}])
      +line([(-150*s,0),(-30*s,0)],c,10*s)+line([(30*s,0),(150*s,0)],c,10*s)+line([(0,0),(0,150*s)],c,10*s)+rr(50*s,10*s,"#05132A",0,(-130*s,-150*s)))
def brain(s=1.0):
    return ell(320*s,240*s,"#FF9FCB",(0,0))+line([(-120*s,-20*s),(-60*s,-60*s),(0,-20*s),(60*s,-60*s),(120*s,-20*s)],"#C2578C",10*s)+line([(-110*s,40*s),(-40*s,10*s),(30*s,50*s),(110*s,20*s)],"#C2578C",10*s)
def arrow(c,flip=1,s=1.0):
    return path([(flip*0,-50*s),(flip*90*s,0),(flip*0,50*s),(flip*0,22*s),(flip*-90*s,22*s),(flip*-90*s,-22*s),(flip*0,-22*s)],c)
GL="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":LBL},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1180)
layer("hghost",shape(room(1.2,"#5A2A6A",MAG)),0,5.0,{"opacity":{"expression":"return 0.35+0.15*math.sin(time*7)"},"position":{"keyframes":[{"time":0,"value":[W/2+40,1160]}],"expression":"local g=0; if (time>1.9 and time<2.6) then g=80*math.sin(time*60) end; return value+Vec.v2(30*math.sin(time*2.5)+g,10*math.cos(time*3))"}},pos=(W/2+40,1160))
layer("hroom",shape(room(1.2)),0,5.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":GL},"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
layer("flash2",{"kind":"color","color":MAG},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.45,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for k in range(4):
    layer(f"hbar{k}",shape(rr(1080,40+k*15,[CYN,MAG,YEL,LBL][k],0,(0,0),0.7)),2.0+k*0.08,2.6,{"opacity":fadeio(0.6-k*0.08,0.02,0.15)},pos=(W/2,700+k*230))
HT("ht1","YOU'VE BEEN HERE",0,1.0,440,130,WHT)
HT("ht2","…BEFORE?",1.0,2.0,440,170,CYN)
HT("ht3","DÉJÀ VU",2.0,3.4,440,190,MAG,0.6)
HT("ht4","IT MIGHT BE LYING",3.4,5.0,440,120,YEL,0.3)
# ---- A 5-14 what it is ----
T_("a0","DÉJÀ VU = “ALREADY SEEN”",5.1,14.1,400,90,MAG,wrap=1000)
S_("aeye",ell(360,200,WHT,(0,0))+ell(150,150,LBL,(0,0))+ell(70,70,DRK,(0,0))+ell(30,30,WHT,(25,-25)),5.4,9.0,(W/2,850),{"scale":popin(3.6,0.3)})
layer("a23",txt("2 IN 3",200,YEL,900,wrap=1000),9.2,14.1,{"opacity":fadeio(4.9,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-4}]}},pos=(W/2,850))
for k in range(3):
    S_(f"ap{k}",ell(70,70,YEL if k<2 else "#2A3E5A",(0,-60))+rr(110,120,YEL if k<2 else "#2A3E5A",50,(0,40)),9.6+k*0.15,14.1,(W/2-180+k*180,1150),{"scale":popin(4.5-k*0.15,0.3)})
T_("a1","people have felt it",10.0,14.1,1380,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","most common: ages 15–25",11.4,14.1,1500,62,CYN,900,pop=False)
# ---- B 14.2-24 VR rooms ----
T_("b0","THE VIRTUAL ROOM TEST",14.3,24.1,400,96,CYN,wrap=1000)
S_("broom1",room(0.6),14.8,24.1,(W/2-250,820),{"scale":popin(9.3,0.3)})
T_("bl1","SEEN",15.3,24.1,1030,50,GRY,900,x=W/2-250,pop=False)
S_("broom2",room(0.6,"#4A2A5A",MAG),18.6,24.1,(W/2+250,820),{"scale":popin(5.5,0.3)})
T_("bl2","NEW",19.0,24.1,1030,50,MAG,900,x=W/2+250,pop=False)
T_("b1","Colorado State University",15.6,24.1,1180,52,GRY,800,pop=False)
S_("bp1",plan(0.55),20.4,24.1,(W/2-250,1400),{"scale":popin(3.7,0.3)})
S_("bp2",plan(0.55,MAG),20.8,24.1,(W/2+250,1400),{"scale":popin(3.3,0.3)})
T_("beq","=",21.2,24.1,1400,120,YEL,900)
T_("b2","same LAYOUT, forgotten",21.6,24.1,1640,64,YEL,900,pop=False)
# ---- C 24.2-34 match no memory ----
T_("c0","MATCH… BUT NO MEMORY",24.3,34.1,400,96,MAG,wrap=1000)
S_("cbrain",brain(1.1),24.6,34.1,(W/2,880),{"scale":popin(9.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,880]}],"expression":BOB}})
for k in range(3):
    S_(f"cf{k}",rr(150,110,"#2A4A7A",14,(0,0))+rr(70,24,"#2A4A7A",8,(-40,-62)),26.0+k*0.4,30.0,(W/2-220+k*220,1180),{"scale":popin(4.0-k*0.4,0.3)})
    T_(f"cq{k}","?",26.2+k*0.4,30.0,1185,80,YEL,900,x=W/2-220+k*220,pop=False)
T_("c1","brain senses a MATCH",25.6,34.1,1360,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("c2","can't find the memory",27.4,34.1,1470,60,RED,900,pop=False)
T_("c3","= weird FAMILIARITY",30.2,34.1,1180,92,YEL,900)
T_("c4","the feeling stays, the memory doesn't",31.6,34.1,1600,46,GRY,800,pop=False,wrap=1000)
# ---- D 34.2-45.6 prediction ----
T_("d0","But wait… CAN YOU PREDICT?",34.3,45.7,400,86,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dpath",rr(160,360,"#1C3A66",20,(0,40))+rr(620,160,"#1C3A66",20,(0,-140)),35.0,45.7,(W/2,960),{"scale":popin(10.7,0.3)})
S_("dl",arrow(CYN,-1,1.0),37.0,45.7,(W/2-230,820),{"scale":popin(8.7,0.3)})
S_("dr",arrow(MAG,1,1.0),37.2,45.7,(W/2+230,820),{"scale":popin(8.5,0.3)})
T_("dq","?",37.4,45.7,820,120,YEL,900)
T_("d1","people felt SURE",38.6,45.7,1300,70,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
layer("d50",txt("50/50",190,YEL,900,wrap=1000),41.0,45.7,{"opacity":fadeio(4.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":3}]}},pos=(W/2,1480))
T_("d2","accuracy = no better than a guess",42.4,45.7,1660,54,RED,900,pop=False,wrap=1000)
T_("d3","Cleary & Claxton, Psychological Science 2018",43.6,45.7,1770,36,GRY,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 triggers ----
T_("e0","IT MIGHT HIT MORE WHEN…",45.9,54.3,400,90,CYN,wrap=1000)
ICON=[ell(160,160,YEL,(0,0))+ell(140,140,"#14305A",(40,-30)),
 path([(30,-90),(-40,10),(5,10),(-25,95),(55,-20),(10,-20),(40,-90)],ORG),
 rr(200,150,MAG,24,(0,10))+rr(80,40,MAG,14,(0,-80))+rr(70,24,"#14305A",8,(0,-80))+rr(200,14,"#14305A",0,(0,0))]
labs=["tired","stressed","new place"]
for k in range(3):
    x=W/2-320+k*320; t0=46.4+k*1.0
    S_(f"ec{k}",rr(280,300,"#12284A",36,(0,0)),t0,54.3,(x,900),{"scale":popin(54.3-t0,0.3)})
    S_(f"ei{k}",ICON[k],t0+0.1,54.3,(x,870),{"scale":popin(54.2-t0,0.3)})
    T_(f"el{k}",labs[k],t0+0.2,54.3,1000,40,WHT,900,x=x,pop=False,wrap=270)
T_("e1","your memory DOUBLE-CHECKING",50.6,54.3,1320,64,YEL,900,pop=False,wrap=1000)
T_("e2","usually harmless",51.8,54.3,1440,52,GRN,800,pop=False)
# ---- OUT ----
T_("o1","Been here before?",54.5,60,470,100,WHT,wrap=1040)
T_("o2","YOUR BRAIN THINKS SO.",55.6,60,640,96,MAG,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,800,48,CYN,800,pop=False)
layer("oghost",shape(room(0.9,"#5A2A6A",MAG)),54.8,60,{"opacity":{"expression":"return 0.3+0.15*math.sin(time*7)"},"position":{"keyframes":[{"time":0,"value":[W/2+30,1330]}],"expression":"return value+Vec.v2(25*math.sin(time*2.5),8*math.cos(time*3))"}},pos=(W/2+30,1330))
S_("oroom",room(0.9),54.8,60,(W/2,1340),{"scale":popin(5.2,0.3)})
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,):
        c["stroke"]={"width":3,"color":c["color"],"order":"fill-over-stroke"}

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#05132A"},"layers":L}
json.dump(scene,open("ep54/scene.json","w")); print(len(L))
