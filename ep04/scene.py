import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/1f7a4c3a-f791-4267-9f84-e324d49bf96e.m4a"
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
NAVY="#0A0A0A"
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
RED="#FF3B3B"; GOLD="#FFC83D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1A1A1A"},{"offset":0.6,"color":"#0D0D0D"},{"offset":1,"color":"#000000"}]}]}
layer("bg",bg,0,T)
# subtle diagonal stripes
stripes=[]
for i in range(-6,7): stripes+=grp(rr(60,2600,"#FFFFFF",0,(0,0),0.025),(i*180,0),25)
layer("stripes",shape(stripes),0,T,{"position":{"expression":"return value+Vec.v2((time*20)%180,0)"}},pos=(W/2,H/2))
# ---- timeline at bottom ----
TL_Y=1760
layer("tl",shape(rr(900,8,"#FFFFFF",4,(0,0),0.35)),0.5,T,{"opacity":fadeio(59.5,0.5,0.01)},pos=(W/2,TL_Y))
marks=[(1869,4.9,140),(1961,14.8,420),(1989,35.7,700),(2005,55.2,940)]
for yr,ts,x in marks:
    layer(f"tm{yr}",shape(ell(26,26,GOLD)),ts,T,{"scale":popin(60-ts,0.1)},pos=(x,TL_Y))
    layer(f"tml{yr}",txt(str(yr) if yr!=1989 else "late 80s",34,"#FFFFFF",800),ts,T,{"opacity":fadeio(60-ts,0.3,0.01)},pos=(x,TL_Y+50))
mk={"keyframes":[{"time":0,"value":[60,TL_Y]}]+[{"time":ts,"value":[x,TL_Y],"easing":"ease_in_out"} for yr,ts,x in marks]}
for k in range(len(mk["keyframes"])-1): mk["keyframes"][k]["easing"]="ease_in_out"
layer("tlmark",shape(ring(50,50,RED,6)),0,T,{"position":mk},pos=(60,TL_Y))
# ---- hook 0-4.7 ----
tag=(path([(-220,-110),(150,-110),(240,0),(150,110),(-220,110)],RED)+ell(40,40,"#0D0D0D",(170,0)))
S_("tag",grp(tag,(0,0),-8),0,4.7,(W/2,640),{"scale":popin(4.7,0.3),"rotation":{"expression":"return 4*math.sin(time*2)"}})
T_("tagt","BLACK FRIDAY",0.2,4.7,630,64,"#FFFFFF",900)
T_("h1","It has NOTHING to do with profits",0.8,4.7,980,84,"#FFFFFF")
T_("h2","The real story is darker…",1.8,4.7,1180,56,GOLD,800,pop=False)
# ---- A 1869 gold crash 4.7-14.7 ----
T_("ya","1869",4.9,14.7,470,150,GOLD)
for i in range(6):
    x=-160+(i%3)*160; y=60-(i//3)*90
    bar=grp(path([(-65,-35),(65,-35),(80,35),(-80,35)],GOLD)+rr(110,12,"#FFE28A",4,(0,-20),0.8),(0,0),0)
    layer(f"gold{i}",shape(bar),5.3+i*0.15,14.7,{"opacity":fadeio(9.4-i*0.15,0.2),
        "position":{"keyframes":[{"time":0,"value":[W/2+x,500+y],"easing":"ease_out"},{"time":0.5,"value":[W/2+x,780+y],"easing":"step"},{"time":4.4-i*0.15,"value":[W/2+x,780+y],"easing":"ease_in"},{"time":5.4-i*0.15,"value":[W/2+x+(i-2.5)*60,2300+y]}]},
        "rotation":{"keyframes":[{"time":4.4-i*0.15,"value":0,"easing":"ease_in"},{"time":5.4-i*0.15,"value":(i-2.5)*25}]}},pos=(W/2+x,500+y))
chart={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-380,-120]},{"point":[-220,-180]},{"point":[-60,-150]},{"point":[60,-200]},{"point":[160,100]},{"point":[380,220]}]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":1.6,"value":1}]}},{"type":"stroke","color":RED,"width":14}]}
layer("chart",chart,9.4,14.7,{"opacity":fadeio(5.3,0.1)},pos=(W/2,820))
T_("a1","Gold market CRASHES",10.3,14.7,1250,74,RED)
T_("a2","Wall Street panics → the first \"Black Friday\"",11.3,14.7,1400,50,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 1960s Philadelphia 14.7-26.7 ----
T_("yb","1960s · PHILADELPHIA",14.9,26.7,470,72,GOLD)
cap=(rr(300,70,"#1F3A93",20,(0,40))+path([(-150,40),(-120,-90),(120,-90),(150,40)],"#2D4FBF")+rr(320,30,"#11224F",14,(30,80))+poly(6,30,GOLD,(0,-25)))
S_("cap",cap,15.2,26.7,(W/2,700),{"scale":popin(11.5,0.3),"rotation":{"expression":"return 3*math.sin(time*1.7)"}})
for i,col in enumerate([RED,"#3D7BFF"]):
    layer(f"siren{i}",shape(ell(70,70,col,(0,0),0.9)+ell(150,150,col,(0,0),0.2)),16.5,26.7,
          {"opacity":{"expression":f"return (math.floor(time*4+{i})%2==0) and 1 or 0.1"}},pos=(W/2-120+i*240,560))
carcol=["#E8E8E8",GOLD,RED,"#5DADE2","#B0B0B0","#F39C12"]
for i in range(6):
    car=(rr(170,60,carcol[i],20,(0,0))+rr(100,45,carcol[i],16,(0,-40))+ell(40,40,"#111111",(-50,32))+ell(40,40,"#111111",(50,32)))
    layer(f"car{i}",shape(car),17.5+i*0.2,26.7,{"opacity":fadeio(9.2-i*0.2,0.2),
        "position":{"expression":f"return Vec.v2(-150+{i}*230+math.min(time,1.2)*120+6*math.sin(time*9+{i}), {1080+ (i%2)*95})"}},pos=(0,1080))
T_("b1","Crowds • Traffic jams • Shoplifting",19.5,26.7,1330,58,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","Police: \"BLACK FRIDAY\"",21.5,26.7,1480,78,RED)
# ---- C Big Friday 26.7-35.6 ----
T_("c1","Stores tried a rebrand:",26.9,35.6,600,58,"#FFFFFF",800,pop=False)
bf=layer("bigf",txt("BIG FRIDAY",150,GOLD,900),27.6,35.6,{"opacity":fadeio(8.0),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]},{"time":2.4,"value":[1,1],"easing":"ease_in"},{"time":3.4,"value":[0.85,0.85]}]},
    "rotation":{"keyframes":[{"time":2.4,"value":0,"easing":"ease_in"},{"time":3.4,"value":-8}]}},pos=(W/2,880))
