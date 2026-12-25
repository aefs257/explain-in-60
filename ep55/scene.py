import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/04c63fb2-00d1-48d1-a288-361b5fe0e87f.m4a"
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
NAVY="#140404"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE8FF"; GRY="#E8C9B8"; GRN="#5BE38A"; RED="#FF4D4D"; ORG="#FFA24D"; DRK="#140404"; CRM="#FFF4D6"; KRN="#F2A23A"; BLU="#5FB8FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#4A0E0E"},{"offset":0.55,"color":"#250606"},{"offset":1,"color":"#120303"}]}]}
layer("bg",bg,0,T)
random.seed(55)
for i in range(12):
    x=random.randint(40,1040); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"crumb{i}",shape(ell(22,18,CRM,(0,0))+ell(16,14,CRM,(10,-6))),0,T,{"opacity":{"expression":f"return 0.08+0.14*math.max(0,math.sin(time*1.2+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(5*math.sin(time+{ph:.2f}),(time*20+{ph*40:.0f})%150)"}},pos=(x,y))
def kernel(s=1.0,water=False):
    it=ell(170*s,220*s,KRN,(0,0))+ell(110*s,150*s,"#FFC266",(-15*s,-20*s),0.7)+ell(60*s,50*s,"#8A4A1A",(0,95*s))
    if water: it+=ell(70*s,90*s,BLU,(10*s,10*s),0.85)
    return it
def popped(s=1.0):
    return (ell(180*s,160*s,CRM,(0,0))+ell(140*s,130*s,CRM,(-90*s,-40*s))+ell(140*s,130*s,CRM,(90*s,-30*s))+ell(120*s,110*s,CRM,(-50*s,70*s))
      +ell(120*s,110*s,CRM,(60*s,70*s))+ell(110*s,100*s,"#FFFFFF",(0,-80*s))+ell(60*s,40*s,KRN,(20*s,110*s)))
def bucket(s=1.0):
    it=path([(-170*s,-150*s),(170*s,-150*s),(130*s,220*s),(-130*s,220*s)],WHT)
    for k in range(4): it+=path([(-170*s+k*85*s+20*s,-150*s),(-170*s+k*85*s+62*s,-150*s),(-130*s+k*65*s+40*s,220*s),(-130*s+k*65*s+12*s,220*s)],RED)
    return [{"type":"group","contents":list(reversed(popped(0.75*s))),"position":[0,-170*s]}]+it
SHK="local k=math.max(0,0.5-time)*30+math.min(1,time/2)*12*(time<2.0 and 1 or 0); return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":ORG},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1150)
layer("hkern",shape(kernel(1.6)),0,2.05,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":POP},{"time":0.3,"value":[1,1]},{"time":1.9,"value":[1.25,1.15],"easing":"ease_in"},{"time":2.05,"value":[1.4,1.3]}]}},pos=CC)
layer("hpress",txt("PRESSURE ↑",64,RED,900,wrap=600),0.3,2.0,{"opacity":fadeio(1.7,0.1,0.1),"scale":{"expression":"local s=1+0.08*math.sin(time*14); return Vec.v2(s,s)"}},pos=(W/2,1450))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hpop",shape(popped(1.6)),2.0,5.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":"local d=time; return value+Vec.v2(0,-260*math.sin(math.min(d,0.6)/0.6*math.pi))"},"rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.6,"value":360}]},"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
random.seed(551)
for k in range(10):
    a=random.uniform(0,2*math.pi); r=random.uniform(450,700)
    tx=W/2+math.cos(a)*r; ty=1150+math.sin(a)*r*0.9
    layer(f"hfly{k}",shape(popped(0.35)),2.0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1150],"easing":"ease_out"},{"time":0.5,"value":[tx,ty]}]},"rotation":{"expression":f"return time*{random.choice([-200,200])}"},"opacity":fadeio(3,0.02,0.5)},pos=(W/2,1150))
