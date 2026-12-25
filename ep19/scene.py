import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9737984e-483c-4c8e-9b02-aad94217e1e1.m4a"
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
NAVY="#2B2140"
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

COR="#F26B5B"; TEAL="#2A9D8F"; MUST="#E9A23B"; INK="#2B2140"; WOOD="#8A5A36"; GLS="#BFE6F2"; SANDC="#E9B44C"; WHT="#FFFFFF"; GRY="#A79E8F"; PLUM="#7A4E9C"; GRN="#3FB47C"; RED="#E5484D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1400],
    "colorStops":[{"offset":0,"color":"#FFF4DF"},{"offset":1,"color":"#E6CFA6"}]}]}
layer("bg",bg,0,T)
random.seed(19)
for i in range(14):
    x=random.randint(20,1060); y=random.randint(300,1850); ph=random.uniform(0,6); c=random.choice([COR,TEAL,MUST])
    layer(f"dot{i}",shape(ell(14,14,c,(0,0),0.35)),0,T,{"position":{"expression":f"return Vec.v2({x}+12*math.sin(time*0.6+{i}), {y}+12*math.cos(time*0.5+{i}))"}},pos=(x,y))
def ink(id,t,s,e,y,size=56,c=INK,x=W/2,wrap=920,weight=800,anim=None):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center"}
    if anim: cont["animations"]=anim
    return layer(id,cont,s,e,{"opacity":fadeio(d)},pos=(x,y))
def hourglass():
    return (rr(420,40,WOOD,14,(0,-330))+rr(420,40,WOOD,14,(0,330))+rr(26,660,WOOD,12,(-185,0))+rr(26,660,WOOD,12,(185,0))
            +path([(-150,-310),(150,-310),(14,-10),(14,10),(150,310),(-150,310),(-14,10),(-14,-10)],GLS,0.45))
def pie(id,s,e,pos,frac,c,size=360):
    d=snap(e)-snap(s)
    layer(id+"b",shape(ell(size,size,"#FFFFFF",(0,0),0.9)+ring(size,size,INK,8,(0,0))),s,e,{"opacity":fadeio(d),"scale":popin(d,0.3)},pos=pos)
    p={"kind":"shape","items":[{"type":"ellipse","size":[size/2,size/2]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0.4,"value":0,"easing":"ease_out"},{"time":1.4,"value":frac}]}},{"type":"stroke","color":c,"width":size/2}]}
    layer(id+"p",p,s,e,{"opacity":fadeio(d),"rotation":{"keyframes":[{"time":0,"value":-90}]}},pos=pos)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*34; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":COR},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.06+0.22*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.9,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":INK},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.45,"easing":"ease_out"},{"time":0.5,"value":0}]}})
HP=(W/2,1120)
hgan={"opacity":fadeio(5.0,0.01),"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(HP)}],"expression":SHK},
    "rotation":{"keyframes":[{"time":0,"value":0},{"time":2.4,"value":0,"easing":{"kind":"cubic_bezier","control":[0.3,1.6,0.6,1]}},{"time":2.8,"value":180}]}}
