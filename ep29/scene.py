import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9bead7f3-84a7-4b2b-825d-5201d7ad0668.m4a"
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
NAVY="#081A0C"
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

LIME="#B6F23C"; RED="#FF3B3B"; YEL="#FFE14D"; WHT="#FFFFFF"; GRY="#8FA393"; GRN="#4ADE80"; SKIN="#F2C29B"; DK="#10301A"; PNK="#FF7AA8"; CYN="#4FE3FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#1C4A26"},{"offset":1,"color":"#030A05"}]}]}
layer("bg",bg,0,T)
random.seed(29)
for i in range(7):
    x=random.randint(60,1020); y=random.randint(1500,1900)
    layer(f"lf{i}",shape(ell(260,90,"#0F3A1A",(0,0),0.8)),0,T,{"rotation":{"expression":f"return {random.randint(-40,40)}+5*math.sin(time*0.7+{i})"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def mosq(sc=1.0):
    s=sc
    return (line([(-40*s,10*s),(-120*s,90*s)],"#2B2B2B",6*s)+line([(0,15*s),(-30*s,120*s)],"#2B2B2B",6*s)+line([(40*s,10*s),(90*s,110*s)],"#2B2B2B",6*s)
            +ell(220*s,70*s,"#3A3A3A",(-40*s,0))+ell(80*s,70*s,"#3A3A3A",(90*s,-10*s))+ell(30*s,30*s,RED,(110*s,-20*s))+line([(125*s,0),(220*s,50*s)],"#2B2B2B",6*s)
            +ell(200*s,80*s,"#DFF6FF",(-20*s,-70*s),0.55)+ell(180*s,70*s,"#DFF6FF",(-60*s,-50*s),0.45))
def person(c=SKIN,body="#3E8E5A"): return ell(150,150,c,(0,-230))+rr(220,320,body,90,(0,0))
def target(): return ring(420,420,RED,14,(0,0))+ring(280,280,RED,12,(0,0))+ell(60,60,RED,(0,0))+line([(-260,0),(-150,0)],RED,10)+line([(150,0),(260,0)],RED,10)+line([(0,-260),(0,-150)],RED,10)+line([(0,150),(0,260)],RED,10)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK v2 ----
layer("pulse",{"kind":"color","color":RED},0,5.0,{"opacity":{"expression":"local p=(time%0.6)/0.6; return 0.08+0.25*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
PP=(W/2,1250)
layer("hper",shape(person()),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":list(PP)}],"expression":SHK}},pos=PP)
layer("htgt",shape(target()),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}],"expression":"local p=(time%0.6)/0.6; return value*(1+0.06*math.exp(-p*7))"},"rotation":{"expression":"return time*30"}},pos=(PP[0],PP[1]-60))
layer("hmq",shape(mosq(1.4)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},
    "position":{"keyframes":[{"time":0,"value":[W/2+260,800],"easing":"ease_in_out"},{"time":1.9,"value":[W/2+40,1060]}],"expression":"return value+Vec.v2(30*math.sin(time*23)+18*math.sin(time*41),24*math.cos(time*19))"},"rotation":{"expression":"return 12*math.sin(time*9)"}},pos=(W/2+260,800))
hand=rr(300,340,SKIN,80,(0,0))+sum([rr(60,180,SKIN,30,(-105+k*70,-220)) for k in range(4)],[])+rr(60,150,SKIN,30,(-190,-40))
layer("hhand",shape(hand),1.75,2.6,{"opacity":fadeio(0.85,0.01,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+300,500],"easing":"ease_in"},{"time":0.25,"value":[W/2+60,1030]}]},"rotation":{"keyframes":[{"time":0,"value":-30}]}},pos=(W/2+300,500))
splat=G([{"type":"polystar","starType":"star","points":10,"outerRadius":130,"innerRadius":60},{"type":"fill","color":RED,"opacity":0.85}])
layer("hspl",shape(splat),2.0,5.0,{"opacity":fadeio(3.0,0.01,0.3),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.25,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":15}]}},pos=(W/2+60,1050))
layer("hmq2",shape(mosq(0.9)),2.6,5.0,{"opacity":fadeio(2.4,0.1),"position":{"keyframes":[{"time":0,"value":[W/2-380,900]}],"expression":"return value+Vec.v2(60*math.sin(time*5)+15*math.sin(time*37),40*math.cos(time*4))"}},pos=(W/2-380,900))
HT("ht1","THEY HAVE A FAVORITE",0,1.0,440,112,YEL)
HT("ht2","IS IT YOU?",1.0,2.0,440,150,RED)
HT("ht3","MOSQUITO MAGNET?",2.0,3.4,440,120,LIME)
HT("ht4","HERE'S WHY →",3.4,5.0,440,130,WHT,0.3)
# ---- A 5-14 experiment ----
T_("a0","THE EXPERIMENT",5.1,14.1,420,100,LIME)
T_("a0s","Rockefeller University • published 2022",5.6,14.1,530,42,CYN,800,pop=False)
for i,(x,c) in enumerate([(W/2-280,"#E7D8C9"),(W/2,"#F3E6C8"),(W/2+280,"#E9DCD2")]):
    S_(f"asmp{i}",rr(200,260,c,30,(0,0))+rr(200,40,GRY,10,(0,-110)),6.4+i*0.3,14.1,(x,920),{"scale":popin(7.7-i*0.3,0.3)})
    T_(f"asl{i}",f"#{i+1}",6.4+i*0.3,14.1,950,56,NAVY,900,x=x,pop=False)
    L[-1]["content"]["stroke"]={"width":0,"color":NAVY,"order":"fill-over-stroke"}
for i in range(5):
    layer(f"amq{i}",shape(mosq(0.45)),8.8+i*0.2,14.1,{"opacity":fadeio(5.3-i*0.2,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-400+i*200,1300],"easing":"ease_in_out"},{"time":1.6,"value":[W/2+280+(i%2)*40-20,900+(i-2)*30]}],"expression":"return value+Vec.v2(12*math.sin(time*25),10*math.cos(time*21))"}},pos=(W/2-400+i*200,1300))
