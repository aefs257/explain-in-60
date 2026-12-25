YEL="#FFE066"; WHT="#FFFFFF"; CYN="#8FE3FF"; GRY="#D8C8E8"; GRN="#7BEFA0"; RED="#FF5C6E"; ORG="#FF9A4D"; PUR="#B98CFF"; PNK="#FF8FC0"; DRK="#1A0F2E"; ROAD="#3A3550"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#4A2470"},{"offset":0.5,"color":"#B4486A"},{"offset":1,"color":"#E8884A"}]}]}
layer("bg",bg,0,T)
layer("sunbg",shape(ell(520,520,"#FFD27A",(0,0),0.35)),0,T,pos=(W/2,1500))
layer("road",shape(rr(1200,260,ROAD,0,(0,0))),0,T,pos=(W/2,1760))
for k in range(6):
    layer(f"dash{k}",shape(rr(120,18,WHT,9,(0,0),0.8)),0,T,{"position":{"keyframes":[{"time":0,"value":[k*220,1760]}],"expression":"return Vec.v2((value.x-time*500)%1320-120,value.y)"}},pos=(k*220,1760))
def car(s=1.0,c=RED): return rr(360*s,110*s,c,40*s,(0,0))+rr(210*s,90*s,c,40*s,(-10*s,-80*s))+rr(80*s,60*s,CYN,12*s,(-55*s,-80*s))+rr(80*s,60*s,CYN,12*s,(40*s,-80*s))+ell(100*s,100*s,DRK,(-110*s,60*s))+ell(100*s,100*s,DRK,(110*s,60*s))+ell(40*s,40*s,GRY,(-110*s,60*s))+ell(40*s,40*s,GRY,(110*s,60*s))
def house(s=1.0): return path([(-170*s,-40*s),(0,-190*s),(170*s,-40*s)],RED)+rr(280*s,220*s,YEL,10*s,(0,70*s))+rr(70*s,120*s,DRK,8*s,(0,120*s))
def pin(s=1.0,c=CYN): return ell(160*s,160*s,c,(0,-60*s))+path([(-70*s,-20*s),(70*s,-20*s),(0,130*s)],c)+ell(60*s,60*s,WHT,(0,-60*s))
def clockf(s=1.0,c=WHT): return ell(260*s,260*s,c)+G([{"type":"ellipse","size":[260*s,260*s]},{"type":"stroke","color":DRK,"width":12*s}])+ell(24*s,24*s,DRK)
def hand(s=1.0,c=DRK,l=100): return rr(14*s,l*s,c,7*s,(0,-l*s/2))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
def clockset(id,s,e,pos,sc=1.0,speed=60,extra=None):
    ex=dict(extra or {})
    layer(id+"f",shape(clockf(sc)),s,e,ex,pos=pos)
    e1=dict(ex); e1["rotation"]={"expression":f"return time*{speed}"}
    layer(id+"m",shape(hand(sc,DRK,100)),s,e,e1,pos=pos)
    e2=dict(ex); e2["rotation"]={"expression":f"return time*{speed/12}"}
    layer(id+"h",shape(hand(sc,RED,65)),s,e,e2,pos=pos)
