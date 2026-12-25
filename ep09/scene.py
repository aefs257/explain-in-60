import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/cd460a8b-3469-453f-ba4a-6a196bb3fdb7.m4a"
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
NAVY="#0B1A3A"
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
ICE="#BFE9FF"; PINK="#FF9BC8"; GOLD="#FFD34D"; BLUE="#3E8BFF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#13264F"},{"offset":0.6,"color":"#0B1A3A"},{"offset":1,"color":"#060E22"}]}]}
layer("bg",bg,0,T)
random.seed(31)
for i in range(30):
    x=random.randint(10,1070); sz=random.choice([6,8,10,14]); per=random.uniform(8,16); off=random.uniform(0,per)
    layer(f"sn{i}",shape(ell(sz,sz,"#FFFFFF")),0,T,{"position":{"expression":f"local p={per:.2f}; local u=((time+{off:.2f})%p)/p; return Vec.v2({x}+math.sin(time*0.9+{i})*30, -40+u*2000)"},"opacity":{"keyframes":[{"time":0,"value":0.55}]}})
def flake(R=260,color="#FFFFFF",w=18,fill=True):
    arms=[]
    for k in range(6):
        arm=[{"type":"rect","size":[w,R],"position":[0,-R/2],"roundness":w/2}]
        for b in (0.45,0.72):
            L_=R*0.32*(1.1-b)
            arm+=[{"type":"group","contents":[{"type":"rect","size":[w*0.8,L_],"position":[0,-L_/2],"roundness":w/3}],"position":[0,-R*b],"rotation":45},
                  {"type":"group","contents":[{"type":"rect","size":[w*0.8,L_],"position":[0,-L_/2],"roundness":w/3}],"position":[0,-R*b],"rotation":-45}]
        arms.append({"type":"group","contents":arm,"rotation":k*60})
    paint=[{"type":"fill","color":color}] if fill else [{"type":"stroke","color":color,"width":4}]
    return [{"type":"group","contents":arms+paint}]+G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":R*0.22},{"type":"fill","color":color}] if fill else [{"type":"polystar","starType":"polygon","points":6,"outerRadius":R*0.22},{"type":"stroke","color":color,"width":4}])
