import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/e99a622e-db34-4c27-a991-d1caafe20bd2.m4a"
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
NAVY="#0E1116"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FF5E0"; GRY="#B9C4CF"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; DRK="#14171E"; SKN="#F5C49A"; SLV="#DDE6EE"; GLS="#9FD8F0"; HAIR="#3A2A20"; SHIRT="#4A7BE0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2A3340"},{"offset":0.55,"color":"#1A1F28"},{"offset":1,"color":"#0E1116"}]}]}
layer("bg",bg,0,T)
random.seed(57)
for i in range(12):
    x=random.randint(40,1040); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"spk{i}",shape(path([(0,-16),(4,-4),(16,0),(4,4),(0,16),(-4,4),(-16,0),(-4,-4)],WHT)),0,T,{"opacity":{"expression":f"return 0.05+0.25*math.max(0,math.sin(time*1.6+{ph:.2f}))^3"},"rotation":{"expression":f"return time*40+{ph*30:.0f}"}},pos=(x,y))
def mirror(w,h,s=1.0): return rr(w*s+40*s,h*s+40*s,SLV,30*s,(0,0))+rr(w*s,h*s,GLS,20*s,(0,0),0.55)+path([(-w*s*0.4,-h*s*0.45),(-w*s*0.25,-h*s*0.45),(-w*s*0.45,-h*s*0.1),(-w*s*0.45,-h*s*0.3)],WHT,0.35)
def face(s=1.0,raise_side=1):
    return (rr(200*s,160*s,SHIRT,60*s,(0,170*s))+ell(170*s,190*s,SKN,(0,0))+rr(180*s,60*s,HAIR,30*s,(0,-80*s))
      +ell(20*s,24*s,DRK,(-38*s,-5*s))+ell(20*s,24*s,DRK,(38*s,-5*s))+line([(-30*s,50*s),(0,60*s),(30*s,50*s)],"#B0503A",7*s)
      +line([(raise_side*95*s,140*s),(raise_side*150*s,30*s),(raise_side*160*s,-90*s)],SKN,30*s)+ell(60*s,60*s,YEL,(raise_side*160*s,-110*s)))
def back(s=1.0,raise_side=1):
    return (rr(260*s,200*s,SHIRT,70*s,(0,190*s))+ell(200*s,220*s,HAIR,(0,0))
      +line([(raise_side*120*s,150*s),(raise_side*190*s,30*s),(raise_side*200*s,-110*s)],SKN,36*s)+ell(70*s,70*s,YEL,(raise_side*200*s,-135*s)))
