import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/4123b2d3-321c-42b1-b93a-2ef2e149ac35.m4a"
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
NAVY="#0B1233"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#6FF0E0"; GRY="#B8C0E8"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; DRK="#0B1233"; SKN="#F5C49A"; PUR="#9A8BFF"; BLU="#5FB8FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#2A3A8A"},{"offset":0.55,"color":"#16205A"},{"offset":1,"color":"#0B1233"}]}]}
layer("bg",bg,0,T)
random.seed(56)
for i in range(12):
    x=random.randint(40,1040); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"zz{i}",txt("z",random.choice([40,56,72]),GRY,900,wrap=100),0,T,{"opacity":{"expression":f"return 0.06+0.14*math.max(0,math.sin(time*1.1+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value-Vec.v2(-8*math.sin(time+{ph:.2f}),(time*22+{ph*40:.0f})%160)"}},pos=(x,y))
def head(s=1.0):
    return (ell(300*s,320*s,SKN,(0,0))+rr(300*s,90*s,"#4A2E1E",45*s,(0,-130*s))+line([(-90*s,0),(-40*s,10*s)],"#3A2414",10*s)+line([(40*s,10*s),(90*s,0)],"#3A2414",10*s)
      +ell(60*s,40*s,"#C9705A",(0,85*s)))
def plate(s=1.0):
    return ell(380*s,120*s,WHT,(0,0))+ell(300*s,80*s,"#E8E8F0",(0,-4*s))+ell(160*s,70*s,ORG,(-50*s,-20*s))+ell(110*s,60*s,GRN,(70*s,-20*s))+ell(90*s,50*s,"#FFD9A0",(10*s,-40*s))
def clockf(s=1.0):
    it=ell(340*s,340*s,WHT,(0,0))+ring(340*s,340*s,ORG,16*s)
    for k in range(12):
        a=k*math.pi/6; it+=ell(16*s,16*s,DRK,(math.sin(a)*140*s,-math.cos(a)*140*s))
    return it
def batt(s=1.0): return G([{"type":"rect","size":[220*s,380*s],"roundness":30*s},{"type":"stroke","color":WHT,"width":14*s}])+rr(80*s,30*s,WHT,8*s,(0,-205*s))
def car(s=1.0,c=RED): return rr(160*s,260*s,c,40*s,(0,0))+rr(120*s,80*s,"#9FD8FF",16*s,(0,-50*s))+rr(30*s,60*s,DRK,8*s,(-90*s,-70*s))+rr(30*s,60*s,DRK,8*s,(90*s,-70*s))+rr(30*s,60*s,DRK,8*s,(-90*s,70*s))+rr(30*s,60*s,DRK,8*s,(90*s,70*s))
def bed(s=1.0): return rr(600*s,140*s,"#5A6AC8",30*s,(0,40*s))+rr(170*s,90*s,WHT,40*s,(-180*s,-30*s))+rr(380*s,110*s,PUR,40*s,(90*s,-10*s))+ell(120*s,110*s,SKN,(-170*s,-90*s))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*55; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":ORG},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hplate",shape(plate(1.3)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1430]}],"expression":SHK}},pos=(W/2,1430))
layer("hhead",shape(head(1.25)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1020]},{"time":1.8,"value":[W/2,1020],"easing":"ease_in"},{"time":2.0,"value":[W/2,1230],"easing":{"kind":"cubic_bezier","control":[0.34,1.7,0.64,1]}},{"time":2.4,"value":[W/2,1120]}],"expression":SHK},"rotation":{"keyframes":[{"time":0,"value":-6,"easing":"ease_in_out"},{"time":0.9,"value":10,"easing":"ease_in_out"},{"time":1.8,"value":-4,"easing":"ease_in"},{"time":2.0,"value":25,"easing":"ease_out"},{"time":2.5,"value":12}]}},pos=(W/2,1020))
layer("flash2",{"kind":"color","color":"#000000"},2.0,2.6,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.6,"value":0}]}})
for k in range(3):
    layer(f"hz{k}",txt("Z",110+k*30,YEL,900,wrap=200),2.1+k*0.25,5.0,{"opacity":fadeio(2.9-k*0.25,0.1,0.3),"position":{"keyframes":[{"time":0,"value":[W/2+180,1000],"easing":"ease_out"},{"time":1.2,"value":[W/2+260+k*60,760-k*90]}]}},pos=(W/2+180,1000))