SPIN={"expression":"return time*12"}
# ---- hook 0-4.8: dramatic (standard hook) ----
layer("hflash",{"kind":"color","color":"#BFE9FF"},0,4.8,{"opacity":{"expression":"local a=math.exp(-time*6)*0.6; local p=(time%0.9)/0.9; return a+0.08*math.exp(-p*8)"}})
layer("f0w",shape(flake(R=300)),0,4.8,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":2.1,"value":1,"easing":"ease_in"},{"time":2.4,"value":0}]},"rotation":SPIN,
    "scale":{"keyframes":[{"time":0,"value":[2.6,2.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},
    "position":{"keyframes":[{"time":0,"value":[W/2,800]}],"expression":"local k=math.max(0,0.5-time)*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"}},pos=(W/2,800))
layer("f0c",shape(flake(R=300,color=ICE,fill=False)),2.2,4.8,{"opacity":fadeio(2.6,0.15),"rotation":{"expression":"return 26+time*12"}},pos=(W/2,800))
random.seed(77)
for n in range(14):
    a=random.uniform(0,2*math.pi); d=random.uniform(380,620)
    shard=path([(0,-18),(10,12),(-10,12)],"#FFFFFF")
    layer(f"shard{n}",shape(shard),2.2,3.6,{"opacity":{"keyframes":[{"time":0,"value":1,"easing":"ease_in"},{"time":1.4,"value":0}]},
        "position":{"keyframes":[{"time":0,"value":[W/2,800],"easing":"ease_out"},{"time":1.2,"value":[W/2+d*math.cos(a),800+d*math.sin(a)]}]},"rotation":{"expression":f"return time*{random.randint(200,600)}"}},pos=(W/2,800))
wt=layer("hwhite",{"kind":"text","text":"WHITE?","font":{"family":"inter-variable","size":190,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.6,4.8,
    {"opacity":fadeio(4.2,0.05),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.35,"value":[1,1]}]}},pos=(W/2,420))
xm={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-330,-90]},{"point":[330,90]}]},{"type":"path","closed":False,"vertices":[{"point":[-330,90]},{"point":[330,-90]}]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.2,"value":1}]}},{"type":"stroke","color":"#FF3B4E","width":26}]}
layer("hx",xm,1.6,4.8,{"opacity":fadeio(3.2,0.02)},pos=(W/2,420))
q=txt("It's CLEAR ICE",110,ICE,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hclear",q,2.9,4.8,{"opacity":fadeio(1.9,0.05),"scale":popin(1.9,0.3)},pos=(W/2,1300))
# ---- A 4.8-15: scattering ----
layer("f1",shape(flake(color=ICE,fill=False)),4.9,15.1,{"opacity":fadeio(10.2),"rotation":SPIN},pos=(W/2,760))
cols=["#FF5A5A","#FFB03B","#FFE45C","#5BE37D","#4FB3FF","#9B7BFF"]
for i in range(12):
    ang=i*30; c=cols[i%6]
    ray={"kind":"shape","items":[{"type":"rect","size":[340,10],"position":[200,0],"roundness":5},{"type":"fill","color":c}]}
    layer(f"ray{i}",ray,6.5+i*0.12,15.1,{"opacity":fadeio(8.6-i*0.12,0.3),"rotation":{"keyframes":[{"time":0,"value":ang}],"expression":"return value+time*15"},
        "scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":0.6,"value":[1,1]}]}},pos=(W/2,760))
T_("a1","Light bounces off EVERY surface",8.5,15.1,1200,62,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
for i,c in enumerate(cols):
    S_(f"cb{i}",rr(90,90,c,45,(0,0)),10.5+i*0.1,15.1,(W/2-330+i*100,1400),{"position":{"keyframes":[{"time":0,"value":[W/2-330+i*100,1400]},{"time":2.4,"value":[W/2-330+i*100,1400],"easing":"ease_in"},{"time":3.4,"value":[W/2,1400]}]}})
S_("cbw",ell(170,170,"#FFFFFF"),13.6,15.1,(W/2,1400),{"scale":popin(1.5,0.2)})
T_("a2","All colors = WHITE",12.0,15.1,1560,64,GOLD)
# ---- B 15-24: packed snow glows blue ----
pile={"kind":"shape","items":[{"type":"rect","size":[860,820],"roundness":60},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-410],"endPoint":[0,410],
     "colorStops":[{"offset":0,"color":"#FFFFFF"},{"offset":0.35,"color":"#CFEFFF"},{"offset":0.75,"color":"#5AB0F0"},{"offset":1,"color":"#1F6FD1"}]}]}
