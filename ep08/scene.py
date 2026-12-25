import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f09032f5-1aca-4cf1-aab9-3efdfdb98c71.m4a"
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
NAVY="#0A0320"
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
OR="#FF7A1A"; CY="#22D3EE"; MG="#E040FB"; GOLD="#FFD34D"; GRN="#4ADE80"; RD="#FB5A5A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1A0838"},{"offset":0.6,"color":"#0C0322"},{"offset":1,"color":"#05010F"}]}]}
layer("bg",bg,0,T)
grid=[]
for i in range(-6,7): grid+=rr(2,1920,MG,0,(i*90,0),0.12)
for j in range(0,10): grid+=rr(1080,2,MG,0,(0,200+j*j*9),0.14)
layer("grid",shape(grid),0,T,pos=(W/2,1100))
def wave(prefix,s,e,y,color,amp,sign=1,n=26,amp_expr=None,size=22,speed=4.0,x0=90,x1=990):
    for i in range(n):
        x=x0+(x1-x0)*i/(n-1); ph=i*0.55
        a=amp_expr if amp_expr else str(amp)
        layer(f"{prefix}{i}",shape(ell(size,size,color)),s,e,{"opacity":fadeio(snap(e)-snap(s),0.3),
            "position":{"expression":f"local A={a}; return Vec.v2({x:.1f}, {y}+{sign}*A*math.sin({ph:.2f}-time*{speed}))"}},pos=(x,y))
def headphones(scale=1.0):
    band=G([{"type":"path","closed":False,"vertices":[{"point":[-250,60],"outTangent":[0,-260]},{"point":[0,-250],"inTangent":[-170,0],"outTangent":[170,0]},{"point":[250,60],"inTangent":[0,-260]}]},{"type":"stroke","color":"#E5E7EB","width":40}])
    cups=rr(130,220,"#2D2A4A",50,(-250,140))+rr(130,220,"#2D2A4A",50,(250,140))+rr(70,170,MG,30,(-250,140),0.8)+rr(70,170,MG,30,(250,140),0.8)
    return band+cups
# ---- hook 0-5 ----
S_("hp0",headphones(),0,5.1,(W/2,720),{"scale":popin(5.1,0.3)})
wave("hw",0.2,5.1,1080,OR,70,1,n=22,size=18,speed=6)
T_("h1","They FIGHT sound",1.0,5.1,1300,96,"#FFFFFF")
T_("h2","…with more sound",2.0,5.1,1430,70,CY,pop=False)
# ---- A 5-15: sound wave + mics ----
T_("a0","Sound = a PRESSURE wave",5.3,15.1,450,72,"#FFFFFF")
wave("aw",5.5,15.1,760,OR,110,1,size=24)
S_("hp1",headphones(),7.0,15.1,(W/2,1260),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[0.7,0.7]}]}})
for i,x in enumerate([-175,175]):
    layer(f"mic{i}",shape(ell(30,30,GOLD)+ring(60,60,GOLD,4,(0,0),0.6)),7.6,15.1,{"opacity":{"expression":"return (math.floor(time*8)%2==0) and 1 or 0.3"}},pos=(W/2+x,1330))
T_("a1","Mics listen 1000s of times a second",9.0,15.1,1560,54,GOLD,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 15-24: noise vs anti-noise ----
T_("b0","NOISE",15.3,24.1,560,56,OR,pop=False)
wave("bn",15.4,24.1,700,OR,100,1,size=24)
T_("b1","ANTI-NOISE",16.8,24.1,960,56,CY,pop=False)
wave("ba",16.9,24.1,1100,CY,100,-1,size=24)
T_("b2","Noise PUSHES ↑   Anti-noise PULLS ↓",18.5,24.1,1400,52,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24-33.5: cancel ----
T_("c0","Push + Pull = 0",24.3,33.6,450,96,"#FFFFFF")
wave("cn",24.4,33.6,800,OR,100,1,size=22)
T_("cplus","+",24.6,33.6,920,80,"#FFFFFF",pop=False)
wave("ca",24.4,33.6,1040,CY,100,-1,size=22)
T_("ceq","=",24.6,33.6,1160,80,"#FFFFFF",pop=False)
wave("cs",24.6,33.6,1290,"#FFFFFF",0,1,size=22,amp_expr="100*math.max(0,1-math.max(0,time-1.4)/2.5)")
T_("c1","SILENCE",29.0,33.6,1480,120,GRN)
# ---- D 33.7-44: what works ----
T_("d0","What it cancels best",33.9,44.1,450,64,"#FFFFFF",pop=False)
for i,(lbl,sub,c,mark) in enumerate([("LOW & STEADY","engines • hum • AC","#16352A","✓"),("SUDDEN & HIGH","voices • clatter","#3A1820","✗")]):
    y=760+i*380
    S_(f"dc{i}",rr(860,300,c,36,(0,0),0.95),34.3+i*2.5,44.1,(W/2,y),{"scale":popin(9.8-i*2.5,0.3)})
    T_(f"dm{i}",mark,34.5+i*2.5,44.1,y-30,110,GRN if i==0 else RD,x=W/2-320)
    T_(f"dl{i}",lbl,34.5+i*2.5,44.1,y-40,64,"#FFFFFF",x=W/2+60,pop=False)
    T_(f"ds{i}",sub,34.7+i*2.5,44.1,y+40,44,"#C4B5FD",800,x=W/2+60,pop=False)
T_("d2","Ear cushions block the rest",40.0,44.1,1560,54,CY,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44-54.5: history ----
T_("e0","But wait…",44.3,54.6,450,96,"#FFFFFF")
for i,(yr,lbl,c) in enumerate([("1930s","Patented",OR),("1986","Pilots' ears",CY)]):
    S_(f"hc{i}",rr(420,280,"#1F1640",30,(0,0),0.95),45.3+i*2.6,54.6,(W/2-225+i*450,820),{"scale":popin(9.3-i*2.6,0.3)})
    T_(f"hy{i}",yr,45.5+i*2.6,54.6,790,96,c,x=W/2-225+i*450)
    T_(f"hl{i}",lbl,45.5+i*2.6,54.6,880,44,"#FFFFFF",800,x=W/2-225+i*450,pop=False)
T_("harr","→",46.6,54.6,820,90,"#FFFFFF",pop=False)
plane=(path([(-220,0),(200,-20),(240,0),(200,20)],"#E5E7EB")+path([(-20,-10),(-90,-150),(-40,-150),(60,-10)],"#C9CCD6")+path([(-20,10),(-90,150),(-40,150),(60,10)],"#C9CCD6")+path([(-210,-5),(-250,-70),(-220,-70),(-170,-5)],"#C9CCD6"))
S_("plane",plane,48.6,54.6,(W/2,1240),{"position":{"keyframes":[{"time":0,"value":[-300,1300],"easing":"ease_out"},{"time":2.0,"value":[W/2,1240]}],"expression":"return value+Vec.v2(0,10*math.sin(time*2))"},"rotation":{"keyframes":[{"time":0,"value":-6}]}})
T_("e1","~50 years from idea to cockpit",50.0,54.6,1520,54,GOLD,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
S_("hp2",headphones(),54.8,60,(W/2,760),{"scale":popin(5.2,0.3)})
T_("o1","Your silence is actually SOUND",55.2,60,1180,82,"#FFFFFF")
T_("o2","Follow Explain in 60",56.6,60,1340,60,GOLD,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#05010F"},"layers":L}
json.dump(scene,open("ep08/scene.json","w")); print(len(L))
