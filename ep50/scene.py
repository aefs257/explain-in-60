import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/d41ea633-1281-4702-ac84-0e67dbfa0ba4.m4a"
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
NAVY="#160810"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE0FF"; GRY="#C9B8B0"; GRN="#5BE38A"; RED="#FF5A6E"; PNK="#FF8FB0"; ORG="#FFA24D"; DRK="#1A0C08"; SKN="#F2C29B"; SK2="#C98B5E"; SK3="#8A5A3C"; PPL="#7A4A9A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1E0E14"},{"offset":0.6,"color":"#4A1E3A"},{"offset":1,"color":"#8A3A2A"}]}]}
layer("bg",bg,0,T)
random.seed(50)
for i in range(10):
    x=random.randint(60,1020); y=random.randint(300,700); ph=random.uniform(0,6); c=random.choice([YEL,PNK,CYN,ORG])
    layer(f"lt{i}",shape(ell(30,30,c,(0,0))),0,T,{"opacity":{"expression":f"return 0.15+0.3*math.max(0,math.sin(time*1.5+{ph:.2f}))"}},pos=(x,y))
def person(s=1.0,skin=SKN,shirt=PPL):
    return rr(200*s,260*s,shirt,90*s,(0,180*s))+ell(170*s,170*s,skin,(0,0))+ell(20*s,20*s,DRK,(-30*s,-5*s))+ell(20*s,20*s,DRK,(30*s,-5*s))
def bubble(w=300,h=140,c=WHT,flip=1):
    return rr(w,h,c,h/2,(0,0))+path([(flip*(-w*0.2),h/2-10),(flip*(-w*0.35),h/2+50),(flip*(-w*0.05),h/2-10)],c)
def ear(s=1.0,c=SKN):
    return ell(160*s,240*s,c,(0,0))+ring(90*s,150*s,SK2,14*s,(10*s,-10*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
def crowd(id,s,e,y=1250,n=5,sc=0.8,talk=True,seed=2):
    d=snap(e)-snap(s); rnd=random.Random(seed)
    skins=[SKN,SK2,SK3]; shirts=[PPL,"#3A7AB0","#2E8A6A","#B0503A","#5A5AB0"]
    for k in range(n):
        x=W/2-400+k*(800/(n-1)); yy=y+(k%2)*60
        S_(f"{id}p{k}",person(sc,skins[k%3],shirts[k%5]),s,e,(x,yy),{"position":{"keyframes":[{"time":0,"value":[x,yy]}],"expression":f"return value+Vec.v2(0,6*math.sin(time*4+{k}))"}},fi=0.01 if s==0 else 0.3)
        if talk:
            layer(f"{id}b{k}",shape(bubble(170,90,"#E8D8F0",1 if k%2 else -1)),s,e,{"opacity":{"expression":f"local p=((time*0.8)+{k*0.37})%1; return (p<0.6) and 0.85 or 0"},"scale":{"expression":f"local p=((time*0.8)+{k*0.37})%1; local s=math.min(1,p*6); return Vec.v2(s,s)"}},pos=(x+(50 if k%2 else -50),yy-160*sc-40))
            layer(f"{id}t{k}",txt("blah",40,"#5A4A6A",900,wrap=160),s,e,{"opacity":{"expression":f"local p=((time*0.8)+{k*0.37})%1; return (p<0.6) and 1 or 0"}},pos=(x+(50 if k%2 else -50),yy-160*sc-45))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.3,"value":0}]}})
