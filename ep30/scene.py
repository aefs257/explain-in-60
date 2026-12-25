import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9b53afe5-4e0f-4b8d-9368-e3542f32ad1a.m4a"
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
NAVY="#060D2A"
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

PNK="#FF8FB1"; PNKD="#D9668C"; ORG="#FF9A3C"; CYN="#4FE3FF"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF3B4E"; GRN="#4ADE80"; GRY="#7F8BB0"; DK="#121F4A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#16287A"},{"offset":1,"color":"#030714"}]}]}
layer("bg",bg,0,T)
random.seed(30)
for i in range(22):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,CYN,(0,0))),0,T,{"opacity":{"expression":f"return 0.15+0.35*math.max(0,math.sin(time*2.3+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def brain(c=PNK,cd=PNKD,op=1):
    it=ell(600,440,c,(0,0),op)+ell(360,300,c,(-170,-80),op)+ell(360,300,c,(170,-80),op)+ell(320,260,c,(-160,110),op)+ell(320,260,c,(160,110),op)+ell(220,150,c,(120,230),op)
    if op>0.5:
        it+=line([(0,-210),(20,-80),(-20,40),(10,200)],cd,12)+line([(-260,-40),(-140,-10),(-200,80)],cd,10)+line([(260,-40),(140,-10),(200,80)],cd,10)+line([(-120,-200),(-60,-130)],cd,10)+line([(120,-200),(60,-130)],cd,10)
    return it
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*36; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
BP=(W/2,1130)
# ---- HOOK v2 ----
layer("pulse",{"kind":"color","color":"#3A5BFF"},0,5.0,{"opacity":{"expression":"local p=(time%0.55)/0.55; return 0.08+0.25*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("flash2",{"kind":"color","color":ORG},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hbr_dim",shape(brain("#3A4270","#2A3058")),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(BP)}],"expression":SHK}},pos=BP)
layer("hbr_spot",shape(ell(150,130,ORG,(0,0),0.95)+ell(220,190,ORG,(0,0),0.3)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"local p=(time%0.5)/0.5; return value*(1+0.12*math.exp(-p*6))"},"position":{"keyframes":[{"time":0,"value":[BP[0]+150,BP[1]-90]}],"expression":SHK}},pos=(BP[0]+150,BP[1]-90))
layer("hbr_on",shape(brain()),2.0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(BP)}],"expression":SHK}},pos=BP)
layer("hglow",shape(ell(820,640,ORG,(0,0),0.25)),2.0,5.0,{"opacity":{"expression":"return 0.6+0.4*math.sin(time*8)"},"scale":{"keyframes":[{"time":0,"value":[0.6,0.6],"easing":"ease_out"},{"time":0.4,"value":[1.05,1.05]}]}},pos=BP)
L.insert(len(L)-2,L.pop())
for i in range(12):
    a=math.radians(i*30); r=330
    layer(f"hzap{i}",shape(line([(0,0),(30,-20),(10,-40),(45,-70)],YEL,8)),2.0+i*0.05,5.0,{"opacity":{"expression":f"return math.max(0,math.sin(time*14+{i}))"},"rotation":{"keyframes":[{"time":0,"value":i*30}]}},pos=(BP[0]+math.cos(a)*r,BP[1]+math.sin(a)*r*0.75))
