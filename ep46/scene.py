import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/8f7ee64a-6eb3-4d85-9fa9-34c81b5ffe1b.m4a"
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
NAVY="#06140F"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE0FF"; GRY="#B8C4CC"; MNT="#6FF0B0"; GRN="#5BD38A"; BRN="#7A5232"; SOIL="#4A3220"; DRK="#0A1A14"; CLD="#8796A3"; SKN="#F2C29B"; PNK="#FF8FB0"; ORG="#FFA24D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0D1F2A"},{"offset":0.6,"color":"#1C3B38"},{"offset":1,"color":"#4A3A26"}]}]}
layer("bg",bg,0,T)
def cloud(s=1.0,c=CLD):
    return ell(380*s,240*s,c,(0,0))+ell(280*s,200*s,c,(-200*s,50*s))+ell(300*s,210*s,c,(210*s,40*s))+rr(700*s,140*s,c,70*s,(0,90*s))
def bolt(s=1.0,c=YEL):
    return path([(20*s,-200*s),(-80*s,20*s),(0,20*s),(-40*s,200*s),(90*s,-40*s),(10*s,-40*s),(60*s,-200*s)],c)
def drop(s=1.0,c=CYN):
    return path([(0,-60*s),(-34*s,10*s),(-30*s,30*s),(-15*s,44*s),(0,48*s),(15*s,44*s),(30*s,30*s),(34*s,10*s)],c)
def rainfield(id,s,e,x0,x1,y0,y1,n=14,spd=1.0,c=CYN,ln=60,seed=1):
    d=snap(e)-snap(s); rnd=random.Random(seed)
    for i in range(n):
        x=rnd.uniform(x0,x1); ph=rnd.uniform(0,1); per=rnd.uniform(0.7,1.0)/spd
        layer(f"{id}{i}",shape(rr(8,ln,c,4,(0,0),0.85)),s,e,{"opacity":fadeio(d,0.15,0.2),"position":{"keyframes":[{"time":0,"value":[x,y0]}],
            "expression":f"local p=((time/{per:.2f})+{ph:.2f})%1; return value+Vec.v2(-p*40,p*{y1-y0})"},"rotation":{"keyframes":[{"time":0,"value":8}]}},pos=(x,y0))
def soil(w=900,h=260):
    it=rr(w,h,SOIL,30,(0,0))+rr(w,40,BRN,20,(0,-h/2+20))
    rnd=random.Random(7)
    for k in range(14): it+=ell(rnd.randint(16,30),rnd.randint(12,20),"#6A4A30",(rnd.uniform(-w/2+40,w/2-40),rnd.uniform(-h/2+60,h/2-30)))
    return it
def face(s=1.0):
    return ell(300*s,340*s,SKN,(0,0))+path([(130*s,-30*s),(200*s,60*s),(130*s,80*s)],SKN)+ell(30*s,30*s,DRK,(40*s,-60*s))+line([(20*s,120*s),(90*s,120*s)],DRK,10*s)
def waves(id,s,e,pos,c=MNT,sc=1.0,flip=1):
    d=snap(e)-snap(s)
    for k in range(3):
        pts=[(flip*(-160+j*40)*sc,(math.sin(j*1.3)*22-k*50)*sc) for j in range(9)]
        layer(f"{id}{k}",shape(line(pts,c,10*sc)),s+k*0.2,e,{"opacity":{"expression":f"local p=((time+{k*0.5})%1.5)/1.5; return math.sin(p*3.14)"},"position":{"keyframes":[{"time":0,"value":list(pos)}],"expression":f"local p=((time+{k*0.5})%1.5)/1.5; return value+Vec.v2({-flip}*p*120,0)"}},pos=pos)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hcloud",shape(cloud(1.15)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2,840]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=(W/2,840))
