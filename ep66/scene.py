import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/436e6647-dc03-46d1-ac3b-2c81d65de4d0.m4a"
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
NAVY="#07170F"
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

YEL="#FFE066"; WHT="#FFFFFF"; CYN="#9BEBFF"; GRY="#C9DCCF"; GRN="#7BEFA0"; RED="#FF6B6B"; ORG="#FFB25B"; PUR="#C9A0FF"; PNK="#FF9FD0"; SKIN="#F2B48C"; DRK="#07170F"; PAPER="#FFF8E7"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1E5A40"},{"offset":0.55,"color":"#123B2A"},{"offset":1,"color":"#06150D"}]}]}
layer("bg",bg,0,T)
random.seed(66)
for i in range(16):
    x=random.randint(60,1020); y=random.randint(300,1850)
    layer(f"dust{i}",shape(ell(10,10,WHT)),0,T,{"opacity":{"expression":f"return 0.12+0.1*math.sin(time*1.5+{i})"}},pos=(x,y))
def checklist(s=1.0,done=(1,0,0,0)):
    r=rr(460*s,600*s,PAPER,30*s,(0,0))
    for k,d in enumerate(done):
        y=-200*s+k*130*s
        r+=ring(70*s,70*s,DRK,8*s,(-150*s,y)) if False else rr(70*s,70*s,WHT,12*s,(-150*s,y))+G([{"type":"rect","size":[70*s,70*s],"roundness":12*s,"position":[-150*s,y]},{"type":"stroke","color":DRK,"width":8*s}])
        r+=rr(200*s,18*s,GRY if d else "#8AA394",9*s,(30*s,y))
        if d: r+=line([(-175*s,y),(-155*s,y+22*s),(-115*s,y-25*s)],"#2DBE6C",14*s)
    return r
def ghost(s=1.0,c=WHT): return rr(300*s,360*s,c,150*s,(0,0),0.92)+path([(-150*s,150*s),(-100*s,230*s),(-50*s,160*s),(0,230*s),(50*s,160*s),(100*s,230*s),(150*s,150*s)],c,0.92)+ell(50*s,70*s,DRK,(-60*s,-40*s))+ell(50*s,70*s,DRK,(60*s,-40*s))+ell(60*s,40*s,DRK,(0,50*s))
def waiter(s=1.0): return ell(150*s,150*s,SKIN,(0,-260*s))+rr(190*s,330*s,WHT,60*s,(0,-20*s))+path([(-30*s,-180*s),(30*s,-180*s),(0,-140*s)],DRK)+rr(60*s,280*s,DRK,30*s,(-45*s,260*s))+rr(60*s,280*s,DRK,30*s,(45*s,260*s))+rr(110*s,140*s,PAPER,12*s,(150*s,-40*s))
def brain(s=1.0): return ell(420*s,320*s,PNK,(0,0))+ell(240*s,200*s,"#FFC2E2",(-90*s,-40*s),0.6)+line([(-150*s,-20*s),(-60*s,40*s),(20*s,-30*s),(110*s,40*s),(170*s,-10*s)],"#D46AA8",10*s)
def plancard(s=1.0): return rr(620*s,440*s,"#2A5C45",30*s,(0,0))+G([{"type":"rect","size":[620*s,440*s],"roundness":30*s},{"type":"stroke","color":WHT,"width":8*s}])+rr(620*s,60*s,GRN,20*s,(0,-190*s))
def pen(s=1.0): return rr(30*s,260*s,ORG,10*s,(0,0))+path([(-15*s,130*s),(15*s,130*s),(0,175*s)],DRK)
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
FLOAT="return value+Vec.v2(30*math.sin(time*2),20*math.sin(time*3))"
# ---- HOOK ----
layer("flash",{"kind":"color","color":GRN},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.33,"value":0}]}})
layer("hlist",shape(checklist(1.1,(1,0,0,0))),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2-120,1150]}],"expression":SHK}},pos=(W/2-120,1150))
layer("hghost",shape(ghost(1.0)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2+260,1000],"easing":"ease_in"},{"time":1.9,"value":[W/2+260,1000],"easing":POP},{"time":2.15,"value":[W/2+120,900]}],"expression":FLOAT},"scale":{"keyframes":[{"time":0,"value":[0.8,0.8]},{"time":1.9,"value":[0.8,0.8],"easing":POP},{"time":2.2,"value":[1.3,1.3]}]}},pos=(W/2+260,1000))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","YOUR TO-DO LIST…",0,1.0,420,140,YEL)
HT("ht2","IS HAUNTING YOU",1.0,2.0,420,140,WHT)
HT("ht3","BOO!",2.0,3.4,420,230,GRN,0.7)
HT("ht4","WRONG REASON?",3.4,5.0,420,150,RED,0.3)
# ---- A 5-14 waiter ----
layer("a20",txt("1920s",200,YEL,900,wrap=1000),5.1,14.1,{"opacity":fadeio(9.0,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,420))
T_("a0","the story goes…",5.8,14.1,590,62,GRY,800,pop=False,wrap=1000)
S_("await",waiter(1.1),6.0,14.1,(W/2-180,1100),{"scale":popin(8.1,0.3)})
T_("a1","UNPAID: remembered ✓",7.5,14.1,850,64,GRN,900,x=W/2+180,pop=False,wrap=520)
T_("a2","PAID: forgotten",10.6,14.1,1180,64,RED,900,x=W/2+180,pop=False,wrap=520)
T_("a3","a waiter remembers every open order",11.6,14.1,1640,58,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- B 14.2-24 Zeigarnik ----
T_("b0","BLUMA ZEIGARNIK",14.3,24.1,400,88,PUR,wrap=1000)
T_("b1","psychologist · tested it",15.0,24.1,520,56,GRY,800,pop=False,wrap=1000)
S_("blist",checklist(1.0,(1,1,0,0)),15.5,24.1,(W/2,960),{"scale":popin(8.6,0.3)})
layer("bstick",txt("UNFINISHED = STICKS?",88,YEL,900,wrap=1000),18.0,24.1,{"opacity":fadeio(6.1,0.1),"scale":popin(6.1,0.4)},pos=(W/2,1380))
T_("b2","the ZEIGARNIK EFFECT",20.3,24.1,1560,76,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- C 24.2-34 nag ----
T_("c0","UNFINISHED GOALS NAG",24.3,34.1,400,100,ORG,wrap=1000)
S_("cbrain",brain(1.3),24.6,34.1,(W/2,900),{"scale":popin(9.5,0.3)})
for k in range(3):
    layer(f"cg{k}",shape(ghost(0.32)),25.5+k*0.5,34.1,{"opacity":fadeio(8.6-k*0.5,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-260+k*260,720+(k%2)*80]}],"expression":"return value+Vec.v2(40*math.sin(time*2.5+%d),25*math.sin(time*3))"%k}},pos=(W/2-260+k*260,720))