T_("a1","Skin scent samples → let mosquitoes choose",10.4,14.1,1580,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 magnets: carboxylic acids ----
T_("b0","MOSQUITO MAGNETS",14.3,24.1,420,96,RED)
layer("bper",shape(person()),14.4,24.1,{"opacity":fadeio(9.7,0.2),"scale":{"keyframes":[{"time":0,"value":[0.9,0.9]}]}},pos=(W/2,1080))
for i in range(8):
    a=i*0.785
    layer(f"bmq{i}",shape(mosq(0.4)),15.0+i*0.15,24.1,{"opacity":fadeio(9.1-i*0.15,0.2),"position":{"expression":f"local th=time*1.5+{a:.2f}; return Vec.v2({W/2}+330*math.cos(th)+10*math.sin(time*30), 1000+260*math.sin(th))"}},pos=(W/2,1000))
for i in range(6):
    off=i/6
    layer(f"bacid{i}",shape(ell(40,40,LIME,(0,0),0.8)),18.0,24.1,{"opacity":{"expression":f"local u=((time*0.5)+{off:.2f})%1; return math.sin(u*3.14)*0.9"},"position":{"expression":f"local u=((time*0.5)+{off:.2f})%1; return Vec.v2({W/2-120+i*48}+20*math.sin(u*6), 1150-u*400)"}},pos=(W/2,1150))
S_("bch",rr(780,110,DK,55,(0,0),0.95),19.4,24.1,(W/2,1560),{"scale":popin(4.7,0.3)})
T_("bcht","Skin loaded with CARBOXYLIC ACIDS",19.4,24.1,1560,48,LIME,900,pop=False)
T_("b1","again and again",17.0,24.1,580,52,YEL,800,pop=False)
# ---- C 24.2-34 stable ----
T_("c0","IT DOESN'T FADE",24.3,34.1,420,100,YEL)
cal=rr(300,280,WHT,24,(0,20))+rr(300,70,RED,20,(0,-100))
for r_ in range(3):
    for c_ in range(4): cal+=rr(46,36,"#D9D9E0",6,(-105+c_*70,10+r_*55))
S_("ccal",cal,24.6,34.1,(W/2-230,900),{"scale":popin(9.5,0.3)})
cnt="local t=math.min(1,math.max(0,time-0.6)/1.6); t=1-(1-t)^3; return tostring(math.floor(12*t+0.5))..' mo'"
layer("ccnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":120,"weight":900},"color":LIME,"alignment":"center","verticalAlign":"center","stroke":{"width":14,"color":NAVY,"order":"fill-over-stroke"}},24.6,34.1,{"opacity":fadeio(9.5,0.1)},pos=(W/2+230,880))
T_("c1","stable for a year or more",26.0,34.1,1100,56,WHT,800,pop=False)
T_("c2","Once a magnet… likely ALWAYS a magnet",28.4,34.1,1580,54,RED,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 caveat ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d1","LINK ≠ PROOF",35.2,44.6,700,130,YEL)
for i,(lbl,st) in enumerate([("Other skin chemicals might matter",37.0),("Scientists are still testing",38.6)]):
    S_(f"dch{i}",rr(820,110,DK,55,(0,0),0.95),st,44.6,(W/2,1000+i*150),{"scale":popin(44.6-st,0.3)})
    T_(f"dct{i}",lbl,st,44.6,1000+i*150,46,CYN,900,pop=False)
mag=ring(260,260,YEL,24,(0,0))+ell(220,220,WHT,(0,0),0.12)+rr(40,200,YEL,20,(140,150))
S_("dmag",grp(mag,(0,0),-30),40.0,44.6,(W/2,1450),{"scale":popin(4.6,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1450]}],"expression":"return value+Vec.v2(30*math.sin(time*1.2),0)"}})
# ---- E 44.7-53.5 hope ----
T_("e0","THE HOPE",44.8,53.6,420,110,GRN)
layer("eper",shape(person()),45.0,53.6,{"opacity":fadeio(8.6,0.2),"scale":{"keyframes":[{"time":0,"value":[0.8,0.8]}]}},pos=(W/2-200,1080))
layer("eshield",shape(ell(520,680,CYN,(0,0),0.18)+ring(520,680,CYN,10,(0,0))),46.4,53.6,{"opacity":fadeio(7.2,0.4),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]}},pos=(W/2-200,1020))
for i in range(3):
    layer(f"emq{i}",shape(mosq(0.45)),46.8,53.6,{"opacity":fadeio(6.8,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+380,800+i*200]}],"expression":f"return value+Vec.v2(40*math.sin(time*3+{i})+10*math.sin(time*31),20*math.cos(time*4+{i}))"}},pos=(W/2+380,800+i*200))
T_("e1","Hide the scent… better repellents?",48.4,53.6,1580,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("e2","(scientists MIGHT get there)",49.8,53.6,1680,40,GRY,800,pop=False)
# ---- OUT (loop) ----
T_("o1","Are YOU their favorite?",53.8,60,600,100,WHT)
for i,(lbl,c) in enumerate([("YES",RED),("NO",GRN)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,LIME,800,pop=False)
layer("omq",shape(mosq(0.8)),56.4,60,{"opacity":fadeio(3.6,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-200,1450],"easing":"ease_in_out"},{"time":3.6,"value":[W/2+260,1300]}],"expression":"return value+Vec.v2(20*math.sin(time*23),14*math.cos(time*19))"}},pos=(W/2-200,1450))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#030A05"},"layers":L}
json.dump(scene,open("ep29/scene.json","w")); print(len(L))
