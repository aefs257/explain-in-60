import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/6f40f4e5-26f1-447f-8c93-9a1b161a8e52.m4a"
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
NAVY="#1C0E05"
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

ORG="#FF9A3C"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF4D5E"; GRN="#4ADE80"; MNT="#5EF2C8"; PNK="#FF8FB1"; CYN="#4FE3FF"; GRY="#C9B49F"; SKN="#F2C29B"; DK="#3A2410"; BLU="#7AA8FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#6A3A1A"},{"offset":1,"color":"#120804"}]}]}
layer("bg",bg,0,T)
random.seed(35)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,YEL,(0,0))),0,T,{"opacity":{"expression":f"return 0.12+0.3*math.max(0,math.sin(time*1.8+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def clock(s=1.0,c=RED):
    it=ell(110*s,110*s,c,(-150*s,-190*s))+ell(110*s,110*s,c,(150*s,-190*s))+rr(140*s,40*s,"#5A3A1E",16*s,(0,-235*s))
    it+=line([(-120*s,170*s),(-160*s,230*s)],"#5A3A1E",22*s)+line([(120*s,170*s),(160*s,230*s)],"#5A3A1E",22*s)
    it+=ell(420*s,420*s,c,(0,0))+ell(340*s,340*s,"#FFF6E8",(0,0))
    for k in range(12):
        a=math.radians(k*30); it+=ell(16*s,16*s,DK,(math.cos(a)*140*s,math.sin(a)*140*s))
    it+=line([(0,0),(0,-110*s)],DK,14*s)+line([(0,0),(80*s,30*s)],DK,12*s)+ell(26*s,26*s,DK,(0,0))
    return it
def face(s=1.0,sleepy=True):
    it=ell(320*s,320*s,SKN,(0,0))
    if sleepy: it+=line([(-90*s,-10*s),(-40*s,-10*s)],DK,12*s)+line([(40*s,-10*s),(90*s,-10*s)],DK,12*s)+ell(60*s,30*s,DK,(0,80*s),0.8)
    else: it+=ell(40*s,40*s,DK,(-65*s,-10*s))+ell(40*s,40*s,DK,(65*s,-10*s))+line([(-50*s,70*s),(0,95*s),(50*s,70*s)],DK,12*s)
    return it
def person(c): return ell(40,40,c,(0,-34))+rr(56,50,c,24,(0,16))
def bed(s=1.0): return rr(620*s,90*s,"#8B5A2B",20*s,(0,60*s))+rr(600*s,90*s,"#F2E6D8",30*s,(0,0))+rr(160*s,70*s,WHT,30*s,(-200*s,-50*s))+rr(400*s,100*s,BLU,40*s,(90*s,-30*s))+rr(30*s,200*s,"#8B5A2B",10*s,(-310*s,0))
def warn(s=1.0): return path([(0,-150*s),(170*s,140*s),(-170*s,140*s)],YEL)+rr(30*s,120*s,DK,10*s,(0,10*s))+ell(34*s,34*s,DK,(0,100*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
RING="local k=(time<2.0) and 1 or 0; return value+k*7*math.sin(time*80)"
CP=(W/2,1150)
# ---- HOOK ----
layer("pulse",{"kind":"color","color":"#FF9A3C"},0,5.0,{"opacity":{"expression":"local p=(time%0.25)/0.25; local k=(time<2.0) and 1 or 0.3; return k*(0.05+0.16*math.exp(-p*7))"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hclock",shape(clock(1.15)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":0}],"expression":RING},"position":{"keyframes":[{"time":0,"value":list(CP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]},{"time":2.0,"value":[1,1],"easing":POP},{"time":2.15,"value":[1.12,0.85]},{"time":2.4,"value":[1,1]}]}},pos=CP)
for side in [-1,1]:
    for k in range(3):
        layer(f"hrl{side}{k}",shape(line([(0,-40),(0,40)],YEL,12)),0,2.0,{"opacity":{"expression":f"return math.max(0,math.sin(time*20+{k}))"},"rotation":{"keyframes":[{"time":0,"value":side*(20+k*25)}]}},pos=(CP[0]+side*(330+k*20),CP[1]-260+k*90))
layer("hhand",shape(rr(300,200,SKN,60,(0,0))+rr(70,200,SKN,35,(-110,-150))+rr(70,220,SKN,35,(-35,-160))+rr(70,220,SKN,35,(40,-160))+rr(70,200,SKN,35,(115,-150))),1.6,3.6,{"opacity":fadeio(2.0,0.05,0.4),"position":{"keyframes":[{"time":0,"value":[CP[0],420],"easing":"ease_in"},{"time":0.4,"value":[CP[0],CP[1]-480],"easing":"ease_out"},{"time":0.8,"value":[CP[0],CP[1]-560]}]},"rotation":{"keyframes":[{"time":0,"value":180}]}},pos=(CP[0],420))
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i,(dx,dy,sz) in enumerate([(220,-330,90),(300,-420,110),(380,-520,130)]):
    layer(f"hz{i}",{"kind":"text","text":"Z","font":{"family":"inter-variable","size":sz,"weight":900},"color":BLU,"alignment":"center","verticalAlign":"center","stroke":{"width":12,"color":NAVY,"order":"fill-over-stroke"}},2.3+i*0.25,5.0,{"opacity":fadeio(2.7-i*0.25,0.1),"scale":popin(2.7-i*0.25,0.3),"position":{"keyframes":[{"time":0,"value":[CP[0]+dx,CP[1]+dy]}],"expression":"return value+Vec.v2(0,-12*math.sin(time*3))"}},pos=(CP[0]+dx,CP[1]+dy))
T_("hsnz","SNOOZE",2.0,5.0,CP[1]+330,64,YEL,900)
HT("ht1","SNOOZE = EVIL?",0,1.0,440,140,RED)
HT("ht2","MAYBE NOT.",1.0,2.0,440,170,MNT)
HT("ht3","SCIENCE TESTED IT",2.0,3.4,440,130,YEL)
HT("ht4","ONE BIG CATCH →",3.4,5.0,440,130,WHT,0.3)
# ---- A 5-14 inertia ----
T_("a0","SLEEP INERTIA",5.1,14.1,400,110,BLU)
S_("aface",face(1.0,True),5.4,14.1,(W/2,920),{"scale":popin(8.7,0.3),"rotation":{"keyframes":[{"time":0,"value":0}],"expression":"return 6*math.sin(time*1.5)"}})
for i in range(5):
    x=random.randint(120,960); y=random.randint(700,1150)
    layer(f"afog{i}",shape(ell(260,110,"#D9CFC4",(0,0),0.25)+ell(160,90,"#D9CFC4",(60,-30),0.25)),5.6+i*0.2,14.1,{"opacity":fadeio(8.5-i*0.2,0.5),"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(40*math.sin(time*0.8+{i}),0)"}},pos=(x,y))
T_("a1","that GROGGY feeling",6.2,14.1,1200,64,WHT,900,pop=False)
mn="local t=math.min(1,time/0.8); t=1-(1-t)^3; return tostring(math.floor(15*t+0.5))..'–'..tostring(math.floor(60*t+0.5))..' MIN'"
layer("amin",{"kind":"text","text":{"expression":mn},"font":{"family":"inter-variable","size":150,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},9.6,14.1,{"opacity":fadeio(4.5,0.1),"scale":popin(4.5,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,1430))
T_("a2","usually fades within",9.4,14.1,1320,48,GRY,800,pop=False)
# ---- B 14.2-24 survey ----
T_("b0","THE SURVEY",14.3,24.1,400,110,ORG)
T_("b1","~1,700 people • Sweden • 2023",14.6,24.1,540,48,GRY,800,pop=False)
for r in range(5):
    for c in range(10):
        k=r*10+c; on=k<35
        layer(f"bp{k}",shape(person(ORG if on else "#6B5440")),14.8+k*0.02,24.1,{"opacity":fadeio(9.3-k*0.02,0.15),"scale":popin(9.3-k*0.02,0.3)},pos=(W/2-405+c*90,1180+r*110))
pc="local t=math.min(1,time/0.8); t=1-(1-t)^3; return tostring(math.floor(69*t+0.5))..'%'"
layer("bpct",{"kind":"text","text":{"expression":pc},"font":{"family":"inter-variable","size":240,"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},16.4,24.1,{"opacity":fadeio(7.7,0.1),"scale":popin(7.7,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,800))
T_("b2","snooze or set extra alarms",17.4,24.1,990,56,WHT,900,pop=False)
T_("b3","(at least sometimes)",18.4,24.1,1060,40,GRY,800,pop=False)
# ---- C 24.2-34 lab ----
T_("c0","THE SLEEP LAB",24.3,34.1,400,110,MNT)
S_("cbed",bed(1.2),24.5,34.1,(W/2,880),{"scale":popin(9.6,0.3)})
layer("cbz",{"kind":"text","text":"Zz","font":{"family":"inter-variable","size":90,"weight":900},"color":BLU,"alignment":"center","verticalAlign":"center","stroke":{"width":12,"color":NAVY,"order":"fill-over-stroke"}},25.0,34.1,{"opacity":fadeio(9.1,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-150,700]}],"expression":"return value+Vec.v2(0,-15*math.sin(time*2))"}},pos=(W/2-150,700))
T_("c1","31 regular snoozers",25.4,34.1,1090,60,WHT,900,pop=False)
T_("c2","30 MIN of snoozing",26.4,34.1,1190,72,YEL)
T_("c3","lost a BIT of sleep",28.6,34.1,1360,56,ORG,900,x=W/2,pop=False)
T_("c4","NOT sleepier",30.6,34.1,1510,84,GRN)
S_("cchk",line([(-50,0),(-12,38),(60,-50)],GRN,20),30.8,34.1,(W/2-330,1510),{"scale":popin(3.3,0.3)})
# ---- D 34.2-44.5 sharper ----
T_("d0","But wait…",34.3,44.6,400,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
bulb=ell(240,240,YEL,(0,0))+rr(110,80,"#B8B8C8",14,(0,150))+line([(-30,190),(30,190)],"#8A8A9A",10)
S_("dbulb",bulb,35.0,39.6,(W/2,820),{"scale":popin(4.6,0.3)})
layer("dglow",shape(ell(420,420,YEL,(0,0),0.2)),35.2,39.6,{"opacity":{"expression":"return 0.5+0.5*math.sin(time*5)"}},pos=(W/2,820))
T_("d1","a little SHARPER on some tests",36.0,39.6,1130,58,YEL,900,pop=False)
T_("d2","right after waking",37.0,39.6,1220,46,GRY,800,pop=False)
gr=G([{"type":"path","closed":False,"vertices":[{"point":[-420,-120]},{"point":[-300,-40]},{"point":[-200,80]},{"point":[-60,80]},{"point":[40,-20]},{"point":[160,-110]},{"point":[300,-120]},{"point":[420,-150]}]},{"type":"stroke","color":BLU,"width":14},{"type":"trim","start":0,"end":1}])
S_("dgr",gr,39.8,44.6,(W/2,1000),{"scale":popin(4.8,0.3)})
T_("dg1","deep sleep",40.2,44.6,1150,44,BLU,900,x=W/2-130,pop=False)
T_("dg2","light sleep",40.4,44.6,760,44,GRY,900,x=W/2+330,pop=False)
S_("dpin",ell(40,40,GRN,(0,0))+ring(70,70,GRN,6,(0,0)),41.0,44.6,(W/2+380,850),{"scale":popin(3.6,0.3)})
T_("d3","NOT yanked out of deep sleep",41.4,44.6,1340,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("d4","(maybe why)",42.6,44.6,1430,42,GRY,800,pop=False)
# ---- E 44.7-53.5 catch ----
T_("e0","THE CATCH",44.8,53.6,400,120,RED)
S_("ewarn",warn(1.0),45.0,53.6,(W/2,760),{"scale":popin(8.6,0.3),"rotation":{"keyframes":[{"time":0,"value":0}],"expression":"return 4*math.sin(time*6)"}})
T_("e1","only HABITUAL snoozers",46.0,53.6,1010,62,WHT,900,pop=False)
T_("e2","who fall back asleep EASILY",47.4,53.6,1100,52,GRY,800,pop=False)
T_("e3","Not you?",49.4,53.6,1290,80,YEL)
T_("e4","JUST GET UP.",50.4,53.6,1440,110,GRN,anim=[{"preset":"shake","params":{"intensity":0.3}}])
layer("eup",shape(face(0.5,False)),50.6,53.6,{"opacity":fadeio(3.0,0.1),"position":{"keyframes":[{"time":0,"value":[W/2,1800],"easing":POP},{"time":0.4,"value":[W/2,1640]}]}},pos=(W/2,1800))
# ---- OUT ----
T_("o1","Your snooze button",53.8,60,560,90,WHT)
T_("o2","might NOT be evil.",54.4,60,690,96,MNT)
T_("o3","Just remember the catch.",55.4,60,830,66,YEL,anim=[{"preset":"word_lift"}],pop=False)
T_("o4","Follow Explain in 60",56.2,60,950,48,CYN,800,pop=False)
layer("oclk",shape(clock(0.7)),56.2,60,{"opacity":fadeio(3.8,0.2),"scale":popin(3.8,0.3),"rotation":{"expression":"return 4*math.sin(time*30)*math.max(0,math.sin(time*2))"}},pos=(W/2,1400))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#120804"},"layers":L}
json.dump(scene,open("ep35/scene.json","w")); print(len(L))
