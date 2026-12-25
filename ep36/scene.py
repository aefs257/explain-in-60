import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9ccd9dbc-062e-408b-baed-4efa45fdef1d.m4a"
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
NAVY="#04191A"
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

CRM="#F5E6CC"; COF="#6F4E37"; COFD="#4A3222"; ORG="#FF9A3C"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF4D5E"; GRN="#4ADE80"; MNT="#5EF2C8"; PNK="#FF8FB1"; CYN="#4FE3FF"; GRY="#A8C4C0"; DK="#0D3333"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#13605E"},{"offset":1,"color":"#031414"}]}]}
layer("bg",bg,0,T)
random.seed(36)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,CRM,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.3*math.max(0,math.sin(time*1.9+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def mug(s=1.0,c=CRM,label=None):
    it=ring(160*s,170*s,c,34*s,(190*s,10*s))+rr(320*s,360*s,c,50*s,(0,0))+ell(280*s,60*s,COF,(0,-160*s))
    return it
def steam(s=1.0): return line([(0,0),(20*s,-40*s),(0,-80*s),(20*s,-120*s)],WHT,10*s)
def torso(s=1.0): return rr(560*s,760*s,"#2E7A74",200*s,(0,0),0.55)+G([{"type":"rect","size":[560*s,760*s],"roundness":200*s},{"type":"stroke","color":MNT,"width":8*s}])
def stomach(s=1.0,c=PNK): return grp(ell(300*s,190*s,c,(0,0))+ell(120*s,170*s,c,(-120*s,-60*s))+ell(80*s,110*s,c,(140*s,40*s)),rot=-15)
def colon(s=1.0,c="#FFB46B",wd=46):
    pts=[(-190*s,200*s),(-190*s,-120*s),(190*s,-120*s),(190*s,200*s),(60*s,230*s)]
    return G([{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"stroke","color":c,"width":wd*s}])
def person(c): return ell(44,44,c,(0,-50))+rr(64,80,c,30,(0,20))
def toilet(s=1.0): return rr(200*s,140*s,WHT,20*s,(0,-160*s))+ell(260*s,120*s,WHT,(0,-50*s))+rr(170*s,170*s,WHT,30*s,(0,40*s))+ell(200*s,70*s,"#D7E6EA",(0,-55*s))
def xmark(s=1.0,c=RED): return line([(-60*s,-60*s),(60*s,60*s)],c,18*s)+line([(60*s,-60*s),(-60*s,60*s)],c,18*s)
def chk(s=1.0,c=GRN): return line([(-50*s,0),(-12*s,38*s),(60*s,-50*s)],c,20*s)
def hexm(s=1.0,c=MNT): return G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":60*s,"position":[0,0]},{"type":"stroke","color":c,"width":8*s}])
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
MP=(W/2-150,1180)
layer("pulse",{"kind":"color","color":"#FF9A3C"},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.05+0.16*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hpour",shape(rr(40,340,COF,20,(0,0))),0,1.8,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.7,"value":1},{"time":1.8,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"return Vec.v2(1+0.15*math.sin(time*30),1)"}},pos=(MP[0],MP[1]-340))
layer("hmug",shape(mug(1.1)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(MP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=MP)
for k in range(3):
    layer(f"hst{k}",shape(steam(1.2)),0.2,2.0,{"opacity":{"expression":f"return 0.3+0.5*math.max(0,math.sin(time*4+{k}))"},"position":{"keyframes":[{"time":0,"value":[MP[0]-80+k*80,MP[1]-260]}],"expression":"return value+Vec.v2(0,-20*math.sin(time*2))"}},pos=(MP[0]-80+k*80,MP[1]-260))
GP=(W/2,1180)
layer("htor",shape(torso(0.95)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":list(GP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=GP)
layer("hsto",shape(stomach(0.7)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":[GP[0],GP[1]-200]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=(GP[0],GP[1]-200))
layer("hcol",shape(colon(1.0)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":[GP[0],GP[1]+80]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.3,"value":[1,1]}],"expression":"return value*(1+0.06*math.sin(time*30))"}},pos=(GP[0],GP[1]+80))
layer("hglow",shape(ell(560,520,ORG,(0,0),0.22)),2.0,5.0,{"opacity":{"expression":"return 0.6+0.4*math.sin(time*9)"}},pos=(GP[0],GP[1]+80))
L.insert(len(L)-3,L.pop())
layer("flash2",{"kind":"color","color":ORG},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
mc="return '~4 MIN'"
layer("hmin",{"kind":"text","text":{"expression":mc},"font":{"family":"inter-variable","size":130,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},0,2.0,
    {"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":-20,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.4,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}]}},pos=(W/2+210,900))
HT("ht1","COFFEE → BATHROOM?",0,1.0,440,124,CRM)
HT("ht2","IN ~4 MINUTES?!",1.0,2.0,440,140,YEL)
HT("ht3","NOT JUST CAFFEINE",2.0,3.4,440,124,ORG)
HT("ht4","SO WHAT IS IT? →",3.4,5.0,440,130,WHT,0.3)
# ---- A 5-14 survey ----
T_("a0","THE 1990 STUDY",5.1,14.1,400,104,CRM)
T_("a1","young adults + coffee",5.6,14.1,540,50,GRY,800,pop=False)
for i in range(10):
    on=i<3
    layer(f"ap{i}",shape(person(ORG if on else "#3E6E6A")),6.2+i*0.08,14.1,{"opacity":fadeio(7.9-i*0.08,0.15),"scale":popin(7.9-i*0.08,0.3)},pos=(W/2-450+i*100,800))
pc="local t=math.min(1,time/0.8); t=1-(1-t)^3; return tostring(math.floor(3*t+0.5))..' in 10'"
layer("apc",{"kind":"text","text":{"expression":pc},"font":{"family":"inter-variable","size":190,"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},7.4,14.1,{"opacity":fadeio(6.7,0.1),"scale":popin(6.7,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,1040))
S_("atoi",toilet(1.0),9.6,14.1,(W/2,1430),{"scale":popin(4.5,0.3)})
T_("a2","\"sent me to the bathroom\"",10.4,14.1,1660,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 colon ----
T_("b0","THEY MEASURED THE COLON",14.3,24.1,400,74,MNT)
BP=(W/2-140,1050)
S_("btor",torso(0.9),14.5,24.1,BP,{"scale":popin(9.6,0.4)})
S_("bsto",stomach(0.6),14.7,24.1,(BP[0],BP[1]-200),{"scale":popin(9.4,0.3)})
layer("bcol",shape(colon(0.9)),14.9,24.1,{"opacity":fadeio(9.2,0.2),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]}],"expression":"local on=(time>3.4) and 1 or 0; return value*(1+on*0.07*math.sin(time*30))"}},pos=(BP[0],BP[1]+70))
layer("bglow",shape(ell(440,440,ORG,(0,0),0.25)),18.3,24.1,{"opacity":{"expression":"return 0.5+0.5*math.sin(time*8)"},"scale":popin(5.8,0.3)},pos=(BP[0],BP[1]+70))
L.insert(len(L)-2,L.pop())
tm="local t=math.min(1,time/2.4); local s=math.floor(240*t); return tostring(math.floor(s/60))..':'..string.format('%02d',s%60)"
layer("btm",{"kind":"text","text":{"expression":tm},"font":{"family":"inter-variable","size":120,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":14,"color":NAVY,"order":"fill-over-stroke"}},15.8,24.1,{"opacity":fadeio(8.3,0.1),"scale":popin(8.3,0.3)},pos=(W/2+330,820))
T_("b1","colon activity JUMPED",18.4,24.1,1560,64,ORG,900)
T_("b2","too fast for coffee to get there",20.4,24.1,1680,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
S_("bx",xmark(0.8),21.2,24.1,(W/2+330,1080),{"scale":popin(2.9,0.3)})
T_("bxl","coffee ≠ in colon yet",21.4,24.1,1210,40,RED,900,x=W/2+330,pop=False,wrap=340)
# ---- C 24.2-34 signal ----
T_("c0","IT'S A SIGNAL",24.3,34.1,400,110,YEL)
S_("csto",stomach(0.9),24.6,34.1,(W/2,720),{"scale":popin(9.5,0.3)})
S_("ccol",colon(0.8),24.8,34.1,(W/2,1230),{"scale":popin(9.3,0.3)})
for k in range(4):
    layer(f"cw{k}",shape(ring(120,120,YEL,8,(0,0))),25.4+k*0.35,30.0,{"opacity":{"expression":f"local p=((time+{k*0.35})%1.4)/1.4; return 1-p"},"position":{"keyframes":[{"time":0,"value":[W/2,800]}],"expression":f"local p=((time+{k*0.35})%1.4)/1.4; return Vec.v2({W/2},800+330*p)"},"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":f"local p=((time+{k*0.35})%1.4)/1.4; return Vec.v2(0.6+p,0.6+p)"}},pos=(W/2,800))
T_("c1","\"colon, GET MOVING!\"",26.0,30.0,1000,58,ORG,900,x=W/2+40,pop=False)
glass=G([{"type":"path","closed":True,"vertices":[{"point":[-80,-120]},{"point":[80,-120]},{"point":[60,120]},{"point":[-60,120]}]},{"type":"fill","color":"#BFE8FF","opacity":0.5}])+G([{"type":"path","closed":True,"vertices":[{"point":[-80,-120]},{"point":[80,-120]},{"point":[60,120]},{"point":[-60,120]}]},{"type":"stroke","color":WHT,"width":8}])
S_("cgl",glass,30.2,34.1,(W/2-250,1560),{"scale":popin(3.9,0.3)})
T_("cgw","plain hot water",30.4,34.1,1560,52,WHT,900,x=W/2+130,pop=False,wrap=500)
S_("cgx",xmark(0.9),31.0,34.1,(W/2-250,1560),{"scale":popin(3.1,0.3)})
T_("cgn","no effect",31.2,34.1,1650,48,RED,900,x=W/2+130,pop=False)
# ---- D 34.2-44.5 decaf ----
T_("d0","But wait…",34.3,44.6,400,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
S_("dmug",mug(0.9,"#9AD6C8"),35.0,39.6,(W/2-120,900),{"scale":popin(4.6,0.3)})
T_("dml","DECAF",35.2,39.6,1110,64,"#9AD6C8",900,x=W/2-140,pop=False)
S_("dchk",chk(1.4),35.8,39.6,(W/2+300,880),{"scale":popin(3.8,0.3)})
T_("d1","worked TOO",36.0,39.6,1200,80,GRN)
T_("d2","so it's NOT just caffeine",37.0,39.6,1360,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("d3","a later study:",39.8,44.6,600,56,GRY,800,pop=False)
for i,(lbl,h,c,x) in enumerate([("REGULAR",560,ORG,W/2-180),("DECAF",360,"#9AD6C8",W/2+180)]):
    layer(f"dbar{i}",shape([{"type":"rect","size":[220,h],"position":[0,-h/2],"roundness":24},{"type":"fill","color":c}]),40.2+i*0.4,44.6,{"opacity":fadeio(4.4-i*0.4,0.1),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(x,1400))
    T_(f"dbl{i}",lbl,40.4+i*0.4,44.6,1470,48,WHT,900,x=x,pop=False)
T_("d4","stronger",41.2,44.6,800,52,ORG,900,x=W/2-180,pop=False)
T_("d5","still a kick!",41.6,44.6,1000,52,MNT,900,x=W/2+180,pop=False)
# ---- E 44.7-53.5 mystery ----
T_("e0","STILL A MYSTERY",44.8,53.6,400,104,PNK)
random.seed(77)
for i in range(9):
    x=random.randint(170,910); y=random.randint(650,1250); c=[MNT,ORG,PNK,YEL,CYN][i%5]
    layer(f"emol{i}",shape(hexm(1.0,c)+ell(20,20,c,(60,0))+ell(20,20,c,(-30,52))),45.0+i*0.15,53.6,{"opacity":fadeio(8.6-i*0.15,0.2),"scale":popin(8.6-i*0.15,0.3),"rotation":{"expression":f"return time*{20+i*7}"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(15*math.sin(time*1.3+{i}),15*math.cos(time*1.1+{i}))"}},pos=(x,y))
T_("eq","?",46.0,53.6,950,260,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
T_("e1","coffee = a complex mix of chemicals",47.4,53.6,1400,50,WHT,900,pop=False,wrap=1040)
T_("e2","your gut may react to MORE than one",49.4,53.6,1540,50,CRM,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","That morning rush?",53.8,60,560,92,WHT)
T_("o2","Your coffee can wake your gut.",54.6,60,720,70,CRM,wrap=1000)
T_("o3","FAST.",55.4,60,880,150,ORG,anim=[{"preset":"shake","params":{"intensity":0.35}}])
T_("o4","Follow Explain in 60",56.2,60,1040,48,CYN,800,pop=False)
S_("omug",mug(0.8),56.4,60,(W/2-60,1430),{"scale":popin(3.6,0.3)})
for k in range(3):
    layer(f"ost{k}",shape(steam(1.0)),56.8,60,{"opacity":{"expression":f"return 0.3+0.5*math.max(0,math.sin(time*4+{k}))"}},pos=(W/2-130+k*70,1250))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#031414"},"layers":L}
json.dump(scene,open("ep36/scene.json","w")); print(len(L))