rainfield("hr",0,5.0,140,940,980,1500,16,1.3,seed=46)
S_("hface",face(1.0),0,5.0,(W/2-260,1560),{"position":{"keyframes":[{"time":0,"value":[W/2-260,1560]}],"expression":SHK}},fi=0.01)
waves("hw",0.2,5.0,(W/2+120,1540),MNT,1.0,-1)
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hbolt",shape(bolt(1.5)),2.0,3.6,{"opacity":fadeio(1.6,0.02,0.3),"scale":{"keyframes":[{"time":0,"value":[0.4,1.6],"easing":"ease_out"},{"time":0.15,"value":[1,1]}]},"rotation":{"expression":"return 4*math.sin(time*60)"}},pos=(W/2+180,1140))
HT_=None
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,440))
HT("ht1","SMELL THAT?",0,1.0,440,170,MNT)
HT("ht2","RAIN IS COMING",1.0,2.0,440,140,WHT)
HT("ht3","IT'S NOT THE RAIN",2.0,3.4,440,130,YEL)
HT("ht4","SO WHAT IS IT?",3.4,5.0,440,140,CYN,0.3)
# ---- A 5-14 petrichor ----
T_("a0","IT HAS A NAME",5.1,14.1,400,96,CYN)
T_("a1","PETRICHOR",5.8,14.1,620,150,MNT)
layer("a64",txt("1964",170,YEL,900,wrap=600),7.6,14.1,{"opacity":fadeio(6.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-300,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,880))
T_("a2","named by Australian scientists",8.2,14.1,1010,44,GRY,800,pop=False)
S_("arock",path([(-260,60),(-200,-60),(-60,-120),(120,-100),(250,-20),(270,70),(-270,80)],"#7C8790")+path([(-120,-40),(-40,-80),(40,-60)],"#9AA5AD"),10.0,14.1,(W/2-180,1420),{"scale":popin(4.1,0.3)})
S_("adrop",drop(1.6,"#C9304A"),10.6,14.1,(W/2+250,1400),{"scale":popin(3.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+250,1400]}],"expression":BOB}})
T_("a3","petra = STONE",11.0,14.1,1620,50,GRY,900,x=W/2-240,pop=False,wrap=460)
T_("a4","ichor = BLOOD",11.4,14.1,1620,50,PNK,900,x=W/2+250,pop=False,wrap=460)
T_("a5","\"blood of the stone\"",12.2,14.1,1760,52,WHT,800,pop=False)
# ---- B 14.2-24 geosmin ----
T_("b0","SOIL BACTERIA",14.3,24.1,400,110,GRN)
S_("bsoil",soil(),14.6,24.1,(W/2,1060),{"scale":popin(9.5,0.3)})
rnd=random.Random(3)
for i in range(10):
    x=rnd.uniform(-380,380); y=rnd.uniform(-60,100)
    layer(f"bb{i}",shape(rr(56,22,GRN,11,(0,0))),15.0+i*0.12,24.1,{"opacity":fadeio(9.1-i*0.12,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+x,1060+y]}],"expression":f"return value+Vec.v2(10*math.sin(time*3+{i}),6*math.cos(time*4+{i}))"},"rotation":{"expression":f"return 25*math.sin(time*2+{i})"}},pos=(W/2+x,1060+y))
for i in range(7):
    x=rnd.uniform(-350,350)
    layer(f"bg{i}",shape(ell(26,26,MNT,(0,0),0.8)),16.5+i*0.25,24.1,{"opacity":{"expression":f"local p=((time+{i*0.3})%2)/2; return 1-p"},"position":{"keyframes":[{"time":0,"value":[W/2+x,940]}],"expression":f"local p=((time+{i*0.3})%2)/2; return value+Vec.v2(20*math.sin(p*9),-p*320)"}},pos=(W/2+x,940))
T_("b1","GEOSMIN",17.0,24.1,700,110,MNT)
layer("b5",txt("5",260,YEL,900,wrap=400),19.4,24.1,{"opacity":fadeio(4.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.7,"value":0}]}},pos=(W/2-300,1460))
T_("b2","parts per TRILLION",19.8,24.1,1430,70,WHT,900,x=W/2+130,pop=False,wrap=620)
T_("b3","some noses can detect it",20.6,24.1,1560,46,GRY,800,x=W/2+130,pop=False,wrap=620)
# ---- C 24.2-34 MIT raindrops ----
T_("c0","MIT FILMED RAINDROPS",24.3,34.1,400,96,CYN,wrap=1000)
S_("csoil",soil(900,220),24.6,34.1,(W/2,1460),{"scale":popin(9.5,0.3)})
layer("cdrop",shape(drop(2.4)),25.0,27.4,{"opacity":fadeio(2.4,0.1,0.15),"position":{"keyframes":[{"time":0,"value":[W/2,650],"easing":"ease_in"},{"time":2.2,"value":[W/2,1290]}]}},pos=(W/2,650))
S_("csplash",ell(420,120,CYN,(0,0),0.85),27.3,34.1,(W/2,1320),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[1,1]}]}})
for i in range(9):
    x=-160+i*40
    layer(f"cbub{i}",shape(ring(36,36,WHT,5)),27.6+i*0.12,34.1,{"opacity":{"expression":f"local p=((time+{i*0.17})%1.6)/1.6; return 1-p*p"},"position":{"keyframes":[{"time":0,"value":[W/2+x,1300]}],"expression":f"local p=((time+{i*0.17})%1.6)/1.6; return value+Vec.v2({x*0.6}*p,-p*460)"},"scale":{"expression":f"local p=((time+{i*0.17})%1.6)/1.6; local s=0.6+p*0.8; return Vec.v2(s,s)"}},pos=(W/2+x,1300))
