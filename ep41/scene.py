import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f37c5a5c-a3b9-48ac-8ec5-30a1efdbadd5.m4a"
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
NAVY="#120830"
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

GLD="#FFD23F"; RED="#FF4D5E"; WHT="#FFFFFF"; PUR="#B79BFF"; GRY="#BDB3D9"; GRN="#5BE38A"; CRM="#FFF1C2"; PNK="#FF7FC8"; CYN="#6FE7FF"; DRK="#1A0E3A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#3A1F7A"},{"offset":1,"color":"#0C0624"}]}]}
layer("bg",bg,0,T)
random.seed(41)
for i in range(18):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"spk{i}",shape(ell(10,10,GLD,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def cup(s=1.0):
    w1,w2,h=180*s,130*s,240*s
    it=[]
    for k in range(5):
        x0=-w1/2+k*w1/5; x1=-w2/2+k*w2/5
        it+=path([(x0,-h/2),(x0+w1/5,-h/2),(x1+w2/5,h/2),(x1,h/2)],RED if k%2==0 else WHT)
    for i,(x,y) in enumerate([(-60,-140),(-20,-160),(25,-150),(65,-138),(-40,-120),(10,-125),(50,-118),(0,-175),(-75,-118),(78,-115)]):
        it=ell(56*s,48*s,CRM,(x*s,y*s))+it
    return it
def tag(txt_,c=GLD,w=200): return rr(w,80,c,20,(0,0))
def mag(s=1.0,c=PUR,lbl=""):
    return rr(220*s,300*s,c,16*s,(0,0))+rr(180*s,40*s,WHT,8*s,(0,-110*s))+rr(180*s,140*s,"#00000033"[:7],10*s,(0,20*s),0.25)
def hand(s=1.0): return rr(70*s,200*s,"#F2C29B",35*s,(0,-60*s))+rr(170*s,150*s,"#F2C29B",50*s,(-30*s,70*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
CX=[W/2-330,W/2-30,W/2+290]; SZ=[0.75,1.0,1.3]; CY=1250
# ---- HOOK ----
layer("pulse",{"kind":"color","color":GLD},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.04+0.14*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
for i in range(3):
    an={"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[CX[i],CY]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}}
    if i==1:
        an["position"]={"keyframes":[{"time":0,"value":[CX[1],CY]},{"time":2.0,"value":[CX[1],CY],"easing":"ease_in"},{"time":2.6,"value":[CX[1],CY+700]}],"expression":SHK}
        an["rotation"]={"keyframes":[{"time":2.0,"value":0,"easing":"ease_in"},{"time":2.6,"value":70}]}
    if i==2: an["scale"]={"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}],"expression":"return value*(1+0.05*math.sin(time*8))"}
    layer(f"hcup{i}",shape(cup(SZ[i])),0,5.0,an,pos=(CX[i],CY))
    T_(f"hl{i}","SML"[i],0.0,5.0 if i!=1 else 2.0,CY+230,64,GLD if i==2 else GRY,900,x=CX[i],pop=False,wrap=200)
layer("hglow",shape(ring(420,420,GLD,12,(0,0))),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":0.9}]},"scale":{"expression":"return Vec.v2(1+0.08*math.sin(time*8),1+0.08*math.sin(time*8))"}},pos=(CX[2],CY-30))
layer("flash2",{"kind":"color","color":RED},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hstamp",txt("DECOY",110,RED,900,wrap=600),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"scale":{"keyframes":[{"time":0,"value":[2.5,2.5],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-14}]}},pos=(CX[1],CY-60))
HT("ht1","YOU PICKED LARGE?",0,1.0,440,124,GLD)
HT("ht2","THAT WAS THE PLAN",1.0,2.0,440,124,WHT)
HT("ht3","THE MEDIUM = BAIT",2.0,3.4,440,124,RED)
HT("ht4","1 QUESTION FIX →",3.4,5.0,440,120,GRN,0.3)
# ---- A 5-14 menu ----
T_("a0","THE MENU",5.1,14.1,400,110,GLD)
for i,(p,t0) in enumerate([("$3",6.2),("$6.50",7.5),("$7",8.9)]):
    S_(f"acup{i}",cup(SZ[i]),t0-0.3,14.1,(CX[i],1050),{"scale":popin(14.1-t0+0.3,0.3)})
    layer(f"ap{i}",txt(p,80,GLD,900,wrap=300),t0,14.1,{"opacity":fadeio(14.1-t0,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]}]}},pos=(CX[i],1330))
T_("anote","(example prices)",9.6,14.1,1440,40,GRY,800,pop=False)
S_("aring",ring(330,330,RED,10,(0,0)),11.2,14.1,(CX[1],1050),{"scale":popin(2.9,0.3)})
T_("adec","DECOY",11.4,14.1,1590,96,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}])
# ---- B 14.2-24 compare ----
T_("b0","LARGE = A STEAL?",14.3,24.1,400,104,GLD)
for k,i in enumerate([1,2]):
    x=W/2-230+k*460
    S_(f"bcup{k}",cup(SZ[i]*1.1),14.6+k*0.4,24.1,(x,940),{"scale":popin(9.5-k*0.4,0.3)})
    T_(f"bp{k}",["$6.50","$7"][k],15.0+k*0.4,24.1,1250,84,GLD,x=x,wrap=320)
T_("bvs","vs",15.6,24.1,950,70,GRY,900,pop=False)
layer("b50",txt("+50¢",120,GRN,900,wrap=500),16.8,24.1,{"opacity":fadeio(7.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-180,"easing":"ease_out"},{"time":0.6,"value":-8}]}},pos=(W/2+230,1420))
T_("b1","your brain COMPARES",19.0,24.1,1600,72,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","…the big one wins",20.4,24.1,1720,62,GLD,900,pop=False)
# ---- C 24.2-34 magazine test ----
T_("c0","ONE CLASS TEST",24.3,34.1,400,104,CYN)
S_("cm1",mag(1.0,CYN),24.6,34.1,(W/2-260,860),{"scale":popin(9.5,0.3)})
S_("cm3",mag(1.0,GLD),24.9,34.1,(W/2+260,860),{"scale":popin(9.2,0.3)})
T_("cml1","cheap deal",25.0,34.1,1070,46,CYN,900,x=W/2-260,pop=False,wrap=380)
T_("cml3","pricey deal",25.2,34.1,1070,46,GLD,900,x=W/2+260,pop=False,wrap=380)
layer("c68",txt("68%",120,CYN,900,wrap=400),26.6,30.6,{"opacity":fadeio(4,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-200,"easing":"ease_out"},{"time":0.6,"value":-6}]}},pos=(W/2-260,1270))
S_("cm2",mag(0.8,GRY),30.6,34.1,(W/2-260,1270),{"scale":popin(3.5,0.3),"rotation":{"keyframes":[{"time":0,"value":8}]}})
T_("cm2l","+ useless 3rd option",30.6,34.1,1470,50,GRY,900,pop=False)
layer("c84",txt("84%",150,GLD,900,wrap=400),31.0,34.1,{"opacity":fadeio(3.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-220,"easing":"ease_out"},{"time":0.6,"value":6}]}},pos=(W/2+260,1270))
T_("c1","went PRICEY",31.6,34.1,1640,80,GLD,anim=[{"preset":"shake","params":{"intensity":0.3}}])
# ---- D 34.2-44.5 nobody picked it ----
T_("d0","But wait… NOBODY PICKED IT",34.3,44.6,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=980)
S_("dmag",mag(1.2,GRY),35.0,44.6,(W/2,900),{"scale":popin(9.6,0.3)})
layer("d0p",txt("0%",200,RED,900,wrap=500),36.0,44.6,{"opacity":fadeio(8.6,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-240,"easing":"ease_out"},{"time":0.6,"value":0}]}},pos=(W/2,900))
T_("d1","just there to make another deal look good",38.0,44.6,1240,56,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("d2","…and it doesn't ALWAYS work",41.6,44.6,1460,66,CYN,anim=[{"preset":"shake","params":{"intensity":0.2}}])
# ---- E 44.7-53.5 the question ----
T_("e0","THE 1 QUESTION",44.8,53.6,400,110,GRN)
S_("ebub",rr(940,300,WHT,70,(0,0))+path([(-200,140),(-100,140),(-230,260)],WHT),45.3,53.6,(W/2,720),{"scale":popin(8.3,0.3)})
layer("etx",{"kind":"text","text":"Would I still buy this without the middle option?","font":{"family":"inter-variable","size":62,"weight":900},"color":DRK,"alignment":"center","wrapWidth":860,"verticalAlign":"center","animations":[{"preset":"word_lift"}]},45.7,53.6,{"opacity":fadeio(7.9,0.2)},pos=(W/2,720))
for i in range(3): S_(f"ecup{i}",cup(SZ[i]),46.4,53.6,(CX[i],1260),{"scale":popin(7.2,0.3)})
layer("ehand",shape(hand(1.2)),49.0,53.6,{"opacity":fadeio(4.6,0.1),"position":{"keyframes":[{"time":0,"value":[CX[1],1900],"easing":"ease_out"},{"time":0.5,"value":[CX[1],1290]}]}},pos=(CX[1],1290))
T_("e1","COVER the decoy",50.2,53.6,1620,80,GLD,anim=[{"preset":"shake","params":{"intensity":0.25}}])
# ---- OUT ----
T_("o1","Next time you pick the large…",53.8,60,500,70,WHT,wrap=1040)
T_("o2","was that the PLAN?",55.0,60,660,100,GLD,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,CYN,800,pop=False)
for i in range(3): S_(f"ocup{i}",cup(SZ[i]),54.4+i*0.2,60,(CX[i],1300),{"scale":popin(5.6-i*0.2,0.3)})
layer("oring",shape(ring(420,420,GLD,12,(0,0))),55.2,60,{"opacity":fadeio(4.8,0.2),"scale":{"expression":"return Vec.v2(1+0.08*math.sin(time*8),1+0.08*math.sin(time*8))"}},pos=(CX[2],1270))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0C0624"},"layers":L}
json.dump(scene,open("ep41/scene.json","w")); print(len(L))
