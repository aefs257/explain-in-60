import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/5312f1fa-1caf-4bcb-a054-a3f384e7c5fc.m4a"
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
NAVY="#1A0626"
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

ORG="#FF9A3C"; PNK="#FF7FA8"; PNKD="#D94F7E"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF4D5E"; GRN="#4ADE80"; CYN="#4FE3FF"; PUR="#B57BFF"; GRY="#B9A3C9"; SKN="#F2C29B"; DK="#2E0F45"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#5A1C7A"},{"offset":1,"color":"#0E0216"}]}]}
layer("bg",bg,0,T)
random.seed(33)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,ORG,(0,0))),0,T,{"opacity":{"expression":f"return 0.12+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def torso(s=1.0): return rr(560*s,760*s,"#7A4A9E",200*s,(0,0),0.55)+G([{"type":"rect","size":[560*s,760*s],"roundness":200*s},{"type":"stroke","color":PUR,"width":8*s}])
def stomach(s=1.0,c=PNK): return grp(ell(300*s,190*s,c,(0,0))+ell(120*s,170*s,c,(-120*s,-60*s))+ell(80*s,110*s,c,(140*s,40*s)),rot=-15)
def intestine(s=1.0,c="#FF9EC0",wd=46):
    pts=[]; rows=4
    for r in range(rows):
        y=(r-1.5)*70*s
        xs=[-170,170] if r%2==0 else [170,-170]
        pts+=[(xs[0]*s,y),(xs[1]*s,y)]
    return G([{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"stroke","color":c,"width":wd*s}])
def waves(n=3,c=YEL,s=1.0):
    it=[]
    for k in range(n): it+=G([{"type":"ellipse","size":[(140+k*90)*s,(140+k*90)*s],"position":[0,0]},{"type":"stroke","color":c,"width":10*s},{"type":"trim","start":0.1,"end":0.4}])
    return it
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
GRL="return value*(1+0.06*math.sin(time*40)*math.max(0,math.sin(time*3)))"
BC=(W/2,1180)
# ---- HOOK ----
layer("pulse",{"kind":"color","color":"#FF7FA8"},0,5.0,{"opacity":{"expression":"local p=(time%0.6)/0.6; return 0.05+0.18*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("htor",shape(torso(1.0)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(BC)}],"expression":SHK}},pos=BC)
layer("hsto",shape(stomach(1.0)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":POP},{"time":0.3,"value":[1,1]}],"expression":GRL},"position":{"keyframes":[{"time":0,"value":[BC[0],BC[1]-170]}],"expression":SHK}},pos=(BC[0],BC[1]-170))
layer("hint",shape(intestine(1.0)),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.35,"value":[1,1]}],"expression":"return value*(1+0.05*math.sin(time*30))"},"position":{"keyframes":[{"time":0,"value":[BC[0],BC[1]+150]}],"expression":SHK}},pos=(BC[0],BC[1]+150))
layer("hglow",shape(ell(560,380,YEL,(0,0),0.22)),2.0,5.0,{"opacity":{"expression":"return 0.6+0.4*math.sin(time*9)"},"scale":{"keyframes":[{"time":0,"value":[0.5,0.5],"easing":"ease_out"},{"time":0.4,"value":[1,1]}]}},pos=(BC[0],BC[1]+150))
L.insert(len(L)-2,L.pop())
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for side in [-1,1]:
    layer(f"hw{side}",shape(waves(3)),0,5.0,{"opacity":{"expression":"return 0.4+0.6*math.max(0,math.sin(time*7))"},"scale":{"keyframes":[{"time":0,"value":[side,1]}],"expression":"local p=(time%0.5)/0.5; return Vec.v2(value.x*(0.8+0.4*p),value.y*(0.8+0.4*p))"}},pos=(BC[0]+side*330,BC[1]-60))
gr="local s='GRR'; local n=math.floor(time*8)%5; for i=1,n do s=s..'R' end; return s"
layer("hgrr",{"kind":"text","text":"GRRRR","font":{"family":"inter-variable","size":120,"weight":900},"color":ORG,"alignment":"left","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.5}}]},0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":-12}]}},pos=(150,720))
HT("ht1","THAT GROWL?",0,1.0,440,150,ORG)
HT("ht2","NOT JUST STOMACH",1.0,2.0,440,124,RED)
HT("ht3","OFTEN YOUR INTESTINE",2.0,3.4,440,116,YEL)
HT("ht4","HAPPENING RIGHT NOW →",3.4,5.0,440,116,WHT,0.3)
# ---- A 5-14 squeeze ----
T_("a0","SQUEEZE & PUSH",5.1,14.1,400,100,PNK)
TY=900
S_("atube",rr(980,240,DK,120,(0,0))+G([{"type":"rect","size":[980,240],"roundness":120},{"type":"stroke","color":PNK,"width":22}]),5.3,14.1,(W/2,TY),{"scale":popin(8.8,0.3)})
for i in range(8):
    c=[CYN,ORG,CYN,"#C68B59",CYN,ORG,CYN,"#C68B59"][i]; sz=56 if c==CYN else 70
    layer(f"ab{i}",shape(ell(sz,sz,c,(0,0),0.9 if c!=CYN else 0.6)+(ring(sz,sz,WHT,4,(0,0),0.7) if c==CYN else [])),5.6,14.1,{"opacity":fadeio(8.5,0.3),"position":{"keyframes":[{"time":0,"value":[0,TY]}],"expression":f"local x=((time*170+{i*125})%1000)+40; return Vec.v2(x,{TY}+30*math.sin(time*6+{i}))"}},pos=(0,TY))
