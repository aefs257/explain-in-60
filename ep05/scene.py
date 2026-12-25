import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/13950e6d-2e5f-4a3d-89a0-0e36d8fdfe47.m4a"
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
NAVY="#070A1F"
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
CYAN="#5EE7FF"; RED="#FF4D5E"; GOLD="#FFD34D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#05061A"},{"offset":0.6,"color":"#140C33"},{"offset":1,"color":"#1C1240"}]}]}
layer("bg",bg,0,T)
random.seed(17)
for i in range(40):
    x=random.randint(10,1070); y=random.randint(10,1500); sz=random.choice([3,4,5,7])
    layer(f"star{i}",shape(ell(sz,sz,"#FFFFFF")),0,T,{"opacity":{"expression":f"return 0.35+0.35*math.sin(time*{random.uniform(1,3):.2f}+{i})"}},pos=(x,y))
# Earth at bottom
earth={"kind":"shape","items":list(reversed(
    G([{"type":"ellipse","size":[2050,2050]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1025],"colorStops":[{"offset":0,"color":"#5EE7FF"},{"offset":1,"color":"#5EE7FF"}],"alphaStops":[{"offset":0.86,"alpha":0},{"offset":0.93,"alpha":0.35},{"offset":1,"alpha":0}]}])
    +G([{"type":"ellipse","size":[1800,1800]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-900],"endPoint":[0,300],"colorStops":[{"offset":0,"color":"#2F7BE0"},{"offset":1,"color":"#0E2E6B"}]}])
    +ell(420,160,"#3FAE6B",(-300,-760),0.85)+ell(300,120,"#3FAE6B",(320,-800),0.85)+ell(500,90,"#FFFFFF",(80,-700),0.35)))}
layer("earth",earth,0,T,{"rotation":{"expression":"return time*1.2"}},pos=(W/2,2250))
def hubble():
    panel=[]
    for r in range(2):
        for c in range(4): panel+=rr(52,46,"#2B4FA8",4,(-82+c*55,-26+r*50))
    body=(rr(150,330,"#C9CED6",40,(0,0))+rr(150,40,"#9AA2AE",8,(0,-60))+rr(150,40,"#9AA2AE",8,(70,0))[:0]+rr(150,26,"#8A929E",6,(0,90))
          +rr(130,50,"#E8ECF2",20,(0,-170))+ell(110,40,"#3A3F4A",(0,-190)))
    return grp(panel+rr(230,104,"#1B2F6B",6,(0,0),0.5),(-215,0),0)+grp(panel+rr(230,104,"#1B2F6B",6,(0,0),0.5),(215,0),0)+rr(310,10,"#9AA2AE",4,(0,0))+body
HUB=hubble()
# ---- hook 0-4.8: falling hubble + alarm ----
S_("hub0",grp(HUB,(0,0),30),0,4.8,(W/2,600),{"position":{"keyframes":[{"time":0,"value":[W/2-120,520],"easing":"ease_in"},{"time":4.8,"value":[W/2+160,860]}],"expression":"return value+Vec.v2(6*math.sin(time*13),0)"},"rotation":{"expression":"return 25+time*8"}})
layer("alarm",{"kind":"color","color":RED},0,4.8,{"opacity":{"expression":"return (math.floor(time*3)%2==0) and 0.10 or 0"}})
T_("h1","HUBBLE IS FALLING",0.2,4.8,1100,104,RED)
T_("h2","…and NASA is asking for help",1.2,4.8,1260,58,"#FFFFFF",800,pop=False)
# ---- A 4.8-14: orbit, speed ----
orbit=layer("hub1",shape(grp(HUB,(0,0),0)),5.0,14.1,{"opacity":fadeio(9.1),
    "position":{"expression":"local a=-2.4+time*0.32; return Vec.v2(540+430*math.cos(a), 1250+700*math.sin(a))"},"rotation":{"expression":"return -2.4*57+time*18+90"},
    "scale":{"keyframes":[{"time":0,"value":[0.55,0.55]}]}},pos=(W/2,800))
