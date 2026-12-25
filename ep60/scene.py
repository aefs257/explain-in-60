import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/555d2560-892f-4b5c-9cf8-77ac37be8a90.m4a"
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
NAVY="#06150F"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE8FF"; GRY="#B8D4C4"; GRN="#7BE36A"; RED="#FF4D5E"; ORG="#FFA24D"; BRN="#A0612E"; BRN2="#6E3B16"; CRM="#FFF1C9"; DRK="#06150F"; LEM="#FFE25A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1C5A3E"},{"offset":0.55,"color":"#0C2F21"},{"offset":1,"color":"#04140D"}]}]}
layer("bg",bg,0,T)
random.seed(60)
for i in range(14):
    x=random.randint(60,1020); y=random.randint(300,1850); r=random.randint(10,26); sp=random.uniform(0.5,1.2)
    layer(f"dot{i}",shape(ell(r*2,r*2,"#FFFFFF")),0,T,{"opacity":{"expression":"return 0.06"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(0,30*math.sin(time*{sp:.2f}+{i}))"}},pos=(x,y))
def apple(s=1.0,c=RED): return ell(420*s,400*s,c,(-70*s,20*s))+ell(420*s,400*s,c,(70*s,20*s))+ell(120*s,80*s,"#FFFFFF",(-110*s,-60*s),0.25)+rr(22*s,90*s,BRN2,10*s,(0,-200*s))+path([(10*s,-200*s),(150*s,-260*s),(90*s,-170*s)],GRN)
def face(s=1.0): return ell(400*s,380*s,RED,(0,0))+ell(360*s,340*s,CRM,(0,0))+ell(60*s,100*s,"#E8D29A",(0,0))+path([(-15*s,-25*s),(0,-55*s),(15*s,-25*s),(0,-5*s)],BRN2)+path([(-15*s,25*s),(0,55*s),(15*s,25*s),(0,5*s)],BRN2)
def brownface(s=1.0): return ell(360*s,340*s,BRN,(0,0))
def lemon(s=1.0): return ell(300*s,220*s,LEM,(0,0))+ell(50*s,40*s,LEM,(155*s,0))+ell(80*s,40*s,"#FFFFFF",(-60*s,-50*s),0.3)
def o2(s=1.0): return ell(70*s,70*s,CYN,(-30*s,0))+ell(70*s,70*s,CYN,(30*s,0))
def pac(s=1.0,c=ORG): return path([(0,0)]+[(math.cos(a)*70*s,math.sin(a)*70*s) for a in [i*math.pi/12 for i in range(3,22)]],c)
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.35,"value":0}]}})
layer("happle",shape(apple(1.5)),0,2.0,{"rotation":{"expression":"return 6*math.sin(time*7)"},"position":{"keyframes":[{"time":0,"value":[W/2,1150]}],"expression":SHK}},pos=(W/2,1150))
layer("hknife",shape(rr(40,420,"#D9E3EA",8,(0,0))+rr(50,180,"#3A2A1A",14,(0,-290))),0,2.1,{"position":{"keyframes":[{"time":0,"value":[W/2,560],"easing":"ease_in"},{"time":2.0,"value":[W/2,1180]}]}},pos=(W/2,560))
layer("flash2",{"kind":"color","color":CRM},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
for k,dx in enumerate([-1,1]):
    layer(f"hhalf{k}",shape(face(1.3)),2.0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1150],"easing":POP},{"time":0.5,"value":[W/2+dx*250,1150+dx*30]}],"expression":SHK},"rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.5,"value":dx*12}]}},pos=(W/2,1150))
    layer(f"hbr{k}",shape(brownface(1.3)),3.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":2.0,"value":0.75}]},"position":{"keyframes":[{"time":0,"value":[W/2+dx*250,1150+dx*30]}]},"rotation":{"keyframes":[{"time":0,"value":dx*12}]}},pos=(W/2+dx*250,1150))
HT("ht1","YOUR APPLE…",0,1.0,440,170,RED)
HT("ht2","TURNED BROWN?",1.0,2.0,440,150,WHT)
HT("ht3","SLICE!",2.0,3.4,440,220,YEL,0.6)
HT("ht4","IT'S NOT ROT",3.4,5.0,440,150,GRN,0.3)
# ---- A 5-14 cells / enzyme ----
T_("a0","YOU BROKE ITS CELLS",5.1,14.1,400,104,CRM,wrap=1000)
for i in range(9):
    cx=W/2-260+(i%3)*260; cy=760+(i//3)*230
    layer(f"acell{i}",shape(rr(220,200,"#C9E8A8",40,(0,0),0.35)+ring(220,200,GRN,8)),5.3+i*0.05,7.4,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1},{"time":1.8,"value":1,"easing":"ease_in"},{"time":2.1,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":1.8,"value":[1,1],"easing":"ease_out"},{"time":2.1,"value":[1.6,1.6]}]}},pos=(cx,cy))
layer("acrack",shape(line([(-420,-330),(-120,-60),(-200,60),(140,260),(60,380),(420,560)],RED,14)),6.8,7.5,{"opacity":fadeio(0.7,0.05,0.2)},pos=(W/2,900))
S_("apac",pac(1.6),7.6,14.1,(W/2-180,1000),{"scale":popin(6.5,0.3),"rotation":{"expression":"return 8*math.sin(time*8)"}})
T_("al1","PPO enzyme",8.0,14.1,1170,60,ORG,900,x=W/2-180,pop=False,wrap=500)
for k in range(4):
    S_(f"aph{k}",G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":46},{"type":"fill","color":YEL}]),10.0+k*0.2,14.1,(W/2+120+(k%2)*130,880+(k//2)*150),{"scale":popin(4.1-k*0.2,0.3)})
T_("al2","phenols",10.4,14.1,1170,60,YEL,900,x=W/2+190,pop=False,wrap=500)
T_("al3","polyphenol oxidase",11.4,14.1,1560,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- B 14.2-24 oxygen -> melanin ----
T_("b0","+ OXYGEN = BROWN",14.3,24.1,400,116,CYN,wrap=1000)
S_("bface",face(1.5),14.5,24.1,(W/2,1000),{"scale":popin(9.6,0.5)})
layer("bbrown",shape(brownface(1.5)),16.0,24.1,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":6.0,"value":0.85},{"time":7.7,"value":0.85,"easing":"ease_in"},{"time":8.1,"value":0}]}},pos=(W/2,1000))
for k in range(6):
    ang=k*math.pi/3
    layer(f"bo2{k}",shape(o2(0.9)),14.8+k*0.15,20.0,{"opacity":fadeio(5.2-k*0.15),"position":{"keyframes":[{"time":0,"value":[W/2+math.cos(ang)*520,1000+math.sin(ang)*520],"easing":"ease_in"},{"time":2.0,"value":[W/2+math.cos(ang)*170,1000+math.sin(ang)*160]}],"expression":"return value+Vec.v2(0,10*math.sin(time*5))"}},pos=(W/2,1000))
T_("bo2l","O₂ from the air",15.4,20.0,1430,64,CYN,900,pop=False,wrap=1000)
layer("bmel",txt("MELANIN",150,BRN,900,wrap=1000),20.0,24.1,{"opacity":fadeio(4.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]}},pos=(W/2,1440))
T_("b1","a cousin of the pigment in YOUR skin",21.2,24.1,1600,56,CRM,900,pop=False,wrap=1000)
# ---- C 24.2-34 minutes, safe ----
T_("c0","IT STARTS IN MINUTES",24.3,34.1,400,104,ORG,wrap=1000)
S_("cwatch",ell(320,320,WHT)+ring(320,320,ORG,16),24.5,29.8,(W/2,880),{"scale":popin(5.3,0.3)})
layer("chand",shape(rr(14,130,RED,7,(0,-65))),24.5,29.8,{"opacity":fadeio(5.3,0.3),"rotation":{"expression":"return time*240"}},pos=(W/2,880))
S_("cface",face(1.2),29.8,34.1,(W/2,920),{"scale":popin(4.3,0.4)})
layer("cbr",shape(brownface(1.2)),29.8,34.1,{"opacity":{"expression":"return 0.8"}},pos=(W/2,920))
layer("csafe",txt("STILL SAFE ✓",140,GRN,900,wrap=1000),30.0,34.1,{"opacity":fadeio(4.1,0.05),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-10},{"time":0.4,"value":-4}]}},pos=(W/2,1300))
T_("c1","not rot · just looks sad",31.4,34.1,1500,66,CRM,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("c2","oxidation starts fast",25.4,29.8,1260,66,WHT,900,pop=False,wrap=1000)
# ---- D 34.2-45.6 arctic apple ----
T_("d0","But wait… A NO-BROWN APPLE",34.3,45.7,400,88,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("d2015",txt("2015",200,YEL,900,wrap=1000),35.4,40.0,{"opacity":fadeio(4.6,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,800))
T_("d1","the US approved it",36.6,40.0,960,64,CRM,900,pop=False,wrap=1000)
S_("dsw",rr(300,140,"#2A4A3A",70,(0,0))+ring(300,140,WHT,8),39.0,45.7,(W/2-230,1180),{"scale":popin(6.7,0.3)})
layer("dknob",shape(ell(110,110,GRN)),39.0,45.7,{"opacity":fadeio(6.7),"position":{"keyframes":[{"time":0,"value":[W/2-160,1180]},{"time":1.4,"value":[W/2-160,1180],"easing":"ease_in_out"},{"time":1.8,"value":[W/2-300,1180]}]}},pos=(W/2-160,1180))
T_("dsl","browning genes: OFF",40.6,45.7,1330,60,RED,900,x=W/2-230,pop=False,wrap=520)
S_("dface",face(0.9),39.4,45.7,(W/2+250,1180),{"scale":popin(6.3,0.3)})
layer("darc",txt("ARCTIC APPLE",104,CYN,900,wrap=1000),42.4,45.7,{"opacity":fadeio(3.3,0.1),"scale":popin(3.3,0.4)},pos=(W/2,1560))
# ---- E 45.8-54.2 fix ----
T_("e0","NO SPECIAL APPLE?",45.9,54.3,400,110,GRN,wrap=1000)
S_("elem",lemon(1.3),46.6,54.3,(W/2-220,860),{"scale":popin(7.7,0.3),"rotation":{"expression":"return -20+6*math.sin(time*3)"}})
for k in range(4):
    layer(f"edrop{k}",shape(path([(0,-30),(20,10),(0,30),(-20,10)],LEM)),47.4+k*0.3,50.0,{"opacity":{"expression":"return 0.9"},"position":{"keyframes":[{"time":0,"value":[W/2-120,960]}],"expression":f"local p=(time%0.9)/0.9; return Vec.v2({W/2-120+k*30},960+p*260)"}},pos=(W/2-120,960))
S_("eface",face(0.9),46.8,54.3,(W/2+200,1180),{"scale":popin(7.5,0.3)})
T_("e1","LEMON: acid slows the enzyme",48.0,54.3,1450,66,LEM,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
S_("eglass",rr(160,200,CYN,24,(0,0),0.3)+rr(160,16,WHT,8,(0,-100),0.6),50.6,54.3,(W/2-330,1640),{"scale":popin(3.7,0.3)})
T_("e2","or cold water, away from air",50.8,54.3,1640,58,CYN,900,x=W/2+120,pop=False,wrap=620)
T_("e3","UW–Madison · Scientific American · Nature Biotech",52.6,54.3,1820,34,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Your apple slice…",54.5,60,430,100,WHT,wrap=1040)
T_("o2","ISN'T GOING BAD.",55.6,60,660,140,RED,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,930,48,CYN,800,pop=False)
S_("oapple",apple(1.2),54.8,60,(W/2,1350),{"scale":popin(5.2,0.3),"rotation":{"expression":"return 5*math.sin(time*3)"}})
layer("ocrunch",txt("CRUNCH!",140,YEL,900,wrap=900),59.2,60,{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=(W/2,1720))

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0C2F21"},"layers":L}
json.dump(scene,open("ep60/scene.json","w")); print(len(L))
