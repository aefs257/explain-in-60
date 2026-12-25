import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/17ee7eb7-3ae0-4900-8036-828a8f224d52.m4a"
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
NAVY="#061A22"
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
TEAL="#3FE0C5"; ORANGE="#FF8A3D"; GOLD="#FFD34D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0B2E3A"},{"offset":0.6,"color":"#071E27"},{"offset":1,"color":"#030D12"}]}]}
layer("bg",bg,0,T)
random.seed(23)
for i in range(18):
    x=random.randint(30,1050); per=random.uniform(9,15); off=random.uniform(0,per)
    layer(f"silt{i}",shape(ell(6,6,"#BFEFE6")),0,T,{"position":{"expression":f"local p={per:.2f}; local u=((time+{off:.2f})%p)/p; return Vec.v2({x}+math.sin(time*0.6+{i})*20, -40+u*2000)"},"opacity":{"keyframes":[{"time":0,"value":0.35}]}})
# ---- hook 0-4.6: viewer comment bubble ----
bub=(rr(820,230,"#F4F4F4",40,(0,0))+path([(-300,110),(-260,200),(-200,110)],"#F4F4F4")+ell(90,90,"#B05CC8",(-330,-30)))
S_("bub",bub,0.1,4.6,(W/2,700),{"scale":popin(4.5,0.3)})
layer("bubn",{"kind":"text","text":"Viewer question","font":{"family":"inter-variable","size":34,"weight":800},"color":"#666666","alignment":"left","verticalAlign":"center"},0.3,4.6,{"opacity":fadeio(4.3)},pos=(W/2-250,650))
layer("bubt",{"kind":"text","text":"What about the Mariana Trench?","font":{"family":"inter-variable","size":46,"weight":900},"color":"#111111","alignment":"left","verticalAlign":"center","wrapWidth":600,"animations":[{"preset":"typewriter","params":{"duration":1.0}}]},0.5,4.6,{"opacity":fadeio(4.1,0.05)},pos=(W/2-250,730))
T_("h1","Here's how Earth MADE it",1.8,4.6,1080,84,TEAL)
# ---- A 4.6-15: plate collision cross-section ----
T_("a0","UNDER THE PACIFIC",4.9,15.1,430,62,GOLD,900,pop=False)
mantle=rr(1100,520,"#7A2E12",0,(0,140),0.9)
S_("mantle",mantle,5.0,15.1,(W/2,1260))
for i in range(7):
    x=random.randint(-450,450); y=random.randint(100,300)
    layer(f"mag{i}",shape(ell(random.randint(40,90),random.randint(30,60),ORANGE,(0,0),0.7)),5.2,15.1,{"opacity":fadeio(9.9),"position":{"expression":f"return Vec.v2({W/2+x}+12*math.sin(time*1.3+{i}), {1260+y}-8*math.sin(time*2+{i}))"}},pos=(W/2+x,1260+y))
# Pacific plate (right) diving under Philippine Sea plate (left)
pac=path([(-640,-60),(0,-60),(0,60),(-640,60)],"#4C6B7A")
layer("pac",shape(pac),5.4,15.1,{"opacity":fadeio(9.7),"position":{"keyframes":[{"time":0,"value":[W/2+560,1080],"easing":"ease_in_out"},{"time":6,"value":[W/2+500,1070]}]},
    "rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":6,"value":-20}]}},pos=(W/2+560,1080))
phil=path([(-620,-60),(0,-60),(40,60),(-620,60)],"#6E8C5A")
S_("phil",phil,5.4,15.1,(W/2-20,1060))
T_("pl1","PHILIPPINE SEA PLATE",6.0,15.1,960,32,"#DCEFD0",800,x=W/2-280,pop=False)
T_("pl2","PACIFIC PLATE",6.0,15.1,960,32,"#D0E4EE",800,x=W/2+300,pop=False)
for i,(x,d) in enumerate([(W/2+330,-1),(W/2-330,1)]):
    T_(f"arr{i}","←" if d<0 else "→",6.5,15.1,880,90,"#FFFFFF",900,x=x)
