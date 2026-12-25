import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/30dabc92-f251-4706-9997-da36a1344410.m4a"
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
NAVY="#1A0C04"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#8FE6FF"; GRY="#D8C8B4"; GRN="#5BE38A"; RED="#FF5A5A"; ORG="#FFA24D"; DRK="#1A0C04"; CRUST="#B8651E"; CRUMB="#F6DDAA"; STALE="#D8C9A8"; FRG="#DDE8F0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#24120A"},{"offset":0.6,"color":"#4E2814"},{"offset":1,"color":"#7A3E1E"}]}]}
layer("bg",bg,0,T)
random.seed(51)
for i in range(16):
    x=random.randint(30,1050); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"crb{i}",shape(ell(random.choice([10,14,18]),random.choice([10,14]),CRUMB,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.15*math.max(0,math.sin(time*1.1+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(8*math.sin(time*0.6+{ph:.2f}),12*math.sin(time*0.8+{ph:.2f}))"}},pos=(x,y))
def slice_(s=1.0,crumb=CRUMB,crust=CRUST):
    it=ell(260*s,200*s,crust,(-120*s,-150*s))+ell(260*s,200*s,crust,(120*s,-150*s))+rr(460*s,420*s,crust,40*s,(0,60*s))
    it+=ell(220*s,165*s,crumb,(-115*s,-140*s))+ell(220*s,165*s,crumb,(115*s,-140*s))+rr(420*s,385*s,crumb,30*s,(0,60*s))
    for (x,y,r) in [(-120,-120,22),(60,-90,16),(-40,40,18),(110,80,24),(-130,150,16),(30,180,14)]:
        it+=ell(r*s,r*s*0.8,"#E0BD80",(x*s,y*s))
    return it
def chain(aligned=False,n=6,s=1.0,c=YEL,seed=0):
    rnd=random.Random(seed); it=[]
    for k in range(n):
        if aligned: x=(k-n/2)*40*s; y=0
        else: x=(k-n/2)*36*s; y=rnd.uniform(-40,40)*s
        it+=ell(34*s,34*s,c,(x,y))
    return it
def fridge(s=1.0):
    return rr(380*s,620*s,FRG,40*s,(0,0))+rr(360*s,4*s,"#9AAABB",2,(0,-110*s))+rr(24*s,110*s,"#9AAABB",12*s,(140*s,-210*s))+rr(24*s,150*s,"#9AAABB",12*s,(140*s,60*s))
def oven(s=1.0):
    return rr(520*s,440*s,"#3A3A44",40*s,(0,0))+rr(420*s,260*s,"#1A1A20",24*s,(0,40*s))+rr(380*s,220*s,"#FF8A3C",20*s,(0,40*s),0.45)+rr(260*s,24*s,"#C0C0C8",12*s,(0,-130*s))+ell(36*s,36*s,"#C0C0C8",(-160*s,-180*s))+ell(36*s,36*s,"#C0C0C8",(160*s,-180*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1180)
layer("hsl",shape(slice_(1.25,STALE,"#9A5A22")),0,2.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"rotation":{"expression":"return 6*math.sin(time*4)"},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
layer("hknk",txt("KNOCK KNOCK",70,GRY,900,wrap=600),0.1,2.0,{"opacity":fadeio(1.9,0.05,0.1),"rotation":{"keyframes":[{"time":0,"value":-8}]}},pos=(W/2+220,1520))
layer("flash2",{"kind":"color","color":ORG},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for k,(dx,rot) in enumerate([(-1,-22),(1,18)]):
    clip=[{"type":"group","contents":list(reversed(slice_(1.25,STALE,"#9A5A22")))}]
    layer(f"hhalf{k}",shape(rr(300,700,STALE,30,(0,0))+rr(300,60,"#9A5A22",30,(0,-320))),2.0,5.0,{"opacity":fadeio(3,0.02,0.3),"position":{"keyframes":[{"time":0,"value":[CC[0]+dx*150,CC[1]],"easing":"ease_out"},{"time":0.5,"value":[CC[0]+dx*270,CC[1]+60]}]},"rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.5,"value":rot}]}},pos=(CC[0]+dx*150,CC[1]))
for i in range(12):
    a=i*0.52
    layer(f"hcr{i}",shape(rr(28,22,STALE,6,(0,0))),2.0,5.0,{"opacity":fadeio(3,0.02,0.3),"position":{"keyframes":[{"time":0,"value":list(CC),"easing":"ease_out"},{"time":0.9,"value":[CC[0]+math.cos(a)*330,CC[1]+math.sin(a)*330]}]},"rotation":{"expression":f"return time*{200+i*20}"}},pos=CC)
HT("ht1","STALE BREAD?",0,1.0,440,170,ORG)
HT("ht2","NOT DRY!",1.0,2.0,440,180,WHT)
HT("ht3","IT'S CRYSTALS",2.0,3.4,440,150,CYN)
HT("ht4","FRIDGE = WORSE",3.4,5.0,440,140,RED,0.3)
# ---- A 5-14 starch ----
T_("a0","IT'S ABOUT STARCH",5.1,14.1,400,110,YEL,wrap=1000)
S_("asl",slice_(1.0),5.4,14.1,(W/2,1000),{"scale":popin(8.7,0.3)})
for k in range(5):
    layer(f"ach{k}",shape(chain(False,6,1.0,YEL,k)),7.0+k*0.2,14.1,{"opacity":fadeio(7.1-k*0.2,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-150+(k%3)*150,860+k*70]}],"expression":f"return value+Vec.v2(20*math.sin(time*2+{k}),14*math.cos(time*2.4+{k}))"},"rotation":{"expression":f"return 25*math.sin(time*1.5+{k})"}},pos=(W/2-150+(k%3)*150,860+k*70))
for i in range(8):
    layer(f"adr{i}",shape(drop_ if False else ell(26,34,CYN,(0,0))),8.6+i*0.1,14.1,{"opacity":fadeio(5.5-i*0.1,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-300+i*85,1380]}],"expression":f"return value+Vec.v2(0,10*math.sin(time*3+{i}))"}},pos=(W/2-300+i*85,1380))
T_("a1","starch + WATER = soft & loose",9.4,14.1,1560,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","fresh from the oven",10.8,14.1,1670,48,GRY,800,pop=False)
# ---- B 14.2-24 crystals ----
T_("b0","IT COOLS → CRYSTALS",14.3,24.1,400,100,CYN,wrap=1000)
for k in range(5):
    y=820+k*80
    layer(f"bch{k}",shape(chain(False,6,1.1,YEL,k+10)),14.6+k*0.15,18.2,{"opacity":fadeio(3.6-k*0.15,0.2),"position":{"keyframes":[{"time":0,"value":[W/2+(k%2)*60-30,y+rnd_ if False else y]}]}},pos=(W/2+(k%2)*60-30,y))
    layer(f"bcx{k}",shape(chain(True,6,1.1,CYN,0)+[{"type":"group","contents":[{"type":"rect","size":[260,8],"position":[0,0]},{"type":"fill","color":CYN,"opacity":0.6}]}]),17.4+k*0.25,24.1,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.6,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[0.6,0.6],"easing":"ease_out"},{"time":0.6,"value":[1,1]}]}},pos=(W/2,y))