layer("hglass",shape(hourglass()),0,5.0,hgan,pos=HP)
layer("hsandT",shape(path([(-120,-290),(120,-290),(0,-30)],SANDC)),0,5.0,{**hgan,"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1],"easing":"ease_in"},{"time":2.4,"value":[0.3,0.3]}]}},pos=HP)
layer("hsandB",shape(path([(-130,300),(130,300),(0,150)],SANDC)),0,5.0,hgan,pos=HP)
layer("hstream",shape(rr(10,300,SANDC,5,(0,150))),0.3,2.4,{"opacity":fadeio(2.1,0.05,0.05),"position":{"keyframes":[{"time":0,"value":list(HP)}],"expression":"return value+Vec.v2(0,0)"}},pos=HP)
cracks=[[(0,-60),(-50,-130),(-30,-200),(-90,-260)],[(0,-60),(60,-120),(100,-220)],[(0,60),(40,140),(110,220)]]
for i,pts in enumerate(cracks):
    layer(f"hcr{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},
        {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.25,"value":1}]}},{"type":"stroke","color":INK,"width":7}]},2.5,5.0,{"opacity":fadeio(2.5,0.01),"rotation":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":180}]}},pos=HP)
for i in range(10):
    a=math.radians(i*36); dx=math.cos(a)*random.uniform(300,480); dy=math.sin(a)*random.uniform(300,480)
    layer(f"hgr{i}",shape(ell(16,16,SANDC,(0,0))),2.5,3.8,{"opacity":fadeio(1.3,0.01,0.4),"position":{"keyframes":[{"time":0,"value":list(HP),"easing":"ease_out"},{"time":1.2,"value":[HP[0]+dx,HP[1]+dy]}]}},pos=HP)
cnt="local t=math.min(1,time/2.3); t=t*t; return tostring(math.floor(365*(1-t)+0.5))"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":220,"weight":900},"color":COR,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":INK,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.25}}]},0.05,5.0,
    {"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":2.3,"value":[1,1],"easing":"ease_out"},{"time":2.45,"value":[1.25,1.25]},{"time":2.7,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,420))
T_("hlbl","DAYS LEFT…",0.4,5.0,600,60,MUST,pop=False)
q=txt("Where did the YEAR go?!",92,COR,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1720))
# ---- A 5-14 proportional ----
T_("a0","1 YEAR = ?",5.1,14.1,420,120,TEAL)
for i,(age,frac,c,lbl,st) in enumerate([("AGE 5",0.2,COR,"1/5 of your life",5.6),("AGE 50",0.02,PLUM,"1/50 of your life",8.4)]):
    x=W/2-230+i*460
    pie(f"ap{i}",st,14.1,(x,880),frac,c,360)
    T_(f"aag{i}",age,st,14.1,620,64,c,x=x)
    ink(f"alb{i}",lbl,st+0.6,14.1,1110,46,INK,x=x,wrap=420,weight=900)