HT("ht1","POST-LUNCH CRASH",0,1.0,440,130,ORG)
HT("ht2","IS IT THE FOOD?",1.0,2.0,440,140,WHT)
HT("ht3","NOPE.",2.0,3.4,440,200,YEL,0.6)
HT("ht4","26-MINUTE FIX",3.4,5.0,440,140,CYN,0.3)
# ---- A 5-14 post-lunch dip ----
T_("a0","THE POST-LUNCH DIP",5.1,14.1,400,104,ORG,wrap=1000)
S_("abatt",batt(1.2),5.4,14.1,(W/2-220,960),{"scale":popin(8.7,0.3)})
layer("afill",shape(rr(220,400,GRN,20,(0,-200))),5.6,14.1,{"opacity":fadeio(8.5,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":3.5,"value":[1,0.25]}]}},pos=(W/2-220,960+200*1.0))
S_("aclock",clockf(0.85),6.0,14.1,(W/2+220,960),{"scale":popin(8.1,0.3)})
layer("ahr",shape(rr(16,90,DRK,8,(0,-45))),6.0,14.1,{"opacity":fadeio(8.1,0.3),"rotation":{"keyframes":[{"time":0,"value":30}]}},pos=(W/2+220,960))
layer("amn",shape(rr(10,125,ORG,5,(0,-62))),6.0,14.1,{"opacity":fadeio(8.1,0.3),"rotation":{"expression":"return 30+time*90"}},pos=(W/2+220,960))
T_("a1","early afternoon slump",7.2,14.1,1350,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","even if you SKIP lunch",9.6,14.1,1470,70,YEL,900,pop=False)
S_("askip",plate(0.6)+line([(-140,-60),(140,60)],RED,16)+line([(-140,60),(140,-60)],RED,16),10.0,14.1,(W/2,1660),{"scale":popin(4.1,0.3)})
# ---- B 14.2-24 sleep pressure vs clock ----
T_("b0","YOUR BODY CLOCK",14.3,24.1,400,110,CYN,wrap=1000)
S_("btank",G([{"type":"rect","size":[200,480],"roundness":30},{"type":"stroke","color":WHT,"width":12}]),14.6,24.1,(W/2-230,980),{"scale":popin(9.5,0.3)})
layer("bpres",shape(rr(180,460,PUR,24,(0,-230))),15.2,24.1,{"opacity":fadeio(8.9,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.05],"easing":"ease_in_out"},{"time":6,"value":[1,0.95]}]}},pos=(W/2-230,980+230))
T_("bl1","SLEEP PRESSURE",14.9,24.1,1290,40,PUR,900,x=W/2-230,pop=False,wrap=400)
S_("btank2",G([{"type":"rect","size":[200,480],"roundness":30},{"type":"stroke","color":WHT,"width":12}]),15.0,24.1,(W/2+230,980),{"scale":popin(9.1,0.3)})
layer("bwake",shape(rr(180,460,YEL,24,(0,-230))),15.2,24.1,{"opacity":fadeio(8.9,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.9]},{"time":4.6,"value":[1,0.9],"easing":"ease_in_out"},{"time":5.6,"value":[1,0.3]}]}},pos=(W/2+230,980+230))
T_("bl2","WAKE SIGNAL",15.3,24.1,1290,40,YEL,900,x=W/2+230,pop=False,wrap=400)
T_("b1","builds all day…",16.4,24.1,1420,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","afternoon: wake signal DIPS",20.4,24.1,1530,60,YEL,900,pop=False,wrap=1000)
T_("b3","→ pressure WINS",21.8,24.1,1660,84,PUR,900)
# ---- C 24.2-34 two windows graph ----
T_("c0","TWO SLEEPY WINDOWS",24.3,34.1,400,104,PUR,wrap=1000)
pts=[]
for i in range(49):
    h=i/2; a=1.0-0.9*math.exp(-((h-3.5)/2.2)**2)-0.35*math.exp(-((h-14.5)/1.5)**2)-0.9*math.exp(-((h-27.5)/2.2)**2)
    pts.append((-420+i*17.5,-a*300+150))
S_("caxes",line([(-440,170),(440,170)],GRY,6)+line([(-440,170),(-440,-180)],GRY,6),24.6,34.1,(W/2,960),{"scale":popin(9.5,0.3)})
layer("ccurve",shape(line(pts,CYN,14)),25.0,34.1,{"opacity":fadeio(9.1,0.3),"scale":{"keyframes":[{"time":0,"value":[0.02,1],"easing":"ease_out"},{"time":1.5,"value":[1,1]}]}},pos=(W/2,960))
T_("cl1","3 AM",26.6,34.1,1170,44,WHT,900,x=W/2-420+7*17.5,pop=False,wrap=200)
T_("cl2","~2 PM",27.6,34.1,1170,44,YEL,900,x=W/2-420+29*17.5,pop=False,wrap=200)
layer("cdot1",shape(ell(50,50,PUR,(0,0))),26.4,34.1,{"opacity":fadeio(7.7,0.2),"scale":{"expression":"local s=1+0.25*math.sin(time*6); return Vec.v2(s,s)"}},pos=(W/2-420+7*17.5,960+pts[7][1]))
layer("cdot2",shape(ell(50,50,YEL,(0,0))),27.4,34.1,{"opacity":fadeio(6.7,0.2),"scale":{"expression":"local s=1+0.25*math.sin(time*6); return Vec.v2(s,s)"}},pos=(W/2-420+29*17.5,960+pts[29][1]))
T_("c1","BIG one at night",28.0,34.1,1370,64,PUR,900,pop=False)
T_("c2","smaller one after lunch",29.6,34.1,1480,64,YEL,900,pop=False)
T_("c3","alertness over 24 hours",31.2,34.1,1600,44,GRY,800,pop=False)
# ---- D 34.2-45.6 food matters ----
T_("d0","But wait… FOOD STILL MATTERS",34.3,45.7,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
for k in range(5):
    S_(f"dlane{k}",rr(18,90,WHT,4,(0,0)),35.0,45.7,(W/2-150,700+k*160),{"scale":popin(10.7,0.3)})
    S_(f"dlane2{k}",rr(18,90,WHT,4,(0,0)),35.0,45.7,(W/2+150,700+k*160),{"scale":popin(10.7,0.3)})
layer("dcar",shape(car(1.0)),35.4,45.7,{"opacity":fadeio(10.3,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1000]}],"expression":"local d=math.max(0,time-2.4); return value+Vec.v2(math.sin(d*2.2)*math.min(1,d/1.5)*150,0)"},"rotation":{"expression":"local d=math.max(0,time-2.4); return math.cos(d*2.2)*math.min(1,d/1.5)*12"}},pos=(W/2,1000))
T_("d1","heavy lunch → more LANE DRIFTING",37.2,45.7,1410,58,RED,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("d2","driving simulator study",39.0,45.7,1520,44,GRY,800,pop=False)
T_("d3","bad night's sleep = WORSE dip",41.6,45.7,1650,62,ORG,900,pop=False,wrap=1000)
# ---- E 45.8-54.2 nap ----
T_("e0","THE FIX: A SHORT NAP",45.9,54.3,400,100,CYN,wrap=1000)
S_("ebed",bed(1.1),46.3,54.3,(W/2,900),{"scale":popin(8,0.3)})
for k in range(3):
    layer(f"ez{k}",txt("z",70+k*20,WHT,900,wrap=100),46.8+k*0.4,54.3,{"opacity":{"expression":f"local p=((time+{k*0.4})%1.8)/1.8; return 1-p"},"position":{"keyframes":[{"time":0,"value":[W/2-150,760]}],"expression":f"local p=((time+{k*0.4})%1.8)/1.8; return value+Vec.v2(p*120,-p*200)"}},pos=(W/2-150,760))
layer("e26",txt("26 MIN",150,WHT,900,wrap=1000),47.8,54.3,{"opacity":fadeio(6.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]}},pos=(W/2,1180))
T_("e1","NASA pilot study",48.6,54.3,1300,52,GRY,800,pop=False)
layer("e54",txt("+54%",190,GRN,900,wrap=1000),50.4,54.3,{"opacity":fadeio(3.9,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-4}]}},pos=(W/2,1480))
T_("e2","alertness (up to)",51.2,54.3,1650,56,WHT,900,pop=False)
# ---- OUT ----
T_("o1","Not your lunch…",54.5,60,470,100,WHT,wrap=1040)
T_("o2","YOUR CLOCK.",55.6,60,640,140,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,800,48,CYN,800,pop=False)
S_("oclock",clockf(1.1),54.8,60,(W/2,1300),{"scale":popin(5.2,0.3)})
layer("ohr",shape(rr(18,110,DRK,9,(0,-55))),54.8,60,{"opacity":fadeio(5.2,0.3),"rotation":{"keyframes":[{"time":0,"value":60}]}},pos=(W/2,1300))
layer("omn",shape(rr(12,160,ORG,6,(0,-80))),54.8,60,{"opacity":fadeio(5.2,0.3),"rotation":{"expression":"return time*120"}},pos=(W/2,1300))
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,):
        c["stroke"]={"width":3,"color":c["color"],"order":"fill-over-stroke"}

vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#16205A"},"layers":L}
json.dump(scene,open("ep56/scene.json","w")); print(len(L))