crowd("hc",0,5.0,1350,5,0.75,True,1)
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hname",shape(bubble(640,220,YEL,1)),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,920]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-6}]}},pos=(W/2,920))
layer("hnamet",txt("YOUR NAME!",110,DRK,900,wrap=640),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,915]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-6}]}},pos=(W/2,915))
for k in range(3):
    layer(f"hring{k}",shape(ring(300,300,YEL,10)),2.0+k*0.25,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; return 1-p"},"scale":{"expression":"local p=(time%0.9)/0.9; local s=0.5+p*2.5; return Vec.v2(s,s)"}},pos=(W/2,920))
HT("ht1","LOUD ROOM…",0,1.0,440,170,ORG)
HT("ht2","BLAH BLAH BLAH",1.0,2.0,440,140,GRY)
HT("ht3","…YOUR NAME?!",2.0,3.4,440,150,YEL)
HT("ht4","YOUR BRAIN SPIED",3.4,5.0,440,130,CYN,0.3)
# ---- A 5-14 cocktail party ----
T_("a0","COCKTAIL PARTY EFFECT",5.1,14.1,400,92,ORG,wrap=1000)
layer("a53",txt("1953",150,YEL,900,wrap=500),6.4,14.1,{"opacity":fadeio(7.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-300,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,600))
S_("ame",person(1.0,SKN,"#E0663A"),7.6,14.1,(W/2,1080),{"scale":popin(6.5,0.3)})
for k,(x,y,on) in enumerate([(W/2-330,900,True),(W/2+330,900,False),(W/2-330,1300,False),(W/2+330,1300,False)]):
    S_(f"av{k}",bubble(240,110,WHT if on else "#6A4A6A",1 if x>W/2 else -1),8.4+k*0.2,14.1,(x,y),{"scale":popin(5.7-k*0.2,0.3)})
    T_(f"avt{k}","HI!" if on else "…",8.5+k*0.2,14.1,y-5,60,DRK if on else GRY,900,x=x,pop=False,wrap=220)
S_("abeam",line([(-330,-180),(0,0)],YEL,10),9.6,14.1,(W/2,1080),{"scale":popin(4.5,0.3)})
T_("a1","1 voice IN, the rest = noise",10.4,14.1,1600,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 background scan ----
T_("b0","BUT IT KEEPS SCANNING",14.3,24.1,400,92,CYN,wrap=1000)
crowd("bc",14.6,24.1,1350,5,0.7,True,4)
S_("bradar",ring(700,700,CYN,6,(0,0),0.5)+ring(420,420,CYN,4,(0,0),0.4),15.0,24.1,(W/2,1000))
layer("bsweep",shape(line([(0,0),(0,-350)],CYN,12)),15.2,24.1,{"opacity":fadeio(8.9,0.2),"rotation":{"expression":"return time*120"}},pos=(W/2,1000))
layer("bnm",shape(bubble(420,150,YEL,1)),19.8,24.1,{"opacity":fadeio(4.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[1,1]}]}},pos=(W/2+150,760))
T_("bnmt","YOUR NAME!",19.9,24.1,755,70,DRK,900,x=W/2+150,wrap=420)
T_("b1","in the background",16.0,24.1,560,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","important stuff gets through",20.4,24.1,1780,56,YEL,900,pop=False)
# ---- C 24.2-34 1 in 3 ----
T_("c0","CLASSIC TESTS",24.3,34.1,400,110,ORG)
S_("chead",person(0.9,SKN,"#E0663A"),24.6,34.1,(W/2,1000),{"scale":popin(9.5,0.3)})
S_("cphL",rr(60,140,DRK,30,(0,0)),24.8,34.1,(W/2-95,1000))
S_("cphR",rr(60,140,DRK,30,(0,0)),24.8,34.1,(W/2+95,1000))
T_("cL","REPEAT",25.6,34.1,780,60,GRN,900,x=W/2-300,pop=False,wrap=300)
T_("cR","IGNORE",26.2,34.1,780,60,RED,900,x=W/2+300,pop=False,wrap=300)
for k in range(3):
    layer(f"cwl{k}",shape(ring(80+k*50,80+k*50,GRN,8)),25.8,34.1,{"opacity":{"expression":f"local p=((time+{k*0.3})%0.9)/0.9; return 1-p"}},pos=(W/2-260,1000))
    layer(f"cwr{k}",shape(ring(80+k*50,80+k*50,RED,8)),26.4,34.1,{"opacity":{"expression":f"local p=((time+{k*0.3})%0.9)/0.9; return (1-p)*0.6"}},pos=(W/2+260,1000))
layer("c13",txt("1 IN 3",190,YEL,900,wrap=900),29.6,34.1,{"opacity":fadeio(4.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,1450))
T_("c1","noticed their name in the IGNORED voice",30.2,34.1,1640,50,WHT,900,pop=False,wrap=980)
# ---- D 34.2-44.5 working memory ----
T_("d0","But wait… FOCUS MATTERS",34.3,44.6,400,88,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
T_("dyr","2001 STUDY",35.0,44.6,540,64,CYN,900,pop=False)
for k,(x,lbl,pct,h,c) in enumerate([(W/2-230,"stronger\nworking memory","20%",200,GRN),(W/2+230,"weaker\nworking memory","65%",650,ORG)]):
    T_(f"dl{k}",lbl,36.0+k*0.6,44.6,1700,48,WHT,900,x=x,pop=False,wrap=400)
    layer(f"db{k}",shape(rr(260,h,c,24,(0,-h/2))),37.5+k*1.8,44.6,{"opacity":fadeio(7.1-k*1.8,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.02],"easing":"ease_out"},{"time":1.0,"value":[1,1]}]}},pos=(x,1600))
    layer(f"dp{k}",txt(pct,110,YEL,900,wrap=360),38.4+k*1.8,44.6,{"opacity":fadeio(6.2-k*1.8,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-300,"easing":"ease_out"},{"time":0.6,"value":0}]}},pos=(x,1600-h-80))
