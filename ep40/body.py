RED="#FF4A3D"; ORG="#FF9A3C"; YEL="#FFD84D"; WHT="#FFFFFF"; ICE="#8FE3FF"; ICED="#3AA8D8"; GRY="#B9CFC9"; MW="#DCE3E8"; MWD="#8A979F"; GRN="#7BE07B"; GRM="#9BE564"; MNT="#5FF2C9"; DRK="#0A1C1A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#0F4A44"},{"offset":1,"color":"#021412"}]}]}
layer("bg",bg,0,T)
random.seed(40)
for i in range(18):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"dot{i}",shape(ell(10,10,MNT,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def plate(s=1.0):
    it=ell(560*s,260*s,"#F4F4F4",(0,0))+ell(440*s,190*s,"#E2E2E2",(0,0))+ell(400*s,160*s,"#E8B04A",(0,-5*s))
    it+=ell(150*s,80*s,RED,(-90*s,-10*s))+ell(90*s,50*s,ORG,(-110*s,-20*s))+ell(60*s,30*s,YEL,(-100*s,-25*s))
    it+=rr(90*s,70*s,ICE,14*s,(100*s,-10*s))+rr(60*s,50*s,"#CFF3FF",10*s,(150*s,20*s))+rr(30*s,10*s,WHT,5*s,(90*s,-30*s))
    return it
def ptop(s=1.0):
    return ell(440*s,440*s,"#F4F4F4",(0,0))+ell(340*s,340*s,"#E8B04A",(0,0))+ell(130*s,130*s,RED,(-80*s,-40*s))+ell(70*s,70*s,YEL,(-90*s,-50*s))+rr(90*s,90*s,ICE,14*s,(80*s,60*s))+rr(60*s,60*s,"#CFF3FF",10*s,(40*s,-90*s))
def micro(s=1.0):
    it=rr(820*s,520*s,MW,50*s,(0,0))+rr(560*s,400*s,DRK,30*s,(-100*s,0))+rr(160*s,400*s,"#C6CFD6",20*s,(290*s,0))
    for i in range(3): it+=ell(60*s,60*s,MWD,(290*s,(-110+i*90)*s))
    it+=rr(110*s,40*s,"#103030",8*s,(290*s,-170*s))+rr(30*s,300*s,MWD,15*s,(160*s,0))
    return it
def wave(w=520,amp=40,n=3,c=YEL,wd=10):
    pts=[(-w/2+w*k/48, amp*math.sin(2*math.pi*n*k/48)) for k in range(49)]
    return line(pts,c,wd)
def germ(s=1.0,c=GRM):
    it=ell(120*s,120*s,c,(0,0))
    for k in range(8):
        a=k*math.pi/4; it+=ell(34*s,34*s,c,(math.cos(a)*72*s,math.sin(a)*72*s))
    it+=ell(26*s,26*s,DRK,(-22*s,-12*s))+ell(26*s,26*s,DRK,(22*s,-12*s))+line([(-25*s,25*s),(0,15*s),(25*s,25*s)],DRK,6*s)
    return it
def ice(s=1.0): return rr(200*s,200*s,ICE,30*s,(0,0))+rr(140*s,30*s,"#CFF3FF",15*s,(-10*s,-60*s))+ring(200*s,200*s,ICED,8*s,(0,0)) if False else rr(200*s,200*s,ICE,30*s,(0,0))+rr(120*s,26*s,"#CFF3FF",13*s,(-20*s,-60*s))
def drop(s=1.0): return path([(0,-130*s),(-80*s,20*s),(80*s,20*s)],ICED)+ell(160*s,160*s,ICED,(0,40*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":RED},0,5.0,{"opacity":{"expression":"local p=(time%0.54)/0.54; return 0.04+0.14*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
PC=(W/2,1200)
layer("hplate",shape(plate(1.6)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(PC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=PC)
for i in range(6):
    x=PC[0]-200+(i%3)*50; t0=i*0.3
    layer(f"hstm{i}",shape(line([(0,0),(20,-60),(-20,-120),(0,-180)],WHT,12)),t0,t0+1.6,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":0.8},{"time":1.6,"value":0}]},"position":{"keyframes":[{"time":0,"value":[x,PC[1]-80],"easing":"ease_out"},{"time":1.6,"value":[x,PC[1]-320]}]}},pos=(x,PC[1]-80))
T_("hlava","LAVA",0.2,5.0,PC[1]+250,70,RED,900,x=PC[0]-190,pop=False,wrap=400)
T_("hice","ICE",0.2,5.0,PC[1]+250,70,ICE,900,x=PC[0]+200,pop=False,wrap=400)
layer("flash2",{"kind":"color","color":ICE},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i,pts in enumerate([[(0,0),(-60,-80),(-20,-140),(-90,-230)],[(0,0),(70,-60),(40,-150),(120,-220)],[(0,0),(90,40),(170,10)]]):
    layer(f"hcr{i}",shape(line(pts,WHT,8)),2.0,5.0,{"opacity":fadeio(3.0,0.02,0.3),"scale":{"keyframes":[{"time":0,"value":[0,0],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]}},pos=(PC[0]+260,PC[1]-20))
for i in range(8):
    a=math.radians(-160+i*20); r=random.randint(260,380)
    layer(f"hsh{i}",shape(rr(40,40,ICE,8,(0,0))),2.0,3.6,{"opacity":fadeio(1.6,0.02,0.4),"position":{"keyframes":[{"time":0,"value":[PC[0]+260,PC[1]-20],"easing":"ease_out"},{"time":0.7,"value":[PC[0]+260+math.cos(a)*r,PC[1]-20+math.sin(a)*r]}]},"rotation":{"expression":"return time*400"}},pos=(PC[0]+260,PC[1]-20))
HT("ht1","LAVA HERE…",0,1.0,440,140,RED)
HT("ht2","ICE THERE?!",1.0,2.0,440,140,ICE)
HT("ht3","SAME PLATE!",2.0,3.4,440,150,YEL)
HT("ht4","3-MINUTE FIX →",3.4,5.0,440,124,MNT,0.3)
# ---- A 5-14 standing waves ----
T_("a0","WAVES BOUNCE",5.1,14.1,400,110,YEL)
S_("amw",micro(1.15),5.3,14.1,(W/2,960),{"scale":popin(8.8,0.3)})
for i in range(3):
    layer(f"awv{i}",shape(wave(560,40,3,YEL,10)),5.8+i*0.4,9.6,{"opacity":fadeio(3.8-i*0.4,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-115,850+i*110]}],"expression":f"return value+Vec.v2(70*math.sin(time*{5+i}),0)"}},pos=(W/2-115,850+i*110))
for r in range(3):
    for c in range(4):
        hot=(r+c)%2==0; x=W/2-115-210+c*140; y=850+r*110
        layer(f"asp{r}{c}",shape(ell(90,90,RED if hot else "#1E3A44",(0,0))),9.4+(r*4+c)*0.05,14.1,{"opacity":fadeio(4.7-(r*4+c)*0.05,0.2),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[1,1]}],"expression":"local p=(time%0.9)/0.9; return value*(1+0.08*math.exp(-p*5))" if hot else None}},pos=(x,y))
T_("a1","HOT spots",10.0,14.1,1340,64,RED,900,x=W/2-220,pop=False,wrap=440)
T_("a2","DEAD spots",10.4,14.1,1340,64,GRY,900,x=W/2+220,pop=False,wrap=440)
# ---- B 14.2-24 spacing + turntable ----
T_("b0","ONLY A FEW CM APART",14.3,24.1,400,92,RED)
for i in range(5):
    layer(f"bhs{i}",shape(ell(110,110,RED,(0,0),0.85)),14.6+i*0.12,24.1,{"opacity":fadeio(9.5-i*0.12,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"local p=(time%0.8)/0.8; return value*(1+0.1*math.exp(-p*5))"}},pos=(W/2-400+i*200,760))
S_("bru",rr(860,16,WHT,8,(0,0))+sum([rr(6,40,WHT,3,(-430+k*43,-20)) for k in range(21)],[]),15.4,24.1,(W/2,880),{"scale":popin(8.7,0.3)})
T_("bcm","a few cm",15.8,24.1,960,48,WHT,900,pop=False)
layer("bplate",shape(ptop(1.0)),17.2,24.1,{"opacity":fadeio(6.9,0.2),"scale":popin(6.9,0.3),"rotation":{"expression":"return time*60"}},pos=(W/2,1320))
T_("b1","why the plate SPINS",19.4,24.1,1640,74,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
T_("b2","drags food through the hot spots",20.6,24.1,1760,46,GRY,800,pop=False)
# ---- C 24.2-34 frozen ----
T_("c0","FROZEN = WORSE",24.3,34.1,400,110,ICE)
S_("cice",ice(1.2),24.8,34.1,(W/2-250,820),{"scale":popin(9.3,0.3)})
S_("cdrop",drop(1.0),25.6,34.1,(W/2+250,810),{"scale":popin(8.5,0.3)})
T_("cil","ICE: barely absorbs",26.0,34.1,1040,48,ICE,900,x=W/2-250,pop=False,wrap=440)
T_("cwl","WATER: absorbs",27.0,34.1,1040,48,ORG,900,x=W/2+250,pop=False,wrap=440)
layer("cwv",shape(wave(300,26,2,YEL,8)),26.6,29.6,{"opacity":fadeio(3,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-100,600],"easing":"linear"},{"time":3.0,"value":[W/2+300,600]}]}},pos=(W/2-100,600))
S_("cblk",rr(760,320,ICE,40,(0,0))+rr(560,30,"#CFF3FF",15,(-60,-110)),28.6,34.1,(W/2,1380),{"scale":popin(5.5,0.3)})
layer("chot",shape(ell(160,160,RED,(0,0))),29.4,34.1,{"opacity":fadeio(4.7,0.2),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_in"},{"time":4.0,"value":[1.5,1.5]}]}},pos=(W/2-120,1380))
T_("c1","melted spot: HOT",30.0,34.1,1640,62,RED,900,pop=False)
T_("c2","ice next door: FROZEN",30.8,34.1,1740,56,ICE,900,pop=False)
# ---- D 34.2-44.5 germs ----
T_("d0","But wait… GERMS",34.3,44.6,400,110,GRM,anim=[{"preset":"shake","params":{"intensity":0.3}}])
S_("dcold",ell(560,560,"#1E3A44",(0,0))+ring(560,560,ICE,10,(0,0)),34.8,44.6,(W/2,900),{"scale":popin(9.8,0.3)})
T_("dcl","COLD SPOT",35.0,44.6,575,52,ICE,900,pop=False)
for i,(dx,dy) in enumerate([(-120,-20),(110,40),(0,130),(-60,-150)]):
    layer(f"dg{i}",shape(germ(0.8)),35.6+i*0.3,44.6,{"opacity":fadeio(9-i*0.3,0.2),"scale":popin(9-i*0.3,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+dx,900+dy]}],"expression":f"return value+Vec.v2(12*math.sin(time*3+{i}),10*math.cos(time*2.6+{i}))"},"rotation":{"expression":f"return 12*math.sin(time*4+{i})"}},pos=(W/2+dx,900+dy))
