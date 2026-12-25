import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/631bcf86-f6e6-4feb-950e-e6e287a010bf.m4a"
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
NAVY="#080C24"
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

SUN="#FFB547"; ORG="#FF8A3C"; YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FD8FF"; PNK="#FF8FB0"; GRY="#AEB6D6"; RED="#FF4D5E"; GRN="#5BE38A"; SKN="#F2C29B"; DRK="#0C1230"; BED="#3D5AFE"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0A1030"},{"offset":0.65,"color":"#1E2A66"},{"offset":1,"color":"#7A3A4A"}]}]}
layer("bg",bg,0,T)
random.seed(45)
for i in range(22):
    x=random.randint(10,1070); y=random.randint(260,1300); ph=random.uniform(0,6)
    layer(f"star{i}",shape(ell(9,9,WHT,(0,0))),0,T,{"opacity":{"expression":f"return 0.15+0.4*math.max(0,math.sin(time*1.6+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def aclock(s=1.0,c=RED):
    return ell(150*s,150*s,c,(-150*s,-170*s))+ell(150*s,150*s,c,(150*s,-170*s))+rr(30*s,80*s,c,10*s,(-130*s,200*s))+rr(30*s,80*s,c,10*s,(130*s,200*s))+ell(420*s,420*s,c,(0,0))+ell(350*s,350*s,WHT,(0,0))+ell(30*s,30*s,DRK,(0,0))
def hands(id,s,e,pos,sc=1.0,spin=1.0):
    d=snap(e)-snap(s)
    for k,(L,wd,sp) in enumerate([(130,14,spin*30),(100,18,spin*2.5)]):
        layer(f"{id}{k}",shape(rr(wd*sc,L*sc,DRK,wd*sc/2,(0,-L*sc/2))),s,e,{"opacity":fadeio(d,0.05,0.1),"rotation":{"expression":f"return time*{sp}+{k*120}"}},pos=pos)
def sleeper(s=1.0):
    return rr(700*s,180*s,BED,40*s,(0,80*s))+rr(240*s,110*s,WHT,50*s,(-230*s,-20*s))+ell(170*s,170*s,SKN,(-200*s,-70*s))+line([(-250*s,-70*s),(-215*s,-60*s)],DRK,8*s)+line([(-185*s,-70*s),(-150*s,-60*s)],DRK,8*s)+rr(520*s,140*s,"#8FA2FF",60*s,(110*s,20*s))
def sun(s=1.0):
    it=[]
    for k in range(12):
        a=k*math.pi/6; it+=line([(math.cos(a)*170*s,math.sin(a)*170*s),(math.cos(a)*230*s,math.sin(a)*230*s)],SUN,16*s)
    return it+ell(280*s,280*s,SUN,(0,0))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":SUN},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.04+0.14*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1150)
layer("hclock",shape(aclock(1.25)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK+"" if False else "local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40+((time>2.0 and time<3.2) and 14 or 0); return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
hands("hh",0,5.0,CC,1.25,8)
layer("flash2",{"kind":"color","color":SUN},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i in range(8):
    a=math.radians(-160+i*20)
    layer(f"hrl{i}",shape(rr(14,70,YEL,7,(0,0))),2.0,3.4,{"opacity":fadeio(1.4,0.02,0.3),"position":{"keyframes":[{"time":0,"value":[CC[0]+math.cos(a)*300,CC[1]-120+math.sin(a)*300],"easing":"ease_out"},{"time":0.4,"value":[CC[0]+math.cos(a)*420,CC[1]-120+math.sin(a)*420]}]},"rotation":{"keyframes":[{"time":0,"value":math.degrees(a)+90}]}},pos=(CC[0],CC[1]))
layer("hbeat",txt("BEAT IT!",130,YEL,900,wrap=700),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"rotation":{"keyframes":[{"time":0,"value":-10}]},"scale":{"keyframes":[{"time":0,"value":[2.3,2.3],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]}},pos=(W/2,1620))
HT("ht1","WOKE UP EARLY?",0,1.0,440,140,SUN)
HT("ht2","AGAIN?!",1.0,2.0,440,180,WHT)
HT("ht3","1 MIN BEFORE ALARM",2.0,3.4,440,116,RED)
HT("ht4","YOUR BODY PLANNED IT?",3.4,5.0,440,110,CYN,0.3)
# ---- A 5-14 internal clock ----
T_("a0","YOUR INTERNAL CLOCK",5.1,14.1,400,96,CYN)
S_("asl",sleeper(1.0),5.3,14.1,(W/2,1000),{"scale":popin(8.8,0.3)})
for i in range(3):
    layer(f"az{i}",txt("Z",90-i*15,CYN,900,wrap=200),5.6+i*0.4,14.1,{"opacity":{"expression":f"local p=((time+{i*0.6})%1.8)/1.8; return 1-p"},"position":{"keyframes":[{"time":0,"value":[W/2-120,820]}],"expression":f"local p=((time+{i*0.6})%1.8)/1.8; return value+Vec.v2(p*160,-p*220)"}},pos=(W/2-120,820))
for k,d in enumerate(["M","T","W","T","F","S","S"]):
    x=W/2-390+k*130
    S_(f"ad{k}",rr(110,140,"#26346E",20,(0,0))+G([{"type":"rect","size":[110,140],"roundness":20},{"type":"stroke","color":SUN,"width":5}]),8.6+k*0.12,14.1,(x,1400),{"scale":popin(5.5-k*0.12,0.3)})
    T_(f"adl{k}",d,8.7+k*0.12,14.1,1370,48,WHT,900,x=x,pop=False,wrap=110)
    T_(f"adt{k}",'7AM',8.8+k*0.12,14.1,1430,34,SUN,900,x=x,pop=False,wrap=110)
T_("a1","same wake time → it LEARNS",10.6,14.1,1620,64,YEL,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 warm up the engine ----
T_("b0","IT WARMS UP THE ENGINE",14.3,24.1,400,88,SUN,wrap=1000)
layer("bsun",shape(sun(1.0)),14.6,24.1,{"opacity":fadeio(9.5,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1500],"easing":"ease_out"},{"time":4.0,"value":[W/2,900]}]},"rotation":{"expression":"return time*12"}},pos=(W/2,1500))
S_("bax",line([(-400,0),(400,0)],GRY,6),17.0,24.1,(W/2,1640),{"scale":popin(7.1,0.3)})
layer("bcurve",shape([{"type":"path","closed":False,"vertices":[{"point":[-400,0]},{"point":[-150,-20]},{"point":[100,-120]},{"point":[400,-300]}]},{"type":"stroke","color":ORG,"width":14}]),17.2,24.1,{"opacity":fadeio(6.9,0.2),"scale":{"keyframes":[{"time":0,"value":[0.1,0.1],"easing":"ease_out"},{"time":1.4,"value":[1,1]}]}},pos=(W/2,1640))
T_("b1","CORTISOL rises before you wake",18.0,24.1,1260,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","early morning",19.4,24.1,1700,44,GRY,800,pop=False)
# ---- C 24.2-34 1999 study ----
T_("c0","1999 STUDY",24.3,34.1,400,120,YEL)
for k,(x,lbl,c,surge) in enumerate([(W/2-250,"told 6 AM",SUN,True),(W/2+250,"told 9 AM",GRY,False)]):
    S_(f"cp{k}",rr(460,760,"#1A2350",50,(0,0))+G([{"type":"rect","size":[460,760],"roundness":50},{"type":"stroke","color":c,"width":8}]),25.0+k*0.4,34.1,(x,1080),{"scale":popin(9.1-k*0.4,0.3)})
    T_(f"cl{k}",lbl,25.2+k*0.4,34.1,760,58,c,900,x=x,pop=False,wrap=420)
    S_(f"cc{k}",aclock(0.45,c),25.4+k*0.4,34.1,(x,960),{"scale":popin(8.7-k*0.4,0.3)})
    pts=[(-170,0),(-60,-10),(40,-200 if surge else -15),(170,-230 if surge else -20)]
    layer(f"ccv{k}",shape([{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"stroke","color":c,"width":12}]),27.0+k*0.4,34.1,{"opacity":fadeio(7.1-k*0.4,0.2),"scale":{"keyframes":[{"time":0,"value":[0.1,0.1],"easing":"ease_out"},{"time":1.2,"value":[1,1]}]}},pos=(x,1360))
layer("c1h",txt("~1 HOUR",110,YEL,900,wrap=500),29.0,34.1,{"opacity":fadeio(5.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-240,"easing":"ease_out"},{"time":0.6,"value":-6}]}},pos=(W/2-250,1600))
T_("c1l","hormone surge before",29.4,34.1,1700,40,WHT,800,x=W/2-250,pop=False,wrap=420)
T_("c2","no surge",30.4,34.1,1600,64,GRY,900,x=W/2+250,pop=False,wrap=420)
# ---- D 34.2-44.5 caveats ----
T_("d0","But wait… NOT SO SIMPLE",34.3,44.6,400,92,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
T_("dq","?",35.0,44.6,820,300,CYN,anim=[{"preset":"shake","params":{"intensity":0.2}}])
T_("d1","scientists aren't sure how PRECISE it is",36.0,44.6,1080,58,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
layer("dface",shape(ell(240,240,SKN,(0,0))+line([(-60,-10),(-20,0)],DRK,10)+line([(20,0),(60,-10)],DRK,10)+line([(-40,60),(40,60)],DRK,10)),39.0,44.6,{"opacity":fadeio(5.6,0.2),"scale":popin(5.6,0.3),"rotation":{"expression":"return 6*math.sin(time*3)"}},pos=(W/2-240,1380))
T_("d2","early + GROGGY?",39.4,44.6,1320,62,PNK,900,x=W/2+200,wrap=520)
T_("d3","might = poor sleep",40.4,44.6,1430,52,WHT,900,x=W/2+200,pop=False,wrap=520)
# ---- E 44.7-53.5 routine ----
T_("e0","MAKE IT WORK FOR YOU",44.8,53.6,400,92,GRN,wrap=1000)
for k,d in enumerate(["M","T","W","T","F","S","S"]):
    x=W/2-390+k*130; c=SUN if k<5 else GRN
    S_(f"ed{k}",rr(110,140,"#26346E",20,(0,0))+G([{"type":"rect","size":[110,140],"roundness":20},{"type":"stroke","color":c,"width":6}]),45.4+k*0.15,53.6,(x,900),{"scale":popin(8.2-k*0.15,0.3)})
    T_(f"edl{k}",d,45.5+k*0.15,53.6,870,48,WHT,900,x=x,pop=False,wrap=110)
    T_(f"edt{k}",'7AM',45.6+k*0.15,53.6,930,34,c,900,x=x,pop=False,wrap=110)
T_("e1","same wake time — even WEEKENDS",47.6,53.6,1100,62,GRN,900,pop=False)
S_("eclk",aclock(0.7,GRN),49.0,53.6,(W/2,1430),{"scale":popin(4.6,0.3),"rotation":{"expression":"return 5*math.sin(time*4)"}})
hands("eh",49.0,53.6,(W/2,1430),0.7,3)
T_("e2","your clock LOVES routine",50.0,53.6,1760,60,YEL,900,pop=False)
# ---- OUT ----
T_("o1","Beat your alarm tomorrow?",53.8,60,470,66,WHT,wrap=1040)
T_("o2","Your body PLANNED it.",55.0,60,640,88,SUN,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,CYN,800,pop=False)
layer("osun",shape(sun(0.8)),54.2,60,{"opacity":fadeio(5.8,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+260,1700],"easing":"ease_out"},{"time":3.0,"value":[W/2+260,1200]}]},"rotation":{"expression":"return time*12"}},pos=(W/2+260,1700))
S_("oclk",aclock(0.7),54.4,60,(W/2-200,1350),{"scale":popin(5.6,0.3)})
hands("oh",54.4,60,(W/2-200,1350),0.7,3)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0A1030"},"layers":L}
json.dump(scene,open("ep45/scene.json","w")); print(len(L))