BOUNCE="return value+Vec.v2(0,-6*math.abs(math.sin(time*12)))"
# ---- HOOK ----
layer("flash",{"kind":"color","color":ORG},0,0.33,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.33,"value":0}]}})
layer("hcar",shape(car(1.2)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2+200,1580],"easing":"ease_in"},{"time":1.9,"value":[W/2+200,1580],"easing":POP},{"time":2.2,"value":[W/2-200,1580]}],"expression":"local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),-6*math.abs(math.sin(time*12))+k*math.cos(time*77))"},"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":1.95,"value":[1,1],"easing":POP},{"time":2.2,"value":[-1,1]}]}},pos=(W/2+200,1580))
S_("hhouse",house(1.0),0,5.0,(W/2-330,1420),{},fi=0)
S_("hpin",pin(1.0,CYN),0,5.0,(W/2+380,1400),{},fi=0)
clockset("hcl",0,5.0,(W/2,920),1.1,400,{"position":{"keyframes":[{"time":0,"value":[W/2,920]}],"expression":SHK}})
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","GOING THERE…",0,1.0,420,150,YEL)
HT("ht2","TAKES FOREVER",1.0,2.0,420,140,WHT)
HT("ht3","GOING HOME?",2.0,3.4,420,160,CYN,0.7)
HT("ht4","SO FAST?!",3.4,5.0,420,180,GRN,0.3)
# ---- A 5-14 ----
T_("a0","SAME ROAD. SAME DISTANCE.",5.1,14.1,400,90,WHT,wrap=1000)
layer("acar",shape(car(0.9)),5.3,14.1,{"opacity":fadeio(8.8),"position":{"keyframes":[{"time":0,"value":[W/2-300,1580]}],"expression":BOUNCE}},pos=(W/2-300,1580))
S_("apin",pin(0.8),5.6,14.1,(W/2+350,1420),{"scale":popin(8.5,0.3)})
T_("a1","→ feels LONG",6.4,14.1,760,80,ORG,900,pop=False,wrap=1000)
T_("a2","← feels SHORT",8.2,14.1,900,80,CYN,900,pop=False,wrap=1000)
layer("arte",txt("THE RETURN TRIP EFFECT",92,YEL,900,wrap=1000),11.0,14.1,{"opacity":fadeio(3.1,0.05),"scale":popin(3.1,0.4)},pos=(W/2,1120))
# ---- B 14.2-24 22% ----
T_("b0","A 2011 STUDY",14.3,24.1,400,120,WHT,wrap=1000)
layer("b22",txt("UP TO 22%",160,YEL,900,wrap=1000),15.0,24.1,{"opacity":fadeio(9.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,700))
T_("b1","shorter, felt on the way back",16.4,24.1,880,66,WHT,900,pop=False,wrap=1000)
S_("bbar1",rr(800,70,ORG,35,(0,0)),17.4,24.1,(W/2,1050),{"scale":popin(6.7,0.3)})
T_("bl1","THERE",17.4,24.1,1050,48,WHT,900,pop=False,wrap=600)
S_("bbar2",rr(624,70,CYN,35,(-88,0)),18.2,24.1,(W/2,1170),{"scale":popin(5.9,0.3)})
T_("bl2","BACK",18.2,24.1,1170,48,WHT,900,x=W/2-88,pop=False,wrap=600)
T_("b2","even on a DIFFERENT route home",20.4,24.1,1330,66,GRN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("b3","van de Ven et al., Psychonomic Bulletin & Review (2011)",22.0,24.1,1470,38,WHT,800,pop=False,wrap=1000)
# ---- C 24.2-34 optimism ----
T_("c0","WE'RE TOO OPTIMISTIC",24.3,34.1,400,104,ORG,wrap=1000)
T_("c1","EXPECTED: 20 min",25.2,34.1,620,72,WHT,900,pop=False,wrap=1000)
T_("c2","ACTUAL: 35 min",27.0,34.1,740,72,RED,900,pop=False,wrap=1000)
clockset("ccl",26.0,34.1,(W/2,1060),0.9,500,{"opacity":fadeio(8.1)})
layer("clong",txt("= FEELS LONG",130,YEL,900,wrap=1000),29.4,34.1,{"opacity":fadeio(4.7,0.1),"scale":popin(4.7,0.4)},pos=(W/2,1330))
T_("c3","(example numbers)",30.5,34.1,1440,40,WHT,800,pop=False,wrap=1000)
# ---- D 34.2-45.6 ----
T_("d0","BUT WAIT…",34.3,45.7,400,130,CYN,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
T_("d1","way back: we brace for LONG",35.2,45.7,600,70,WHT,900,pop=False,wrap=1000)
layer("dbeat",txt("IT BEATS OUR GUESS",112,GRN,900,wrap=1000),37.2,45.7,{"opacity":fadeio(8.5,0.1),"scale":popin(8.5,0.4)},pos=(W/2,800))
layer("dcar",shape(car(0.8)),37.5,45.7,{"opacity":fadeio(8.2),"position":{"keyframes":[{"time":0,"value":[W/2+400,1100],"easing":"ease_in_out"},{"time":1.2,"value":[W/2-150,1100]}],"expression":BOUNCE},"scale":{"keyframes":[{"time":0,"value":[-1,1]}]}},pos=(W/2+400,1100))
T_("d2","told to expect a long trip?",40.8,45.7,1250,64,WHT,900,pop=False,wrap=1000)
layer("dvan",txt("EFFECT VANISHED",100,RED,900,wrap=1000),42.0,45.7,{"opacity":fadeio(3.7,0.05),"scale":popin(3.7,0.4)},pos=(W/2,1440))
# ---- E 45.8-54.2 ----
T_("e0","A 2015 STUDY",45.9,54.3,400,120,PUR,wrap=1000)
clockset("ecl",46.3,54.3,(W/2,820),0.9,-200,{"opacity":fadeio(8.0)})
layer("eafter",txt("FELT AFTERWARD",100,YEL,900,wrap=1000),47.6,54.3,{"opacity":fadeio(6.7,0.1),"scale":popin(6.7,0.4)},pos=(W/2,1100))
T_("e1","when you look back, not during the ride",49.0,54.3,1270,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e2","Ozawa et al., PLOS ONE (2015)",51.5,54.3,1420,40,WHT,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Now you know why…",54.5,60,420,80,WHT,wrap=1040)
T_("o2","YOUR TRIP HOME FEELS SHORTER.",55.5,60,640,100,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,860,48,CYN,800,pop=False)
S_("ohouse",house(0.9),54.8,60,(W/2-330,1430),{"scale":popin(5.2,0.3)})
layer("ocar",shape(car(1.0)),55.0,60,{"opacity":fadeio(5.0,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+400,1580],"easing":"ease_out"},{"time":2.5,"value":[W/2-60,1580]}],"expression":BOUNCE},"scale":{"keyframes":[{"time":0,"value":[-1,1]}]}},pos=(W/2+400,1580))
