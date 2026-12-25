import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9dc4a082-9e05-4c8f-a0a8-29984ecf3fd7.m4a"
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
NAVY="#1A0509"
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

GOLD="#F5C542"; CASH="#5CC97B"; CASHD="#2F8F52"; CARD="#4F7CFF"; CARDD="#2A4FCF"; RED="#FF4D5E"; WHT="#FFFFFF"; CRM="#FFF4E0"; GRY="#9A8A8E"; PINK="#FF8FB1"; DK="#3A0D16"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#5A1422"},{"offset":1,"color":"#12040A"}]}]}
layer("bg",bg,0,T)
random.seed(24)
for i in range(18):
    x=random.randint(10,1070); off=random.uniform(0,30); sz=random.choice([10,14,20])
    layer(f"sn{i}",shape(G([{"type":"polystar","starType":"star","points":6,"outerRadius":sz/2,"innerRadius":sz/5},{"type":"fill","color":WHT,"opacity":0.35}])),0,T,
      {"position":{"expression":f"return Vec.v2({x}+16*math.sin(time*0.7+{i}), 240+((time+{off:.2f})*50)%1700)"}},pos=(x,300))
def card(c=CARD,cd=CARDD): return rr(520,330,c,32,(0,0))+rr(520,60,cd,0,(0,-70))+rr(90,70,GOLD,12,(-160,30))+rr(220,22,WHT,11,(60,110),0.7)+ring(70,70,WHT,6,(170,-130),0.7)+ring(70,70,WHT,6,(210,-130),0.7)
def bill(): return rr(380,190,CASH,16,(0,0))+ring(110,110,CASHD,10,(0,0))+rr(340,150,CASHD,10,(0,0),0.0)+G([{"type":"rect","size":[340,150],"roundness":10},{"type":"stroke","color":CASHD,"width":6}])
def coin(): return ell(80,80,GOLD,(0,0))+ring(56,56,"#C99A1E",6,(0,0))
def ticket(): return rr(360,170,GOLD,18,(0,0))+ell(40,40,DK,(-180,0))+ell(40,40,DK,(180,0))+line([(-90,-70),(-90,70)],DK,4)
def phone(): return rr(220,420,"#111111",34,(0,0))+rr(196,370,"#1E2B4A",24,(0,6))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*32; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#B3122E"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.25*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":GOLD},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.45,"easing":"ease_out"},{"time":0.5,"value":0}]}})
CP=(W/2,880)
layer("hrcpt",shape(rr(300,640,CRM,10,(0,320))+sum([rr(220,14,"#C9BBA6",7,(0,60+k*70)) for k in range(8)],[])),0.3,5.0,{"opacity":fadeio(4.7,0.05),
    "scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":2.2,"value":[1,1]}]}},pos=(CP[0],CP[1]+100))
layer("hcard",shape(card()),0,5.0,{"opacity":fadeio(5.0,0.01),"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},
    "position":{"keyframes":[{"time":0,"value":list(CP)}],"expression":SHK},"rotation":{"keyframes":[{"time":0,"value":-25,"easing":"ease_out"},{"time":0.35,"value":-8}]}},pos=CP)
for i in range(14):
    a=math.radians(-160+i*24); dx=math.cos(a)*random.uniform(300,520); dy=math.sin(a)*random.uniform(300,520)
    layer(f"hcoin{i}",shape(coin()),2.5,4.2,{"opacity":fadeio(1.7,0.01,0.4),"position":{"keyframes":[{"time":0,"value":list(CP),"easing":"ease_out"},{"time":1.5,"value":[CP[0]+dx,CP[1]+dy+300]}]},"rotation":{"expression":f"return time*{200+i*30}"}},pos=CP)
cnt="local t=math.min(1,time/1.6); t=1-(1-t)^3; local v=1+t; return string.format and (tostring(math.floor(v*10+0.5)/10)..'X') or 'X'"
cnt="local t=math.min(1,time/1.6); t=1-(1-t)^3; local v=math.floor((1+t)*10+0.5); return tostring(math.floor(v/10))..'.'..tostring(v%10)..'X'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":230,"weight":900},"color":GOLD,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.6,"value":[1,1],"easing":"ease_out"},{"time":1.75,"value":[1.25,1.25]},{"time":2.0,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,420))
T_("hlbl","the spending?",0.5,5.0,570,56,CRM,pop=False)
q=txt("CARD = SPEND MORE?!",92,GOLD,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1720))
# ---- A 5-14 auction setup ----
T_("a0","THE MIT EXPERIMENT",5.1,14.1,410,72,GOLD)
T_("a0s","Prelec & Simester, 2001",5.6,14.1,530,44,CRM,800,pop=False)
S_("atk",ticket(),5.8,14.1,(W/2,720),{"scale":popin(8.3,0.3),"rotation":{"keyframes":[{"time":0,"value":-4}]}})
T_("atkl","CELTICS TICKETS",5.9,14.1,720,40,DK,900,pop=False)
L[-1]["content"]["stroke"]={"width":0,"color":NAVY,"order":"fill-over-stroke"}
for i,(it,lbl,c,st) in enumerate([(bill(),"PAY CASH",CASH,8.4),(card(),"PAY CARD",CARD,10.2)]):
    x=W/2-240+i*480
    S_(f"aopt{i}",it,st,14.1,(x,1100),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.75,0.75]}]}})
    T_(f"aol{i}",lbl,st,14.1,1310,56,c,900,x=x,pop=False)