T_("d1","noticed their name",36.6,44.6,660,56,GRY,800,pop=False)
# ---- E 44.7-53.5 two ears ----
T_("e0","YOUR 2 EARS HELP",44.8,53.6,400,110,GRN,wrap=1000)
S_("eL",ear(1.0),45.2,53.6,(W/2-330,1050),{"scale":popin(8.4,0.3)})
S_("eR",ear(1.0),45.4,53.6,(W/2+330,1050),{"scale":{"keyframes":[{"time":0,"value":[-0.3,0.3],"easing":POP},{"time":0.5,"value":[-1,1]}]}})
S_("eV",person(0.7,SK2,"#3A7AB0"),46.0,53.6,(W/2,780),{"scale":popin(7.6,0.3)})
for k in range(3):
    layer(f"ewl{k}",shape(line([(0,0),(-260,260)],YEL,8)),46.8,53.6,{"opacity":{"expression":f"local p=((time+{k*0.3})%0.9)/0.9; return 1-p"},"scale":{"expression":f"local p=((time+{k*0.3})%0.9)/0.9; return Vec.v2(p,p)"}},pos=(W/2,880))
    layer(f"ewr{k}",shape(line([(0,0),(260,260)],YEL,8)),46.8,53.6,{"opacity":{"expression":f"local p=((time+{k*0.3})%0.9)/0.9; return 1-p"},"scale":{"expression":f"local p=((time+{k*0.3})%0.9)/0.9; return Vec.v2(p,p)"}},pos=(W/2,880))
T_("e1","WHERE it comes from",48.0,53.6,1400,66,YEL,900,pop=False)
T_("e2","+ its PITCH",49.2,53.6,1510,66,CYN,900,pop=False)
T_("e3","→ lock onto ONE voice",50.4,53.6,1640,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Heard your name across the room?",53.8,60,470,66,WHT,wrap=1040)
T_("o2","Your brain was SPYING.",55.0,60,640,90,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,CYN,800,pop=False)
crowd("oc",54.0,60,1350,5,0.7,True,8)
layer("onm",shape(bubble(380,140,YEL,1)),55.6,60,{"opacity":fadeio(4.4,0.1),"scale":popin(4.4,0.3)},pos=(W/2+180,1020))
T_("onmt","YOUR NAME!",55.7,60,1015,62,DRK,900,x=W/2+180,wrap=380)
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,"#5A4A6A"):
        c["stroke"]={"width":3,"color":c["color"],"order":"fill-over-stroke"}
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#1E0E14"},"layers":L}
json.dump(scene,open("ep50/scene.json","w")); print(len(L))
