import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f5dc57a0-0303-44b3-9928-7770d9d8e5ea.m4a"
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
NAVY="#1C0A0A"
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

YEL="#FFE066"; WHT="#FFFFFF"; CYN="#8FE3FF"; GRY="#E0C6C0"; GRN="#7BEFA0"; RED="#FF4D5E"; ORG="#FF9F45"; PUR="#C9A0FF"; PNK="#FF9FB8"; SKIN="#F2B48C"; DRK="#1C0A0A"; TRK="#C2412D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#6A2418"},{"offset":0.55,"color":"#3B1414"},{"offset":1,"color":"#160707"}]}]}
layer("bg",bg,0,T)
for k in range(4):
    layer(f"lane{k}",shape(rr(1200,8,WHT,4,(0,0),0.12)),0,T,{"position":{"keyframes":[{"time":0,"value":[W/2,1700+k*60]}],"expression":"return value-Vec.v2((time*600)%120,0)"}},pos=(W/2,1700+k*60))
def runner(s=1.0,c=SKIN): return ell(140*s,140*s,c,(20*s,-300*s))+rr(130*s,300*s,c,60*s,(0,-90*s))+line([(0,40*s),(-90*s,200*s),(-40*s,340*s)],c,50*s)+line([(0,40*s),(100*s,170*s),(180*s,300*s)],c,50*s)+line([(-10*s,-170*s),(-110*s,-80*s),(-60*s,10*s)],c,40*s)+line([(10*s,-170*s),(110*s,-110*s),(170*s,-200*s)],c,40*s)
def ribs(s=1.0,c=WHT): return [x for k in range(4) for x in line([(-160*s,-120*s+k*60*s),(0,-150*s+k*60*s),(160*s,-120*s+k*60*s)],c,12*s)]
def torso(s=1.0): return rr(420*s,620*s,SKIN,180*s,(0,0),0.9)
def lining(s=1.0,c=PNK): return ring(340*s,380*s,c,16*s,(0,80*s))
def diaphragm(s=1.0,c=ORG): return line([(-190*s,0),(-120*s,-60*s),(0,-90*s),(120*s,-60*s),(190*s,0)],c,18*s)
def bolt(s=1.0,c=YEL): return path([(0,-90*s),(40*s,-10*s),(10*s,-10*s),(30*s,90*s),(-40*s,0),(-10*s,0)],c)
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
BOB="return value+Vec.v2(0,-30*math.abs(math.sin(time*7)))"
# ---- HOOK ----
layer("flash",{"kind":"color","color":RED},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.35,"value":0}]}})
layer("hrun",shape(runner(1.3)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1200]}],"expression":"local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),-30*math.abs(math.sin(time*7))+k*math.cos(time*77))"},"rotation":{"keyframes":[{"time":0,"value":0},{"time":1.95,"value":0,"easing":POP},{"time":2.2,"value":12}]}},pos=(W/2,1200))
layer("hbolt",shape(bolt(1.4)),2.0,5.0,{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.25,"value":[1.2,1.2]},{"time":0.5,"value":[1,1]}],"expression":"local s=1+0.1*math.sin(time*20); return value*s"}},pos=(W/2+90,1120))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","RUNNING…",0,1.0,420,170,ORG)
HT("ht2","FEELING GOOD…",1.0,2.0,420,140,WHT)
HT("ht3","OUCH!",2.0,3.4,420,220,RED,0.7)
HT("ht4","BUT WHY?!",3.4,5.0,420,170,YEL,0.3)
# ---- A 5-14 ----
T_("a0","THE SIDE STITCH",5.1,14.1,400,110,ORG,wrap=1000)
S_("arib",torso(1.1)+ribs(1.1),5.3,14.1,(W/2,880),{"scale":popin(8.8,0.3)})
layer("abolt",shape(bolt(0.8)),5.8,14.1,{"opacity":{"expression":"return (math.floor(time*5)%2==0) and 1 or 0.4"},"scale":popin(8.3,0.3)},pos=(W/2+130,1000))
T_("a1","sharp pain under your ribs",6.8,14.1,1260,66,WHT,900,pop=False,wrap=1000)
layer("a70",txt("70%",230,YEL,900,wrap=1000),9.0,14.1,{"opacity":fadeio(5.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1480))
T_("a2","of runners · in the past year",10.2,14.1,1680,58,GRY,800,pop=False,wrap=1000)
# ---- B 14.2-24 diaphragm ----
T_("b0","OLD IDEA: DIAPHRAGM CRAMP",14.3,24.1,400,92,CYN,wrap=1000)
S_("btor",torso(1.1)+ribs(1.1,"#FFE6DC"),14.5,24.1,(W/2,900),{"scale":popin(9.6,0.3)})
layer("bdia",shape(diaphragm(1.3)),15.2,24.1,{"opacity":fadeio(8.9),"scale":{"expression":"local s=1+0.12*math.sin(time*6); return Vec.v2(1,s)"}},pos=(W/2,980))
T_("b1","from hard breathing",16.5,24.1,1300,66,WHT,900,pop=False,wrap=1000)
layer("bx",txt("X",380,RED,900),20.0,24.1,{"opacity":fadeio(4.1,0.05),"scale":popin(4.1,0.3)},pos=(W/2,920))
T_("b2","newer research doesn't back it up",20.3,24.1,1500,64,RED,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- C 24.2-34 lining ----
T_("c0","LEADING IDEA:",24.3,34.1,400,110,GRN,wrap=1000)
T_("c0b","THE BELLY LINING",25.0,34.1,530,96,PNK,wrap=1000)
layer("ctor",shape(torso(1.1)),25.3,34.1,{"opacity":fadeio(8.8),"position":{"keyframes":[{"time":0,"value":[W/2,1000]}],"expression":BOB}},pos=(W/2,1000))
layer("clin",shape(lining(1.1)),25.8,34.1,{"opacity":{"expression":"return 0.6+0.4*math.sin(time*14)"},"position":{"keyframes":[{"time":0,"value":[W/2,1000]}],"expression":"return value+Vec.v2(8*math.sin(time*20),-30*math.abs(math.sin(time*7)))"}},pos=(W/2,1000))
T_("c1","rubbed & irritated",28.0,34.1,1460,76,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("c2","as everything bounces (might!)",30.0,34.1,1590,60,GRY,800,pop=False,wrap=1000)
# ---- D 34.2-45.6 shoulder ----
T_("d0","BUT WAIT… YOUR SHOULDER?!",34.3,45.7,400,92,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dtor",torso(1.2)+ell(200,140,SKIN,(-260,-300),0.9),35.0,45.7,(W/2+60,1050),{"scale":popin(10.7,0.3)})
layer("dsh",shape(bolt(0.7)),37.0,45.7,{"opacity":{"expression":"return (math.floor(time*5)%2==0) and 1 or 0.3"},"scale":popin(8.7,0.3)},pos=(W/2-200,750))
T_("d1","shoulder-tip pain",37.2,45.7,560,70,YEL,900,pop=False,wrap=1000)
S_("dnerve",line([(-200,-300),(-120,-150),(-40,-20),(0,60)],CYN,14),40.0,45.7,(W/2+60,1050),{"scale":popin(5.7,0.3),"opacity":{"expression":"return 0.6+0.4*math.sin(time*10)"}})
layer("dner",txt("SHARED NERVE",110,CYN,900,wrap=1000),41.0,45.7,{"opacity":fadeio(4.7,0.1),"scale":popin(4.7,0.4)},pos=(W/2,1550))
T_("d3","Morton & Callister, Sports Medicine (2015)",42.6,45.7,1720,38,GRY,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 fix ----
T_("e0","THE FIX",45.9,54.3,400,130,GRN,wrap=1000)
for k,(t,c) in enumerate([("SLOW DOWN",WHT),("BREATHE DEEP",CYN),("PRESS + BEND",YEL)]):
    layer(f"efx{k}",txt(f"{k+1}. {t}",92,c,900,wrap=1000),46.4+k*1.2,54.3,{"opacity":fadeio(7.9-k*1.2,0.1),"scale":popin(7.9-k*1.2,0.4)},pos=(W/2,700+k*170))
layer("e2h",txt("NO BIG MEAL 2 HRS BEFORE",80,ORG,900,wrap=1000),51.0,54.3,{"opacity":fadeio(3.3,0.05),"scale":popin(3.3,0.4)},pos=(W/2,1300))
S_("erun",runner(0.6),49.0,54.3,(W/2,1620),{"scale":popin(5.3,0.3)})
T_("e4","Sports Medicine · UCLA Health · GoodRx",52.6,54.3,1820,34,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Now you know why you get…",54.5,60,420,72,WHT,wrap=1040)
T_("o2","A STITCH WHEN YOU RUN.",55.4,60,640,110,ORG,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,900,48,YEL,800,pop=False)
layer("orun",shape(runner(1.0)),54.8,60,{"opacity":fadeio(5.2,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1350]}],"expression":BOB}},pos=(W/2,1350))
layer("obolt",shape(bolt(0.8)),58.6,60,{"scale":popin(1.4,0.2)},pos=(W/2+80,1290))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#3B1414"},"layers":L}
json.dump(scene,open("ep64/scene.json","w")); print(len(L))