oring={"kind":"shape","items":[{"type":"ellipse","size":[860,1400]},{"type":"stroke","color":CYAN,"width":4,"opacity":0.35}]}
layer("oring",oring,5.0,14.1,{"opacity":fadeio(9.1)},pos=(W/2,1250))
T_("a0","SINCE 1990",5.2,14.1,380,56,GOLD,900,pop=False)
spd=("local t=math.min(1,math.max(0,(time-0.2)/1.8)); t=1-(1-t)^3; local n=math.floor(27000*t+0.5); local th=math.floor(n/1000); local r=n-th*1000; "
     "local rs=tostring(r); if r<10 then rs='00'..rs elseif r<100 then rs='0'..rs end; if th>0 then return tostring(th)..','..rs end; return tostring(n)")
layer("spd",{"kind":"text","text":{"expression":spd},"font":{"family":"inter-variable","size":150,"weight":900},"color":CYAN,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},6.0,14.1,{"opacity":fadeio(8.1,0.2)},pos=(W/2,780))
T_("spdl","km/h",6.2,14.1,900,56,"#FFFFFF",800,pop=False)
T_("lap","1 lap around Earth every 95 minutes",9.5,14.1,1020,54,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14-24: school bus + drag ----
S_("hub2",grp(HUB,(0,0),90),14.3,24.1,(W/2+180,700),{"scale":popin(9.8,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+180,640]},{"time":5.0,"value":[W/2+180,640],"easing":"ease_in"},{"time":9.8,"value":[W/2+180,860]}],"expression":"return value+Vec.v2(0,6*math.sin(time*2))"}})
bus=(rr(560,170,"#F5B700",28,(0,0))+rr(560,22,"#1A1A1A",6,(0,30))+ell(70,70,"#1A1A1A",(-180,95))+ell(70,70,"#1A1A1A",(180,95)))
for c in range(5): bus+=rr(80,60,"#BFE3FF",8,(-200+c*100,-40))
S_("bus",grp(bus,(0,0),0),15.0,24.1,(W/2-60,1080),{"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":POP},{"time":0.5,"value":[0.62,0.62]}]}})
T_("b1","13 m long — a school bus",15.6,24.1,1300,64,GOLD)
for i in range(10):
    y=random.randint(500,900)
    layer(f"drag{i}",shape(rr(120,6,"#FFFFFF",3,(0,0),0.6)),19.0+i*0.25,24.1,{"opacity":fadeio(5.1-i*0.25,0.1),"position":{"expression":f"return Vec.v2(-100+((time*900+{i*137})%1300), {y})"}},pos=(0,y))
T_("b2","Thin air drags it DOWN",19.4,24.1,1460,72,RED)
# ---- C 24-33: shuttle era ----
shuttle=(path([(0,-260),(70,-150),(80,170),(-80,170),(-70,-150)],"#F2F2F2")+path([(-80,40),(-200,190),(-80,170)],"#DADADA")+path([(80,40),(200,190),(80,170)],"#DADADA")
         +rr(60,40,"#1A1A1A",10,(0,-180))+path([(-50,170),(50,170),(30,240),(-30,240)],"#FF8A3D"))
S_("shuttle",grp(shuttle,(0,0),0),24.3,33.1,(W/2,760),{"scale":popin(8.8,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,760]}],"expression":"return value+Vec.v2(0,10*math.sin(time*2))"}})
for i,(lbl,yr,c) in enumerate([("Last astronaut visit","2009",CYAN),("Shuttle retired","2011",RED)]):
    S_(f"cc{i}",rr(420,190,"#1B1640",28,(0,0),0.95),25.5+i*1.8,33.1,(W/2-225+i*450,1200),{"scale":popin(7.6-i*1.8,0.3)})
    T_(f"ccl{i}",lbl,25.5+i*1.8,33.1,1150,36,"#FFFFFF",800,x=W/2-225+i*450,pop=False)
    T_(f"ccy{i}",yr,25.7+i*1.8,33.1,1235,90,c,x=W/2-225+i*450)