pct="local t=math.min(1,time/0.7); t=1-(1-t)^3; return tostring(math.floor(10*t+0.5))..'%'"
layer("hpct",{"kind":"text","text":{"expression":pct},"font":{"family":"inter-variable","size":180,"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},0,2.0,
    {"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.6,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}]}},pos=(BP[0]+150,BP[1]-90))
for i in range(10):
    a=math.radians(i*36); dx=math.cos(a)*420; dy=math.sin(a)*360
    layer(f"hsh{i}",shape(path([(0,-30),(26,14),(-20,22)],ORG,0.95)),2.0,3.3,{"opacity":fadeio(1.3,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[BP[0]+150,BP[1]-90],"easing":"ease_out"},{"time":1.2,"value":[BP[0]+150+dx,BP[1]-90+dy]}]},"rotation":{"expression":f"return time*{300+i*50}"}},pos=BP)
HT("ht1","ONLY 10%?",0,1.0,440,160,ORG)
HT("ht2","WRONG.",1.0,2.0,440,190,RED)
HT("ht3","YOU USE IT ALL",2.0,3.4,440,130,YEL)
HT("ht4","HERE'S PROOF →",3.4,5.0,440,130,WHT,0.3)
# ---- A 5-14 scans ----
T_("a0","PROOF #1: BRAIN SCANS",5.1,14.1,420,80,CYN)
for i,(lbl,x) in enumerate([("PET",W/2-250),("fMRI",W/2+250)]):
    S_(f"ascan{i}",ell(420,520,DK,(0,0),0.95)+ring(420,520,CYN,10,(0,0)),5.4+i*0.3,14.1,(x,1000),{"scale":popin(8.7-i*0.3,0.3)})
    S_(f"abr{i}",brain(),5.6+i*0.3,14.1,(x,1000),{"scale":{"keyframes":[{"time":0,"value":[0.25,0.25],"easing":POP},{"time":0.4,"value":[0.55,0.55]}]}})
    random.seed(i+3)
    for k in range(7):
        dx=random.randint(-120,120); dy=random.randint(-100,100); ph=random.uniform(0,6)
        layer(f"ahot{i}{k}",shape(ell(60,50,ORG,(0,0),0.85)),6.8+k*0.2,14.1,{"opacity":{"expression":f"return 0.3+0.6*math.max(0,math.sin(time*2.5+{ph:.2f}))"}},pos=(x+dx,1000+dy))
    T_(f"asl{i}",lbl,5.6+i*0.3,14.1,1320,56,CYN,900,x=x,pop=False)
T_("a1","Activity ALL OVER — even at rest",9.6,14.1,1560,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 energy ----
T_("b0","PROOF #2: ENERGY",14.3,24.1,420,96,ORG)
body_=ell(150,150,"#C9D2F0",(0,-280))+rr(260,420,"#C9D2F0",100,(0,0))+rr(70,300,"#C9D2F0",35,(-170,0))+rr(70,300,"#C9D2F0",35,(170,0))+rr(80,320,"#C9D2F0",40,(-60,360))+rr(80,320,"#C9D2F0",40,(60,360))
S_("bbody",body_,14.4,24.1,(W/2-260,1050),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.5,"value":[0.7,0.7]}]}})
S_("bbrn",ell(130,110,PNK,(0,0)),15.0,24.1,(W/2-260,850),{"scale":popin(9.1,0.3)})
T_("bw","a few % of\nbody weight",15.6,24.1,1460,40,GRY,900,x=W/2-260,pop=False,wrap=380)
ec="local t=math.min(1,math.max(0,time-0.4)/1.6); t=1-(1-t)^3; return tostring(math.floor(20*t+0.5))..'%'"
layer("bcnt",{"kind":"text","text":{"expression":ec},"font":{"family":"inter-variable","size":200,"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},16.6,24.1,{"opacity":fadeio(7.5,0.1),"scale":popin(7.5,0.3)},pos=(W/2+220,900))
T_("bcl","of your ENERGY",17.0,24.1,1060,52,WHT,900,x=W/2+220,pop=False,wrap=440)
T_("b1","An idle 90% would be a HUGE waste",19.6,24.1,1620,54,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 damage ----
T_("c0","PROOF #3: SMALL DAMAGE",24.3,34.1,420,80,RED)
S_("cbr",brain(),24.5,34.1,(W/2,1000),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[0.9,0.9]}]}})
layer("cdmg",shape(ell(90,80,RED,(0,0))+ring(150,130,RED,8,(0,0),0.6)),25.8,34.1,{"opacity":fadeio(8.3,0.05),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.3,"value":[1,1]}],"expression":"local p=(time%0.7)/0.7; return value*(1+0.1*math.exp(-p*6))"}},pos=(W/2-130,940))
T_("c1","Even a small area → serious problems",27.6,34.1,1420,52,WHT,900,pop=False)
T_("c2","If 90% were unused… that WOULDN'T happen",29.4,34.1,1600,50,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 nuance ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
for i,(lbl,frac) in enumerate([("ONE MOMENT",0.3),("WHOLE DAY",1.0)]):
    y=820+i*420
    S_(f"dbr{i}",brain("#3A4270","#2A3058"),35.2+i*2.0,44.6,(W/2-120,y),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.55,0.55]}]}})
    random.seed(40+i)
    n=3 if i==0 else 12
    for k in range(n):
        dx=random.randint(-140,140); dy=random.randint(-100,100)
        layer(f"dlit{i}{k}",shape(ell(70,60,ORG,(0,0),0.9)),35.6+i*2.0+k*0.08,44.6,{"opacity":{"expression":f"return 0.5+0.5*math.max(0,math.sin(time*3+{k}))"}},pos=(W/2-120+dx,y+dy))
    T_(f"dl{i}",lbl,35.4+i*2.0,44.6,y,52,[CYN,ORG][i],900,x=W/2+300,pop=False,wrap=320)
T_("d1","Over a day, you use pretty much ALL of it",40.4,44.6,1620,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 origin ----
T_("e0","WHERE THE MYTH CAME FROM",44.8,53.6,420,70,PNK)
book=rr(300,400,ORG,16,(0,0))+rr(30,400,"#C46E24",4,(-135,0))+rr(200,24,WHT,10,(20,-100),0.8)+rr(160,18,WHT,8,(0,-50),0.6)
S_("ebook",book,45.2,53.6,(W/2-220,920),{"scale":popin(8.4,0.3),"rotation":{"keyframes":[{"time":0,"value":-8}]}})
T_("eyr","early 1900s",45.6,53.6,1170,48,GRY,900,x=W/2-220,pop=False)
T_("ebk","SELF-HELP BOOKS",46.2,53.6,860,60,YEL,x=W/2+230,wrap=420)
T_("e1","\"untapped potential\" → a FAKE number",48.0,53.6,1450,54,WHT,900,pop=False)
T_("e2","(no proof Einstein ever said it)",49.6,53.6,1600,44,GRY,800,pop=False)
# ---- OUT (loop) ----
T_("o1","10%? Not even close.",53.8,60,600,104,WHT)
T_("o2","Which myth should I bust next?",54.8,60,800,64,ORG)
T_("o3","Comment below • Follow Explain in 60",55.8,60,1000,52,CYN,800,pop=False)
S_("obr",brain(),56.2,60,(W/2,1380),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[0.6,0.6]}]}})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#030714"},"layers":L}
json.dump(scene,open("ep30/scene.json","w")); print(len(L))