layer("asq",shape(rr(90,320,PNKD,40,(0,0))),5.8,14.1,{"opacity":fadeio(8.3,0.3),"position":{"keyframes":[{"time":0,"value":[0,TY]}],"expression":f"local x=((time*170+60)%1000)+40; return Vec.v2(x-80,{TY})"},"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"return Vec.v2(1,1+0.15*math.sin(time*10))"}},pos=(0,TY))
T_("a1","food • liquid • GAS",6.6,14.1,1160,64,WHT,900,pop=False)
T_("a2","sloshing gas = the rumble",8.4,14.1,1290,54,CYN,anim=[{"preset":"word_lift"}],pop=False)
T_("a3","BORBORYGMI",10.6,14.1,1500,110,ORG,anim=[{"preset":"shake","params":{"intensity":0.25}}])
T_("a4","(bor-buh-RIG-mee)",11.2,14.1,1620,44,GRY,800,pop=False)
# ---- B 14.2-24 small intestine ----
T_("b0","NOT JUST THE STOMACH",14.3,24.1,400,80,YEL)
S_("btor",torso(1.0),14.5,19.4,(W/2,1000),{"scale":popin(4.9,0.4)})
S_("bsto",stomach(0.75,"#8E5AA8"),14.7,19.4,(W/2,830),{"scale":popin(4.7,0.3)})
layer("bint",shape(intestine(1.0)),15.4,19.4,{"opacity":fadeio(4.0,0.2),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]}],"expression":"return value*(1+0.04*math.sin(time*25)*math.max(0,math.sin(time*3)))"}},pos=(W/2,1130))
for side in [-1,1]:
    layer(f"bw{side}",shape(waves(3,YEL,0.8)),16.0,19.4,{"opacity":{"expression":"return 0.4+0.6*math.max(0,math.sin(time*6))"},"scale":{"keyframes":[{"time":0,"value":[side,1]}]}},pos=(W/2+side*360,1130))
T_("bl","SMALL INTESTINE",16.0,19.4,1500,70,PNK)
T_("bl2","stomach",15.2,19.4,830,40,WHT,800,pop=False)
T_("b1","like a long pipe…",19.6,24.1,620,70,WHT,900)
PY=1000
S_("bpipe",rr(940,260,"#3A2350",30,(0,0))+rr(940,120,"#3A8BFF",20,(0,65),0.8)+G([{"type":"rect","size":[940,260],"roundness":30},{"type":"stroke","color":GRY,"width":16}]),19.8,24.1,(W/2,PY),{"scale":popin(4.3,0.3)})
for i in range(7):
    layer(f"bpb{i}",shape(ring(50,50,WHT,5,(0,0))),20.2+i*0.1,24.1,{"opacity":fadeio(3.9-i*0.1,0.2),"position":{"keyframes":[{"time":0,"value":[0,PY]}],"expression":f"local x=((time*220+{i*140})%800)+140; return Vec.v2(x,{PY-50}+20*math.sin(time*8+{i}))"}},pos=(0,PY))