layer("pile",pile,15.3,24.1,{"opacity":fadeio(8.8),"scale":{"keyframes":[{"time":0,"value":[1,0.1],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(W/2,960))
light={"kind":"shape","items":[{"type":"rect","size":[24,700],"position":[0,350],"roundness":12},{"type":"trim","start":0,"end":1},{"type":"fill","color":GOLD,"opacity":0.85}]}
layer("light",light,16.5,24.1,{"opacity":fadeio(7.6,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_in_out"},{"time":2.0,"value":[1,1]}]}},pos=(W/2,600))
T_("b1","Packed tight → light goes DEEP",15.6,24.1,470,58,"#FFFFFF",pop=False)
T_("b2","Ice absorbs a little RED…",18.8,24.1,1470,60,"#FF8A8A",pop=False)
T_("b3","…so it glows BLUE",20.3,24.1,1580,80,BLUE)
# ---- C 24-35: hexagon ----
T_("c0","Why SIX sides?",24.3,35.1,450,96,"#FFFFFF")
hexes=[]
for (x,y) in [(0,0),(0,-150),(130,-75),(130,75),(0,150),(-130,75),(-130,-75)]:
    hexes+=G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":86,"position":[x,y],"rotation":30},{"type":"stroke","color":ICE,"width":5,"opacity":0.5}])
for k in range(6):
    a=math.radians(k*60+30); x=86*math.cos(a); y=86*math.sin(a)
    hexes+=ell(34,34,"#FF6B6B",(x,y))+ell(18,18,"#FFFFFF",(x+16,y-12))
S_("lattice",hexes,24.8,30.5,(W/2,820),{"scale":popin(5.7,0.3),"rotation":{"expression":"return time*6"}})
T_("c1","Water molecules lock into a HEXAGON",26.0,30.5,1180,58,ICE,anim=[{"preset":"word_lift"}],pop=False)
layer("grow",shape(flake()),30.5,35.1,{"opacity":fadeio(4.6,0.2),"scale":{"keyframes":[{"time":0,"value":[0.05,0.05],"easing":"ease_out"},{"time":2.5,"value":[1,1]}]},"rotation":SPIN},pos=(W/2,820))
T_("c2","Every flake grows from that core",31.0,35.1,1200,58,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- D 35-45: no two alike ----
for i,(x,R,w) in enumerate([(W/2-240,200,14),(W/2+240,170,22)]):
    layer(f"fd{i}",shape(flake(R=R,w=w,color=["#FFFFFF",ICE][i])),35.4+i*0.5,45.1,{"opacity":fadeio(9.7-i*0.5),"rotation":{"expression":f"return {i*20}+time*{10+i*6}"},
        "position":{"keyframes":[{"time":0,"value":[x,400],"easing":"ease_out"},{"time":2.0,"value":[x,820]}],"expression":"return value+Vec.v2(15*math.sin(time*1.3),0)"}},pos=(x,820))
T_("d0","≠",37.0,45.1,820,120,GOLD,pop=False)
T_("d1","Temperature + humidity shape each arm",38.0,45.1,1200,56,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
T_("d2","\"No two are alike\"",40.0,45.1,1360,80,ICE)
# ---- E 45-54.5: 1988 twins ----
T_("e0","But wait…",45.3,54.6,450,96,"#FFFFFF")
T_("e1","1988",46.3,54.6,600,150,GOLD)
for i,x in enumerate([W/2-200,W/2+200]):
    prism=G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":110,"rotation":30},{"type":"fill","color":ICE,"opacity":0.35}])+G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":110,"rotation":30},{"type":"stroke","color":"#FFFFFF","width":6}])+G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":55,"rotation":30},{"type":"stroke","color":"#FFFFFF","width":4,"opacity":0.6}])
    S_(f"twin{i}",prism,47.5+i*0.3,54.6,(x,950),{"scale":popin(7.1-i*0.3,0.2),"rotation":{"expression":"return 4*math.sin(time*2)"}})
T_("eeq","=",48.2,54.6,950,110,GOLD)
T_("e2","Two identical snow crystals",49.0,54.6,1210,66,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
T_("e3","(tiny, simple ones)",50.5,54.6,1310,46,ICE,800,pop=False)
layer("efl",{"kind":"color","color":"#FFFFFF"},46.3,46.8,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.25,"easing":"ease_in"},{"time":0.5,"value":0}]}})
# ---- OUT ----
layer("fo",shape(flake(R=180)),54.8,60,{"opacity":fadeio(5.2),"rotation":SPIN,"scale":popin(5.2,0.3)},pos=(W/2,760))
T_("o1","Maybe not so unique after all",55.1,60,1100,76,"#FFFFFF")
T_("o2","Follow Explain in 60",56.5,60,1260,60,GOLD,pop=False)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#060E22"},"layers":L}
json.dump(scene,open("ep09/scene.json","w")); print(len(L))
