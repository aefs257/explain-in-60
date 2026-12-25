import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f5d8981f-4498-4700-a3d6-67fc1cca6ac1.m4a"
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
NAVY="#1A0610"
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

GLD="#FFD23F"; PNK="#FF7FC8"; CYN="#6FE7FF"; WHT="#FFFFFF"; RED="#FF4D5E"; GRY="#D6B8C6"; SKN="#F2C29B"; SKND="#D99C72"; HAIR="#6B3A22"; LIM="#B8F04A"; ORG="#FF9A3C"; DRK="#1A0610"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#5A0F2E"},{"offset":1,"color":"#12020A"}]}]}
layer("bg",bg,0,T)
random.seed(43)
for i in range(18):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"dot{i}",shape(ell(10,10,PNK,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def note(s=1.0,c=GLD): return ell(70*s,54*s,c,(0,0))+rr(12*s,150*s,c,6*s,(30*s,-70*s))+rr(50*s,14*s,c,7*s,(52*s,-140*s))
def phones(s=1.0,c=CYN):
    return line([(-200*s,40*s),(-200*s,-60*s),(-140*s,-170*s),(0,-210*s),(140*s,-170*s),(200*s,-60*s),(200*s,40*s)],c,26*s)+rr(90*s,170*s,c,40*s,(-200*s,60*s))+rr(90*s,170*s,c,40*s,(200*s,60*s))
def brain(s=1.0,c=PNK):
    return ell(520*s,380*s,c,(0,0))+ell(300*s,260*s,c,(-150*s,-70*s))+ell(300*s,260*s,c,(140*s,-70*s))+line([(-180*s,-40*s),(-60*s,-10*s),(-120*s,80*s)],"#C2557A",10*s)+line([(160*s,-40*s),(60*s,-10*s),(120*s,80*s)],"#C2557A",10*s)
def cat(s=1.0,c="#9A8C98"):
    it=[]
    for k in range(20):
        a=k*math.pi/10; it+=line([(math.cos(a)*150*s,math.sin(a)*110*s),(math.cos(a)*210*s,math.sin(a)*160*s)],c,14*s)
    it+=ell(320*s,240*s,c,(0,0))+ell(160*s,150*s,c,(150*s,-110*s))+path([(100*s,-160*s),(110*s,-230*s),(150*s,-180*s)],c)+path([(170*s,-180*s),(210*s,-230*s),(210*s,-160*s)],c)
    it+=ell(26*s,30*s,GLD,(130*s,-120*s))+ell(26*s,30*s,GLD,(185*s,-120*s))
    return it
SKIN=(W/2,1350)
def skinpatch(id,s,e,pos,w=860,h=380,trigger=2.0,n=7):
    d=snap(e)-snap(s)
    S_(id+"_sk",rr(w,h,SKN,60,(0,0)),s,e,pos,{"scale":popin(d,0.6)} if s>0 else {"opacity":{"keyframes":[{"time":0,"value":1},{"time":d-0.05,"value":1},{"time":d,"value":0}]}},fi=0.05)
    for i in range(n):
        x=pos[0]-w/2+w*(i+0.5)/n; y=pos[1]+(30 if i%2 else -20)
        layer(f"{id}_b{i}",shape(ell(70,50,SKND,(0,0))),s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":d-0.05,"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.2,0.2]},{"time":trigger,"value":[0.2,0.2],"easing":POP},{"time":trigger+0.3,"value":[1,1]}]}},pos=(x,y+10))
        layer(f"{id}_h{i}",shape([{"type":"path","closed":False,"vertices":[{"point":[0,0]},{"point":[0,-130]}]},{"type":"stroke","color":HAIR,"width":9}]),s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":d-0.05,"value":1},{"time":d,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":75},{"time":trigger,"value":75,"easing":POP},{"time":trigger+0.35,"value":0}]}},pos=(x,y))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":PNK},0,5.0,{"opacity":{"expression":"local p=(time%0.62)/0.62; return 0.05+0.15*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hph",shape(phones(1.3)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2,880]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}],"expression":"local p=(time%0.62)/0.62; return value*(1+0.05*math.exp(-p*6))"}},pos=(W/2,880))
