import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/996a1a3b-2ea4-4310-a290-6b774b36f65b.m4a"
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
NAVY="#0B0A26"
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

YEL="#FFD84D"; WHT="#FFFFFF"; CYN="#7FE7FF"; GRN="#6CF0A0"; RED="#FF4D5E"; ORG="#FF9A3D"; PUR="#C49BFF"; PNK="#FF8FC8"; DRK="#0B0A26"; GOLD="#FFC83D"; PAPER="#FFF8EC"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#070B2A"},{"offset":0.6,"color":"#1C1450"},{"offset":1,"color":"#3E1A5E"}]}]}
layer("bg",bg,0,T)
for k in range(14):
    x=40+(k*151)%1000; y=260+(k*263)%1500
    layer(f"star{k}",shape(ell(10,10,WHT,(0,0),0.8)),0,T,{"opacity":{"keyframes":[{"time":0,"value":0.5}],"expression":f"return 0.2+0.6*math.abs(math.sin(time*1.3+{k}))"}},pos=(x,y))
def burst(id,t,pos,c=GOLD,r=170,n=12,d=1.4):
    it=[]
    for i in range(n):
        a=2*math.pi*i/n; it+=ell(22,22,c,(r*math.cos(a),r*math.sin(a)))
    it+=ell(40,40,WHT,(0,0),0.9)
    layer(id,shape(it),t,t+d,{"scale":{"keyframes":[{"time":0,"value":[0.1,0.1],"easing":"ease_out"},{"time":d,"value":[1.3,1.3]}]},"opacity":{"keyframes":[{"time":0,"value":1,"easing":"ease_in"},{"time":d,"value":0}]}},pos=pos)
def cal(s=1.0,hc=RED): return rr(380*s,420*s,PAPER,30*s,(0,20*s))+rr(380*s,110*s,hc,30*s,(0,-145*s))+rr(380*s,40*s,hc,0,(0,-110*s))+ell(30*s,30*s,DRK,(-110*s,-195*s))+ell(30*s,30*s,DRK,(110*s,-195*s))
def CALT(id,t1,t2,s,e,pos,sc=1.0,extra=None):
    ex=dict(extra or {})
    layer(id+"p",shape(cal(sc)),s,e,ex,pos=pos)
    layer(id+"m",txt(t1,int(64*sc),WHT,900),s,e,ex,pos=(pos[0],pos[1]-145*sc))
    layer(id+"d",txt(t2,int(170*sc),DRK,900),s,e,ex,pos=(pos[0],pos[1]+40*sc))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