T_("d1","can SURVIVE here",37.0,44.6,1260,72,GRM,900)
T_("d2","experts: STIR HALFWAY",40.2,44.6,1440,72,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
layer("dspoon",shape(rr(30,300,MW,15,(0,-100))+ell(90,120,MW,(0,70))),40.6,44.6,{"opacity":fadeio(4,0.2),"rotation":{"expression":"return time*360"}},pos=(W/2,1660))
# ---- E 44.7-53.5 stand ----
T_("e0","THE FIX: LET IT STAND",44.8,53.6,400,92,MNT)
S_("etim",ell(440,440,"#0E2E2B",(0,0))+ring(440,440,MNT,14,(0,0)),45.2,53.6,(W/2,880),{"scale":popin(8.4,0.3)})
layer("ehand",shape(rr(16,180,WHT,8,(0,-80))),45.4,53.6,{"opacity":fadeio(8.2,0.2),"rotation":{"keyframes":[{"time":0,"value":0,"easing":"linear"},{"time":5.0,"value":1080}]}},pos=(W/2,880))
layer("enum",txt("3 MIN",130,YEL,900,wrap=600),46.0,53.6,{"opacity":fadeio(7.6,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-200,"easing":"ease_out"},{"time":0.6,"value":0}]}},pos=(W/2,1240))
T_("e1","at least",46.0,53.6,1140,44,GRY,800,pop=False)
for i in range(3):
    layer(f"eh{i}",shape(ell(220,220,RED,(0,0),0.5)),47.6,53.6,{"opacity":fadeio(6,0.2),"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":"ease_out"},{"time":4.0,"value":[1.4,1.4]}]}},pos=(W/2-280+i*280,1560))
for i in range(2):
    layer(f"ec{i}",shape(ell(180,180,ICE,(0,0),0.8)),47.6,53.6,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":0.9},{"time":3.5,"value":0.1},{"time":6.0,"value":0}]}},pos=(W/2-140+i*280,1560))
T_("e2","heat spreads → cold spots",48.6,53.6,1760,56,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Stir. Wait. Then eat.",53.8,60,500,96,MNT,wrap=1040)
T_("o2","Or keep eating LAVA + ICE.",55.0,60,660,74,RED,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,YEL,800,pop=False)
S_("omw",micro(0.9),54.2,60,(W/2,1300),{"scale":popin(5.8,0.3)})
layer("opl",shape(ptop(0.6)),54.6,60,{"opacity":fadeio(5.4,0.2),"rotation":{"expression":"return time*60"}},pos=(W/2-90,1300))
