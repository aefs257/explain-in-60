import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/d859a189-b5a3-4217-8147-860dcf3bcc6f.m4a"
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
NAVY="#06182E"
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

ICE="#8FE3FF"; ICED="#3AA8D8"; WHT="#FFFFFF"; YEL="#FFE14D"; ORG="#FF9A3C"; RED="#FF5A5A"; GRY="#A9BCD0"; SKN="#F2C29B"; SKND="#D99C72"; BLU="#3D6BFF"; PNK="#FF7FC8"; MNT="#7CFFC4"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#1C4E80"},{"offset":1,"color":"#04101F"}]}]}
layer("bg",bg,0,T)
random.seed(38)
for i in range(26):
    x=random.randint(10,1070); y=random.randint(-100,1900); ph=random.uniform(0,6); sp=random.uniform(40,90)
    layer(f"snow{i}",shape(ell(12,12,WHT,(0,0))),0,T,{"opacity":{"keyframes":[{"time":0,"value":0.35}]},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return Vec.v2({x}+30*math.sin(time*0.9+{ph:.2f}),({y}+time*{sp:.0f})%2000-40)"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def face(s=1.0,hat=BLU):
    it=ell(320*s,360*s,SKN,(0,0))+path([(150*s,-20*s),(200*s,30*s),(145*s,50*s)],SKND)+ell(30*s,36*s,"#1A2238",(70*s,-40*s))
    it+=ell(56*s,56*s,"#5A2A2A",(140*s,110*s))+ell(70*s,40*s,"#FF9DA8",(40*s,40*s),0.6)
    it+=rr(360*s,140*s,hat,70*s,(0,-170*s))+rr(380*s,60*s,WHT,30*s,(0,-110*s))+ell(80*s,80*s,WHT,(-40*s,-260*s))
    it+=rr(300*s,80*s,RED,40*s,(-10*s,200*s))+rr(70*s,160*s,RED,30*s,(-90*s,260*s))
    return it
def cloud(s=1.0,c=WHT,op=1):
    return ell(220*s,160*s,c,(0,0),op)+ell(160*s,140*s,c,(-110*s,20*s),op)+ell(170*s,150*s,c,(110*s,15*s),op)+ell(150*s,130*s,c,(30*s,-60*s),op)+ell(140*s,110*s,c,(-60*s,-40*s),op)
def puff(id,s,e,org,dx=420,dy=-80,sc=1.0,c=WHT,op=0.9):
    d=snap(e)-snap(s)
    return layer(id,shape(cloud(0.5*sc,c,op)),s,e,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.15,"value":1},{"time":d*0.6,"value":0.9},{"time":d,"value":0}]},
        "position":{"keyframes":[{"time":0,"value":list(org),"easing":"ease_out"},{"time":d,"value":[org[0]+dx,org[1]+dy]}]},
        "scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":d,"value":[1.5,1.5]}]}},pos=org)
def thermo(s=1.0,c=RED,lvl=0.7):
    h=420*s
    return rr(70*s,h,"#E8F4FF",35*s,(0,0))+ell(120*s,120*s,"#E8F4FF",(0,h/2))+rr(36*s,h*lvl,c,18*s,(0,h/2-h*lvl/2))+ell(90*s,90*s,c,(0,h/2))