T_("b1","RETROGRADATION",18.6,24.1,1330,86,YEL,900,wrap=1040)
T_("b2","= hard, firm crumb",19.6,24.1,1450,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
S_("bbag",rr(300,200,"#C8E0F0",30,(0,0),0.35)+G([{"type":"rect","size":[300,200],"roundness":30},{"type":"stroke","color":WHT,"width":6}])+slice_(0.3,STALE),21.0,24.1,(W/2,1660),{"scale":popin(3.1,0.3)})
T_("b3","even in a sealed bag",21.2,24.1,1800,44,GRY,800,pop=False)
# ---- C 24.2-34 fridge ----
T_("c0","THE FRIDGE TRAP",24.3,34.1,400,110,RED)
S_("cfr",fridge(1.0),24.6,34.1,(W/2-230,1060),{"scale":popin(9.5,0.3)})
S_("cslF",slice_(0.35,STALE),25.4,34.1,(W/2-230,1150),{"scale":popin(8.7,0.3)})
T_("cfl","FRIDGE",25.0,34.1,700,60,CYN,900,x=W/2-230,pop=False,wrap=400)
S_("cct",rr(400,30,"#8A5A3A",10,(0,0)),25.8,34.1,(W/2+250,1300),{"scale":popin(8.3,0.3)})
S_("cslC",slice_(0.35),26.0,34.1,(W/2+250,1180),{"scale":popin(8.1,0.3)})
T_("ccl","COUNTER",25.6,34.1,700,60,ORG,900,x=W/2+250,pop=False,wrap=400)
T_("ct","fastest at fridge temp",27.0,34.1,1460,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
layer("c2x",txt("2× FASTER",160,YEL,900,wrap=1000),29.0,34.1,{"opacity":fadeio(5.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,1630))
T_("c3","stale (one test kitchen)",29.6,34.1,1770,44,GRY,800,pop=False)
# ---- D 34.2-44.5 freezer ----
T_("d0","But wait… USE THE FREEZER",34.3,44.6,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
T_("d1","fridge DOES slow mold",35.4,44.6,580,62,GRN,900,pop=False)
S_("dfz",rr(560,500,"#BFE7FF",40,(0,0),0.9)+G([{"type":"rect","size":[560,500],"roundness":40},{"type":"stroke","color":WHT,"width":10}]),37.0,44.6,(W/2,1050),{"scale":popin(7.6,0.3)})
S_("dsl",slice_(0.6),37.4,44.6,(W/2,1060),{"scale":popin(7.2,0.3)})
for k in range(6):
    a=k*1.047
    layer(f"dsn{k}",txt("*",110,WHT,900,wrap=100),38.0+k*0.1,44.6,{"opacity":fadeio(6.6-k*0.1,0.2),"rotation":{"expression":"return time*40"}},pos=(W/2+math.cos(a)*330,1050+math.sin(a)*290))
T_("d2","frozen water LOCKS the starch",39.6,44.6,1420,60,CYN,900,anim=[{"preset":"word_lift"}],pop=False)
T_("d3","staling nearly STOPS",41.0,44.6,1540,76,YEL,900,pop=False)
T_("d4","freeze slices, toast later",42.2,44.6,1660,48,GRY,800,pop=False)
# ---- E 44.7-53.5 reheat ----
T_("e0","ALREADY STALE? HEAT IT",44.8,53.6,400,92,ORG,wrap=1000)
S_("eov",oven(1.2),45.2,53.6,(W/2,1000),{"scale":popin(8.4,0.3)})
for i in range(4):
    layer(f"ehw{i}",shape(line([(0,0),(15,-40),(-10,-80),(10,-120)],ORG,10)),46.0,53.6,{"opacity":{"expression":f"local p=((time+{i*0.3})%1.2)/1.2; return math.sin(p*3.14)"},"position":{"keyframes":[{"time":0,"value":[W/2-180+i*120,700]}],"expression":f"local p=((time+{i*0.3})%1.2)/1.2; return value+Vec.v2(0,-p*60)"}},pos=(W/2-180+i*120,700))
T_("e1","heat LOOSENS the crystals",47.6,53.6,1400,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("e2","soft again…",49.2,53.6,1520,72,GRN,900,pop=False)
T_("e3","until it cools",50.4,53.6,1630,56,GRY,800,pop=False)
# ---- OUT ----
T_("o1","Bread gone hard?",53.8,60,470,84,WHT,wrap=1040)
T_("o2","It's CRYSTALS, not dry.",55.0,60,640,84,CYN,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,YEL,800,pop=False)
S_("osl",slice_(1.0,STALE,"#9A5A22"),54.2,60,(W/2,1320),{"scale":popin(5.8,0.3),"rotation":{"expression":"return 5*math.sin(time*2)"}})
for k in range(4):
    layer(f"ocx{k}",shape(chain(True,5,0.8,CYN,0)),55.0+k*0.2,60,{"opacity":fadeio(5-k*0.2,0.2)},pos=(W/2,1220+k*70))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#24120A"},"layers":L}
json.dump(scene,open("ep51/scene.json","w")); print(len(L))
