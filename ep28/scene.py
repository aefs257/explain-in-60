import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9e9bc71f-e3a4-47c2-82fa-5845ae33cb76.m4a"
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
NAVY="#0A0414"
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

CY="#00E5FF"; MG="#FF2BD6"; YEL="#FFE14D"; WHT="#FFFFFF"; GRY="#8A86A0"; GRN="#4ADE80"; RED="#FF4D5E"; DK="#1A1030"; SKIN="#F2C29B"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#24104A"},{"offset":1,"color":"#05020C"}]}]}
layer("bg",bg,0,T)
for i in range(28):
    x=60+i*35
    layer(f"wv{i}",shape(rr(18,200,CY if i%2 else MG,9,(0,0),0.35)),0,T,{"scale":{"keyframes":[{"time":0,"value":[1,0.3]}],"expression":f"return Vec.v2(1, 0.15+0.85*math.abs(math.sin(time*{3+i%5}+{i})))"}},pos=(x,1800))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def mic(c=WHT): return rr(170,300,"#C9C6D8",85,(0,-80))+sum([rr(130,8,"#8A86A0",4,(0,-170+k*36)) for k in range(6)],[])+line([(-120,-40),(-120,40),(0,130),(120,40),(120,-40)],c,16)+rr(16,150,c,8,(0,200))+rr(160,20,c,10,(0,280))
def headside(c=SKIN): return ell(520,600,c,(0,0))+rr(180,200,c,60,(-30,320))+ell(80,120,c,(250,40))+ell(30,30,NAVY,(160,-40))+ell(70,110,"#E0A57E",(-200,0))
SHK="local k=8+math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*36; if time>2.6 then k=math.max(0,0.45-math.abs(time-2.0))*36 end; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK v2 0-5 (frame 0 already busy) ----
layer("pulse",{"kind":"color","color":MG},0,5.0,{"opacity":{"expression":"local p=(time%0.55)/0.55; return 0.10+0.28*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("flash2",{"kind":"color","color":CY},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.5,"value":0}]}})
MP=(W/2,1130)
for k in range(3):
    layer(f"hrng{k}",shape(ring(300,300,CY if k%2 else MG,10,(0,0))),0,5.0,{"opacity":{"expression":f"local u=((time*1.6)+{k/3:.2f})%1; return (1-u)*0.9"},"scale":{"expression":f"local u=((time*1.6)+{k/3:.2f})%1; return Vec.v2(1+u*2.2,1+u*2.2)"}},pos=(MP[0],MP[1]-80))
layer("hmic",shape(mic()),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}]},
    "position":{"keyframes":[{"time":0,"value":list(MP)}],"expression":SHK},"rotation":{"expression":"return 6*math.sin(time*20)*math.max(0,1-time*0.3)"}},pos=MP)
cr=[[(0,-220),(-30,-150),(15,-90),(-20,-30)],[(0,-220),(50,-160),(30,-100),(70,-40)]]
for i,pts in enumerate(cr):
    layer(f"hcr{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.2,"value":1}]}},{"type":"stroke","color":NAVY,"width":10}]},2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"position":{"keyframes":[{"time":0,"value":list(MP)}],"expression":"local k=math.max(0,0.45-time)*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"}},pos=MP)
for i in range(10):
    a=math.radians(i*36); dx=math.cos(a)*420; dy=math.sin(a)*380
    layer(f"hsh{i}",shape(path([(0,-30),(26,14),(-20,22)],WHT,0.9)),2.0,3.3,{"opacity":fadeio(1.3,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[MP[0],MP[1]-120],"easing":"ease_out"},{"time":1.2,"value":[MP[0]+dx,MP[1]-120+dy]}]},"rotation":{"expression":f"return time*{300+i*50}"}},pos=MP)
HT("ht1","YOUR VOICE?",0,1.0,450,150,YEL)
HT("ht2","NEVER HEARD IT",1.0,2.0,450,130,WHT)
HT("ht3","EVERYONE ELSE HAS",2.0,3.4,450,120,CY)
HT("ht4","TWIST AT THE END →",3.4,5.0,450,110,MG,0.3)
# ---- A 5-14 two paths ----
T_("a0","TWO WAYS TO HEAR",5.1,14.1,420,96,YEL)
HP=(W/2-30,1050)
S_("ahead",headside(),5.2,14.1,HP,{"scale":popin(8.9,0.3)})
air={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[p[0],p[1]]} for p in [(250,130),(380,200),(420,40),(360,-200),(40,-360),(-260,-260),(-330,-60),(-220,0)]]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":1.6,"value":1}]}},{"type":"stroke","color":CY,"width":16}]}
layer("aair",air,6.6,14.1,{"opacity":fadeio(7.5,0.1)},pos=HP)
bone={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[p[0],p[1]]} for p in [(200,120),(80,40),(-60,60),(-200,0)]]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":1.2,"value":1}]}},{"type":"stroke","color":MG,"width":22}]}
layer("abone",bone,9.0,14.1,{"opacity":fadeio(5.1,0.1)},pos=HP)
T_("aal","AIR",7.2,14.1,640,64,CY,x=W/2+380)
T_("abl","BONE",9.4,14.1,1450,64,MG,x=W/2-60)
T_("a1","Air + your SKULL",10.8,14.1,1620,62,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 bone boosts low tones ----
T_("b0","YOUR SKULL = BASS BOOST",14.3,24.1,420,72,MG)
for i in range(8):
    x=W/2-350+i*100; base=[520,480,420,340,260,200,160,140][i]
    layer(f"beq{i}",shape(rr(70,base,MG if i<3 else CY,14,(0,-base/2))),14.6+i*0.08,24.1,{"opacity":fadeio(9.5-i*0.08,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.8,"value":[1,1]}],"expression":f"return Vec.v2(value.x, value.y*(0.85+0.15*math.sin(time*{4+i})))"}},pos=(x,1250))