def plane(s=1.0):
    return rr(420*s,70*s,"#E8F4FF",35*s,(0,0))+path([(-40*s,0),(60*s,0),(-60*s,-170*s),(-110*s,-170*s)],"#C8D8EA")+path([(-40*s,0),(60*s,0),(-60*s,170*s),(-110*s,170*s)],"#C8D8EA")+path([(-170*s,0),(-130*s,0),(-200*s,-90*s),(-230*s,-90*s)],"#C8D8EA")+ell(40*s,30*s,ICED,(150*s,-8*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":ICE},0,5.0,{"opacity":{"expression":"local p=(time%0.52)/0.52; return 0.04+0.14*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
FP=(W/2-260,1250); MO=(FP[0]+150,FP[1]+110)
layer("hface",shape(face(1.0)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(FP)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=FP)
for i,t0 in enumerate([0.0,0.45,0.9,1.35]): puff(f"hp{i}",t0,t0+1.4,MO,dx=380,dy=-60-i*20,sc=0.9)
layer("flash2",{"kind":"color","color":ICE},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hbig",shape(cloud(1.6)),2.0,5.0,{"opacity":fadeio(3.0,0.05,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+200,1050]}],"expression":"return value+Vec.v2(10*math.sin(time*3),12*math.cos(time*2.4))"},"scale":{"keyframes":[{"time":0,"value":[0.1,0.1],"easing":POP},{"time":0.35,"value":[1,1]}]}},pos=(W/2+200,1050))
random.seed(381)
for i in range(10):
    a=math.radians(i*36); r=random.randint(330,460)
    layer(f"hdr{i}",shape(ell(26,34,ICE,(0,0))),2.05,4.0,{"opacity":fadeio(1.95,0.05,0.5),"position":{"keyframes":[{"time":0,"value":[W/2+200,1050],"easing":"ease_out"},{"time":0.7,"value":[W/2+200+math.cos(a)*r,1050+math.sin(a)*r]}]}},pos=(W/2+200,1050))
HT("ht1","YOUR BREATH",0,1.0,440,140,ICE)
HT("ht2","= A CLOUD?",1.0,2.0,440,160,WHT)
HT("ht3","POOF!",2.0,3.4,440,200,YEL)
HT("ht4","NO FREEZE NEEDED",3.4,5.0,440,120,MNT,0.3)
# ---- A 5-14 warm wet breath ----
T_("a0","WARM + WET",5.1,14.1,400,110,ORG)
S_("aface",face(0.8),5.3,14.1,(W/2-250,980),{"scale":popin(8.8,0.3)})
for i in range(14):
    x=W/2-110+random.randint(0,380); y=920+random.randint(-140,140); ph=random.uniform(0,6)
    layer(f"avap{i}",shape(ell(22,22,ICE,(0,0))),6.4+i*0.08,14.1,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":0.55},{"time":7.0,"value":0.55},{"time":7.6,"value":0}]},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(20*math.sin(time*1.5+{ph:.2f}),15*math.cos(time*1.3+{ph:.2f}))"}},pos=(x,y))
S_("ath",thermo(0.8,ORG,0.85),6.0,14.1,(W/2+330,980),{"scale":popin(8.1,0.3)})
T_("a1","≈ 34°C",7.0,14.1,1260,96,ORG,x=W/2+300,wrap=420)
T_("a2","near body temp",7.6,14.1,1350,42,GRY,800,x=W/2+300,pop=False,wrap=420)
T_("a3","invisible WATER VAPOR",10.0,14.1,1520,68,ICE,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 cold air, dew point ----
T_("b0","COLD AIR",14.3,24.1,400,110,ICE)
T_("b0b","holds LESS water",14.6,24.1,520,64,WHT,900,pop=False)
for k,(x,lbl,c,n,bw) in enumerate([(W/2-240,"WARM AIR",ORG,12,360),(W/2+240,"COLD AIR",ICE,3,360)]):
    S_(f"bbox{k}",G([{"type":"rect","size":[bw,440],"roundness":40},{"type":"stroke","color":c,"width":10}]),15.0+k*0.6,24.1,(x,900),{"scale":popin(9,0.3)})
    T_(f"bl{k}",lbl,15.2+k*0.6,24.1,1180,52,c,900,x=x,pop=False,wrap=380)
    for i in range(n):
        layer(f"bd{k}_{i}",shape(ell(34,34,ICE,(0,0))),15.4+k*0.6+i*0.05,24.1,{"opacity":fadeio(8.6-k*0.6-i*0.05,0.2),"position":{"keyframes":[{"time":0,"value":[x-120+(i%3)*120,760+(i//3)*90]}],"expression":f"return value+Vec.v2(10*math.sin(time*2+{i}),8*math.cos(time*2.3+{i}))"}},pos=(x-120+(i%3)*120,760+(i//3)*90))
T_("b1","breath MIXES in → cools FAST",18.0,24.1,1330,58,WHT,900,pop=False)
S_("bgauge",rr(800,40,"#24405E",20,(0,0)),19.0,24.1,(W/2,1500),{"scale":popin(5.1,0.3)})
S_("bdew",rr(10,90,YEL,4,(0,0)),19.2,24.1,(W/2-100,1500))
T_("bdewl","DEW POINT",19.4,24.1,1590,46,YEL,900,x=W/2-100,pop=False,wrap=400)
layer("bmark",shape(ell(70,70,ORG,(0,0))+ring(70,70,WHT,6,(0,0))),19.4,24.1,{"opacity":fadeio(4.7,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+340,1500],"easing":"ease_in_out"},{"time":2.0,"value":[W/2-300,1500]}]}},pos=(W/2+340,1500))
T_("b2","↓ BELOW IT",21.6,24.1,1700,72,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
# ---- C 24.2-34 droplets -> cloud ----
T_("c0","VAPOR → DROPLETS",24.3,34.1,400,96,ICE)
random.seed(24)
for i in range(18):
    a=random.uniform(0,6.28); r=random.randint(380,520); tx=W/2+random.randint(-200,200); ty=960+random.randint(-110,110)
    layer(f"cdr{i}",shape(ell(30,38,ICE,(0,0))),24.8+i*0.06,28.0,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.2,"value":1},{"time":2.6,"value":1},{"time":3.1,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2+math.cos(a)*r,960+math.sin(a)*r],"easing":"ease_in_out"},{"time":2.4,"value":[tx,ty]}]}},pos=(tx,ty))
layer("ccloud",shape(cloud(1.5)),27.4,34.1,{"opacity":fadeio(6.7,0.2),"scale":popin(6.7,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,960]}],"expression":"return value+Vec.v2(12*math.sin(time*1.6),8*math.cos(time*1.3))"}},pos=(W/2,960))
T_("c1","MILLIONS of tiny droplets",25.4,34.1,1300,62,WHT,900,pop=False)
T_("c2","= A REAL MINI CLOUD",28.4,34.1,1460,86,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
T_("c3","same stuff as the sky's clouds",30.6,34.1,1600,48,GRY,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 humidity twist ----
T_("d0","But wait… COLD ISN'T ENOUGH",34.3,44.6,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=980)
for k,(x,lbl,c) in enumerate([(W/2-260,"DRY + COLD",GRY),(W/2+260,"DAMP + CHILLY",MNT)]):
    S_(f"dpan{k}",rr(470,820,"#0E2A48",50,(0,0))+G([{"type":"rect","size":[470,820],"roundness":50},{"type":"stroke","color":c,"width":8}]),35.0+k*3.0,44.6,(x,1050),{"scale":popin(9.6-k*3,0.3)})
    T_(f"dl{k}",lbl,35.3+k*3.0,44.6,720,52,c,900,x=x,pop=False,wrap=440)
    S_(f"df{k}",face(0.5),35.6+k*3.0,44.6,(x-80,1040),{"scale":popin(9-k*3,0.3)})
T_("dno","might see\nNOTHING",36.8,44.6,1340,58,GRY,900,x=W/2-260,wrap=420)
for i,t0 in enumerate([38.8,39.6,40.4,41.2,42.0,42.8]): puff(f"dp{i}",t0,t0+1.6,(W/2+260+20,1095),dx=150,dy=-160,sc=0.7)
T_("dyes","visible even\nABOVE 0°C",40.0,44.6,1340,58,MNT,900,x=W/2+260,wrap=440)
T_("d3","HUMIDITY decides",42.2,44.6,1560,72,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
# ---- E 44.7-53.5 contrails ----
T_("e0","SAME AS JET CONTRAILS",44.8,53.6,400,88,ICE,wrap=980)
layer("etrail",shape([{"type":"path","closed":False,"vertices":[{"point":[-1600,0]},{"point":[-170,0]}]},{"type":"stroke","color":WHT,"width":40,"opacity":0.85}]),45.2,53.6,
    {"opacity":fadeio(8.4,0.2),"position":{"keyframes":[{"time":0,"value":[-160,860],"easing":"linear"},{"time":8.2,"value":[W+140,860]}]}},pos=(-160,860))
layer("eplane",shape(plane(0.8)),45.2,53.6,{"opacity":fadeio(8.4,0.1),"position":{"keyframes":[{"time":0,"value":[-160,860],"easing":"linear"},{"time":8.2,"value":[W+140,860]}]}},pos=(-160,860))
T_("e1","HOT, WET exhaust",46.8,53.6,1150,66,ORG,900,pop=False)
T_("e2","+ ICY air",47.8,53.6,1260,66,ICE,900,pop=False)
T_("e3","= a cloud in the sky",49.0,53.6,1400,80,YEL,anim=[{"preset":"word_lift"}])
S_("ecl",cloud(0.8),50.0,53.6,(W/2,1650),{"scale":popin(3.6,0.3)})
# ---- OUT ----
T_("o1","Next cold morning, breathe out.",53.8,60,480,62,WHT,wrap=1040)
T_("o2","You just made a CLOUD.",55.0,60,660,84,ICE,wrap=1040)
T_("o4","Follow Explain in 60",56.0,60,860,48,YEL,800,pop=False)
S_("oface",face(0.8),54.2,60,(W/2-250,1300),{"scale":popin(5.8,0.3)})
for i,t0 in enumerate([55.0,55.8,56.6,57.4,58.2]): puff(f"op{i}",t0,t0+1.7,(W/2-250+120,1388),dx=380,dy=-120,sc=1.0)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#04101F"},"layers":L}
json.dump(scene,open("ep38/scene.json","w")); print(len(L))