HT("ht1","POP!",0,1.0,440,200,YEL)
HT("ht2","A TINY BOMB?",1.0,2.0,440,150,WHT)
HT("ht3","BANG!",2.0,3.4,440,200,ORG,0.6)
HT("ht4","IT'S NOT THE SHELL",3.4,5.0,440,120,CYN,0.3)
# ---- A 5-14 water inside ----
T_("a0","INSIDE EVERY KERNEL",5.1,14.1,400,100,YEL,wrap=1000)
S_("akern",kernel(2.6,True),5.4,14.1,(W/2,960),{"scale":popin(8.7,0.3)})
T_("aw","WATER",6.4,14.1,990,56,WHT,900,x=W/2+30,pop=False)
layer("a14",txt("~14%",200,CYN,900,wrap=1000),7.6,14.1,{"opacity":fadeio(6.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-4}]}},pos=(W/2,1440))
T_("a1","of its weight is water",8.6,14.1,1600,60,WHT,900,pop=False)
S_("ashell",ring(470,580,ORG,16),10.6,14.1,(W/2,960),{"scale":popin(3.5,0.3)})
T_("a2","sealed in a WATERPROOF shell",10.8,14.1,1720,54,ORG,900,pop=False,wrap=1000)
# ---- B 14.2-24 steam & pressure ----
T_("b0","HEAT → STEAM → PRESSURE",14.3,24.1,400,88,ORG,wrap=1000)
S_("bkern",kernel(2.2),14.6,24.1,(W/2-170,960),{"scale":popin(9.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-170,960]}],"expression":"local k=math.min(1,time/9)*10; return value+Vec.v2(k*math.sin(time*80),k*math.cos(time*70))"}})
for i in range(5):
    layer(f"bst{i}",shape(ring(50,50,WHT,6)),15.6+i*0.3,24.1,{"opacity":{"expression":f"local p=((time+{i*0.25})%1.2)/1.2; return 0.9-p*0.7"},"scale":{"expression":f"local p=((time+{i*0.25})%1.2)/1.2; local s=0.4+p*1.2; return Vec.v2(s,s)"}},pos=(W/2-220+(i%3)*50,920+(i//3)*70))
for k in range(4):
    layer(f"bfl{k}",shape(path([(0,-70),(35,10),(0,40),(-35,10)],ORG if k%2 else RED)),14.8,24.1,{"opacity":fadeio(9.3,0.3),"scale":{"expression":f"local s=0.8+0.25*math.sin(time*12+{k}); return Vec.v2(1,s)"}},pos=(W/2-290+k*80,1250))
S_("bgauge",ell(300,300,"#2A0808",(0,0))+ring(300,300,WHT,12),16.0,24.1,(W/2+250,900),{"scale":popin(8.1,0.3)})
layer("bneedle",shape(rr(14,120,RED,7,(0,-55))),16.0,24.1,{"opacity":fadeio(8.1,0.3),"rotation":{"keyframes":[{"time":0,"value":-120,"easing":"ease_in"},{"time":6.5,"value":110}],"expression":"return value+(time>6 and 6*math.sin(time*60) or 0)"}},pos=(W/2+250,900))
T_("b1","steam TRAPPED",16.4,24.1,1400,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
layer("b180",txt("180°C",180,YEL,900,wrap=1000),20.6,24.1,{"opacity":fadeio(3.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":3}]}},pos=(W/2,1590))
# ---- C 24.2-34 bang ----
layer("cflash",{"kind":"color","color":WHT},25.0,25.4,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.4,"value":0}]}})
T_("c0","BANG! IT BURSTS",24.3,34.1,400,110,YEL,wrap=1000)
layer("ckern",shape(kernel(2.2)),24.4,25.05,{"position":{"keyframes":[{"time":0,"value":[W/2,1000]}],"expression":"return value+Vec.v2(14*math.sin(time*90),14*math.cos(time*70))"}},pos=(W/2,1000))
layer("cpop",shape(popped(1.6)),25.0,34.1,{"opacity":fadeio(9.1,0.02),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":[W/2,1000]}],"expression":"local d=time-4.4; local j=0; if d>0 and d<0.7 then j=-180*math.sin(d/0.7*math.pi) end; return value+Vec.v2(0,j)"},"rotation":{"expression":"local d=time-4.4; if d>0 and d<0.7 then return d/0.7*360 end; return 0"}},pos=(W/2,1000))
T_("c1","starch puffs into FOAM",26.6,34.1,1340,64,CRM,900,anim=[{"preset":"word_lift"}],pop=False)
T_("c2","…and sets instantly",28.0,34.1,1450,58,WHT,900,pop=False)
T_("c3","jumps ~1 cm!",29.6,34.1,1600,90,ORG,900)
# ---- D 34.2-45.6 sound ----
T_("d0","But wait… THE POP SOUND?",34.3,45.7,400,88,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dcam",rr(300,200,"#2A2A2A",30,(0,0))+ell(150,150,"#111111",(0,0))+ell(100,100,BLU,(0,0),0.8)+rr(80,40,"#2A2A2A",10,(-90,-115))+ell(30,30,RED,(110,-60)),35.0,45.7,(W/2-230,880),{"scale":popin(10.7,0.3)})
T_("dcl","HIGH-SPEED CAMERA",35.6,45.7,1040,40,GRY,900,x=W/2-230,pop=False,wrap=420)
S_("dkern",kernel(1.4),36.4,39.6,(W/2+230,880),{"scale":popin(3.2,0.3)})
T_("dx","NOT the shell cracking",37.6,45.7,1250,64,RED,900,anim=[{"preset":"word_lift"}],pop=False)
layer("dpop",shape(popped(1.0)),39.6,45.7,{"opacity":fadeio(6.1,0.02),"scale":popin(6.1,0.2)},pos=(W/2+230,880))
for i in range(4):
    layer(f"dsteam{i}",shape(ring(70,70,WHT,8)),40.4+i*0.2,45.7,{"opacity":{"expression":f"local p=((time+{i*0.3})%1.2)/1.2; return 1-p"},"position":{"keyframes":[{"time":0,"value":[W/2+230+(i-1.5)*50,800]}],"expression":f"local p=((time+{i*0.3})%1.2)/1.2; return value-Vec.v2(0,p*220)"},"scale":{"expression":f"local p=((time+{i*0.3})%1.2)/1.2; local s=0.5+p; return Vec.v2(s,s)"}},pos=(W/2+230,800))
T_("d2","STEAM rushing out",40.6,45.7,1380,84,CYN,900)
T_("d3","the likely source of the pop",41.8,45.7,1500,50,WHT,800,pop=False,wrap=1000)
T_("d4","Virot & Ponomarenko, J. R. Soc. Interface 2015",43.4,45.7,1620,34,GRY,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 duds ----
T_("e0","THE ONES THAT NEVER POP",45.9,54.3,400,94,ORG,wrap=1000)
S_("ekern",kernel(2.4),46.4,54.3,(W/2,960),{"scale":popin(7.9,0.3)})
layer("ecrack",shape(line([(-20,-110),(20,-60),(-10,-20),(30,30)],"#3A1A0A",10)),47.8,54.3,{"opacity":fadeio(6.5,0.1),"scale":popin(6.5,0.3)},pos=(W/2,960))
for i in range(5):
    layer(f"eleak{i}",shape(ring(36,36,WHT,5)),48.2+i*0.25,54.3,{"opacity":{"expression":f"local p=((time+{i*0.25})%1.3)/1.3; return 0.9-p*0.9"},"position":{"keyframes":[{"time":0,"value":[W/2+40,880]}],"expression":f"local p=((time+{i*0.25})%1.3)/1.3; return value+Vec.v2(p*160,-p*200)"}},pos=(W/2+40,880))
T_("e1","tiny CRACKS or weak spots",48.4,54.3,1360,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e2","steam LEAKS → no pressure",50.0,54.3,1480,62,CYN,900,pop=False,wrap=1000)
T_("e3","→ no pop",51.6,54.3,1610,90,RED,900)
# ---- OUT ----
T_("o1","Your popcorn is a",54.5,60,470,90,WHT,wrap=1040)
T_("o2","TINY PRESSURE COOKER",55.4,60,640,104,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,800,48,CYN,800,pop=False)
S_("obuck",bucket(1.3),54.8,60,(W/2,1360),{"scale":popin(5.2,0.3)})
for k in range(6):
    layer(f"ofly{k}",shape(popped(0.3)),58.4+k*0.12,60,{"position":{"keyframes":[{"time":0,"value":[W/2+(k-2.5)*40,1170],"easing":"ease_out"},{"time":0.4,"value":[W/2+(k-2.5)*120,980]},{"time":1.2,"value":[W/2+(k-2.5)*160,1150]}]},"rotation":{"expression":"return time*240"}},pos=(W/2,1170))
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
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#250606"},"layers":L}
json.dump(scene,open("ep55/scene.json","w")); print(len(L))
