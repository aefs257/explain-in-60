import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/32958b66-4195-4c2a-a527-b97073daa020.m4a"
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
NAVY="#1E0A02"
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

RED="#FF4A3D"; ORG="#FF9A3C"; YEL="#FFD84D"; WHT="#FFFFFF"; GRY="#D8B9A0"; CRM="#FFE9C9"; BRN="#7A3B12"; GRN="#7BE07B"; PNK="#FF8FB0"; CYN="#6FE7FF"; DRK="#2A0F05"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#6E2A0C"},{"offset":1,"color":"#160600"}]}]}
layer("bg",bg,0,T)
random.seed(39)
for i in range(18):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"emb{i}",shape(ell(12,12,ORG,(0,0))),0,T,{"opacity":{"expression":f"return 0.12+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return Vec.v2({x},({y}-time*35)%1700+250)"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def face(s=1.0,c=RED,mood="angry"):
    it=ell(360*s,360*s,c,(0,0))
    if mood=="angry":
        it+=line([(-110*s,-90*s),(-30*s,-50*s)],DRK,20*s)+line([(110*s,-90*s),(30*s,-50*s)],DRK,20*s)
        it+=ell(40*s,40*s,DRK,(-65*s,-20*s))+ell(40*s,40*s,DRK,(65*s,-20*s))+line([(-70*s,100*s),(0,60*s),(70*s,100*s)],DRK,18*s)
    else:
        it+=ell(40*s,40*s,DRK,(-65*s,-30*s))+ell(40*s,40*s,DRK,(65*s,-30*s))+line([(-70*s,60*s),(0,100*s),(70*s,60*s)],DRK,18*s)+ell(60*s,30*s,PNK,(-110*s,40*s),0.7)+ell(60*s,30*s,PNK,(110*s,40*s),0.7)
    return it
def burger(s=1.0):
    return rr(340*s,120*s,"#E8A04A",60*s,(0,-80*s))+ell(20*s,12*s,CRM,(-60*s,-110*s))+ell(20*s,12*s,CRM,(30*s,-120*s))+ell(20*s,12*s,CRM,(90*s,-95*s))+rr(360*s,40*s,GRN,20*s,(0,-10*s))+rr(350*s,30*s,YEL,10*s,(0,20*s))+rr(340*s,60*s,BRN,30*s,(0,60*s))+rr(330*s,70*s,"#E8A04A",30*s,(0,120*s))
def bolt(s=1.0,c=YEL): return path([(20*s,-200*s),(-90*s,20*s),(-10*s,20*s),(-40*s,200*s),(90*s,-40*s),(10*s,-40*s)],c)
def stomach(s=1.0): return ell(300*s,220*s,PNK,(0,0))+ell(140*s,120*s,PNK,(-110*s,-90*s))+rr(60*s,120*s,PNK,30*s,(-150*s,-170*s))+line([(-60*s,0),(-20*s,-20*s),(20*s,0),(60*s,-20*s)],"#C2557A",10*s)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
WIG="return value+Vec.v2(8*math.sin(time*30),6*math.cos(time*27))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":RED},0,5.0,{"opacity":{"expression":"local p=(time%0.58)/0.58; return 0.05+0.16*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
FC=(W/2,1180)
layer("hface",shape(face(1.3)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(FC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]},{"time":1.9,"value":[1,1],"easing":POP},{"time":2.2,"value":[1.15,1.15]}]}},pos=FC)
for i,(dx,t0) in enumerate([(-150,0.0),(150,0.3),(-150,0.8),(150,1.1),(-150,1.6),(150,1.9)]):
    layer(f"hst{i}",shape(ell(90,70,WHT,(0,0),0.85)),t0,t0+1.0,{"opacity":{"keyframes":[{"time":0,"value":0.9},{"time":1.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[FC[0]+dx,FC[1]-260],"easing":"ease_out"},{"time":1.0,"value":[FC[0]+dx*1.6,FC[1]-460]}]},"scale":{"keyframes":[{"time":0,"value":[0.4,0.4]},{"time":1.0,"value":[1.4,1.4]}]}},pos=(FC[0]+dx,FC[1]-260))
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for i,(x,y,r) in enumerate([(220,900,-15),(860,1000,20),(200,1500,10),(880,1550,-20)]):
    layer(f"hbo{i}",shape(bolt(0.7)),2.0,3.4,{"opacity":fadeio(1.4,0.02,0.3),"rotation":{"keyframes":[{"time":0,"value":r}]},"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.25,"value":[1,1]}]}},pos=(x,y))
for i,pts in enumerate([[(-540,-300),(-300,-200),(-200,-320),(0,-180)],[(540,300),(300,220),(220,330),(0,180)]]):
    layer(f"hcr{i}",shape(line(pts,WHT,10)),2.0,3.4,{"opacity":fadeio(1.4,0.02,0.3)},pos=(W/2,1180))
S_("hbur",burger(0.9),3.4,5.0,(W/2+300,1620),{"scale":popin(1.6,0.2),"rotation":{"expression":"return 8*math.sin(time*10)"}},fi=0.05)
HT("ht1","NOT ANGRY…",0,1.0,440,140,WHT)
HT("ht2","JUST HUNGRY",1.0,2.0,440,140,YEL)
HT("ht3","HANGRY!",2.0,3.4,440,200,RED)
HT("ht4","1-SENTENCE FIX →",3.4,5.0,440,120,GRN,0.3)
# ---- A 5-14 blood sugar ----
T_("a0","SKIP A MEAL…",5.1,14.1,400,104,ORG)
S_("am",rr(150,640,"#3A1608",40,(0,0))+G([{"type":"rect","size":[150,640],"roundness":40},{"type":"stroke","color":GRY,"width":6}]),5.3,14.1,(W/2-260,1000),{"scale":popin(8.8,0.3)})
layer("amlvl",shape([{"type":"rect","size":[110,600],"position":[0,-300],"roundness":30},{"type":"fill","color":GRN}]),5.5,14.1,{"opacity":fadeio(8.6,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.9]},{"time":1.2,"value":[1,0.9],"easing":"ease_in_out"},{"time":2.8,"value":[1,0.28]}]}},pos=(W/2-260,1300))
T_("aml","BLOOD SUGAR",5.6,14.1,1380,52,GRN,900,x=W/2-260,pop=False,wrap=400)
T_("adn","↓",7.0,14.1,1000,180,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}],x=W/2-60)
S_("abrain",bolt(1.0,ORG),8.6,14.1,(W/2+250,860),{"scale":popin(5.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+250,860]}],"expression":WIG}})
T_("a1","STRESS HORMONES",9.6,14.1,1120,64,YEL,900,x=W/2+230,wrap=480)
for i in range(5):
    layer(f"acor{i}",txt("cortisol",56,ORG,900,wrap=400),10.6+i*0.5,14.1,{"opacity":fadeio(3.5-i*0.5,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+150+(i%2)*170,1600],"easing":"ease_out"},{"time":2.5,"value":[W/2+150+(i%2)*170,1260]}]}},pos=(W/2+150+(i%2)*170,1600))
