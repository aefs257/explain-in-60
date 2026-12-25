import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/ce0c064f-d0cc-48ea-add0-cb28d11f0668.m4a"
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
NAVY="#12041A"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#6FF0E0"; GRY="#D6B8D8"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; DRK="#12041A"; PNK="#FF7FB8"; LIL="#C9A7FF"; BLU="#7FC8FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2A0838"},{"offset":0.55,"color":"#160422"},{"offset":1,"color":"#0A0212"}]}]}
layer("bg",bg,0,T)
random.seed(53)
for i in range(14):
    x=random.randint(40,1040); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"bub{i}",shape(ring(random.choice([24,36,50]),random.choice([24,36,50]),LIL,4)),0,T,{"opacity":{"expression":f"return 0.08+0.14*math.max(0,math.sin(time*1.1+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value-Vec.v2(0,(time*25+{ph*40:.0f})%180)"}},pos=(x,y))
def lungs(s=1.0):
    return rr(46*s,190*s,"#E9C6E0",20*s,(0,-230*s))+ell(200*s,320*s,PNK,(-120*s,0))+ell(200*s,320*s,PNK,(120*s,0))+ell(120*s,220*s,"#FF9FCB",(-130*s,10*s))+ell(120*s,220*s,"#FF9FCB",(130*s,10*s))
def dome(s=1.0,c=ORG,w=24):
    return line([(x*s,(200-70*math.cos(x/280*math.pi/2))*s) for x in range(-280,281,20)],c,w*s)
def cords_l(c=YEL): return rr(28,200,c,14,(0,-100))
def baby(s=1.0):
    return ell(560*s,560*s,"#4A1A50",(0,0),0.7)+ring(560*s,560*s,PNK,10*s)+ell(250*s,320*s,"#FFC8A8",(30*s,60*s))+ell(190*s,190*s,"#FFC8A8",(-40*s,-140*s))+ell(26*s,26*s,DRK,(-80*s,-150*s))
def brain(s=1.0):
    return ell(320*s,240*s,"#FF9FCB",(0,0))+line([(-120*s,-20*s),(-60*s,-60*s),(0,-20*s),(60*s,-60*s),(120*s,-20*s)],"#C2578C",10*s)+line([(-110*s,40*s),(-40*s,10*s),(30*s,50*s),(110*s,20*s)],"#C2578C",10*s)
def glass(s=1.0):
    return path([(-130*s,-200*s),(130*s,-200*s),(100*s,220*s),(-100*s,220*s)],BLU,0.25)+path([(-118*s,-40*s),(118*s,-40*s),(100*s,220*s),(-100*s,220*s)],BLU,0.6)+line([(-130*s,-200*s),(-100*s,220*s),(100*s,220*s),(130*s,-200*s)],WHT,8*s)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*55+math.max(0,0.3-math.abs(time-1.1))*30; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