def bar(id,s,e,y,frac,c,label,val):
    layer(id+"bg",shape(rr(800,90,DRK,45,(0,0),0.6)),s,e,{"opacity":fadeio(e-s)},pos=(W/2,y))
    layer(id,shape(rr(800,90,c,45,(400,0))),s,e,{"opacity":fadeio(e-s),"scale":{"keyframes":[{"time":0,"value":[0.02,1],"easing":"ease_out"},{"time":1.2,"value":[frac,1]}]}},pos=(W/2-400,y))
    layer(id+"l",txt(label,52,WHT,900),s,e,{"opacity":fadeio(e-s)},pos=(W/2-250,y))
    layer(id+"v",txt(val,64,WHT,900),s+1.0,e,{"opacity":fadeio(e-s-1.0),"scale":popin(e-s-1.0,0.3)},pos=(W/2+300,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":GOLD},0,0.33,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.33,"value":0}]}})
burst("hb1",0,(W/2-300,1500),GOLD); burst("hb2",0.4,(W/2+320,1350),PNK,140); burst("hb3",1.0,(W/2-250,800),CYN,120); burst("hb4",2.0,(W/2+280,820),GRN,160)
CALT("hc1","JAN","1",0,2.0,(W/2,1150),1.4,{"rotation":{"keyframes":[{"time":0,"value":0}],"expression":"local k=math.max(0,0.6-time)*12; return k*math.sin(time*70)"}})
CALT("hc2","JAN","19",2.0,5.0,(W/2,1150),1.4,{"rotation":{"keyframes":[{"time":0,"value":-12,"easing":POP},{"time":0.3,"value":4}]}})
layer("flash2",{"kind":"color","color":RED},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","NEW YEAR,",0,1.0,420,160,GOLD)
HT("ht2","NEW YOU?",1.0,2.0,420,170,WHT)
HT("ht3","DEADLINE!",2.0,3.4,420,170,RED,0.7)
HT("ht4","IT'S SOON…",3.4,5.0,420,160,CYN,0.3)
# ---- A 5-14 ----
T_("a0","THE FRESH START EFFECT",5.1,14.1,400,100,GOLD,wrap=1000)
burst("ab1",5.5,(W/2,880),GOLD,200); burst("ab2",6.8,(W/2-280,760),PNK,130)
layer("acal",shape(cal(1.0)),5.4,14.1,{"opacity":fadeio(8.7),"scale":popin(8.7,0.3)},pos=(W/2,900))
layer("acalm",txt("JAN",64,WHT,900),5.4,14.1,{"opacity":fadeio(8.7)},pos=(W/2,755))
layer("acald",txt("1",170,DRK,900),5.4,14.1,{"opacity":fadeio(8.7)},pos=(W/2,940))
T_("a1","a clean slate",7.0,14.1,1220,72,WHT,900,pop=False)
layer("agym",txt("GYM VISITS ↑",120,GRN,900,wrap=1000),10.0,14.1,{"opacity":fadeio(4.1,0.1),"scale":popin(4.1,0.4)},pos=(W/2,1400))
T_("a2","after new beginnings",11.0,14.1,1520,58,WHT,800,pop=False)
# ---- B 14.2-24 ----
layer("b800",txt("800 MILLION",150,YEL,900,wrap=1000),14.3,24.1,{"opacity":fadeio(9.8,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-2}]}},pos=(W/2,450))
T_("b0","workouts analyzed by Strava",15.0,24.1,580,60,WHT,900,pop=False,wrap=1000)
for i,(dd,tt) in enumerate([("5",16.0),("12",17.0),("19",18.4)]):
    CALT(f"bc{i}","JAN",dd,tt,24.1 if i==2 else tt+1.4,(W/2,950),0.9,{"opacity":fadeio((24.1 if i==2 else tt+1.4)-tt,0.1),"rotation":{"keyframes":[{"time":0,"value":-10,"easing":POP},{"time":0.3,"value":3*(i-1)}]}})
layer("bqd",txt("QUITTER'S DAY",130,RED,900,wrap=1000),19.6,24.1,{"opacity":fadeio(4.5,0.1),"scale":popin(4.5,0.4)},pos=(W/2,1330))
T_("b1","many people quit in mid-January",20.6,24.1,1460,56,WHT,800,pop=False,wrap=1000)
T_("b2","Strava activity data (2019)",22.0,24.1,1560,38,WHT,800,pop=False,wrap=1000)
# ---- C 24.2-34 ----
T_("c0","BIG + VAGUE GOALS",24.3,34.1,400,104,ORG,wrap=1000)
S_("cb1",rr(520,140,PUR,70,(0,0)),25.0,34.1,(W/2-180,700),{"scale":popin(9.1,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-180,700]}],"expression":BOB}})
T_("cbt1","GET FIT",25.0,34.1,700,80,WHT,x=W/2-180)
S_("cb2",rr(580,140,PNK,70,(0,0)),26.0,34.1,(W/2+160,900),{"scale":popin(8.1,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+160,900]}],"expression":BOB}})
T_("cbt2","BE BETTER",26.0,34.1,900,80,WHT,x=W/2+160)
layer("cq",txt("FIRST STEP = ?",110,YEL,900,wrap=1000),27.8,34.1,{"opacity":fadeio(6.3,0.1),"scale":popin(6.3,0.4),"rotation":{"keyframes":[{"time":0,"value":0}],"expression":"return 3*math.sin(time*6)"}},pos=(W/2,1130))
layer("cold",txt("OLD HABITS WIN",120,RED,900,wrap=1000),30.6,34.1,{"opacity":fadeio(3.5,0.1),"scale":popin(3.5,0.4)},pos=(W/2,1380))
# ---- D 34.2-45.6 ----
T_("d0","A 2020 STUDY",34.3,45.7,400,120,CYN,wrap=1000)
T_("d1","1,066 people, followed for a year",35.0,45.7,540,58,WHT,800,pop=False,wrap=1000)
bar("dbs",36.8,45.7,760,0.59,GRN,"START","59%")
bar("dbq",39.0,45.7,900,0.47,ORG,"QUIT","47%")
T_("d2","success rate after a year",40.5,45.7,1020,52,WHT,800,pop=False,wrap=1000)
layer("dwin",txt("START SOMETHING",96,GRN,900,wrap=1000),41.6,45.7,{"opacity":fadeio(4.1,0.1),"scale":popin(4.1,0.4)},pos=(W/2,1250))
T_("d3","e.g. \"run twice a week\" beats \"stop snacking\"",42.4,45.7,1390,46,WHT,800,pop=False,wrap=1000)
T_("d4","Oscarsson et al., PLOS ONE (2020)",43.4,45.7,1490,38,WHT,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 ----
T_("e0","BUT WAIT…",45.9,54.3,400,130,PNK,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("eslip",txt("A SLIP ≠ FAILURE",110,YEL,900,wrap=1000),46.5,54.3,{"opacity":fadeio(7.8,0.1),"scale":popin(7.8,0.4)},pos=(W/2,620))
for i,(lab,c,tt) in enumerate([("EVERY MONDAY",CYN,48.3),("EVERY MONTH",GRN,49.6),("YOUR BIRTHDAY",PNK,50.9)]):
    S_(f"ech{i}",rr(720,130,c,65,(0,0)),tt,54.3,(W/2,860+i*170),{"scale":popin(54.3-tt,0.3)})
    T_(f"ecl{i}",lab,tt,54.3,860+i*170,72,WHT)
burst("eb",51.2,(W/2+380,1300),GOLD,120)
T_("e1","= new fresh starts",52.0,54.3,1400,56,WHT,800,pop=False)
T_("e2","Dai, Milkman & Riis, Management Science (2014)",52.6,54.3,1500,36,WHT,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Make it small.",54.5,60,420,90,WHT,wrap=1040)
T_("o2","MAKE IT A START.",55.3,60,550,96,GRN,wrap=1040)
T_("o3","BEAT THE DEADLINE.",56.2,60,680,88,GOLD,wrap=1040)
CALT("oc","JAN","1",54.8,60,(W/2,1150),1.1,{"opacity":fadeio(5.2,0.2),"scale":popin(5.2,0.3)})
burst("ob1",55.5,(W/2-300,1050),GOLD); burst("ob2",56.3,(W/2+300,1250),PNK,140); burst("ob3",57.2,(W/2,1500),CYN,160)
T_("o4","Follow Explain in 60",57.0,60,1600,48,CYN,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#070B2A"},"layers":L}
json.dump(scene,open("ep70/scene.json","w")); print(len(L))
