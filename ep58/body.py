YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FD8FF"; GRY="#9AA4C0"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; DRK="#06070F"; CLD="#4A5272"; CLD2="#5E6890"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#262C4E"},{"offset":0.55,"color":"#12152A"},{"offset":1,"color":"#06070F"}]}]}
layer("bg",bg,0,T)
random.seed(58)
for i in range(22):
    x=random.randint(0,1080); ph=random.uniform(0,3)
    layer(f"rain{i}",shape(line([(0,0),(-10,50)],CYN,4)),0,T,{"opacity":{"expression":"return 0.25"},"position":{"keyframes":[{"time":0,"value":[x,0]}],"expression":f"return value+Vec.v2(-((time*900+{ph*600:.0f})%2000)*0.2,(time*900+{ph*600:.0f})%2000)"}},pos=(x,0))
def cloud(s=1.0,c=CLD): return ell(260*s,180*s,c,(0,0))+ell(220*s,160*s,c,(-170*s,30*s))+ell(220*s,160*s,c,(170*s,30*s))+ell(200*s,150*s,CLD2,(-40*s,-50*s),0.6)+rr(560*s,110*s,c,55*s,(0,70*s))
def bolt(s=1.0,c=YEL): return path([(20*s,-260*s),(-90*s,20*s),(-10*s,20*s),(-60*s,260*s),(100*s,-40*s),(20*s,-40*s),(70*s,-260*s)],c)
def sun(s=1.0): return ell(260*s,260*s,ORG,(0,0))+ell(200*s,200*s,YEL,(0,0))
def house(s=1.0): return path([(0,-150*s),(170*s,-20*s),(-170*s,-20*s)],RED)+rr(260*s,190*s,"#E8E0D0",10*s,(0,75*s))+rr(70*s,110*s,"#8A5A2A",8*s,(0,115*s))+rr(60*s,60*s,CYN,6*s,(80*s,50*s))
def watch(s=1.0): return ell(320*s,320*s,WHT,(0,0))+ring(320*s,320*s,CYN,16*s)+rr(60*s,40*s,CYN,10*s,(0,-185*s))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
FLK="local f=0; for _,h in ipairs({0.0,2.0}) do local d=time-h; if d>=0 and d<0.5 then f=math.max(f,(math.floor(d*20)%2==0) and 1 or 0.2) end end; return f*100"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.35,"value":0}]}})
layer("hcloud",shape(cloud(1.3)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,820]}],"expression":SHK}},pos=(W/2,820))
layer("hbolt",shape(bolt(1.6)),0,5.0,{"opacity":{"expression":"local f=0; for _,h in ipairs({0.0,2.0,3.6}) do local d=time-h; if d>=0 and d<0.6 then f=math.max(f,(math.floor(d*8)%2==0) and 1 or 0.35) end end; return f"},"position":{"keyframes":[{"time":0,"value":[W/2,1250]}],"expression":SHK}},pos=(W/2,1250))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
for k in range(3):
    layer(f"hring{k}",shape(ring(300,300,YEL,10)),2.0+k*0.15,3.4,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":0.9,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.5,0.5],"easing":"ease_out"},{"time":0.9,"value":[3.2,3.2]}]}},pos=(W/2,1500))
HT("ht1","FLASH…",0,1.0,440,190,YEL)
HT("ht2","COUNT: 1, 2, 3…",1.0,2.0,440,140,WHT)
HT("ht3","BOOM!",2.0,3.4,440,210,CYN,0.6)
HT("ht4","1 NUMBER = GET INSIDE",3.4,5.0,440,110,RED,0.3)
# ---- A 5-14 heat ----
T_("a0","LIGHTNING IS HOT",5.1,14.1,400,110,YEL,wrap=1000)
S_("abolt",bolt(1.3),5.3,14.1,(W/2-230,960),{"scale":popin(8.8,0.3),"opacity":{"expression":"return (math.floor(time*3)%5==0) and 0.6 or 1"}})
layer("a30k",txt("30,000°C",170,ORG,900,wrap=1000),6.6,14.1,{"opacity":fadeio(7.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1380))
S_("asun",sun(1.0),9.6,14.1,(W/2+230,960),{"scale":popin(4.5,0.3)})
T_("asx","×5",10.4,14.1,960,120,RED,900,x=W/2+230)
T_("a1","5× hotter than the Sun's surface",10.8,14.1,1560,56,WHT,900,pop=False,wrap=1000)
# ---- B 14.2-24 thunder ----
T_("b0","THAT'S THUNDER",14.3,24.1,400,116,CYN,wrap=1000)
S_("bbolt",bolt(1.2),14.6,24.1,(W/2,960),{"scale":popin(9.5,0.3)})
for k in range(4):
    layer(f"bw{k}",shape(ring(260,260,CYN,10)),15.4+k*0.25,24.1,{"opacity":{"expression":f"local p=((time+{k*0.3})%1.2)/1.2; return 1-p"},"scale":{"expression":f"local p=((time+{k*0.3})%1.2)/1.2; local s=0.6+p*2.8; return Vec.v2(s,s)"}},pos=(W/2,960))
T_("b1","hot air BLASTS outward",15.8,24.1,1380,66,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","like a sonic boom",17.0,24.1,1490,56,GRY,800,pop=False)
T_("b3","CRACK = nearest part",19.6,24.1,1620,64,YEL,900,pop=False)
T_("b4","RUMBLE = farther parts",21.0,24.1,1730,64,CYN,900,pop=False)
# ---- C 24.2-34 count ----
T_("c0","COUNT THE SECONDS",24.3,34.1,400,110,WHT,wrap=1000)
S_("cwatch",watch(1.0),24.6,34.1,(W/2,900),{"scale":popin(9.5,0.3)})
layer("chand",shape(rr(14,130,RED,7,(0,-65))),24.6,34.1,{"opacity":fadeio(9.5,0.3),"rotation":{"expression":"return math.max(0,time-3.0)*120"}},pos=(W/2,900))
for k,n in enumerate(["1","2","3"]):
    T_(f"cn{k}",n,27.6+k*1.0,28.6+k*1.0,900,140,DRK if False else ORG,900,pop=True)
S_("cbar",rr(860,16,GRY,8,(0,0)),30.4,34.1,(W/2,1300),{"scale":popin(3.7,0.3)})
for k in range(4):
    S_(f"ctk{k}",rr(10,60,WHT,4,(0,0)),30.6,34.1,(W/2-420+k*280,1300))
    T_(f"ckm{k}",f"{k} km",30.8,34.1,1370,40,WHT,900,x=W/2-420+k*280,pop=False,wrap=200)
layer("c3s",txt("3 s ≈ 1 km",160,YEL,900,wrap=1000),31.2,34.1,{"opacity":fadeio(2.9,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1580))
T_("c1","light: instant · sound: SLOW",25.6,30.3,1300,58,CYN,900,pop=False,wrap=1000)
# ---- D 34.2-45.6 16 km ----
T_("d0","But wait… IT REACHES FAR",34.3,45.7,400,90,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dcloud",cloud(0.7),34.8,45.7,(W/2-300,760),{"scale":popin(10.9,0.3)})
layer("darc",shape(G([{"type":"path","closed":False,"vertices":[{"point":[x,-(1-((x+300)/600-0.5)**2*4)*220]} for x in range(-300,301,30)]},{"type":"stroke","color":YEL,"width":12}])),36.2,45.7,{"opacity":fadeio(9.5,0.2),"scale":{"keyframes":[{"time":0,"value":[0.02,1],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(W/2,1000))
S_("dperson",ell(60,60,"#F5C49A",(0,-80))+rr(70,120,GRN,30,(0,10)),37.0,45.7,(W/2+300,1060),{"scale":popin(8.7,0.3)})
layer("d16",txt("~16 km",170,YEL,900,wrap=1000),37.6,45.7,{"opacity":fadeio(8.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1320))
T_("d1","hear thunder?",40.4,45.7,1520,72,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("d2","you're close enough to be STRUCK",41.6,45.7,1640,60,RED,900,pop=False,wrap=1000)
# ---- E 45.8-54.2 30/30 ----
T_("e0","THE NUMBER: 30",45.9,54.3,400,120,RED,wrap=1000)
S_("ehouse",house(1.2),46.4,54.3,(W/2,920),{"scale":popin(7.9,0.3)})
T_("e1","count < 30 → GO INDOORS",47.4,54.3,1270,70,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
layer("e30m",txt("30 MIN",150,YEL,900,wrap=1000),49.6,54.3,{"opacity":fadeio(4.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]}},pos=(W/2,1480))
T_("e2","wait after the LAST thunder",50.4,54.3,1650,58,CYN,900,pop=False,wrap=1000)
T_("e3","NOAA / US National Weather Service",51.6,54.3,1760,38,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Measure a storm…",54.5,60,470,100,WHT,wrap=1040)
T_("o2","BY COUNTING.",55.6,60,640,140,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,800,48,CYN,800,pop=False)
S_("ocloud",cloud(1.0),54.8,60,(W/2,1150),{"scale":popin(5.2,0.3)})
layer("obolt",shape(bolt(1.0)),57.5,60,{"opacity":{"expression":"return (math.floor(time*10)%3==0) and 1 or 0.4"}},pos=(W/2,1450))
for k,n in enumerate(["1","2","3"]):
    T_(f"on{k}",n,57.6+k*0.6,60,1790,110,ORG,900,x=W/2-200+k*200)
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,):
        c["stroke"]={"width":3,"color":c["color"],"order":"fill-over-stroke"}