T_("blow","LOW TONES ↑",16.6,24.1,1340,56,MG,900,x=W/2-250,pop=False)
T_("bhigh","high",16.6,24.1,1340,44,CY,800,x=W/2+300,pop=False)
T_("b1","In your head: DEEPER & fuller",19.0,24.1,1580,60,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 mic hears air only ----
T_("c0","THE MIC HEARS…",24.3,34.1,420,100,CY)
S_("cmic",mic(),24.4,34.1,(W/2-260,980),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[0.75,0.75]}]}})
T_("cair","AIR ✓",25.6,34.1,800,72,GRN,x=W/2+220)
T_("cbone","BONE ✗",26.6,34.1,960,72,RED,x=W/2+220)
wave={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-380+k*20,40*math.sin(k*1.3)]} for k in range(39)]},{"type":"stroke","color":CY,"width":8}]}
layer("cwav",wave,28.4,34.1,{"opacity":fadeio(5.7,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1330]}],"expression":"return value+Vec.v2(20*math.sin(time*10),0)"}},pos=(W/2,1330))
T_("c1","Higher, thinner… like a STRANGER",29.4,34.1,1580,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 study twist ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
S_("dch",rr(820,100,DK,50,(0,0),0.95),35.0,44.6,(W/2,560),{"scale":popin(9.6,0.3)})
T_("dcht","2013 study • 80 people • journal Perception",35.0,44.6,560,38,CY,800,pop=False)
T_("dsec","They didn't know their OWN voice was in the mix",36.4,44.6,720,46,YEL,900,pop=False)
for i,(lbl,h,c,st) in enumerate([("OTHER VOICES",300,GRY,38.6),("THEIR OWN",520,MG,39.6)]):
    x=W/2-200+i*400
    layer(f"dbar{i}",shape(rr(240,h,c,24,(0,-h/2))),st,44.6,{"opacity":fadeio(44.6-st),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.9,"value":[1,1]}]}},pos=(x,1400))
    T_(f"dbl{i}",lbl,st,44.6,1460,44,c,900,x=x,pop=False,wrap=380)
T_("dax","attractiveness rating",38.6,44.6,840,40,GRY,800,pop=False)
T_("d1","They rated their own voice MORE attractive",41.0,44.6,1640,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 not used to it ----
S_("ebub",rr(700,170,WHT,85,(0,0),0.95)+path([(-200,80),(-140,80),(-230,160)],WHT,0.95),45.0,53.6,(W/2,700),{"scale":popin(8.6,0.3)})
layer("ebt",{"kind":"text","text":"\"I HATE my voice\"","font":{"family":"inter-variable","size":64,"weight":900},"color":NAVY,"alignment":"center","verticalAlign":"center"},45.0,53.6,{"opacity":fadeio(8.6)},pos=(W/2,700))
S_("ex",line([(-340,0),(340,0)],RED,20),46.6,53.6,(W/2,700),{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":0.3,"value":[1,1]}]}},fi=0.05)
T_("e1","You're just NOT USED to it",47.4,53.6,960,74,YEL)
for i in range(5):
    x=W/2-400+i*200
    S_(f"eear{i}",ell(120,170,SKIN,(0,0))+ell(60,100,"#E0A57E",(0,0)),48.8+i*0.15,53.6,(x,1240),{"scale":popin(4.8-i*0.15,0.3)})
T_("e2","…and everyone else already knows it",50.0,53.6,1560,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT (loops back to hook) ----
T_("o1","Ever heard your REAL voice?",53.8,60,600,96,WHT)
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,WHT,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,CY,800,pop=False)
S_("omic",mic(),56.6,60,(W/2,1450),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.6,0.6]}]}})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#05020C"},"layers":L}
json.dump(scene,open("ep28/scene.json","w")); print(len(L))