T_("c1","tiny bubbles POP",28.2,34.1,760,80,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("c2","like CHAMPAGNE",29.6,34.1,880,72,YEL,900,pop=False)
T_("c3","the mist might carry the scent",31.4,34.1,1720,50,MNT,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 ozone ----
T_("d0","But wait… BEFORE THE STORM?",34.3,44.6,400,86,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dcloud",cloud(1.0,"#5E6B78"),35.0,44.6,(W/2,800),{"scale":popin(9.6,0.3)})
layer("dbolt",shape(bolt(1.2)),37.5,44.6,{"opacity":{"expression":"local p=time%1.4; return (p<0.15 or (p>0.25 and p<0.35)) and 1 or 0.25"},"rotation":{"keyframes":[{"time":0,"value":8}]}},pos=(W/2-60,1080))
layer("dfl",{"kind":"color","color":WHT},37.5,37.9,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.4,"value":0}]}})
for k,(ox,oy) in enumerate([(-70,0),(70,0),(0,-100)]):
    S_(f"do{k}",ell(110,110,CYN,(0,0))+ell(40,40,WHT,(-18,-18),0.5),38.6+k*0.2,44.6,(W/2+250+ox,1350+oy),{"scale":popin(6-k*0.2,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+250+ox,1350+oy]}],"expression":BOB}})
T_("d1","OZONE",39.0,44.6,1530,110,CYN,x=W/2+250,wrap=500)
T_("d2","made by lightning",40.0,44.6,1650,48,WHT,800,x=W/2+250,pop=False,wrap=500)
for i in range(4):
    layer(f"dwd{i}",shape(line([(-120,0),(0,-14),(120,0)],GRY,8)),40.8+i*0.15,44.6,{"opacity":{"expression":f"local p=((time+{i*0.3})%1.2)/1.2; return math.sin(p*3.14)"},"position":{"keyframes":[{"time":0,"value":[W/2-330,1300+i*70]}],"expression":f"local p=((time+{i*0.3})%1.2)/1.2; return value+Vec.v2(p*260,0)"}},pos=(W/2-330,1300+i*70))
T_("d3","pushed ahead by WIND →",41.4,44.6,1800,54,GRY,900,pop=False)
# ---- E 44.7-53.5 light vs heavy ----
T_("e0","LIGHT RAIN WINS?",44.8,53.6,400,110,MNT)
for k,(x,lbl,c,n,sp) in enumerate([(W/2-250,"gentle",MNT,5,0.8),(W/2+250,"downpour",GRY,16,2.2)]):
    S_(f"ep{k}",rr(460,860,"#122A2A",50,(0,0))+G([{"type":"rect","size":[460,860],"roundness":50},{"type":"stroke","color":c,"width":8}]),45.3+k*0.4,53.6,(x,1130),{"scale":popin(8.3-k*0.4,0.3)})
    T_(f"el{k}",lbl,45.5+k*0.4,53.6,780,60,c,900,x=x,pop=False,wrap=420)
    rainfield(f"er{k}",46.0+k*0.4,53.6,x-170,x+170,880,1320,n,sp,c=CYN if k==0 else GRY,ln=40 if k==0 else 80,seed=10+k)
    S_(f"es{k}",rr(400,90,SOIL,20,(0,0))+rr(400,24,BRN,12,(0,-33)),45.8+k*0.4,53.6,(x,1420))
for i in range(5):
    x=W/2-250-100+i*50
    layer(f"ebub{i}",shape(ring(30,30,WHT,5)),47.5+i*0.15,53.6,{"opacity":{"expression":f"local p=((time+{i*0.3})%1.5)/1.5; return 1-p"},"position":{"keyframes":[{"time":0,"value":[x,1370]}],"expression":f"local p=((time+{i*0.3})%1.5)/1.5; return value+Vec.v2(0,-p*300)"}},pos=(x,1370))
T_("e1","MORE scent",48.6,53.6,1650,60,MNT,900,x=W/2-250,pop=False,wrap=420)
T_("e2","too fast to bubble",49.6,53.6,1650,48,GRY,900,x=W/2+250,pop=False,wrap=420)
T_("e3","(might smell stronger)",50.6,53.6,1770,46,WHT,800,pop=False)
# ---- OUT ----
T_("o1","Smell the rain coming?",53.8,60,470,70,WHT,wrap=1040)
T_("o2","It's NOT the rain.",55.0,60,640,96,MNT,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,CYN,800,pop=False)
S_("ocloud",cloud(0.8),54.0,60,(W/2,1150),{"scale":popin(6,0.3)})
rainfield("or",54.3,60,240,840,1260,1560,10,1.0,seed=99)
S_("osoil",soil(800,180),54.2,60,(W/2,1660),{"scale":popin(5.8,0.3)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0D1F2A"},"layers":L}
json.dump(scene,open("ep46/scene.json","w")); print(len(L))