T_("c3","No one can reach it now",29.5,33.1,1420,62,"#FFFFFF",900,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 33-43.5: 2033 + options ----
T_("d0","Expected to fall around",33.3,43.6,450,52,"#FFFFFF",800,pop=False)
T_("d1","2033",33.6,43.6,620,200,RED)
for i,(lbl,c) in enumerate([("BOOST ↑",CYAN),("FIX IT",GOLD),("SAFE DEORBIT ↓","#FF8A3D")]):
    S_(f"op{i}",rr(300,130,"#1B1640",28,(0,0),0.95),36.5+i*0.9,43.6,(W/2-330+i*330,960),{"scale":popin(7.1-i*0.9,0.3)})
    T_(f"opt{i}",lbl,36.5+i*0.9,43.6,960,40,c,900,x=W/2-330+i*330)
T_("d2","NASA is asking companies for ideas",38.8,43.6,1170,56,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
S_("ddl",rr(520,90,RED,45,(0,0),0.9),40.2,43.6,(W/2,1330),{"scale":popin(3.4,0.3)})
T_("ddlt","Deadline: NOV 30",40.2,43.6,1330,50,"#FFFFFF",900)
# ---- E 43.5-53.5: fiery reentry -> ocean ----
T_("e0","But wait…",43.8,53.6,450,92,"#FFFFFF")
fire={"kind":"shape","items":[{"type":"path","closed":True,"vertices":[{"point":[0,-40]},{"point":[420,-130]},{"point":[460,0]},{"point":[420,130]},{"point":[0,40]}]},
   {"type":"gradientFill","gradientType":"linear","startPoint":[0,0],"endPoint":[460,0],"colorStops":[{"offset":0,"color":"#FFE36B"},{"offset":0.5,"color":"#FF7A2F"},{"offset":1,"color":"#C2185B"}],"alphaStops":[{"offset":0,"alpha":0.95},{"offset":1,"alpha":0}]}]}
mv={"keyframes":[{"time":0,"value":[W/2+260,560],"easing":"ease_in"},{"time":9.0,"value":[W/2-120,1250]}]}
layer("fire",fire,45.3,53.6,{"opacity":fadeio(8.3,0.8),"position":mv,"rotation":{"keyframes":[{"time":0,"value":-60}]},"scale":{"expression":"local s=1+0.1*math.sin(time*20); return Vec.v2(s,s)"}},pos=(W/2+260,560))
layer("hub3",shape(grp(HUB,(0,0),30)),44.2,53.6,{"opacity":fadeio(9.4),"position":mv,"rotation":{"expression":"return 30+time*25"},"scale":{"keyframes":[{"time":0,"value":[0.6,0.6]}]}},pos=(W/2+260,560))
T_("e1","Too big to fully burn up",46.0,53.6,1450,66,"#FF8A3D")
T_("e2","Plan B: crash it into a remote ocean",48.5,53.6,1580,54,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT 53.5-60 ----
T_("o1","Should we SAVE Hubble?",53.8,60,620,96,"#FFFFFF")
for i,(lbl,c) in enumerate([("YES",CYAN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,"#FFFFFF",900,x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1130,52,GOLD,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.75}]}]}
layer("vignette",vig,0,T)
for i,ts in enumerate([0.3,49.3]):
    layer(f"flash{i}",{"kind":"color","color":"#FFFFFF"},ts,ts+0.5,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.3,"easing":"ease_in"},{"time":0.5,"value":0}]}})
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#05061A"},"layers":L}
json.dump(scene,open("ep05/scene.json","w")); print(len(L))
