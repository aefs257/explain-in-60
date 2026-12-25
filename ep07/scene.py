import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/30a885e0-74fb-426c-8a90-df262ae40c7d.m4a"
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
NAVY="#FFFFFF"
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
INK="#1A1A2E"; RED="#E63946"; YEL="#FFB703"; BLUE="#2A6FDB"; PINK="#F49AC1"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#FFF7E6"},{"offset":1,"color":"#FFE9C7"}]}]}
layer("bg",bg,0,T)
dots=[]
for r in range(12):
    for c in range(7): dots+=ell(10,10,"#F2D3A0",(-480+c*160+(r%2)*80,-900+r*165))
layer("dots",shape(dots),0,T,{"position":{"expression":"return value+Vec.v2(0,(time*15)%165)"}},pos=(W/2,H/2))
def badge(id,label,s,e):
    S_(id+"b",rr(780,100,RED,50,(0,0)),s,e,(W/2,420),{"scale":popin(e-s,0.2)})
    layer(id+"t",{"kind":"text","text":label,"font":{"family":"inter-variable","size":46,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center"},s,e,{"opacity":fadeio(e-s),"scale":popin(e-s,0.2)},pos=(W/2,420))
def PT(id,t_,s,e,y,size,color=INK,x=W/2,pop=True,anim=None):
    return T_(id,t_,s,e,y,size,color,900,anim=anim,pop=pop,x=x)
brain=(ell(420,300,PINK,(0,0))+ell(220,180,"#F7B2D0",(-90,-40))+ell(220,180,"#F7B2D0",(100,-30))+ell(200,150,"#F7B2D0",(0,60))
       +G([{"type":"path","closed":False,"vertices":[{"point":[0,-140]},{"point":[-20,-40]},{"point":[20,40]},{"point":[0,140]}]},{"type":"stroke","color":"#D46A9A","width":10}]))
# ---- hook 0-4.6 ----
S_("brain0",brain,0,4.7,(W/2,840),{"scale":popin(4.7,0.3),"rotation":{"expression":"return 3*math.sin(time*3)"}})
hook=(G([{"type":"path","closed":False,"vertices":[{"point":[0,-380]},{"point":[0,-60]}]},{"type":"stroke","color":INK,"width":6}])+rr(200,90,YEL,16,(0,0))+ell(18,18,INK,(-70,0)))
layer("hook",shape(hook),0.3,4.7,{"opacity":fadeio(4.4),"position":{"keyframes":[{"time":0,"value":[W/2+150,200],"easing":"ease_out"},{"time":1.0,"value":[W/2+150,620]}],"expression":"return value+Vec.v2(10*math.sin(time*3),0)"}},pos=(W/2+150,620))
PT("hookt","SALE",0.3,4.7,620,46,INK,x=W/2+160,pop=False)
PT("h1","Stores are HACKING your brain",0.8,4.7,1180,90,INK)
PT("h2","3 tricks, right now",1.8,4.7,1360,60,RED,pop=False)
# ---- A 4.6-17: the nine ----
badge("bA","TRICK 1: THE 9",4.8,17.1)
PT("p1999","$19.99",5.6,17.1,760,118,RED,x=W/2-235)
PT("pvs","vs",5.9,17.1,860,52,"#777777",pop=False)
PT("p20","$20.00",6.0,17.1,760,118,INK,x=W/2+235)
circ={"kind":"shape","items":[{"type":"ellipse","size":[120,160]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.6,"value":1}]}},{"type":"stroke","color":BLUE,"width":12}]}
layer("circ1",circ,9.5,17.1,{"opacity":fadeio(7.6,0.05)},pos=(W/2-345,760))
PT("a1","Your brain reads the FIRST digit",9.8,17.1,1000,64,BLUE,anim=[{"preset":"word_lift"}],pop=False)
PT("a2","\"1\" feels much less than \"2\"",11.2,17.1,1120,56,INK,pop=False)
S_("statbg",rr(760,170,"#FFFFFF",30,(0,0)),13.0,17.1,(W/2,1380),{"scale":popin(4.1,0.3)})
PT("a3","~60% of ad prices end in 9",13.2,17.1,1360,52,RED)
PT("a4","(1997 study)",13.6,17.1,1430,34,"#777777",pop=False)
# ---- B 17-28: the anchor ----
badge("bB","TRICK 2: THE ANCHOR",17.3,28.1)
PT("was","WAS $200",18.0,28.1,720,110,"#888888")
strike={"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[-280,0]},{"point":[280,0]}]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.4,"value":1}]}},{"type":"stroke","color":RED,"width":16}]}
layer("strike",strike,20.4,28.1,{"opacity":fadeio(7.7,0.05)},pos=(W/2,720))
PT("now","NOW $99",21.0,28.1,900,150,RED)
anchor=(ring(70,70,INK,12,(0,-150))+rr(18,260,INK,8,(0,0))+rr(160,18,INK,8,(0,-90))
        +G([{"type":"path","closed":False,"vertices":[{"point":[-120,60],"outTangent":[0,90]},{"point":[0,130],"inTangent":[-80,0],"outTangent":[80,0]},{"point":[120,60],"inTangent":[0,90]}]},{"type":"stroke","color":INK,"width":16}]))
S_("anchor",anchor,22.0,28.1,(W/2,1260),{"scale":popin(6.1,0.3),"rotation":{"expression":"return 8*math.sin(time*2)"}})
PT("b1","The old price is bait",23.5,28.1,1500,62,BLUE,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 28-39: the countdown ----
badge("bC","TRICK 3: THE COUNTDOWN",28.3,39.1)
S_("onlybg",rr(760,140,RED,24,(0,0)),29.0,39.1,(W/2,700),{"scale":popin(10.1,0.3),"opacity":{"expression":"return (math.floor(time*2)%2==0) and 1 or 0.65"}})
layer("only",{"kind":"text","text":"ONLY 3 LEFT!","font":{"family":"inter-variable","size":84,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center"},29.0,39.1,{"opacity":fadeio(10.1),"scale":popin(10.1,0.3)},pos=(W/2,700))
cd=("local s=math.max(0,7199-math.floor(time*7)); local h=math.floor(s/3600); local m=math.floor((s%3600)/60); local x=s%60; "
    "local function p(n) if n<10 then return '0'..tostring(n) end return tostring(n) end; return p(h)..':'..p(m)..':'..p(x)")
layer("timer",{"kind":"text","text":{"expression":cd},"font":{"family":"inter-variable","size":150,"weight":900},"color":INK,"alignment":"center","verticalAlign":"center"},30.5,39.1,{"opacity":fadeio(8.6,0.2)},pos=(W/2,940))
PT("c0","Ends in…",30.3,39.1,820,50,"#777777",pop=False)
PT("c1","Scarcity = decide FAST",33.0,39.1,1180,74,BLUE)
PT("c2","before your logic catches up",34.2,39.1,1300,54,INK,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 39-51: dopamine ----
PT("d0","But wait…",39.3,51.1,450,96,INK)
S_("brain1",brain,39.6,51.1,(W/2,760),{"scale":popin(11.5,0.3)})
for i in range(10):
    a=i*36
    layer(f"dop{i}",shape(ell(26,26,YEL)),40.5+i*0.1,51.1,{"opacity":fadeio(10.6-i*0.1,0.2),
        "position":{"expression":f"local r=240+30*math.sin(time*3+{i}); local a=math.rad({a})+time*0.8; return Vec.v2({W/2}+r*math.cos(a), 760+r*0.7*math.sin(a))"}},pos=(W/2,760))
PT("d1","DOPAMINE",41.0,51.1,1000,90,RED)
for i,(lbl,h,c) in enumerate([("WANTING",360,RED),("HAVING",160,"#AAAAAA")]):
    x=W/2-150+i*300
    bar={"kind":"shape","items":[{"type":"rect","size":[180,h],"position":[0,-h/2],"roundness":16},{"type":"fill","color":c}]}
    layer(f"dbar{i}",bar,43.5+i*0.4,51.1,{"opacity":fadeio(7.6-i*0.4,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(x,1560))
    PT(f"dbl{i}",lbl,43.5+i*0.4,51.1,1610,40,INK,x=x,pop=False)
PT("d2","The buzz peaks BEFORE you buy",45.5,51.1,1100,58,INK,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT 51-60 ----
PT("o0","$0.99",51.3,60,760,190,RED)
smile=(ell(30,30,INK,(-60,-30))+ell(30,30,INK,(60,-30))+G([{"type":"path","closed":False,"vertices":[{"point":[-90,20],"outTangent":[20,60]},{"point":[0,70],"inTangent":[-50,0],"outTangent":[50,0]},{"point":[90,20],"inTangent":[-20,60]}]},{"type":"stroke","color":INK,"width":14}]))
S_("smile",smile,52.5,60,(W/2,1000),{"scale":popin(7.5,0.2)})
PT("o1","You know the game.",53.5,60,1180,84,INK)
PT("o2","Follow Explain in 60",55.5,60,1320,60,BLUE,pop=False)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":INK,"alignment":"center","verticalAlign":"center","letterSpacing":6},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":INK,"opacity":0.15}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":RED}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#FFF7E6"},"layers":L}
json.dump(scene,open("ep07/scene.json","w")); print(len(L))
