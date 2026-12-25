import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/e57d208c-a9f7-44ba-8728-ac72dfbd4a77.m4a"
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
NAVY="#061A24"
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

YEL="#FFE88A"; WHT="#FFFFFF"; CYN="#8FE3FF"; GRY="#B7D4DE"; GRN="#7BEFA0"; RED="#FF6B8A"; ORG="#FFB36B"; PUR="#B48CFF"; PNK="#FF9FD6"; SKIN="#F2B48C"; DRK="#061A24"; TEAL="#3FC1C9"; CUR="#FF8FB8"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#15506A"},{"offset":0.55,"color":"#0E3040"},{"offset":1,"color":"#06161F"}]}]}
layer("bg",bg,0,T)
for i in range(6):
    for j in range(10):
        layer(f"tile{i}_{j}",shape(rr(170,170,WHT,14,(0,0),0.04)),0,T,pos=(90+i*180,300+j*180))
def drop(s=1.0,c=CYN): return path([(0,-40*s),(22*s,10*s),(0,30*s),(-22*s,10*s)],c)+ell(44*s,44*s,c,(0,12*s))
def curtain(s=1.0,c=CUR): 
    pts=[(-220*s,-420*s),(220*s,-420*s)]+[(220*s-k*55*s,420*s+(25*s if k%2 else 0)) for k in range(9)]
    return path(pts,c)+[x for k in range(4) for x in rr(10*s,800*s,"#E0709A",5*s,(-150*s+k*100*s,0))]+rr(500*s,24*s,GRY,12*s,(0,-430*s))
def showerhead(s=1.0): return rr(24*s,200*s,GRY,10*s,(0,-100*s))+path([(-110*s,0),(110*s,0),(70*s,60*s),(-70*s,60*s)],GRY)
def person(s=1.0): return ell(150*s,150*s,SKIN,(0,-260*s))+rr(170*s,320*s,SKIN,70*s,(0,-20*s))+rr(60*s,280*s,SKIN,30*s,(-45*s,260*s))+rr(60*s,280*s,SKIN,30*s,(45*s,260*s))
def tub(s=1.0): return rr(900*s,200*s,WHT,60*s,(0,0))+rr(820*s,40*s,"#D6EEF5",20*s,(0,-60*s))
def vortex(s=1.0,c=CYN): return ring(500*s,500*s,c,14*s)+ring(330*s,330*s,c,12*s)+ring(170*s,170*s,c,10*s)+ell(60*s,60*s,RED,(0,0))
def pc(s=1.0): return rr(560*s,360*s,GRY,24*s,(0,0))+rr(500*s,300*s,DRK,14*s,(0,0))+rr(80*s,80*s,GRY,6*s,(0,220*s))+rr(260*s,24*s,GRY,12*s,(0,262*s))
def trophy(s=1.0): return path([(-120*s,-150*s),(120*s,-150*s),(80*s,40*s),(-80*s,40*s)],YEL)+rr(40*s,100*s,YEL,10*s,(0,90*s))+rr(200*s,40*s,ORG,12*s,(0,150*s))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
RAIN="return value+Vec.v2(0,(time*900)%300)"
def rain(prefix,s,e,x0,y0,n=6,sc=0.6):
    for k in range(n):
        layer(f"{prefix}{k}",shape(drop(sc)),s,e,{"opacity":{"expression":"return 0.8"},"position":{"keyframes":[{"time":0,"value":[x0-120+k*48,y0+(k*53)%120]}],"expression":RAIN}},pos=(x0-120+k*48,y0))
# ---- HOOK ----
layer("flash",{"kind":"color","color":CUR},0,0.35,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.35,"value":0}]}})
layer("hhead",shape(showerhead(1.0)),0,5.0,{},pos=(W/2-120,700))
rain("hr",0,5.0,W/2-120,780,6,0.6)
layer("hperson",shape(person(1.1)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2-120,1300]}],"expression":SHK}},pos=(W/2-120,1300))
layer("hcur",shape(curtain(1.0)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2+330,1250],"easing":"ease_in"},{"time":1.9,"value":[W/2+330,1250],"easing":POP},{"time":2.15,"value":[W/2+60,1250]}],"expression":"return value+Vec.v2(25*math.sin(time*6),0)"}},pos=(W/2+330,1250))
layer("flash2",{"kind":"color","color":WHT},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","YOUR CURTAIN…",0,1.0,420,150,CUR)
HT("ht2","IS COMING…",1.0,2.0,420,160,WHT)
HT("ht3","ATTACK!",2.0,3.4,420,210,RED,0.7)
HT("ht4","BUT WHY?!",3.4,5.0,420,170,CYN,0.3)
# ---- A 5-14 hot air? ----
T_("a0","IDEA 1: HOT AIR RISES",5.1,14.1,400,96,ORG,wrap=1000)
S_("acur",curtain(0.8),5.3,14.1,(W/2+250,1000),{"scale":popin(8.8,0.3)})
for k in range(3):
    layer(f"aup{k}",txt("↑",130,ORG,900),6.5+k*0.3,11.8,{"opacity":fadeio(5.3-k*0.3,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-330+k*120,1100]}],"expression":"return value-Vec.v2(0,(time*200)%200)"}},pos=(W/2-330+k*120,1100))