T_("b2","air on top • water below",20.4,24.1,PY+200,46,GRY,800,pop=False)
T_("b4","= gurgle gurgle",21.4,24.1,1300,64,CYN,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 cleanup ----
T_("c0","EMPTY? CLEANUP CREW",24.3,34.1,400,80,GRN)
broom=rr(26,360,"#C68B59",12,(0,-150))+path([(-110,30),(110,30),(80,130),(-80,130)],YEL)
for k in range(6): broom+=line([(-80+k*32,40),(-90+k*36,125)],"#C9A600",6)
layer("cbroom",shape(broom),24.8,29.4,{"opacity":fadeio(4.6,0.2),"position":{"keyframes":[{"time":0,"value":[200,900]}],"expression":"return Vec.v2(200+((time*300)%700),900)"},"rotation":{"expression":"return -20+10*math.sin(time*12)"}},pos=(200,900))
for i in range(6):
    layer(f"ccr{i}",shape(ell(30,24,"#C68B59",(0,0))),24.8,29.4,{"opacity":fadeio(4.6,0.2),"position":{"keyframes":[{"time":0,"value":[0,1040]}],"expression":f"return Vec.v2(300+((time*300+{i*40})%700)+60,1040+8*math.sin(time*9+{i}))"}},pos=(0,1040))
T_("c1","strong sweeping waves",25.4,29.4,1220,56,WHT,900,pop=False)
hr="local t=math.min(1,time/0.8); t=1-(1-t)^3; local a=math.floor(1*t+0.5); return tostring(a)..'–2 HRS'"
layer("chr",{"kind":"text","text":{"expression":hr},"font":{"family":"inter-variable","size":170,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},29.6,34.1,{"opacity":fadeio(4.5,0.1),"scale":popin(4.5,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,720))
T_("c2","EVERY",29.5,34.1,580,56,GRY,900,pop=False)
for i in range(7):
    h=80+i*55
    layer(f"cv{i}",shape([{"type":"rect","size":[70,h],"position":[0,-h/2],"roundness":12},{"type":"fill","color":[GRN,GRN,YEL,YEL,ORG,RED,RED][i]}]),30.6+i*0.12,34.1,{"opacity":fadeio(3.5-i*0.12,0.1),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":f"return Vec.v2(1,0.75+0.25*math.abs(math.sin(time*6+{i})))"}},pos=(W/2-300+i*100,1400))
T_("c3","nothing to muffle = LOUD",31.4,34.1,1560,60,RED,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 but wait ----
T_("d0","But wait…",34.3,44.6,400,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
plate=ell(380,380,WHT,(0,0))+ring(280,280,"#DDD0E8",8,(0,0))+ell(160,110,ORG,(-30,-10))+ell(110,90,GRN,(60,40))
S_("dpl",plate,35.0,39.8,(W/2,880),{"scale":popin(4.8,0.3)})
T_("d1","AFTER A MEAL: still rumbling",35.8,39.8,1180,56,WHT,900,pop=False)
S_("dsto",stomach(0.6,PNK)+ell(150,90,ORG,(0,10),0.9),36.8,39.8,(W/2,1420),{"scale":popin(3.0,0.3)})
T_("d2","food MUFFLES it",37.4,39.8,1620,60,CYN,pop=False)
T_("d3","ALL DAY",40.0,44.6,720,150,YEL)
for i in range(7):
    h=50+i*14
    layer(f"dv{i}",shape([{"type":"rect","size":[70,h],"position":[0,-h/2],"roundness":12},{"type":"fill","color":GRN}]),40.4+i*0.08,44.6,{"opacity":fadeio(4.2-i*0.08,0.1),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":f"return Vec.v2(1,0.75+0.25*math.abs(math.sin(time*6+{i})))"}},pos=(W/2-300+i*100,1100))
T_("d4","you only NOTICE when empty",41.6,44.6,1300,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 silence ----
T_("e0","DOCTORS WORRY MORE…",44.8,53.6,400,84,ORG)
steth=G([{"type":"path","closed":False,"vertices":[{"point":[-120,-200]},{"point":[-120,-20]},{"point":[0,90]},{"point":[120,-20]},{"point":[120,-200]}]},{"type":"stroke","color":GRY,"width":20}])+line([(0,90),(0,220)],GRY,20)+ell(130,130,"#D8D8E0",(0,260))+ell(80,80,"#9A9AB0",(0,260))
S_("est",steth,45.2,53.6,(W/2-220,960),{"scale":popin(8.4,0.3)})
T_("e1","…when a belly goes SILENT",45.8,53.6,580,60,WHT,900,pop=False)
S_("eflat",line([(-180,0),(180,0)],RED,10),46.6,49.6,(W/2+230,1000),{"scale":popin(3.0,0.3)})
T_("e3","silent",46.8,49.6,1080,48,RED,900,x=W/2+230,pop=False)
layer("ewave",shape(G([{"type":"path","closed":False,"vertices":[{"point":[-180+i*30,(-60 if i%2 else 60)*(1 if 2<i<10 else 0.3)]} for i in range(13)]},{"type":"stroke","color":GRN,"width":10}])),49.8,53.6,{"opacity":fadeio(3.8,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"return Vec.v2(1,0.6+0.4*math.abs(math.sin(time*5)))"}},pos=(W/2+230,1000))
T_("e4","gurgling",50.0,53.6,1100,48,GRN,900,x=W/2+230,pop=False)
S_("echk",line([(-60,0),(-15,45),(70,-60)],GRN,22),50.4,53.6,(W/2+230,1240),{"scale":popin(3.2,0.3)})
T_("e5","= your gut doing its JOB",50.8,53.6,1500,60,GRN,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","That growl?",53.8,60,560,104,ORG)
T_("o2","It's happening RIGHT NOW.",54.6,60,740,76,WHT)
T_("o3","You just can't hear it.",55.6,60,900,64,YEL,anim=[{"preset":"word_lift"}],pop=False)
T_("o4","Follow Explain in 60",56.4,60,1040,48,CYN,800,pop=False)
S_("otor",torso(0.6),56.6,60,(W/2,1460),{"scale":popin(3.4,0.3)})
layer("osto",shape(stomach(0.55)),56.8,60,{"opacity":fadeio(3.2,0.2),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]}],"expression":GRL}},pos=(W/2,1380))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0E0216"},"layers":L}
json.dump(scene,open("ep33/scene.json","w")); print(len(L))