layer("c11",txt("2011 STUDY",120,YEL,900,wrap=1000),27.0,34.1,{"opacity":fadeio(7.1,0.1),"scale":popin(7.1,0.4)},pos=(W/2,1240))
T_("c1","intrusive thoughts + worse focus",28.6,34.1,1420,66,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("c2","Masicampo & Baumeister, JPSP (2011)",30.5,34.1,1580,40,GRY,800,pop=False,wrap=1000)
# ---- D 34.2-45.6 twist ----
T_("d0","BUT WAIT…",34.3,45.7,400,130,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("d59",txt("59",280,YEL,900,wrap=1000),35.0,45.7,{"opacity":fadeio(10.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,720))
T_("d1","STUDIES REVIEWED (2025)",35.6,45.7,900,72,WHT,900,pop=False,wrap=1000)
layer("dx",txt("NO RELIABLE MEMORY BOOST",80,RED,900,wrap=1000),37.6,45.7,{"opacity":fadeio(8.1,0.1),"scale":popin(8.1,0.4)},pos=(W/2,1100))
layer("durge",txt("✓ THE URGE TO FINISH",92,GRN,900,wrap=1000),41.0,45.7,{"opacity":fadeio(4.7,0.1),"scale":popin(4.7,0.4)},pos=(W/2,1350))
T_("d3","Ghibellini & Meier, Humanities & Social Sciences Communications (2025)",42.6,45.7,1560,38,GRY,800,pop=False,wrap=980)
# ---- E 45.8-54.2 fix ----
T_("e0","THE FIX: MAKE A PLAN",45.9,54.3,400,100,GRN,wrap=1000)
S_("ecard",plancard(1.2),46.3,54.3,(W/2,900),{"scale":popin(8.0,0.3)})
for k,(t,c) in enumerate([("WHAT",WHT),("WHEN",YEL),("WHERE",CYN)]):
    T_(f"ew{k}",f"{t}: ______",47.2+k*1.0,54.3,800+k*110,72,c,900,pop=False,wrap=600)
layer("epen",shape(pen(1.1)),47.2,54.3,{"opacity":fadeio(7.1),"position":{"keyframes":[{"time":0,"value":[W/2+260,820]},{"time":3.0,"value":[W/2+260,1040]}],"expression":"return value+Vec.v2(25*math.sin(time*9),0)"},"rotation":{"keyframes":[{"time":0,"value":30}]}},pos=(W/2+260,820))
T_("e1","just MAKING the plan quieted the thoughts",50.6,54.3,1360,66,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Make the plan…",54.5,60,420,80,WHT,wrap=1040)
T_("o2","STOP THE HAUNTING.",55.5,60,620,116,GRN,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,860,48,YEL,800,pop=False)
S_("olist",checklist(0.9,(1,1,1,1)),54.8,60,(W/2-120,1400),{"scale":popin(5.2,0.3)})
layer("oghost",shape(ghost(0.6)),55.0,60,{"opacity":{"keyframes":[{"time":0,"value":0.9},{"time":3.5,"value":0.9,"easing":"ease_in"},{"time":4.6,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2+260,1300]},{"time":4.6,"value":[W/2+420,1000]}],"expression":FLOAT}},pos=(W/2+260,1300))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#123B2A"},"layers":L}
json.dump(scene,open("ep66/scene.json","w")); print(len(L))