T_("a1","Older, heavier plate DIVES",9.5,15.1,640,66,"#FFFFFF",900,anim=[{"preset":"word_lift"}],pop=False)
layer("shake",{"kind":"color","color":ORANGE},11.5,12.0,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.2,"easing":"ease_in"},{"time":0.5,"value":0}]}})
# ---- B 15-24: crescent map ----
T_("b0","A crescent-shaped scar",15.3,24.1,430,66,GOLD,900,pop=False)
arc={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-60,-380],"inTangent":[0,0],"outTangent":[160,60]},{"point":[200,-60],"inTangent":[-20,-140],"outTangent":[20,140]},{"point":[40,280],"inTangent":[120,-60],"outTangent":[-120,60]},{"point":[-280,360]}]},
     {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":2.2,"value":1}]}},{"type":"stroke","color":TEAL,"width":46}]}
layer("arc",arc,15.6,24.1,{"opacity":fadeio(8.5,0.1)},pos=(W/2-40,900))
for i,(x,y) in enumerate([(-260,-300),(-300,40),(-200,330),(320,-260)]):
    layer(f"isl{i}",shape(ell(70,40,"#6E8C5A")),16.0+i*0.2,24.1,{"opacity":fadeio(8.1-i*0.2)},pos=(W/2-40+x,900+y))
T_("b1","2,550 km long",18.0,24.1,1330,96,TEAL)
T_("b2","≈ 11 km deep",19.6,24.1,1470,84,"#FFFFFF")
# ---- C 24-35: Trieste 1960 ----
T_("c0","1960",24.3,35.1,430,150,GOLD)
tri=(rr(560,170,"#E8E8E8",80,(0,0))+rr(80,90,"#D0D0D0",14,(0,-120))+rr(560,22,"#B0B0B0",8,(0,20))+ell(150,150,"#4A4A4A",(0,150))+ell(60,60,"#9AD7FF",(0,150)))
S_("trieste",tri,24.6,35.1,(W/2,800),{"scale":popin(10.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,600],"easing":"ease_out"},{"time":3.0,"value":[W/2,820]}],"expression":"return value+Vec.v2(0,8*math.sin(time*1.5))"}})
T_("c1","TRIESTE",25.2,35.1,610,44,"#FFFFFF",900,pop=False)
for i in range(14):
    x=random.randint(-300,300)
    layer(f"cloud{i}",shape(ell(random.randint(60,140),random.randint(40,80),"#B9A98A",(0,0),0.45)),29.0+i*0.05,35.1,{"opacity":fadeio(6.1-i*0.05,0.6),
        "position":{"expression":f"return Vec.v2({W/2+x}+math.sin(time+{i})*30, {1000}-time*25+{i%3*20})"},"scale":{"expression":"local s=0.6+time*0.25; return Vec.v2(s,s)"}},pos=(W/2+x,1000))
T_("c2","Piccard & Walsh",27.0,35.1,1160,72,"#FFFFFF")
T_("c3","20 minutes at the bottom",28.5,35.1,1290,60,TEAL,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 35-44: Cameron 2012 ----
T_("d0","2012",35.3,44.1,430,150,GOLD)
sub=(rr(150,620,"#7BC043",70,(0,0))+rr(150,60,"#5A9A2E",10,(0,-200))+ell(90,90,"#1B3B4A",(0,-250))+rr(220,30,"#5A9A2E",10,(0,250))+ell(26,26,"#FFF6C8",(0,-310)))
S_("dsc",sub,35.6,44.1,(W/2+200,850),{"scale":popin(8.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+200,500],"easing":"ease_out"},{"time":3.0,"value":[W/2+200,850]}],"expression":"return value+Vec.v2(0,8*math.sin(time*1.4))"},"rotation":{"keyframes":[{"time":0,"value":0}]}})
T_("d1","52 YEARS",36.5,44.1,780,110,"#FFFFFF",x=W/2-190)
T_("d1b","later",37.0,44.1,880,52,"#9FE8DA",800,x=W/2-190,pop=False)
T_("d2","James Cameron",38.5,44.1,1300,74,"#FFFFFF")
T_("d3","SOLO dive",39.6,44.1,1420,66,TEAL)
# ---- E 44-54.5: plastic bag ----
T_("e0","But wait…",44.3,54.6,430,96,"#FFFFFF")
bag=(path([(-130,-120),(130,-120),(160,180),(-160,180)],"#F2F6F8",0.75)+G([{"type":"path","closed":False,"vertices":[{"point":[-90,-120]},{"point":[-60,-210]},{"point":[-30,-120]}]},{"type":"stroke","color":"#F2F6F8","width":14,"opacity":0.8}])
     +G([{"type":"path","closed":False,"vertices":[{"point":[30,-120]},{"point":[60,-210]},{"point":[90,-120]}]},{"type":"stroke","color":"#F2F6F8","width":14,"opacity":0.8}])
     +path([(-60,-20),(40,40),(-20,120)],"#DCE6EA",0.5))
S_("bag",bag,45.6,54.6,(W/2,820),{"scale":popin(9.0,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,820]}],"expression":"return value+Vec.v2(30*math.sin(time*0.7),18*math.sin(time*1.1))"},"rotation":{"expression":"return 10*math.sin(time*0.8)"}})
T_("e1","A PLASTIC BAG",46.8,54.6,1180,100,ORANGE)
T_("e2","found nearly 11 km down",48.0,54.6,1310,62,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
layer("efl",{"kind":"color","color":"#FFFFFF"},46.8,47.3,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.25,"easing":"ease_in"},{"time":0.5,"value":0}]}})
# ---- OUT 54.5-60 ----
T_("o1","Even the deepest place on Earth isn't safe from us.",54.8,60,860,74,"#FFFFFF",900,anim=[{"preset":"word_lift"}],pop=False)
T_("o2","Follow Explain in 60",56.3,60,1130,62,GOLD)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.75}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#030D12"},"layers":L}
json.dump(scene,open("ep06/scene.json","w")); print(len(L))
