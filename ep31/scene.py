import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/92faffd7-6376-4a9a-98ea-45be0e54d995.m4a"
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
NAVY="#06180E"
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

RED="#FF4D5E"; GRN="#4ADE80"; LIM="#B8F04A"; ORG="#FF9A3C"; CYN="#4FE3FF"; YEL="#FFE14D"; WHT="#FFFFFF"; GRY="#8FA89A"; DK="#123524"; BRD="#E8B66A"; CRS="#B97A35"; BUT="#FFE680"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#14583A"},{"offset":1,"color":"#03120A"}]}]}
layer("bg",bg,0,T)
random.seed(31)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,LIM,(0,0))),0,T,{"opacity":{"expression":f"return 0.12+0.3*math.max(0,math.sin(time*2.1+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def bread(sc=1.0,butter=False):
    s=sc; it=ell(170*s,130*s,CRS,(-70*s,-110*s))+ell(170*s,130*s,CRS,(70*s,-110*s))+rr(300*s,260*s,CRS,40*s,(0,20*s))
    it+=ell(140*s,100*s,BRD,(-62*s,-100*s))+ell(140*s,100*s,BRD,(62*s,-100*s))+rr(260*s,230*s,BRD,30*s,(0,20*s))
    if butter: it+=rr(120*s,90*s,BUT,16*s,(10*s,10*s))+rr(60*s,30*s,"#FFF5C2",10*s,(0,-5*s))
    return it
def melon(sc=1.0):
    s=sc; it=path([(-170*s,0),(170*s,0),(0,-200*s)],"#2E8B3A")+path([(-145*s,-8*s),(145*s,-8*s),(0,-175*s)],"#FF5A6E")
    for (x,y) in [(-50,-50),(30,-60),(0,-110),(60,-35),(-20,-30)]: it+=ell(14*s,22*s,"#1A1A1A",(x*s,y*s))
    return it
def gummy(sc=1.0,c="#FF6FB5"):
    s=sc; return ell(80*s,80*s,c,(0,-90*s))+ell(36*s,36*s,c,(-34*s,-130*s))+ell(36*s,36*s,c,(34*s,-130*s))+ell(120*s,140*s,c,(0,10*s))+ell(40*s,40*s,c,(-60*s,-20*s))+ell(40*s,40*s,c,(60*s,-20*s))+ell(46*s,46*s,c,(-40*s,80*s))+ell(46*s,46*s,c,(40*s,80*s))+ell(60*s,70*s,WHT,(0,10*s),0.25)
def germ(sc=1.0,c=LIM):
    s=sc; it=[]
    for k in range(8):
        a=math.radians(k*45); it+=line([(0,0),(math.cos(a)*40*s,math.sin(a)*40*s)],c,6*s)
    it+=ell(56*s,56*s,c,(0,0))+ell(14*s,14*s,NAVY,(-10*s,-6*s))+ell(14*s,14*s,NAVY,(10*s,-6*s))
    return it
WOB="return value+Vec.v2(6*math.sin(time*9),6*math.cos(time*7))"
def floor(y0,y1,c1="#D9E2EC",c2="#B7C4D1"):
    it=[]; n=0
    for yy in range(y0,y1,120):
        for xx in range(0,W+120,120):
            it+=rr(116,116,c1 if (xx//120+yy//120)%2==0 else c2,6,(xx-W/2+60,yy))
    return it
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK v2 ----
layer("pulse",{"kind":"color","color":"#3AFF8A"},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.05+0.18*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hfloor",shape(floor(0,480)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2,1500]}],"expression":SHK}},pos=(W/2,1500))
layer("hbread",shape(bread(1.2,True)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":[W/2-120,760],"easing":"ease_in"},{"time":2.0,"value":[W/2-120,1380]}]},"rotation":{"keyframes":[{"time":0,"value":-25,"easing":"ease_in"},{"time":2.0,"value":200}]}},pos=(W/2-120,760))
# landed bread (butter side down -> shows crust back), squashed
layer("hland",shape(bread(1.2,False)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"rotation":{"keyframes":[{"time":0,"value":200}]},"scale":{"keyframes":[{"time":0,"value":[1.3,0.6],"easing":POP},{"time":0.3,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":[W/2-120,1380]}],"expression":SHK}},pos=(W/2-120,1380))
layer("flash2",{"kind":"color","color":LIM},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i in range(8):
    a=math.radians(200+i*20); dx=math.cos(a)*360; dy=math.sin(a)*200
    layer(f"hspl{i}",shape(ell(40,30,BUT,(0,0))),2.0,3.2,{"opacity":fadeio(1.2,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[W/2-120,1400],"easing":"ease_out"},{"time":1.0,"value":[W/2-120+dx,1400+dy]}]}},pos=(W/2-120,1400))
random.seed(7)
for i in range(9):
    sx=random.choice([60,1020]); sy=random.randint(1480,1880); ex=W/2-120+random.randint(-130,130); ey=1380+random.randint(-90,60)
    layer(f"hgerm{i}",shape(germ(0.9)),2.05+i*0.04,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":[sx,sy],"easing":"ease_out"},{"time":0.35,"value":[ex,ey]}],"expression":"return value+Vec.v2(5*math.sin(time*11),5*math.cos(time*9))"},"scale":{"keyframes":[{"time":0,"value":[0.5,0.5]},{"time":0.35,"value":[1,1]}]}},pos=(sx,sy))
tmr="local n=5-math.floor(time*2); return tostring(n)"
layer("htmr",{"kind":"text","text":{"expression":tmr},"font":{"family":"inter-variable","size":260,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0,2.0,
    {"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.5,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[2.0,2.0],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}],"expression":"local p=(time%0.5)/0.5; return value*(1+0.15*math.exp(-p*8))"}},pos=(840,800))
layer("htmr2",{"kind":"text","text":"<1s","font":{"family":"inter-variable","size":210,"weight":900},"color":RED,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.3}}]},2.0,5.0,
    {"opacity":{"keyframes":[{"time":0,"value":1}]},"rotation":{"keyframes":[{"time":0,"value":360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.5,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":POP},{"time":0.35,"value":[1,1]}]}},pos=(820,820))
HT("ht1","5-SECOND RULE?",0,1.0,440,140,YEL)
HT("ht2","IT'S FAKE.",1.0,2.0,440,180,RED)
HT("ht3","GERMS: <1 SEC",2.0,3.4,440,124,LIM)
HT("ht4","THE PROOF →",3.4,5.0,440,140,WHT,0.3)
# ---- A 5-14 setup ----
T_("a0","THE RUTGERS TEST",5.1,14.1,400,90,CYN)
T_("a0b","4 foods",5.4,14.1,560,56,YEL,900,pop=False)
for i,(fn,lbl,x) in enumerate([(lambda:melon(0.55),"watermelon",150),(lambda:bread(0.5),"bread",410),(lambda:bread(0.5,True),"buttered\nbread",670),(lambda:gummy(0.6),"gummy candy",930)]):
    S_(f"af{i}",fn(),5.6+i*0.6,14.1,(x,790),{"scale":popin(8.5-i*0.6,0.3)})
    T_(f"afl{i}",lbl,5.8+i*0.6,14.1,960,36,WHT,800,x=x,pop=False,wrap=240)
T_("a0c","4 surfaces",8.4,14.1,1110,56,YEL,900,pop=False)
for i,(c,lbl,x) in enumerate([("#AEB8C4","steel",150),("#E6EEF5","tile",410),("#A0662E","wood",670),("#6B4C8A","carpet",930)]):
    it=rr(200,200,c,20,(0,0))
    if lbl=="tile": it+=line([(0,-100),(0,100)],"#9FB0C0",6)+line([(-100,0),(100,0)],"#9FB0C0",6)
    if lbl=="wood": it+=line([(-100,-40),(100,-50)],"#7A4A1E",6)+line([(-100,40),(100,30)],"#7A4A1E",6)
    if lbl=="carpet":
        for k in range(6): it+=line([(-80+k*32,-90),(-80+k*32,90)],"#58397A",8)
    if lbl=="steel": it+=line([(-80,-80),(80,80)],WHT,6)
    S_(f"as{i}",it,8.6+i*0.6,14.1,(x,1290),{"scale":popin(5.5-i*0.6,0.3)})
    T_(f"asl{i}",lbl,8.8+i*0.6,14.1,1440,40,WHT,800,x=x,pop=False)
T_("a1","Every food × every surface",11.6,14.1,1620,54,LIM,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 times ----
T_("b0","4 CONTACT TIMES",14.3,24.1,400,96,ORG)
for i,(lbl,y) in enumerate([("< 1 SEC",700),("5 SEC",900),("30 SEC",1100),("300 SEC",1300)]):
    S_(f"bchip{i}",rr(460,150,DK,75,(0,0))+G([{"type":"rect","size":[460,150],"roundness":75},{"type":"stroke","color":ORG,"width":8}]),15.3+i*1.2,24.1,(W/2-170,y),{"scale":popin(8.8-i*1.2,0.3)})
    T_(f"bcl{i}",lbl,15.4+i*1.2,24.1,y,64,WHT,900,x=W/2-170,pop=False)
    for k in range(i+1):
        S_(f"bg{i}{k}",germ(0.55),15.6+i*1.2+k*0.12,24.1,(W/2+160+k*95,y),{"scale":popin(8.5-i*1.2,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+160+k*95,y]}],"expression":WOB}})
T_("b1","Then: count the bacteria",20.6,24.1,1560,58,LIM,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","(a harmless lab bacterium)",21.6,24.1,1660,40,GRY,800,pop=False)
# ---- C 24.2-34 result ----
T_("c0","THE RESULT",24.3,34.1,400,110,RED)
cc="local t=math.min(1,time/0.8); t=1-(1-t)^3; return '<'..tostring(math.max(1,math.floor(5-4*t+0.5)))..' SEC'"
layer("ccnt",{"kind":"text","text":{"expression":cc},"font":{"family":"inter-variable","size":170,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},24.8,34.1,{"opacity":fadeio(9.3,0.1),"scale":popin(9.3,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,640))
T_("c1","is enough for transfer",25.6,34.1,800,54,WHT,900,pop=False)
# bars
S_("cmel",melon(0.6),27.6,34.1,(W/2-230,1500),{"scale":popin(6.5,0.3)})
layer("cbar1",shape([{"type":"rect","size":[200,400],"position":[0,-200],"roundness":20},{"type":"fill","color":RED}]),27.9,34.1,{"opacity":fadeio(6.2,0.1),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(W/2-230,1400))
T_("cm","MOST",28.7,34.1,940,60,RED,900,x=W/2-230)
S_("cgum",gummy(0.6),29.8,34.1,(W/2+230,1470),{"scale":popin(4.3,0.3)})
layer("cbar2",shape([{"type":"rect","size":[200,50],"position":[0,-25],"roundness":12},{"type":"fill","color":GRN}]),30.1,34.1,{"opacity":fadeio(4.0,0.1),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.5,"value":[1,1]}]}},pos=(W/2+230,1380))
T_("cg","LEAST",30.6,34.1,1260,60,GRN,900,x=W/2+230)
T_("c2","wet = more germs",31.4,34.1,1700,56,CYN,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 nuance ----
T_("d0","But wait…",34.3,44.6,400,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d1","TIME STILL MATTERS",35.0,39.6,580,70,ORG)
for i,(lbl,n,x) in enumerate([("1s",1,190),("30s",3,540),("300s",7,890)]):
    S_(f"dpl{i}",ell(280,280,"#E9F0F5",(0,0))+ring(280,280,"#B7C4D1",10,(0,0)),35.6+i*0.9,39.6,(x,900),{"scale":popin(4.0-i*0.9,0.3)})
    random.seed(50+i)
    for k in range(n):
        dx=random.randint(-80,80); dy=random.randint(-80,80)
        S_(f"dg{i}{k}",germ(0.5),35.9+i*0.9+k*0.06,39.6,(x+dx,900+dy),{"scale":popin(3.7-i*0.9,0.3)})
    T_(f"dl{i}",lbl,35.8+i*0.9,39.6,1120,56,WHT,900,x=x,pop=False)
T_("d2","longer = MORE bacteria",37.4,39.6,1260,58,YEL,pop=False)
T_("d3","CARPET vs TILE",39.8,44.6,620,80,CYN)
S_("dcar",rr(320,320,"#6B4C8A",24,(0,0))+sum([line([(-120+k*40,-130),(-120+k*40,130)],"#58397A",10) for k in range(7)],[]),40.0,44.6,(W/2-220,1000),{"scale":popin(4.6,0.3)})
S_("dtil",rr(320,320,"#E6EEF5",24,(0,0))+line([(0,-160),(0,160)],"#9FB0C0",8)+line([(-160,0),(160,0)],"#9FB0C0",8),40.4,44.6,(W/2+220,1000),{"scale":popin(4.2,0.3)})
S_("dcg",germ(0.7),40.8,44.6,(W/2-220,1000),{"scale":popin(3.8,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-220,1000]}],"expression":WOB}})
for k,(dx,dy) in enumerate([(-80,-80),(80,-70),(0,0),(-70,80),(80,80)]):
    S_(f"dtg{k}",germ(0.6),41.0+k*0.1,44.6,(W/2+220+dx,1000+dy),{"scale":popin(3.6-k*0.1,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+220+dx,1000+dy]}],"expression":WOB}})
T_("dcl","LESS",41.4,44.6,1230,64,GRN,900,x=W/2-220)
T_("dtl","MORE",41.6,44.6,1230,64,RED,900,x=W/2+220)
T_("d4","Surprising, right?",42.4,44.6,1420,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 verdict ----
T_("e0","THE VERDICT",44.8,53.6,400,110,LIM)
T_("e1","Not totally wrong…",45.4,53.6,600,70,WHT,900,pop=False)
T_("e2","just WAY TOO GENEROUS",46.6,53.6,740,74,ORG)
S_("ewat",ell(130,170,CYN,(0,20))+path([(-62,0),(62,0),(0,-120)],CYN),48.6,53.6,(W/2-300,1150),{"scale":popin(5.0,0.3)})
T_("ewl","WETNESS",48.8,53.6,1330,48,CYN,900,x=W/2-300,pop=False)
T_("eplus","+",49.2,53.6,1150,110,WHT,900,x=W/2-120)
S_("eflr",floor(0,240)[:0]+rr(220,220,"#E6EEF5",20,(0,0))+line([(0,-110),(0,110)],"#9FB0C0",6)+line([(-110,0),(110,0)],"#9FB0C0",6),49.4,53.6,(W/2+60,1150),{"scale":popin(4.2,0.3)})
T_("efl","FLOOR",49.6,53.6,1330,48,WHT,900,x=W/2+60,pop=False)
T_("egt",">",50.2,53.6,1150,110,YEL,900,x=W/2+230)
S_("eclk",ring(170,170,WHT,10,(0,0))+line([(0,0),(0,-55)],WHT,10)+line([(0,0),(40,0)],WHT,10),50.4,53.6,(W/2+380,1150),{"scale":popin(3.2,0.3)})
T_("eck","CLOCK",50.6,53.6,1330,48,GRY,900,x=W/2+380,pop=False)
T_("e3","(more transfer after 1s, 5s, 30s…)",51.2,53.6,1560,40,GRY,800,pop=False)
# ---- OUT ----
T_("o1","5 seconds? Germs need <1.",53.8,60,600,92,WHT)
T_("o2","Would you still eat it?",54.8,60,800,72,YEL)
T_("o3","Comment below • Follow Explain in 60",55.8,60,1000,48,CYN,800,pop=False,wrap=1040)
S_("obr",bread(0.9,True),56.2,60,(W/2,1420),{"scale":popin(3.8,0.3)})
S_("og",germ(0.8),56.8,60,(W/2+180,1300),{"scale":popin(3.2,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+180,1300]}],"expression":WOB}})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#03120A"},"layers":L}
json.dump(scene,open("ep31/scene.json","w")); print(len(L))