ink("a1","Paul Janet's \"proportional\" idea (1800s)",10.6,14.1,1300,40,INK)
T_("a2","Each year = a SMALLER slice",11.2,14.1,1560,62,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 memory markers ----
T_("b0","BUT MEMORY MATTERS MORE",14.3,24.1,420,72,PLUM)
cards=[(COR,-14),(TEAL,8),(MUST,-6),(PLUM,12),(GRN,-10),(COR,4)]
for i,(c,rot) in enumerate(cards):
    x=W/2-300+(i%3)*300; y=760+(i//3)*300; st=15.4+i*0.35
    lay=S_(f"bcd{i}",rr(220,240,WHT,16,(0,0))+rr(190,150,c,10,(0,-20),0.85)+rr(120,14,"#D8CBB4",7,(0,95)),st,24.1,(x,y),{"scale":popin(24.1-st,0.3)})
    lay["transform"]["rotation"]=rot
ink("b1","New memories = markers of time",19.6,24.1,1360,52,INK,weight=900)
T_("b2","More markers → time FEELS longer",20.6,24.1,1560,60,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 kid vs adult timelines ----
T_("c0","CHILDHOOD vs ADULT",24.3,34.1,420,84,COR)
ink("ck","KID",25.0,34.1,640,52,COR,x=150,weight=900)
ink("cad","ADULT",28.6,34.1,1020,52,PLUM,x=170,weight=900)
S_("cl1",rr(760,10,INK,5,(0,0)),25.0,34.1,(W/2+80,740))
S_("cl2",rr(760,10,INK,5,(0,0)),28.6,34.1,(W/2+80,1120))
firsts=["1st bike","1st school","1st trip","1st friend","1st snow","1st pet"]
for i,f_ in enumerate(firsts):
    x=W/2-260+i*136; st=25.4+i*0.4; y=740-(60 if i%2 else -60)
    S_(f"cst{i}",G([{"type":"polystar","starType":"star","points":5,"outerRadius":46,"innerRadius":20},{"type":"fill","color":[COR,TEAL,MUST,PLUM,GRN,COR][i]}]),st,34.1,(x,740),{"scale":popin(34.1-st,0.3)})
    ink(f"cfl{i}",f_,st,34.1,y,28,INK,x=x,wrap=150,weight=900)
for i in range(6):
    x=W/2-260+i*136; st=29.0+i*0.25
    S_(f"crt{i}",rr(110,60,GRY,12,(0,0),0.9),st,34.1,(x,1120),{"scale":popin(34.1-st,0.3)})
ink("crep","work • sleep • repeat",30.4,34.1,1210,40,GRY,weight=900)
T_("c1","Days BLUR → fewer markers",31.2,34.1,1560,64,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 holiday paradox ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d0s","THE HOLIDAY PARADOX",35.0,44.6,560,66,TEAL)
sun=G([{"type":"polystar","starType":"star","points":12,"outerRadius":110,"innerRadius":80},{"type":"fill","color":MUST}])+ell(140,140,"#FFD166",(0,0))
S_("dsun",sun,35.4,44.6,(W/2+330,760),{"scale":popin(9.2,0.3),"rotation":{"expression":"return time*20"}})
S_("dsuit",rr(300,220,COR,30,(0,20))+rr(120,50,INK,16,(0,-110))+rr(300,16,"#C4473A",8,(0,20)),35.6,44.6,(W/2-260,780),{"scale":popin(9.0,0.3)})
for i,(lbl,w_,c,st) in enumerate([("DURING: flies by",220,COR,37.2),("LOOKING BACK: feels LONG",760,TEAL,38.8)]):
    y=1060+i*200
    ink(f"dbl{i}",lbl,st,44.6,y-70,44,INK,weight=900)
    layer(f"dbar{i}",shape(rr(w_,70,c,35,(w_/2,0))),st,44.6,{"opacity":fadeio(44.6-st),"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(W/2-380,y))
ink("dcr","— psychologist Claudia Hammond",40.6,44.6,1470,40,PLUM,weight=900)
T_("d1","New experiences = rich memories",41.2,44.6,1640,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 stretch time ----
T_("e0","STRETCH YOUR YEAR",44.8,53.6,420,88,GRN)
pin=ell(130,130,COR,(0,-40))+path([(-55,0),(55,0),(0,110)],COR)+ell(50,50,WHT,(0,-40))
skill=G([{"type":"polystar","starType":"star","points":5,"outerRadius":80,"innerRadius":34},{"type":"fill","color":MUST}])
route=line([(-80,80),(-40,0),(30,30),(80,-70)],TEAL,16)+path([(60,-90),(100,-80),(80,-40)],TEAL)
for i,(it,lbl,st) in enumerate([(pin,"NEW PLACES",45.4),(skill,"NEW SKILLS",46.2),(route,"NEW ROUTE HOME",47.0)]):
    x=W/2-320+i*320
    S_(f"eic{i}",ell(250,250,WHT,(0,0),0.95)+ring(250,250,INK,6,(0,0))+it,st,53.6,(x,820),{"scale":popin(53.6-st,0.3)})
    ink(f"eil{i}",lbl,st,53.6,1010,40,INK,x=x,wrap=300,weight=900)
cl=ring(300,300,INK,14,(0,0))+rr(14,110,INK,7,(0,-50))+rr(12,80,COR,6,(35,0))
S_("eclk",cl,49.0,53.6,(W/2,1300),{"scale":{"keyframes":[{"time":0,"value":[0.6,0.6],"easing":"ease_out"},{"time":2.5,"value":[1.15,1]}]}})
T_("e1","New memories MIGHT stretch your year",49.6,53.6,1600,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Did THIS year fly by?",53.8,60,620,96,WHT)
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,MUST,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.35}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#E6CFA6"},"layers":L}
json.dump(scene,open("ep19/scene.json","w")); print(len(L))
