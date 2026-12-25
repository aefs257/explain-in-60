import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/8eeda903-1d14-495a-a3a0-dbb1c5e5bec4.m4a"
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
NAVY="#03202A"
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

AQU="#3FD8FF"; BLU="#2A8CFF"; SKN="#F2C29B"; SHD="#C98E64"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF4D5E"; GRN="#4ADE80"; ORG="#FF9A3C"; GRY="#8FB3C4"; DK="#0B3348"; PNK="#FF8FB1"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#0C5C7E"},{"offset":1,"color":"#021018"}]}]}
layer("bg",bg,0,T)
random.seed(32)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ring(16,16,AQU,3,(0,0))),0,T,{"opacity":{"expression":f"return 0.15+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(0,-((time*30+{ph*100:.0f})%300))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
FX=[-135,-45,45,135]; FL=[260,300,290,240]
def hand(s=1.0,wrinkle=False,down=True):
    sg=1 if down else -1
    it=rr(360*s,340*s,SKN,70*s,(0,-170*sg*s))
    for x,l in zip(FX,FL): it+=rr(80*s,l*s,SKN,40*s,(x*s,(l/2-20)*sg*s))
    it+=grp(rr(80*s,200*s,SKN,40*s,(0,0)),pos=(-215*s,-150*sg*s),rot=35*sg)
    if wrinkle:
        for x,l in zip(FX,FL):
            for k in range(4):
                y=(l-40-k*24)*sg*s; xx=x*s; w=26*s
                it+=line([(xx-w,y),(xx-w/2,y-7*s),(xx,y),(xx+w/2,y-7*s),(xx+w,y)],SHD,5*s)
    return it
def fingertip(s=1.0,wrinkle=True,c=SKN):
    it=rr(200*s,440*s,c,100*s,(0,0))+ell(110*s,80*s,"#F8DCC4",(0,-140*s),0.8)
    if wrinkle:
        for k in range(7):
            y=-160*s+k*36*s; w=80*s
            it+=line([(-w,y),(-w/2,y-12*s),(0,y),(w/2,y-12*s),(w,y)],SHD,7*s)
    return it
def water(w=W,h=620,op=0.6):
    pts=[(-w/2,h)]+[(-w/2+i*w/12,(-14 if i%2 else 14)) for i in range(13)]+[(w/2,h)]
    return path(pts,BLU,op)+line([(-w/2+i*w/12,(-14 if i%2 else 14)) for i in range(13)],AQU,8)
def marble(c,s=1.0): return ell(80*s,80*s,c,(0,0))+ell(26*s,26*s,WHT,(-14*s,-14*s),0.7)
WOB="return value+Vec.v2(6*math.sin(time*5),4*math.cos(time*4))"
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":"#3FD8FF"},0,5.0,{"opacity":{"expression":"local p=(time%0.6)/0.6; return 0.05+0.18*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hhand",shape(hand(1.15)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2+40,1000],"easing":"ease_in_out"},{"time":1.6,"value":[W/2+40,1130]}],"expression":SHK}},pos=(W/2+40,1000))
layer("hhand2",shape(hand(1.15,True)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":[W/2+40,1130],"easing":POP},{"time":0.35,"value":[W/2+40,990]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.15,1.15],"easing":POP},{"time":0.35,"value":[1,1]}]}},pos=(W/2+40,990))
layer("hwater",shape(water()),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2,1380]}],"expression":"return value+Vec.v2(10*math.sin(time*3),6*math.sin(time*5))"}},pos=(W/2,1380))
for i in range(10):
    x=W/2+40+random.choice(FX)*1.15+random.randint(-30,30)
    layer(f"hbub{i}",shape(ring(30,30,WHT,4,(0,0),0.8)),0.2+i*0.17,2.0,{"opacity":fadeio(1.8-i*0.17,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[x,1520],"easing":"ease_out"},{"time":1.2,"value":[x,1390]}]}},pos=(x,1520))
layer("flash2",{"kind":"color","color":AQU},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i in range(8):
    a=math.radians(-160+i*20); dx=math.cos(a)*380; dy=math.sin(a)*260
    layer(f"hdrop{i}",shape(ell(34,46,AQU,(0,0))),2.0,3.3,{"opacity":fadeio(1.3,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[W/2+40,1380],"easing":"ease_out"},{"time":1.1,"value":[W/2+40+dx,1380+dy]}]}},pos=(W/2+40,1380))
# nerve zaps along fingers
for i,x in enumerate(FX):
    layer(f"hnz{i}",shape(line([(0,-200),(18,-140),(-18,-80),(18,-20),(-10,40)],YEL,9)),2.1+i*0.08,5.0,{"opacity":{"expression":f"return 0.4+0.6*math.max(0,math.sin(time*16+{i}))"}},pos=(W/2+40+x*1.15,990+60))