for i in range(6):
    a=math.radians(-150+i*24); t0=i*0.3
    layer(f"hn{i}",shape(note(0.9,[GLD,CYN,PNK][i%3])),t0,min(5.0,t0+1.8),{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.15,"value":1},{"time":1.4,"value":1},{"time":1.8,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2,880],"easing":"ease_out"},{"time":1.8,"value":[W/2+math.cos(a)*460,880+math.sin(a)*380]}]},"rotation":{"expression":"return 20*math.sin(time*6)"}},pos=(W/2,880))
skinpatch("hs",0,5.0,SKIN,trigger=2.0)
layer("flash2",{"kind":"color","color":GLD},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
HT("ht1","A SONG…",0,1.0,440,170,GLD)
HT("ht2","…AND YOUR SKIN?",1.0,2.0,440,130,WHT)
HT("ht3","GOOSEBUMPS!",2.0,3.4,440,128,PNK)
HT("ht4","NOT EVERYONE GETS THEM",3.4,5.0,440,108,CYN,0.3)
# ---- A 5-14 ancient reflex ----
T_("a0","AN ANCIENT REFLEX",5.1,14.1,400,100,GLD)
skinpatch("as",5.3,10.6,(W/2,900),w=820,h=340,trigger=2.0,n=6)
T_("a1","tiny muscles pull each hair UP",6.0,10.6,1180,58,WHT,900,pop=False)
layer("acat",shape(cat(1.2)),10.4,14.1,{"opacity":fadeio(3.7,0.2),"scale":{"keyframes":[{"time":0,"value":[0.5,0.5],"easing":POP},{"time":0.5,"value":[1,1]}],"expression":"return value*(1+0.04*math.sin(time*10))"}},pos=(W/2-60,980))
T_("a2","warmer + BIGGER",11.2,14.1,1400,86,PNK,anim=[{"preset":"shake","params":{"intensity":0.3}}])
# ---- B 14.2-24 triggers ----
T_("b0","FUR GONE. REFLEX STAYED.",14.3,24.1,400,84,WHT,wrap=1000)
for i,(lbl,c,t0) in enumerate([("COLD",CYN,16.2),("FEAR",RED,18.4),("MUSIC?!",GLD,20.4)]):
    y=780+i*300
    S_(f"bcard{i}",rr(760,220,"#3A0A20",40,(0,0))+G([{"type":"rect","size":[760,220],"roundness":40},{"type":"stroke","color":c,"width":8}]),t0,24.1,(W/2,y),{"scale":popin(24.1-t0,0.3)})
    T_(f"bl{i}",lbl,t0+0.1,24.1,y,96,c,x=W/2+120,wrap=500)
S_("bi0",G([{"type":"polystar","starType":"polygon","points":6,"outerRadius":70,"position":[0,0]},{"type":"stroke","color":CYN,"width":12}])+line([(-70,0),(70,0)],CYN,10),16.4,24.1,(W/2-230,780),{"scale":popin(7.7,0.3)})
S_("bi1",ell(130,150,WHT,(0,0))+ell(30,40,DRK,(-30,-10))+ell(30,40,DRK,(30,-10))+ell(40,50,DRK,(0,45)),18.6,24.1,(W/2-230,1080),{"scale":popin(5.5,0.3)})
S_("bi2",note(1.0),20.6,24.1,(W/2-240,1410),{"scale":popin(3.5,0.3)})
# ---- C 24.2-34 dopamine ----
T_("c0","THE BIG MOMENT…",24.3,34.1,400,104,GLD)
for i in range(12):
    h=80+int(420*math.exp(-((i-8)/2.6)**2)); x=W/2-440+i*80
    layer(f"cw{i}",shape([{"type":"rect","size":[56,h],"position":[0,-h/2],"roundness":20},{"type":"fill","color":PNK if i!=8 else GLD}]),24.6+i*0.12,34.1,{"opacity":fadeio(9.5-i*0.12,0.1),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.5,"value":[1,1]}],"expression":f"return value*Vec.v2(1,0.85+0.15*math.sin(time*7+{i}))"}},pos=(x,1000))