JOLT="local j=0; for _,h in ipairs({0.1,1.1,2.0,3.0,4.0}) do local d=time-h; if d>0 and d<0.35 then j=j+math.sin(d/0.35*math.pi)*-70 end end; return value+Vec.v2(0,j)"
# ---- HOOK ----
layer("flash",{"kind":"color","color":PNK},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1180)
layer("hlung",shape(lungs(1.15)),0,5.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":JOLT},"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
layer("hdome",shape(dome(1.15)),0,5.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":JOLT}},pos=CC)
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.45,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for k in range(3):
    layer(f"hring{k}",shape(ring(300,300,YEL,10)),2.0+k*0.15,3.4,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":0.8,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.5,0.5],"easing":"ease_out"},{"time":0.8,"value":[3,3]}]}},pos=(W/2,900))
layer("hbig",txt("HIC!",230,YEL,900,wrap=900,anim=[{"preset":"shake","params":{"intensity":0.6}}]),2.0,3.4,{"opacity":fadeio(1.4,0.01,0.2),"scale":{"keyframes":[{"time":0,"value":[3,3],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-20,"easing":"ease_out"},{"time":0.3,"value":-6}]}},pos=(W/2,900))
HT("ht1","HIC!",0,1.0,440,190,PNK)
HT("ht2","FROM THE WOMB?",1.0,2.0,440,140,WHT)
HT("ht3","IT'S ANCIENT",2.0,3.4,440,150,YEL)
HT("ht4","+ A TRICK TO STOP IT",3.4,5.0,440,110,CYN,0.3)
# ---- A 5-14 mechanism ----
T_("a0","WHAT A HICCUP IS",5.1,14.1,400,104,PNK,wrap=1000)
S_("alung",lungs(0.85),5.3,14.1,(W/2,1000),{"scale":popin(8.8,0.3)})
layer("adome",shape(dome(0.85)),5.5,14.1,{"opacity":fadeio(8.6,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1000]}],"expression":"local d=(time-1.0)%2.2; local j=0; if d<0.35 then j=math.sin(d/0.35*math.pi)*-60 end; return value+Vec.v2(0,j)"}},pos=(W/2,1000))
T_("adl","DIAPHRAGM",6.2,9.0,1250,54,ORG,900,pop=False)
layer("aair",shape(path([(0,-60),(50,10),(18,10),(18,70),(-18,70),(-18,10),(-50,10)],CYN)),8.4,11.2,{"opacity":fadeio(2.8,0.1,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,560],"easing":"ease_in"},{"time":0.8,"value":[W/2,760]}]},"rotation":{"keyframes":[{"time":0,"value":180}]}},pos=(W/2,560))
T_("a1","muscle TWITCHES",7.0,14.1,1450,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","air rushes IN",8.6,14.1,1560,60,CYN,900,pop=False)
for sg,id_ in [(-1,"acl"),(1,"acr")]:
    layer(id_,shape(cords_l(YEL)),10.8,14.1,{"opacity":fadeio(3.3,0.2),"rotation":{"keyframes":[{"time":0,"value":sg*28},{"time":0.5,"value":sg*28,"easing":"ease_in"},{"time":0.65,"value":sg*3}]}},pos=(W/2+sg*14,800))
T_("a3","vocal cords SNAP shut = “hic”",11.0,14.1,1680,56,YEL,900,pop=False,wrap=1000)
# ---- B 14.2-24 triggers ----
T_("b0","COMMON TRIGGERS",14.3,24.1,400,108,ORG,wrap=1000)
ICON=[rr(170,40,"#D98A3A",20,(0,-45))+rr(180,26,GRN,8,(0,-12))+rr(180,30,"#8A3A2A",10,(0,16))+rr(170,34,"#D98A3A",14,(0,48)),
 path([(-60,-70),(60,-70),(45,80),(-45,80)],RED)+rr(30,40,WHT,0,(25,-95))+ell(16,16,WHT,(-15,-20))+ell(12,12,WHT,(15,10))+ell(14,14,WHT,(-5,40)),
 line([(-90,-40),(50,-40),(80,-60)],CYN,14)+line([(-90,0),(80,0)],CYN,14)+line([(-90,40),(50,40),(80,60)],CYN,14),
 rr(40,150,WHT,20,(0,-15))+ell(70,70,RED,(0,60))+rr(18,100,RED,9,(0,-5))]
ic=[("🍔","eating too fast",15.0),("🥤","fizzy drinks",16.6),("💨","swallowing air",18.0),("🧊","sudden cold/hot",19.6)]
for k,(e,lab,t0) in enumerate(ic):
    x=W/2-250+(k%2)*500; y=800+(k//2)*380
    S_(f"bc{k}",rr(420,320,"#3A1248",40,(0,0))+G([{"type":"rect","size":[420,320],"roundness":40},{"type":"stroke","color":ORG,"width":6}]),t0,24.1,(x,y),{"scale":popin(24.1-t0,0.3)})
    S_(f"be{k}",ICON[k],t0+0.1,24.1,(x,y-45),{"scale":popin(24-t0,0.3)})
    T_(f"bl{k}",lab,t0+0.2,24.1,y+95,44,WHT,900,x=x,pop=False,wrap=400)
T_("b1","most bouts end in MINUTES",21.4,24.1,1640,64,GRN,900)
# ---- C 24.2-34 record ----
T_("c0","BUT NOT ALWAYS…",24.3,34.1,400,110,WHT,wrap=1000)
S_("cfarm",ell(150,150,"#FFC8A8",(0,-120))+rr(220,260,"#3E6FB0",50,(0,90))+rr(260,30,"#8A5A2A",10,(0,-180))+rr(170,70,"#8A5A2A",30,(0,-215)),24.6,34.1,(W/2,860),{"scale":popin(9.5,0.3)})
T_("c1","Charles Osborne, US farmer",25.6,34.1,1100,54,GRY,800,pop=False)
layer("c68",txt("68 YEARS",190,YEL,900,wrap=1000),27.6,34.1,{"opacity":fadeio(6.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-4}]}},pos=(W/2,1330))
T_("c2","of hiccups",28.6,34.1,1490,64,WHT,900,pop=False)
T_("c3","1922 → 1990",29.8,34.1,1640,92,PNK,900)
T_("c4","Guinness World Record",31.4,34.1,1770,44,GRY,800,pop=False)
# ---- D 34.2-45.6 womb ----
T_("d0","But wait… WHY HICCUP?",34.3,45.7,400,90,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("dbaby",shape(baby(0.9)),35.4,40.6,{"opacity":fadeio(5.2,0.3),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":[W/2,960]}],"expression":"local d=(time-1.5)%1.6; local j=0; if d>0 and d<0.3 then j=math.sin(d/0.3*math.pi)*-30 end; return value+Vec.v2(0,j)"}},pos=(W/2,960))
T_("d1","babies hiccup in the WOMB",36.2,40.6,1360,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("d2","from ~9 WEEKS",37.6,40.6,1480,80,PNK,900)
S_("dbrain",brain(1.2),40.8,45.7,(W/2,950),{"scale":popin(4.9,0.3)})
for k in range(3):
    layer(f"dw{k}",shape(ring(380,300,YEL,8)),41.4+k*0.3,45.7,{"opacity":{"expression":"local p=(time%1.2)/1.2; return 1-p"},"scale":{"expression":"local p=(time%1.2)/1.2; local s=0.9+p*1.2; return Vec.v2(s,s)"}},pos=(W/2,950))
T_("d3","each hiccup → brain SPARK",41.0,45.7,1300,60,YEL,900,pop=False,wrap=1000)
T_("d4","might teach them to BREATHE",42.6,45.7,1430,64,CYN,900,pop=False,wrap=1000)
T_("d5","small study, 13 newborns",44.0,45.7,1560,42,GRY,800,pop=False)
# ---- E 45.8-54.2 trick ----
T_("e0","THE TRICK",45.9,54.3,400,130,CYN,wrap=1000)
S_("egl",glass(1.0),46.4,54.3,(W/2,1060),{"scale":popin(7.9,0.3)})
layer("estr",shape(line([(40,180),(40,-260),(150,-360)],"#FF5A9E",30)),46.8,54.3,{"opacity":fadeio(7.5,0.2)},pos=(W/2,1060))
for i in range(4):
    layer(f"edrop{i}",shape(ell(26,26,BLU,(0,0))),48.0+i*0.25,51.4,{"opacity":{"expression":f"local p=((time+{i*0.2})%0.8)/0.8; return 1-p*0.3"},"position":{"keyframes":[{"time":0,"value":[W/2+40,1180]}],"expression":f"local p=((time+{i*0.2})%0.8)/0.8; return value-Vec.v2(0,p*400)"}},pos=(W/2+40,1180))
T_("e1","suck HARD through a narrow straw",47.6,54.3,1430,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e2","might STOP them",49.4,54.3,1560,80,GRN,900)
T_("e3","1 study: most users said it worked",51.0,54.3,1690,46,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Your hiccups…",54.5,60,470,90,WHT,wrap=1040)
T_("o2","FROM THE WOMB?",55.4,60,640,120,PNK,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,800,48,CYN,800,pop=False)
S_("olung",lungs(0.8),54.8,60,(W/2,1330),{"scale":popin(5.2,0.3)})
layer("odome",shape(dome(0.8)),54.8,60,{"opacity":fadeio(5.2,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1330]}],"expression":"local d=time-3.8; local j=0; if d>0 and d<0.35 then j=math.sin(d/0.35*math.pi)*-60 end; return value+Vec.v2(0,j)"}},pos=(W/2,1330))
layer("ohic",txt("HIC!",160,YEL,900,wrap=800,anim=[{"preset":"shake","params":{"intensity":0.5}}]),58.6,60,{"opacity":fadeio(1.4,0.01,0.2),"scale":popin(1.4,0.3)},pos=(W/2,1000))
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
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#160422"},"layers":L}
json.dump(scene,open("ep53/scene.json","w")); print(len(L))