xmark={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-330,-120]},{"point":[330,120]}]},{"type":"path","closed":False,"vertices":[{"point":[-330,120]},{"point":[330,-120]}]},
    {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.4,"value":1}]}},{"type":"stroke","color":RED,"width":22}]}
layer("xm",xmark,30.0,35.6,{"opacity":fadeio(5.6,0.05)},pos=(W/2,880))
T_("c2","It NEVER caught on",30.6,35.6,1180,80,RED)
# ---- D red ink -> black ink 35.6-46.4 ----
T_("yd","LATE 1980s",35.8,46.4,470,90,GOLD)
book=(rr(620,460,"#F4EBD8",24,(0,0))+rr(6,420,"#C9B99A",3,(0,0)))
for r in range(5): book+=rr(260,6,"#D9CBAE",3,(-160,-150+r*70))+rr(260,6,"#D9CBAE",3,(160,-150+r*70))
S_("book",book,36.0,46.4,(W/2,830),{"scale":popin(10.4,0.3)})
layer("redink",{"kind":"text","text":"−$$$","font":{"family":"inter-variable","size":84,"weight":900},"color":"#D62828","alignment":"center","verticalAlign":"center"},36.8,46.4,{"opacity":fadeio(9.6),"scale":popin(9.6,0.3)},pos=(W/2-160,800))
layer("blkink",{"kind":"text","text":"+$$$","font":{"family":"inter-variable","size":84,"weight":900},"color":"#111111","alignment":"center","verticalAlign":"center"},40.6,46.4,{"opacity":fadeio(5.8),"scale":popin(5.8,0.3)},pos=(W/2+160,800))
T_("d1","RED ink → BLACK ink",38.5,46.4,1180,76,"#FFFFFF")
T_("d2","\"The day stores finally turn a profit!\"",41.0,46.4,1330,52,GOLD,800,anim=[{"preset":"word_lift"}],pop=False)
# ---- E twist 46.4-55.1 ----
T_("e1","But wait…",46.5,55.1,520,96,"#FFFFFF")
for i,(lbl,yr,c) in enumerate([("The name","1960s",RED),("The profit story","1980s",GOLD)]):
    S_(f"card{i}",rr(420,300,"#1E1E1E",30,(0,0),0.95),47.3+i*0.8,55.1,(W/2-230+i*460,870),{"scale":popin(7.8-i*0.8,0.3)})
    T_(f"cl{i}",lbl,47.3+i*0.8,55.1,800,44,"#FFFFFF",800,x=W/2-230+i*460,pop=False)
    T_(f"cy{i}",yr,47.5+i*0.8,55.1,900,100,c,x=W/2-230+i*460)
T_("e2","= Marketing, added decades later",50.0,55.1,1220,62,"#FFFFFF",900,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT 55.1-60 ----
laptop=(rr(460,290,"#2A2A2A",18,(0,-60))+rr(410,240,"#3D7BFF",10,(0,-60))+path([(-300,95),(300,95),(260,130),(-260,130)],"#444444"))
S_("laptop",laptop,55.2,60,(W/2,760),{"scale":popin(4.8,0.3)})
T_("o0","CYBER MONDAY",55.4,60,700,62,"#FFFFFF",900)
T_("o1","Invented in 2005",56.0,60,1100,84,GOLD)
T_("o2","Follow Explain in 60",57.0,60,1260,58,"#FFFFFF",800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.8}]}]}
layer("vignette",vig,0,T)
for i,ts in enumerate([10.6,46.5]):
    layer(f"flash{i}",{"kind":"color","color":"#FFFFFF"},ts,ts+0.5,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.3,"easing":"ease_in"},{"time":0.5,"value":0}]}})
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#000000"},"layers":L}
json.dump(scene,open("ep04/scene.json","w")); print(len(L))