S_("cbr",brain(0.75),27.8,34.1,(W/2,1290),{"scale":popin(6.3,0.3),"rotation":{"expression":"return 4*math.sin(time*5)"}})
layer("cdopa",txt("DOPAMINE",110,GLD,900,wrap=900),28.6,34.1,{"opacity":fadeio(5.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-160,"easing":"ease_out"},{"time":0.6,"value":0}]}},pos=(W/2,1560))
T_("c1","reward + pleasure chemical",30.2,34.1,1700,54,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 not everyone ----
T_("d0","But wait… NOT EVERYONE",34.3,44.6,400,92,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
for k,(x,lbl,c,n) in enumerate([(W/2-250,"no chills",GRY,2),(W/2+250,"chills",GLD,6)]):
    S_(f"dbr{k}",brain(0.6,PNK if k else "#9A6A80"),35.2+k*0.5,44.6,(x,900),{"scale":popin(9.4-k*0.5,0.3)})
    S_(f"dear{k}",ell(90,120,SKN,(0,0)),35.4+k*0.5,44.6,(x-60,1180),{"scale":popin(9.2-k*0.5,0.3)})
    for j in range(n):
        layer(f"dl{k}{j}",shape(line([(0,0),(-90+j*40,-120),(-150+j*60,-240)],c,8)),37.4+k*1.2+j*0.15,44.6,{"opacity":fadeio(7.2-k*1.2-j*0.15,0.2),"scale":{"keyframes":[{"time":0,"value":[0,0],"easing":"ease_out"},{"time":0.4,"value":[1,1]}]}},pos=(x-60+j*8,1140))
    T_(f"dlb{k}",lbl,36.0+k*0.5,44.6,1340,58,c,900,x=x,pop=False,wrap=440)
T_("d1","MORE hearing ↔ emotion links",40.0,44.6,1520,62,GLD,anim=[{"preset":"word_lift"}],pop=False)
T_("d2","(small study, 20 people)",41.0,44.6,1620,42,GRY,800,pop=False)
# ---- E 44.7-53.5 the wait ----
T_("e0","EVEN THE WAIT MATTERS",44.8,53.6,400,92,CYN)
layer("ebar",shape([{"type":"rect","size":[780,40],"position":[390,0],"roundness":20},{"type":"fill","color":CYN}]),45.2,53.6,{"opacity":fadeio(8.4,0.2),"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":4.0,"value":[1,1]}]}},pos=(W/2-430,1000))
T_("e1","build-up…",45.6,53.6,880,58,CYN,900,x=W/2-200,pop=False,wrap=500)
layer("epk",shape(ell(180,180,GLD,(0,0))),49.2,53.6,{"opacity":fadeio(4.4,0.1),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.4,"value":[1.2,1.2]}],"expression":"local p=(time%0.5)/0.5; return value*(1+0.1*math.exp(-p*6))"}},pos=(W/2+350,1000))
T_("e2","PEAK!",49.3,53.6,1160,96,GLD,x=W/2+280,wrap=400)
T_("e3","a different brain area lights up BEFORE the peak",46.6,53.6,1400,56,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
skinpatch("es",49.0,53.6,(W/2,1680),w=760,h=240,trigger=0.3,n=6)
# ---- OUT ----
T_("o1","A song gave you goosebumps?",53.8,60,480,72,WHT,wrap=1040)
T_("o2","That's your BRAIN…",54.8,60,620,92,GLD,wrap=1040)
T_("o3","…and your FURRY past.",55.8,60,760,86,PNK,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,890,48,CYN,800,pop=False)
layer("ocat",shape(cat(0.9)),55.8,60,{"opacity":fadeio(4.2,0.2),"scale":popin(4.2,0.3)},pos=(W/2+180,1300))
S_("oph",phones(0.8),54.2,60,(W/2-220,1250),{"scale":popin(5.8,0.3)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#12020A"},"layers":L}
json.dump(scene,open("ep43/scene.json","w")); print(len(L))