def arrow(c,s=1.0): return path([(0,-110*s),(60*s,-30*s),(22*s,-30*s),(22*s,90*s),(-22*s,90*s),(-22*s,-30*s),(-60*s,-30*s)],c)
def tree(s=1.0,c=GRN): return rr(40*s,140*s,"#8A5A2A",8*s,(0,40*s))+path([(0,-220*s),(120*s,-20*s),(-120*s,-20*s)],c)+path([(0,-300*s),(90*s,-140*s),(-90*s,-140*s)],c)
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*55; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":CYN},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1080)
layer("hmir",shape(mirror(560,640)),0,5.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
layer("hface",shape(face(1.1,1)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1060]}],"expression":"return value+Vec.v2(12*math.sin(time*3),0)"},"opacity":{"expression":"return 0.95"}},pos=(W/2,1060))
layer("hcrack",shape(line([(-40,-300),(10,-120),(-30,-20),(40,120),(0,300)],WHT,10)+line([(10,-120),(160,-200)],WHT,8)+line([(-30,-20),(-200,40)],WHT,8)+line([(40,120),(220,170)],WHT,8)),2.0,3.4,{"opacity":fadeio(1.4,0.01,0.3),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.15,"value":[1,1]}]}},pos=CC)
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.5,"value":0}]}})
HT("ht1","LEFT ↔ RIGHT?",0,1.0,440,150,CYN)
HT("ht2","THAT'S A LIE",1.0,2.0,440,150,WHT)
HT("ht3","IT FLIPS… THIS",2.0,3.4,440,140,YEL,0.6)
HT("ht4","+ SEE THE REAL YOU",3.4,5.0,440,120,GRN,0.3)
# ---- A 5-14 raise right hand ----
T_("a0","RAISE YOUR RIGHT HAND",5.1,14.1,400,96,YEL,wrap=1000)
S_("amir",mirror(520,560),5.3,14.1,(W/2,860),{"scale":popin(8.8,0.3)})
layer("aface",shape(face(0.85,1)),6.4,14.1,{"opacity":fadeio(7.7,0.3)},pos=(W/2,850))
layer("aback",shape(back(1.1,1)),5.6,14.1,{"opacity":fadeio(8.5,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1520],"easing":"ease_out"},{"time":0.5,"value":[W/2,1420]}]}},pos=(W/2,1520))
T_("ayou","YOU",6.0,14.1,1700,48,GRY,900,pop=False)
layer("aarr",shape(line([(0,-280),(0,280)],YEL,8)),7.6,14.1,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":0.9},{"time":6.2,"value":0.9},{"time":6.5,"value":0}]}},pos=(W/2+190,1080))
T_("a1","SAME side!",8.4,14.1,1250,90,GRN,900,x=W/2-200)
T_("a2","left stays left · up stays up",10.6,14.1,1800,52,WHT,900,pop=False,wrap=1000)
# ---- B 14.2-24 front/back ----
T_("b0","IT FLIPS FRONT ↔ BACK",14.3,24.1,400,96,CYN,wrap=1000)
S_("bline",rr(900,22,SLV,10,(0,0)),14.6,24.1,(W/2,980),{"scale":popin(9.5,0.3)})
T_("bml","MIRROR",14.9,24.1,1030,40,SLV,900,x=W/2+340,pop=False)
layer("bup",shape(arrow(YEL,1.2)),15.4,24.1,{"opacity":fadeio(8.7,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1300],"easing":"ease_out"},{"time":0.6,"value":[W/2,1200]}]}},pos=(W/2,1300))
T_("bl1","your nose →",15.8,24.1,1380,48,YEL,900,x=W/2+250,pop=False,wrap=400)
layer("bdn",shape(arrow(CYN,1.2)),17.2,24.1,{"opacity":fadeio(6.9,0.2),"rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":0.8,"value":180}]},"position":{"keyframes":[{"time":0,"value":[W/2,760]}]}},pos=(W/2,760))
T_("bl2","reflection's nose",17.6,24.1,580,48,CYN,900,x=W/2+250,pop=False,wrap=400)
T_("b1","pointing BACK at you",19.4,24.1,1560,72,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("b2","depth is what flips",21.0,24.1,1680,58,GRY,800,pop=False)
# ---- C 24.2-34 brain turn ----
T_("c0","YOUR BRAIN DOES THE SWAP",24.3,34.1,400,92,ORG,wrap=1000)
S_("cbrain",ell(300,220,"#FF9FCB",(0,0))+line([(-110,-20),(-50,-60),(10,-20),(70,-60),(120,-20)],"#C2578C",10)+line([(-100,40),(-30,10),(40,50),(110,20)],"#C2578C",10),24.6,34.1,(W/2,760),{"scale":popin(9.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,760]}],"expression":BOB}})
layer("cfig",shape(face(0.7,1)),25.6,34.1,{"opacity":fadeio(8.5,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":1.4,"value":[1,1],"easing":"ease_in_out"},{"time":2.4,"value":[-1,1]}]}},pos=(W/2,1180))
S_("carc",G([{"type":"path","closed":False,"vertices":[{"point":[math.cos(a)*260,math.sin(a)*70]} for a in [math.radians(d) for d in range(200,341,10)]]},{"type":"stroke","color":ORG,"width":12}])+path([(250,-40),(290,-110),(200,-90)],ORG),26.6,34.1,(W/2,1460),{"scale":popin(7.5,0.3)})
T_("c1","imagines TURNING AROUND",27.4,34.1,1580,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("c2","→ left & right FEEL swapped",29.4,34.1,1700,58,ORG,900,pop=False,wrap=1000)
# ---- D 34.2-45.6 lake ----
T_("d0","But wait… LAY IT FLAT",34.3,45.7,400,96,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dsky",tree(1.2),35.0,45.7,(W/2,880),{"scale":popin(10.7,0.3)})
S_("dwater",rr(1080,500,"#1F5A80",0,(0,0),0.6),35.4,45.7,(W/2,1290))
layer("dref",shape(tree(1.2,"#3FA36A")),36.4,45.7,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.4,"value":0.55}]},"scale":{"keyframes":[{"time":0,"value":[1,0.1],"easing":"ease_out"},{"time":0.6,"value":[1,-1]}]},"position":{"keyframes":[{"time":0,"value":[W/2,1160]}],"expression":"return value+Vec.v2(6*math.sin(time*3),0)"}},pos=(W/2,1160))
S_("dline",rr(1080,10,SLV,0,(0,0)),35.4,45.7,(W/2,1045))
layer("dud",txt("UP ↔ DOWN",150,YEL,900,wrap=1000),38.6,45.7,{"opacity":fadeio(7.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-180,"easing":"ease_out"},{"time":0.8,"value":0}]}},pos=(W/2,1600))
T_("d1","flips the direction pointing INTO it",41.6,45.7,1740,50,WHT,900,pop=False,wrap=1000)
# ---- E 45.8-54.2 corner mirror ----
T_("e0","SEE THE REAL YOU",45.9,54.3,400,116,GRN,wrap=1000)
S_("em1",rr(24,420,SLV,8,(0,0)),46.3,54.3,(W/2-150,880),{"scale":popin(8,0.3),"rotation":{"keyframes":[{"time":0,"value":-45}]}})
S_("em2",rr(24,420,SLV,8,(0,0)),46.3,54.3,(W/2+150,880),{"scale":popin(8,0.3),"rotation":{"keyframes":[{"time":0,"value":45}]}})
layer("e90",txt("90°",170,YEL,900,wrap=600),47.2,54.3,{"opacity":fadeio(7.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":0}]}},pos=(W/2,700))
layer("eray",shape(line([(-260,420),(-120,60),(120,60),(260,420)],CYN,10)),48.4,54.3,{"opacity":fadeio(5.9,0.2),"scale":{"keyframes":[{"time":0,"value":[0.02,1],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(W/2,820))
T_("e1","double bounce UNDOES the flip",49.4,54.3,1380,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e2","= how others see you",51.0,54.3,1500,70,GRN,900,pop=False)
S_("eface",face(0.6,-1),51.6,54.3,(W/2,1720),{"scale":popin(2.7,0.3)})
# ---- OUT ----
T_("o1","Not the mirror…",54.5,60,470,100,WHT,wrap=1040)
T_("o2","YOUR BRAIN.",55.6,60,640,140,CYN,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,800,48,CYN,800,pop=False)
S_("omir",mirror(480,560),54.8,60,(W/2,1320),{"scale":popin(5.2,0.3)})
layer("oface",shape(face(0.8,1)),55.2,60,{"opacity":fadeio(4.8,0.3)},pos=(W/2,1310))
layer("oflash",{"kind":"color","color":WHT},58.6,59.0,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.4,"value":0}]}})
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,):
        c["stroke"]={"width":3,"color":c["color"],"order":"fill-over-stroke"}

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#1A1F28"},"layers":L}
json.dump(scene,open("ep57/scene.json","w")); print(len(L))