T_("a1","warm air rises… cool air pushes in?",7.4,14.1,1520,64,WHT,900,pop=False,wrap=1000)
layer("ax",txt("X",420,RED,900),11.8,14.1,{"opacity":fadeio(2.3,0.05),"scale":popin(2.3,0.3)},pos=(W/2-200,1000))
T_("a2","COLD WATER does it too",11.9,14.1,1700,80,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- B 14.2-24 Bernoulli ----
T_("b0","IDEA 2: BERNOULLI",14.3,24.1,400,110,CYN,wrap=1000)
for k in range(4):
    layer(f"barr{k}",txt("→",120,WHT,900),15.0+k*0.2,24.1,{"opacity":fadeio(9.1-k*0.2,0.2),"position":{"keyframes":[{"time":0,"value":[150,700+k*110]}],"expression":"return value+Vec.v2((time*500)%700,0)"}},pos=(150,700+k*110))
layer("blow",txt("FAST AIR = LOW PRESSURE",84,YEL,900,wrap=1000),16.6,24.1,{"opacity":fadeio(7.5,0.1),"scale":popin(7.5,0.4)},pos=(W/2,1240))
T_("b1","Close… but",19.5,24.1,1420,70,WHT,900,pop=False,wrap=1000)
T_("b2","it misses the WATER DROPS",20.6,24.1,1560,72,RED,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- C 24.2-34 Schmidt sim ----
layer("cyr",txt("2001",230,YEL,900,wrap=1000),24.3,34.1,{"opacity":fadeio(9.8,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":0}]}},pos=(W/2,430))
T_("c0","engineer David Schmidt",25.0,34.1,610,70,WHT,900,pop=False,wrap=1000)
S_("cpc",pc(1.3),25.6,34.1,(W/2,1000),{"scale":popin(8.5,0.3)})
S_("cbath",tub(0.42)+curtain(0.22)+showerhead(0.3),26.2,34.1,(W/2,1000),{"scale":popin(7.9,0.3),"opacity":{"expression":"return 0.7+0.3*math.sin(time*10)"}})
T_("c1","simulated a whole BATHROOM",26.8,34.1,1430,72,CYN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
layer("c2w",txt("~2 WEEKS",150,ORG,900,wrap=1000),29.6,34.1,{"opacity":fadeio(4.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1610))
T_("c3","of computing on a home PC",30.6,34.1,1750,52,GRY,800,pop=False,wrap=1000)
# ---- D 34.2-45.6 vortex ----
T_("d0","THE ANSWER: A TINY TORNADO",34.3,45.7,400,92,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("dhead",shape(showerhead(0.9)),35.0,45.7,{"opacity":fadeio(10.7)},pos=(W/2-250,620))
rain("dr",35.0,45.7,W/2-250,700,6,0.5)
layer("dvor",shape(vortex(1.0)),36.5,45.7,{"opacity":fadeio(9.2,0.3),"scale":popin(9.2,0.4),"rotation":{"expression":"return time*240"}},pos=(W/2-150,1050))
T_("d1","spray drags air → sideways whirlpool",37.0,45.7,1400,60,CYN,900,pop=False,wrap=1000)
layer("dlow",txt("LOW PRESSURE",110,RED,900,wrap=1000),40.0,45.7,{"opacity":fadeio(5.7,0.1),"scale":popin(5.7,0.4)},pos=(W/2,1560))
layer("dcur",shape(curtain(0.6)),41.0,45.7,{"opacity":fadeio(4.7),"position":{"keyframes":[{"time":0,"value":[W/2+380,1050],"easing":POP},{"time":1.4,"value":[W/2+190,1050]}]}},pos=(W/2+380,1050))
T_("d2","→ curtain gets PULLED IN",42.6,45.7,1720,64,YEL,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- E 45.8-54.2 ig nobel ----
T_("e0","BUT WAIT…",45.9,54.3,400,120,GRN,wrap=1000)
S_("etro",trophy(1.3),46.4,54.3,(W/2,820),{"scale":popin(7.9,0.3),"rotation":{"expression":"return 6*math.sin(time*4)"}})
layer("eig",txt("IG NOBEL PRIZE",120,YEL,900,wrap=1000),46.8,54.3,{"opacity":fadeio(7.5,0.1),"scale":popin(7.5,0.4)},pos=(W/2,1140))
T_("e1","still only a SIMULATION",48.4,54.3,1290,70,PNK,900,pop=False,wrap=1000)
T_("e2","The fix? A HEAVIER curtain might help",50.6,54.3,1460,66,GRN,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e4","Scientific American (2001) · Improbable Research",52.4,54.3,1800,34,GRY,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Your curtain isn't attacking you…",54.5,60,420,70,WHT,wrap=1040)
T_("o2","IT'S IN A TORNADO.",55.6,60,640,116,CUR,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,900,48,CYN,800,pop=False)
S_("ovor",vortex(0.8),54.8,60,(W/2,1400),{"scale":popin(5.2,0.3),"rotation":{"expression":"return time*240"}})
layer("ocur",shape(curtain(0.5)),55.2,60,{"opacity":fadeio(4.8,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+260,1400]}],"expression":"return value+Vec.v2(-40*math.abs(math.sin(time*2)),0)"}},pos=(W/2+260,1400))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0E3040"},"layers":L}
json.dump(scene,open("ep63/scene.json","w")); print(len(L))