T_("a1","Silent auction • same tickets",11.6,14.1,1560,52,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 2x bids ----
T_("b0","THE BIDS…",14.3,24.1,420,110,GOLD)
for i,(lbl,h,c,st) in enumerate([("CASH",300,CASH,15.2),("CARD",660,CARD,16.6)]):
    x=W/2-200+i*400
    layer(f"bbar{i}",shape(rr(240,h,c,24,(0,-h/2))),st,24.1,{"opacity":fadeio(24.1-st),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":1.0,"value":[1,1]}]}},pos=(x,1360))
    T_(f"bbl{i}",lbl,st,24.1,1430,56,c,900,x=x,pop=False)
T_("b2x","2X+",18.0,24.1,620,150,GOLD,x=W/2+200,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("b1","More than DOUBLE… for the same seats",19.0,24.1,1580,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","(they didn't know it was an experiment)",20.8,24.1,1680,40,GRY,800,pop=False)
# ---- C 24.2-34 pain of paying ----
T_("c0","THE PAIN OF PAYING",24.3,34.1,420,88,RED)
S_("cbill",bill(),24.6,34.1,(W/2-240,850),{"scale":{"keyframes":[{"time":0,"value":[0.75,0.75]}]},"position":{"keyframes":[{"time":0,"value":[W/2-240,850],"easing":"ease_in"},{"time":2.0,"value":[W/2-240,850]},{"time":2.8,"value":[W/2-240,700]}]}})
T_("couch","OUCH!",26.2,34.1,1080,96,RED,x=W/2-240,anim=[{"preset":"shake","params":{"intensity":0.4}}])
T_("cl1","Cash = feels like LOSS",26.8,34.1,1200,40,CRM,800,x=W/2-240,pop=False,wrap=440)
S_("cph",phone(),27.6,34.1,(W/2+240,880),{"scale":popin(6.5,0.3)})
for k in range(3):
    layer(f"cwv{k}",shape(ring(120+k*60,120+k*60,CARD,8,(0,0),0.8)),28.4,34.1,{"opacity":{"expression":f"local u=((time*1.2)+{k/3:.2f})%1; return (1-u)*0.9"},"scale":{"expression":f"local u=((time*1.2)+{k/3:.2f})%1; return Vec.v2(0.6+u*0.8,0.6+u*0.8)"}},pos=(W/2+240,560))
T_("cmeh","meh…",28.8,34.1,1180,80,GRY,x=W/2+240)
T_("cl2","Tap = sting MIGHT be hidden",29.2,34.1,1290,40,CRM,800,x=W/2+240,pop=False,wrap=440)
T_("c1","Cash hurts more than a tap",30.8,34.1,1580,60,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 caveat ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
mag=ring(260,260,GOLD,24,(0,0))+ell(220,220,WHT,(0,0),0.12)+rr(40,200,GOLD,20,(140,150))
S_("dmag",grp(mag,(0,0),-30),35.0,44.6,(W/2,850),{"scale":popin(9.6,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,850]}],"expression":"return value+Vec.v2(30*math.sin(time*1.2),15*math.cos(time*1.5))"}})
T_("dq","?",35.4,44.6,830,140,WHT)
T_("d1","The study didn't prove WHY",36.6,44.6,1140,66,GOLD)
S_("dch",rr(820,110,DK,55,(0,0),0.95),38.6,44.6,(W/2,1320),{"scale":popin(6.0,0.3)})
T_("dcht","\"Pain of paying\" = leading explanation",38.6,44.6,1320,44,CRM,800,pop=False)
T_("d2","…but still an interpretation",40.4,44.6,1580,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 holiday tip ----
T_("e0","HOLIDAY SHOPPING TIP",44.8,53.6,420,84,CASH)
S_("eph",phone(),45.2,53.6,(W/2,900),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1.2,1.2]}]}})
ttl="local t=math.min(1,math.max(0,time-0.6)/1.8); t=1-(1-t)^3; local v=math.floor(248*t+0.5); return '$'..tostring(v)..'.00'"
layer("etot",{"kind":"text","text":{"expression":ttl},"font":{"family":"inter-variable","size":72,"weight":900},"color":WHT,"alignment":"center","verticalAlign":"center"},45.4,53.6,{"opacity":fadeio(8.2,0.3)},pos=(W/2,880))
layer("etl",{"kind":"text","text":"TOTAL","font":{"family":"inter-variable","size":34,"weight":800},"color":GRY,"alignment":"center","verticalAlign":"center"},45.4,53.6,{"opacity":fadeio(8.2,0.3)},pos=(W/2,800))
for i,(lbl,st) in enumerate([("✓ Set a budget",47.2),("✓ Check the total BEFORE you tap",48.4)]):
    T_(f"echk{i}",lbl,st,53.6,1240+i*110,50,CASH,900,pop=False)
T_("e1","Seeing the number MIGHT bring the sting back",49.8,53.6,1580,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Do YOU spend more with…",53.8,60,600,92,WHT)
for i,(lbl,c) in enumerate([("CARD",CARD),("CASH",CASH)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,GOLD,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#12040A"},"layers":L}
json.dump(scene,open("ep24/scene.json","w")); print(len(L))