HT("ht1","PRUNEY FINGERS?",0,1.0,440,130,AQU)
HT("ht2","NOT SOGGY SKIN.",1.0,2.0,440,130,RED)
HT("ht3","YOUR NERVES DID IT",2.0,3.4,440,120,YEL)
HT("ht4","BUT WHY? →",3.4,5.0,440,150,WHT,0.3)
# ---- A 5-14 old idea ----
T_("a0","THE OLD IDEA",5.1,9.6,400,100,AQU)
S_("asp",fingertip(1.0,False),5.4,9.6,(W/2,980),{"scale":{"keyframes":[{"time":0,"value":[0.6,0.6],"easing":POP},{"time":0.5,"value":[1,1]},{"time":2.5,"value":[1.2,1.05]}]}})
for i in range(8):
    x=W/2+random.randint(-260,260)
    layer(f"adr{i}",shape(ell(30,42,AQU,(0,0))),5.8+i*0.25,9.6,{"opacity":fadeio(3.8-i*0.25,0.05),"position":{"keyframes":[{"time":0,"value":[x,640],"easing":"ease_in"},{"time":0.8,"value":[W/2+random.randint(-60,60),900]}]}},pos=(x,640))
T_("a1","Skin soaks up water & swells?",6.6,9.6,1360,56,WHT,900,pop=False)
S_("ax",line([(-150,-150),(150,150)],RED,26)+line([(150,-150),(-150,150)],RED,26),8.4,9.6,(W/2,980),{"scale":popin(1.2,0.3)},fi=0.1)
T_("a2","SINCE THE",9.8,14.1,560,64,GRY,900,pop=False)
yr="local t=math.min(1,time/0.9); t=1-(1-t)^3; return tostring(math.floor(1900+30*t+0.5))..'s'"
layer("ayr",{"kind":"text","text":{"expression":yr},"font":{"family":"inter-variable","size":220,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},9.9,14.1,{"opacity":fadeio(4.2,0.1),"scale":popin(4.2,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,780))
clip=rr(300,380,"#C88A4A",20,(0,0))+rr(250,310,WHT,10,(0,20))+rr(120,40,GRY,10,(0,-180))
for k in range(4): clip+=rr(180,16,"#B0C4D0",6,(0,-60+k*50))
S_("aclip",clip,10.6,14.1,(W/2,1220),{"scale":popin(3.5,0.3),"rotation":{"keyframes":[{"time":0,"value":-6}]}})
T_("a3","doctors noticed something weird…",11.6,14.1,1560,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 clue ----
T_("b0","THE CLUE",14.3,24.1,400,110,YEL)
S_("bf1",fingertip(0.75,False),14.6,19.0,(W/2-220,920),{"scale":popin(4.4,0.3)})
S_("bf2",fingertip(0.75,True),15.0,19.0,(W/2+220,920),{"scale":popin(4.0,0.3)})
T_("bl1","NERVE DAMAGE",15.4,19.0,1230,44,RED,900,x=W/2-220,pop=False,wrap=400)
T_("bl1b","no wrinkles",15.8,19.0,1290,40,WHT,800,x=W/2-220,pop=False)
T_("bl2","HEALTHY NERVES",15.6,19.0,1230,44,GRN,900,x=W/2+220,pop=False,wrap=400)
T_("bl2b","wrinkles",16.0,19.0,1290,40,WHT,800,x=W/2+220,pop=False)
T_("b1","= it's a REFLEX",16.8,19.0,1460,70,AQU)
# chain diagram
T_("bc1","NERVES",19.2,24.1,640,64,YEL,x=W/2)
S_("bnz",line([(-300,0),(-200,-40),(-100,40),(0,-40),(100,40),(200,-40),(300,0)],YEL,12),19.3,24.1,(W/2,740))
T_("bc2","↓ squeeze",19.9,24.1,840,48,WHT,800,pop=False)
layer("bves",shape(rr(700,90,RED,45,(0,0))+rr(700,30,"#FF8A96",15,(0,-15),0.6)),20.0,24.1,{"opacity":fadeio(4.1,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"local p=math.min(1,math.max(0,time-0.6)/0.8); return Vec.v2(1,1-0.55*p+0.05*math.sin(time*8))"}},pos=(W/2,960))
T_("bc3","BLOOD VESSELS tighten",20.2,24.1,1070,48,RED,900,pop=False)
S_("bsk",fingertip(0.55,True),21.4,24.1,(W/2,1360),{"scale":popin(2.7,0.3)})
T_("bc4","skin folds into wrinkles",22.0,24.1,1650,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 treads ----
T_("c0","RAIN TREADS?",24.3,34.1,400,110,AQU)
tire=ell(420,420,"#1E2A33",(0,0))+ell(220,220,"#5D6E7A",(0,0))+ell(80,80,"#1E2A33",(0,0))
for k in range(12):
    a=math.radians(k*30); tire+=grp(rr(40,70,"#33444F",8,(0,0)),pos=(math.cos(a)*175,math.sin(a)*175),rot=k*30+90)
layer("ctire",shape(tire),24.6,28.6,{"opacity":fadeio(4.0,0.2),"scale":popin(4.0,0.3),"rotation":{"expression":"return time*60"}},pos=(W/2-220,900))
S_("cfin",fingertip(0.7,True),25.0,28.6,(W/2+230,900),{"scale":popin(3.6,0.3)})
T_("ceq","≈",25.6,28.6,900,120,WHT,900,x=W/2)
T_("c1","drain water → better grip?",26.0,28.6,1300,56,WHT,900,pop=False)
T_("c2","2013 STUDY: wet marbles",28.8,34.1,620,60,YEL)
pc="local t=math.min(1,time/0.8); t=1-(1-t)^3; return tostring(math.floor(12*t+0.5))..'%'"
layer("cpct",{"kind":"text","text":{"expression":pc},"font":{"family":"inter-variable","size":240,"weight":900},"color":GRN,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},29.4,34.1,{"opacity":fadeio(4.7,0.1),"scale":popin(4.7,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,900))
T_("c3","FASTER with wrinkly fingers",30.0,34.1,1100,56,WHT,900,pop=False)
for i,c in enumerate([AQU,PNK,YEL,GRN,ORG]):
    x0=W/2-360; x1=W/2+360
    layer(f"cm{i}",shape(marble(c)),30.4+i*0.6,34.1,{"opacity":fadeio(3.7-i*0.6,0.1),"position":{"keyframes":[{"time":0,"value":[x0,1400],"easing":"ease_in_out"},{"time":0.5,"value":[W/2,1300]},{"time":1.0,"value":[x1,1400]}]}},pos=(x0,1400))
S_("cbowl1",G([{"type":"ellipse","size":[220,90],"position":[0,0]},{"type":"stroke","color":WHT,"width":8}]),30.2,34.1,(W/2-360,1430))
S_("cbowl2",G([{"type":"ellipse","size":[220,90],"position":[0,0]},{"type":"stroke","color":WHT,"width":8}]),30.2,34.1,(W/2+360,1430))
# ---- D 34.2-44.5 but wait ----
T_("d0","But wait…",34.3,44.6,400,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
S_("dm",marble(ORG,2.2),35.0,39.4,(W/2-260,820),{"scale":popin(4.4,0.3)})
T_("dml","DRY objects",35.2,39.4,1000,48,WHT,900,x=W/2-260,pop=False)
T_("d1","NO DIFFERENCE",35.6,39.4,820,70,ORG,x=W/2+200,wrap=460)
T_("d2","Later study:",39.6,44.6,700,64,GRY,900,pop=False)
T_("d3","NO GRIP BOOST",40.0,44.6,860,100,RED)
for i,(x,y) in enumerate([(220,1200),(540,1260),(860,1200)]):
    T_(f"dq{i}","?",41.2+i*0.3,44.6,y,160,YEL,900,x=x)
T_("d4","Scientists are still testing it",42.2,44.6,1500,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 takeaway ----
T_("e0","THE TAKEAWAY",44.8,53.6,400,100,GRN)
T_("e1","NOT just soggy skin",45.4,53.6,580,64,WHT,900)
S_("ex",line([(-40,-40),(40,40)],RED,14)+line([(40,-40),(-40,40)],RED,14),45.6,53.6,(W/2-400,580),{"scale":popin(8,0.3)})
T_("e2","your body REACTS to water",46.6,53.6,700,60,AQU,900)
S_("ef",fingertip(0.8,False),48.4,53.6,(W/2,1150),{"scale":popin(5.2,0.3)})
layer("efw",shape(fingertip(0.8,True)),48.4,53.6,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1},{"time":1.6,"value":1,"easing":"ease_in"},{"time":3.0,"value":0}]}},pos=(W/2,1150))
towel=rr(360,220,PNK,30,(0,0))
for k in range(4): towel+=rr(360,14,"#FFB8CE",6,(0,-70+k*46))
layer("etow",shape(towel),49.6,53.6,{"opacity":fadeio(4.0,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-300,1150],"easing":"ease_in_out"},{"time":0.8,"value":[W/2+300,1150]},{"time":1.6,"value":[W/2-300,1150]}]}},pos=(W/2-300,1150))
T_("e3","…then it smooths out when you dry off",51.0,53.6,1560,48,WHT,800,pop=False)
# ---- OUT ----
T_("o1","Your nerves did that.",53.8,60,600,96,WHT)
T_("o2","ON PURPOSE.",54.8,60,780,110,YEL,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("o3","Follow Explain in 60 for more",55.8,60,960,52,AQU,800,pop=False,wrap=1040)
S_("ohand",hand(0.8,True,False),56.2,60,(W/2,1450),{"scale":popin(3.8,0.3)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#021018"},"layers":L}
json.dump(scene,open("ep32/scene.json","w")); print(len(L))
