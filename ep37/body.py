PNK="#FF7FC8"; PNKD="#D04F9A"; LIM="#B8F04A"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF4D5E"; GRN="#4ADE80"; CYN="#4FE3FF"; ORG="#FF9A3C"; GRY="#C9A9C0"; SKN="#F2C29B"; MET="#B8C4D6"; METD="#7E8AA0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#6A1A5E"},{"offset":1,"color":"#12030F"}]}]}
layer("bg",bg,0,T)
random.seed(37)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,LIM,(0,0))),0,T,{"opacity":{"expression":f"return 0.12+0.3*math.max(0,math.sin(time*2.2+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def palm(s=1.0): 
    it=rr(320*s,300*s,SKN,90*s,(0,0))
    for i,(x,l) in enumerate([(-115,200),(-40,240),(40,235),(115,190)]): it+=rr(70*s,l*s,SKN,35*s,(x*s,(-150-l/2+40)*s))
    it+=grp(rr(80*s,190*s,SKN,40*s,(0,0)),pos=(-190*s,40*s),rot=-40)+ell(160*s,120*s,"#F8DCC4",(0,30*s),0.6)
    return it
def feather(s=1.0,c=PNK): return grp(ell(110*s,360*s,c,(0,0))+line([(0,-200*s),(0,230*s)],WHT,8*s)+sum([line([(0,(-120+k*50)*s),((-50 if k%2 else 50)*s,(-150+k*50)*s)],PNKD,5*s) for k in range(6)],[]),rot=30)
def robot(s=1.0):
    it=rr(260*s,200*s,MET,40*s,(0,-120*s))+ell(56*s,56*s,CYN,(-60*s,-130*s))+ell(56*s,56*s,CYN,(60*s,-130*s))+rr(110*s,20*s,METD,10*s,(0,-60*s))
    it+=line([(0,-220*s),(0,-280*s)],METD,10*s)+ell(36*s,36*s,RED,(0,-290*s))+rr(300*s,260*s,MET,50*s,(0,130*s))+rr(140*s,80*s,METD,20*s,(0,120*s))
    return it
def brain(s=1.0,c=PNK,cere=None):
    it=ell(520*s,380*s,c,(0,0))+ell(300*s,260*s,c,(-150*s,-70*s))+ell(300*s,260*s,c,(140*s,-70*s))
    it+=line([(-180*s,-40*s),(-60*s,-10*s),(-120*s,80*s)],PNKD,10*s)+line([(160*s,-40*s),(60*s,-10*s),(120*s,80*s)],PNKD,10*s)+line([(0,-180*s),(20*s,-60*s),(-10*s,60*s)],PNKD,10*s)
    if cere: it+=ell(180*s,120*s,cere,(170*s,170*s))+line([(110*s,160*s),(230*s,160*s)],"#C9A600",6*s)+line([(120*s,190*s),(220*s,190*s)],"#C9A600",6*s)
    return it
def laugh(s=1.0): return ell(300*s,300*s,YEL,(0,0))+line([(-90*s,-40*s),(-60*s,-60*s),(-30*s,-40*s)],"#5A3A00",10*s)+line([(30*s,-40*s),(60*s,-60*s),(90*s,-40*s)],"#5A3A00",10*s)+G([{"type":"path","closed":True,"vertices":[{"point":[-90*s,20*s]},{"point":[90*s,20*s]},{"point":[0,110*s]}]},{"type":"fill","color":"#5A3A00"}])
WIG="return value+Vec.v2(18*math.sin(time*16),10*math.cos(time*13))"
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":"#FF7FC8"},0,5.0,{"opacity":{"expression":"local p=(time%0.47)/0.47; return 0.05+0.16*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
HP=(W/2+120,1250)
layer("hpalm",shape(palm(1.2)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(HP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=HP)
layer("hfeat",shape(feather(1.0)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[HP[0]-330,HP[1]-120]}],"expression":WIG}},pos=(HP[0]-330,HP[1]-120))
T_("hmeh","meh.",0.6,2.0,HP[1]+330,70,GRY,900,x=HP[0],pop=False)
RB=(W/2-280,1120)
layer("hrob",shape(robot(0.9)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":[-200,RB[1]],"easing":POP},{"time":0.3,"value":list(RB)}],"expression":"return value+Vec.v2(0,8*math.sin(time*10))"}},pos=RB)
layer("harm",shape(rr(260,40,METD,20,(0,0))),2.1,5.0,{"opacity":fadeio(2.9,0.05),"position":{"keyframes":[{"time":0,"value":[RB[0]+200,RB[1]+60]}],"expression":"return value+Vec.v2(10*math.sin(time*20),0)"}},pos=(RB[0]+200,RB[1]+60))
layer("hfeat2",shape(feather(0.9,LIM)),2.1,5.0,{"opacity":fadeio(2.9,0.05),"position":{"keyframes":[{"time":0,"value":[HP[0]-80,HP[1]+20]}],"expression":"return value+Vec.v2(30*math.sin(time*25),15*math.cos(time*21))"}},pos=(HP[0]-80,HP[1]+20))
layer("flash2",{"kind":"color","color":LIM},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i in range(6):
    a=math.radians(-150+i*25)
    layer(f"hha{i}",{"kind":"text","text":"HA","font":{"family":"inter-variable","size":70,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},2.2+i*0.12,5.0,{"opacity":fadeio(2.8-i*0.12,0.05),"position":{"keyframes":[{"time":0,"value":[HP[0],HP[1]-150],"easing":"ease_out"},{"time":0.6,"value":[HP[0]+math.cos(a)*330,HP[1]-150+math.sin(a)*330]}]},"rotation":{"keyframes":[{"time":0,"value":random.randint(-25,25)}]}},pos=(HP[0],HP[1]-150))
HT("ht1","TICKLE YOURSELF?",0,1.0,440,130,PNK)
HT("ht2","YOU CAN'T.",1.0,2.0,440,180,RED)
HT("ht3","BUT A ROBOT CAN",2.0,3.4,440,130,LIM)
HT("ht4","HERE'S WHY →",3.4,5.0,440,140,WHT,0.3)
# ---- A 5-14 predict ----
T_("a0","YOUR BRAIN PREDICTS",5.1,14.1,400,90,PNK)
S_("abr",brain(1.1),5.4,14.1,(W/2,920),{"scale":popin(8.7,0.3)})
layer("acer",shape(brain(1.1,PNK,YEL)[-3:]),8.6,14.1,{"opacity":fadeio(5.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]}],"expression":"local p=(time%0.8)/0.8; return value*(1+0.06*math.exp(-p*6))"}},pos=(W/2,920))
T_("a1","every move → a touch FORECAST",6.2,14.1,1260,56,WHT,900,pop=False)
T_("a2","CEREBELLUM",8.8,14.1,1420,96,YEL,anim=[{"preset":"shake","params":{"intensity":0.2}}])
S_("aarr",line([(0,0),(80,90)],YEL,10)+path([(80,90),(50,90),(80,60)],YEL),9.0,14.1,(W/2+120,1240),{"scale":popin(5.1,0.3)})
# ---- B 14.2-24 turn down ----
T_("b0","…THEN TURNS IT DOWN",14.3,24.1,400,90,LIM)
S_("bsl",rr(80,620,"#3A1A36",40,(0,0))+G([{"type":"rect","size":[80,620],"roundness":40},{"type":"stroke","color":GRY,"width":6}]),14.6,24.1,(W/2-300,1000),{"scale":popin(9.5,0.3)})
layer("bknob",shape(ell(140,140,LIM,(0,0))+ring(140,140,WHT,8,(0,0))),14.8,24.1,{"opacity":fadeio(9.3,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-300,760],"easing":"ease_in_out"},{"time":2.0,"value":[W/2-300,1220]}]}},pos=(W/2-300,760))
T_("bl","TICKLE",15.0,24.1,1380,48,GRY,900,x=W/2-300,pop=False)
S_("bpalm",palm(0.7),15.4,24.1,(W/2+180,960),{"scale":popin(8.7,0.3)})
layer("bfe",shape(feather(0.6)),15.6,24.1,{"opacity":fadeio(8.5,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+40,900]}],"expression":WIG}},pos=(W/2+40,900))
T_("bmeh","barely feels it",16.6,24.1,1230,50,GRY,900,x=W/2+180,pop=False)
T_("b1","brain scans: touch areas LESS active",19.0,24.1,1560,52,WHT,anim=[{"preset":"word_lift"}],pop=False,wrap=980)
# ---- C 24.2-34 someone else ----
T_("c0","SOMEONE ELSE?",24.3,34.1,400,110,ORG)
S_("cq",palm(0.6),24.6,34.1,(W/2-280,850),{"scale":popin(9.5,0.3),"rotation":{"keyframes":[{"time":0,"value":180}]}})
T_("cqm","?",24.9,34.1,850,200,YEL,anim=[{"preset":"shake","params":{"intensity":0.3}}],x=W/2+200)
T_("c1","brain CAN'T predict it",25.6,34.1,1110,62,WHT,900,pop=False)
T_("c2","NO WARNING = FULL TICKLE",27.0,34.1,1250,66,ORG)
layer("claugh",shape(laugh(1.0)),27.6,34.1,{"opacity":fadeio(6.5,0.1),"scale":popin(6.5,0.3),"rotation":{"expression":"return 10*math.sin(time*14)"}},pos=(W/2,1520))
T_("c3","the surprise is the trick",30.0,34.1,1740,50,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 robot ----
T_("d0","But wait… THE ROBOT",34.3,44.6,400,90,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
S_("drob",robot(0.8),34.6,44.6,(W/2-290,900),{"scale":popin(10,0.3)})
S_("dpalm",palm(0.6),35.0,44.6,(W/2+270,920),{"scale":popin(9.6,0.3)})
layer("dfe",shape(feather(0.6,LIM)),35.4,44.6,{"opacity":fadeio(9.2,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+120,880]}],"expression":"local on=(time>4.5) and 1 or 0.2; return value+Vec.v2(25*on*math.sin(time*22),12*on*math.cos(time*19))"}},pos=(W/2+120,880))
T_("d1","you control it",36.0,44.6,1180,52,GRY,900,x=W/2-290,pop=False)
T_("d2","YOUR move",38.0,44.6,1360,48,WHT,900,x=W/2-330,pop=False)
layer("dbar",shape([{"type":"rect","size":[300,40],"position":[150,0],"roundness":20},{"type":"fill","color":YEL}]),38.4,44.6,{"opacity":fadeio(6.2,0.1),"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":1.0,"value":[1,1]}]}},pos=(W/2-160,1360))
T_("d3","tickle",39.4,44.6,1360,48,LIM,900,x=W/2+300,pop=False)
T_("d4","+ tiny DELAY",38.6,44.6,1450,60,YEL,900,pop=False)
T_("d5","(a fraction of a second)",39.4,44.6,1540,42,GRY,800,pop=False)
T_("d6","it starts to TICKLE",41.0,44.6,1680,72,LIM,anim=[{"preset":"shake","params":{"intensity":0.3}}])
# ---- E 44.7-53.5 longer delay ----
T_("e0","LONGER DELAY =",44.8,53.6,400,96,YEL)
T_("e0b","MORE TICKLY",45.2,53.6,520,96,LIM)
for i,(h,lbl) in enumerate([(160,"short"),(330,"longer"),(520,"longest")]):
    layer(f"ebar{i}",shape([{"type":"rect","size":[200,h],"position":[0,-h/2],"roundness":20},{"type":"fill","color":[PNK,ORG,LIM][i]}]),45.8+i*0.5,53.6,{"opacity":fadeio(7.8-i*0.5,0.1),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.6,"value":[1,1]}]}},pos=(W/2-280+i*280,1260))
    T_(f"ebl{i}",lbl+" delay",46.0+i*0.5,53.6,1320,40,WHT,800,x=W/2-280+i*280,pop=False,wrap=260)
T_("e1","prediction ≠ reality",49.2,53.6,1460,62,WHT,900,pop=False)
T_("e2","→ feels like someone ELSE'S touch",50.4,53.6,1580,52,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","You can't tickle yourself.",53.8,60,560,84,WHT,wrap=1000)
T_("o2","Unless you bring a ROBOT.",54.8,60,720,84,LIM,wrap=1000)
T_("o4","Follow Explain in 60",56.0,60,880,48,CYN,800,pop=False)
layer("orob",shape(robot(0.8)),56.2,60,{"opacity":fadeio(3.8,0.2),"scale":popin(3.8,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-120,1400]}],"expression":"return value+Vec.v2(0,10*math.sin(time*6))"}},pos=(W/2-120,1400))
layer("ofe",shape(feather(0.6,LIM)),56.6,60,{"opacity":fadeio(3.4,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+200,1300]}],"expression":WIG}},pos=(W/2+200,1300))