# ---- B 14.2-24 on edge ----
T_("b0","…PUTS YOU ON EDGE",14.3,24.1,400,96,RED)
layer("bface",shape(face(0.9,YEL,"calm")),14.6,17.6,{"opacity":fadeio(3.0,0.2,0.1),"scale":popin(3,0.3)},pos=(W/2,820))
layer("bface2",shape(face(0.9,RED)),17.6,24.1,{"opacity":fadeio(6.5,0.05),"position":{"keyframes":[{"time":0,"value":[W/2,820]}],"expression":WIG}},pos=(W/2,820))
for i in range(4): S_(f"bq{i}",ell(70,70,GRY,(0,-80))+rr(90,130,GRY,40,(0,30)),18.4+i*0.15,24.1,(W/2-330+i*120,1300),{"scale":popin(5.7,0.3)})
T_("bql","slow line",18.6,24.1,1440,46,GRY,900,x=W/2-150,pop=False,wrap=400)
T_("bch","CHOMP CHOMP",19.6,24.1,1290,60,ORG,anim=[{"preset":"shake","params":{"intensity":0.3}}],x=W/2+300,wrap=380)
T_("bcl","loud chewer",19.8,24.1,1440,46,GRY,900,x=W/2+300,pop=False,wrap=400)
layer("b1",txt("tiny things → HUGE",86,YEL,900,wrap=1000),21.4,24.1,{"opacity":fadeio(2.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":POP},{"time":0.6,"value":[1.1,1.1]}]}},pos=(W/2,1640))
# ---- C 24.2-34 study ----
T_("c0","2022 STUDY",24.3,34.1,400,110,CYN)
T_("c0b","5× a day · 3 weeks",24.8,34.1,520,60,WHT,900,pop=False)
for r in range(3):
    for cc in range(7):
        k=r*7+cc
        S_(f"cg{k}",rr(100,100,"#3A1608",20,(0,0))+G([{"type":"rect","size":[100,100],"roundness":20},{"type":"stroke","color":CYN,"width":5}])+sum([ell(14,14,CYN,(-30+j*15,0)) for j in range(5)],[]),25.6+k*0.08,34.1,(W/2-390+cc*130,700+r*130),{"scale":popin(8.5-k*0.08,0.3)},fi=0.1)
for i,(lbl,h,c) in enumerate([("ANGER",420,RED),("IRRITABILITY",460,ORG)]):
    x=W/2-180+i*360
    layer(f"cb{i}",shape([{"type":"rect","size":[200,h],"position":[0,-h/2],"roundness":20},{"type":"fill","color":c}]),29.0+i*0.5,34.1,{"opacity":fadeio(5.1-i*0.5,0.1),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}},pos=(x,1600))
    T_(f"cbl{i}",lbl+" ↑",29.2+i*0.5,34.1,1660,46,c,900,x=x,pop=False,wrap=360)
T_("c1","linked to HUNGER",30.4,34.1,1780,64,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 awareness ----
T_("d0","But wait… NOT THE WHOLE STORY",34.3,44.6,400,82,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=980)
T_("d0b","UNC study",35.0,44.6,560,52,CYN,900,pop=False)
for k,(x,lbl,c,mood) in enumerate([(W/2-250,"NOT paying\nattention",RED,"angry"),(W/2+250,"NOTICED\nthe hunger",YEL,"calm")]):
    S_(f"dp{k}",rr(460,760,"#3A1608",50,(0,0))+G([{"type":"rect","size":[460,760],"roundness":50},{"type":"stroke","color":c,"width":8}]),36.0+k*2.5,44.6,(x,1150),{"scale":popin(8.6-k*2.5,0.3)})
    S_(f"df{k}",face(0.7,c,mood),36.3+k*2.5,44.6,(x,1020),{"scale":popin(8.3-k*2.5,0.3)})
    T_(f"dl{k}",lbl,36.6+k*2.5,44.6,1340,50,c,900,x=x,pop=False,wrap=420)
T_("d1","CRANKIER",37.4,44.6,1470,62,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}],x=W/2-250,wrap=420)
T_("d2","less cranky",40.0,44.6,1470,56,GRN,900,x=W/2+250,wrap=420)
# ---- E 44.7-53.5 fix ----
T_("e0","THE FIX: NAME IT",44.8,53.6,400,104,GRN)
S_("ebub",rr(900,300,WHT,80,(0,0))+path([(-200,140),(-100,140),(-230,260)],WHT),45.4,53.6,(W/2,760),{"scale":popin(8.2,0.3)})
layer("etx",{"kind":"text","text":"I'm not mad.\nI'm just HUNGRY.","font":{"family":"inter-variable","size":78,"weight":900},"color":DRK,"alignment":"center","wrapWidth":840,"verticalAlign":"center","animations":[{"preset":"word_lift"}]},45.8,53.6,{"opacity":fadeio(7.8,0.2)},pos=(W/2,760))
S_("eface",face(0.7,YEL,"calm"),46.4,53.6,(W/2-260,1200),{"scale":popin(7.2,0.3)})
T_("e1","might take the edge off",47.6,53.6,1460,58,WHT,900,pop=False)
layer("ebur",shape(burger(1.0)),49.6,53.6,{"opacity":fadeio(4.0,0.1),"scale":popin(4,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+240,1200]}],"expression":"return value+Vec.v2(0,10*math.sin(time*6))"}},pos=(W/2+240,1200))
T_("e2","CRUNCH",50.6,53.6,1660,90,ORG,anim=[{"preset":"shake","params":{"intensity":0.35}}])
# ---- OUT ----
T_("o1","Next time you snap, check your stomach.",53.8,60,480,62,WHT,wrap=1000)
T_("o2","You're not angry.",55.0,60,660,90,RED,wrap=1040)
T_("o3","You're HUNGRY.",55.8,60,790,100,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,920,48,CYN,800,pop=False)
layer("oface",shape(face(1.0)),54.2,60,{"opacity":fadeio(5.8,0.2),"scale":popin(5.8,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1380]}],"expression":WIG}},pos=(W/2,1380))
S_("ost",stomach(0.6),56.0,60,(W/2+330,1600),{"scale":popin(4,0.3)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#160600"},"layers":L}
json.dump(scene,open("ep39/scene.json","w")); print(len(L))
