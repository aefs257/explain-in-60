import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/44c60388-3a08-45f3-ad9d-3199a1abcd8c.m4a"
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
NAVY="#0A1C06"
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

RED="#FF3B3B"; ORG="#FF9A3C"; YEL="#FFE14D"; WHT="#FFFFFF"; GRN="#4ADE80"; GRD="#2E9E4F"; CYN="#6FE7FF"; BLU="#7FB8FF"; PNK="#FF8FB0"; GRY="#B9C9B5"; DRK="#3A0A0A"; CRM="#FFF6E5"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#1E4A1A"},{"offset":1,"color":"#051203"}]}]}
layer("bg",bg,0,T)
random.seed(44)
for i in range(18):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"emb{i}",shape(ell(12,12,ORG,(0,0))),0,T,{"opacity":{"expression":f"return 0.1+0.3*math.max(0,math.sin(time*2.0+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return Vec.v2({x},({y}-time*40)%1700+250)"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def chili(s=1.0):
    return path([(-160*s,-40*s),(-60*s,-80*s),(80*s,-60*s),(180*s,20*s),(220*s,120*s),(150*s,40*s),(40*s,10*s),(-120*s,30*s)],RED)+path([(-150*s,-60*s),(-210*s,-110*s),(-190*s,-50*s),(-140*s,0)],GRD)+ell(90*s,24*s,"#FF8A8A",(-20*s,-50*s),0.6)
def flame(s=1.0): return path([(0,-200*s),(-110*s,40*s),(-80*s,140*s),(0,180*s),(80*s,140*s),(110*s,40*s)],ORG)+path([(0,-60*s),(-55*s,80*s),(0,150*s),(55*s,80*s)],YEL)
def mouth(s=1.0): return ell(460*s,300*s,DRK,(0,0))+rr(360*s,50*s,WHT,20*s,(0,-110*s))+ell(300*s,160*s,PNK,(0,70*s))
def receptor(s=1.0,c=CYN): return line([(0,60*s),(0,0),(-40*s,-50*s)],c,14*s)+line([(0,0),(40*s,-50*s)],c,14*s)
def glass(s=1.0): return rr(220*s,320*s,"#CFEBFF",24*s,(0,0),0.6)+rr(200*s,200*s,"#8FD0FF",20*s,(0,50*s),0.8)+G([{"type":"rect","size":[220*s,320*s],"roundness":24*s},{"type":"stroke","color":WHT,"width":8*s}])
def carton(s=1.0): return rr(220*s,300*s,WHT,12*s,(0,40*s))+path([(-110*s,-110*s),(110*s,-110*s),(0,-200*s)],BLU)+rr(160*s,60*s,BLU,10*s,(0,40*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK ----
layer("pulse",{"kind":"color","color":RED},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.06+0.16*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
MC=(W/2,1180)
layer("hmouth",shape(mouth(1.3)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(MC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=MC)
for i,(dx,ph) in enumerate([(-200,0),(0,1.3),(200,2.6)]):
    layer(f"hfl{i}",shape(flame(0.9 if i!=1 else 1.2)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[MC[0]+dx,MC[1]-280]}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":2.0,"value":[1,1],"easing":POP},{"time":2.3,"value":[1.4,1.4]}],"expression":f"return value*Vec.v2(1+0.08*math.sin(time*16+{ph}),1+0.12*math.sin(time*13+{ph}))"}},pos=(MC[0]+dx,MC[1]-280))
layer("hchili",shape(chili(1.0)),0,2.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":1.95,"value":1},{"time":2.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2+280,1620]}],"expression":"return value+Vec.v2(10*math.sin(time*12),0)"},"rotation":{"expression":"return -20+10*math.sin(time*8)"}},pos=(W/2+280,1620))
layer("flash2",{"kind":"color","color":ORG},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hfake",txt("FAKE!",150,YEL,900,wrap=600),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"rotation":{"keyframes":[{"time":0,"value":-12}]},"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]}},pos=(W/2,1620))
HT("ht1","ON FIRE?",0,1.0,440,170,RED)
HT("ht2","NOPE…",1.0,2.0,440,170,WHT)
HT("ht3","IT'S FOOLED!",2.0,3.4,440,150,YEL)
HT("ht4","WATER WON'T SAVE YOU",3.4,5.0,440,110,CYN,0.3)
# ---- A 5-14 capsaicin + TRPV1 ----
T_("a0","CAPSAICIN",5.1,14.1,400,120,RED)
S_("achili",chili(1.5),5.3,14.1,(W/2-40,800),{"scale":popin(8.8,0.3),"rotation":{"expression":"return 6*math.sin(time*3)"}})
S_("atongue",rr(900,260,PNK,120,(0,0)),8.0,14.1,(W/2,1360),{"scale":popin(6.1,0.3)})
for i in range(5):
    x=W/2-320+i*160
    S_(f"ar{i}",receptor(1.2),8.4+i*0.1,14.1,(x,1300),{"scale":popin(5.7-i*0.1,0.3)})
    layer(f"acap{i}",shape(ell(46,46,RED,(0,0))),9.6+i*0.15,14.1,{"opacity":fadeio(4.5-i*0.15,0.1),"position":{"keyframes":[{"time":0,"value":[x,950],"easing":"ease_in"},{"time":0.6,"value":[x,1236]}]}},pos=(x,1236))
T_("a1","the HEAT sensor",10.6,14.1,1560,70,CYN,900,pop=False)
layer("atr",txt("TRPV1",120,YEL,900,wrap=600),11.4,14.1,{"opacity":fadeio(2.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-200,"easing":"ease_out"},{"time":0.6,"value":0}]}},pos=(W/2,1720))
# ---- B 14.2-24 false alarm ----
T_("b0","HEAT ALARM",14.3,24.1,400,120,ORG)
T_("b0b","…with NO real heat",14.8,24.1,520,64,WHT,900,pop=False)
layer("balarm",shape(ell(300,300,RED,(0,0))+ring(300,300,WHT,12,(0,0))),15.0,24.1,{"opacity":fadeio(9.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]}],"expression":"local p=(time%0.5)/0.5; return value*(1+0.12*math.exp(-p*6))"}},pos=(W/2,880))
T_("bal","!",15.2,24.1,880,200,WHT,pop=False)
for i in range(4):
    x=W/2-320+i*210
    layer(f"bsw{i}",shape(path([(0,-50),(-30,10),(30,10)],CYN)+ell(60,60,CYN,(0,15))),18.0+i*0.2,24.1,{"opacity":fadeio(6.1-i*0.2,0.1),"position":{"keyframes":[{"time":0,"value":[x,1180],"easing":"ease_in"},{"time":1.5,"value":[x,1320]}]}},pos=(x,1180))
T_("b1","SWEAT to cool down",18.2,24.1,1440,70,CYN,900,pop=False)
T_("b2","+ runny NOSE",20.4,24.1,1580,76,YEL,anim=[{"preset":"shake","params":{"intensity":0.25}}])
# ---- C 24.2-34 water fails ----
T_("c0","WATER? NOPE.",24.3,34.1,400,120,CYN)
S_("cgl",glass(1.4),24.6,34.1,(W/2-260,880),{"scale":popin(9.5,0.3)})
T_("c1","capsaicin doesn't dissolve in water",25.6,34.1,1180,56,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
S_("cmouth",mouth(1.0),27.0,34.1,(W/2,1480),{"scale":popin(7.1,0.3)})
random.seed(441)
for i in range(10):
    a=random.uniform(0,6.28); r=random.randint(60,180)
    layer(f"cd{i}",shape(ell(36,36,RED,(0,0))),28.0,34.1,{"opacity":fadeio(6.1,0.2),"position":{"keyframes":[{"time":0,"value":[W/2,1500],"easing":"ease_out"},{"time":1.5,"value":[W/2+math.cos(a)*r,1500+math.sin(a)*r*0.5]}]}},pos=(W/2,1500))
T_("c2","…just SPREADS it around",29.6,34.1,1720,70,RED,anim=[{"preset":"shake","params":{"intensity":0.25}}])
S_("cx",line([(-110,-110),(110,110)],RED,22)+line([(-110,110),(110,-110)],RED,22),26.4,34.1,(W/2+240,880),{"scale":popin(7.7,0.3)})
# ---- D 34.2-44.5 milk ----
T_("d0","But wait… MILK WORKS",34.3,44.6,400,96,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dmilk",carton(1.3),35.0,44.6,(W/2-280,920),{"scale":popin(9.6,0.3),"rotation":{"expression":"return 5*math.sin(time*3)"}})
layer("dcas",txt("CASEIN",110,CRM,900,wrap=600),36.6,44.6,{"opacity":fadeio(8,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-200,"easing":"ease_out"},{"time":0.6,"value":0}]}},pos=(W/2+200,860))
T_("dcl","a dairy protein",37.0,44.6,960,48,GRY,800,x=W/2+200,pop=False,wrap=500)
CC=(W/2,1380)
S_("dcap",ell(90,90,RED,(0,0)),38.2,44.6,CC,{"scale":popin(6.4,0.3)})
for i in range(6):
    a=i*math.pi/3
    layer(f"dc{i}",shape(ell(70,70,CRM,(0,0))),38.8+i*0.1,44.6,{"opacity":fadeio(5.8-i*0.1,0.1),"position":{"keyframes":[{"time":0,"value":[CC[0]+math.cos(a)*400,CC[1]+math.sin(a)*300],"easing":"ease_out"},{"time":0.8,"value":[CC[0]+math.cos(a)*80,CC[1]+math.sin(a)*80]}]}},pos=(CC[0],CC[1]))
layer("dwash",shape(ell(10,10,WHT,(0,0))),41.0,44.6,{"opacity":{"keyframes":[{"time":0,"value":0}]}},pos=CC)
T_("d1","grabs it + washes it away",40.4,44.6,1620,64,GRN,900,anim=[{"preset":"word_lift"}],pop=False)
T_("d2","like soap on grease",41.6,44.6,1720,50,GRY,800,pop=False)
# ---- E 44.7-53.5 sugar + tolerance ----
T_("e0","NO MILK?",44.8,53.6,400,120,YEL)
S_("esug",rr(200,200,WHT,24,(0,0))+rr(200,200,"#E8EEF5",24,(20,20),0.5)+rr(200,200,WHT,24,(0,0)),45.4,53.6,(W/2-260,830),{"scale":popin(8.2,0.3),"rotation":{"expression":"return 8*math.sin(time*4)"}})
T_("e1","a sugary drink\nmight help",45.8,53.6,840,62,WHT,900,x=W/2+200,pop=False,wrap=520)
for i,(sz,c) in enumerate([(1.3,RED),(1.0,ORG),(0.7,YEL),(0.45,"#FFF3B0")]):
    S_(f"efl{i}",flame(sz*0.7),48.6+i*0.5,53.6,(W/2-330+i*220,1380),{"scale":popin(5-i*0.5,0.3)})
T_("e2","eat more spice → may burn LESS",50.0,53.6,1650,62,GRN,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Mouth burning? Remember…",53.8,60,500,74,WHT,wrap=1040)
T_("o2","It's not on fire.",54.8,60,650,96,RED,wrap=1040)
T_("o3","It's FOOLED.",55.8,60,790,120,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.6,60,930,48,CYN,800,pop=False)
S_("ochili",chili(1.2),54.4,60,(W/2-200,1380),{"scale":popin(5.6,0.3),"rotation":{"expression":"return 8*math.sin(time*4)"}})
S_("omilk",carton(0.9),55.0,60,(W/2+260,1380),{"scale":popin(5,0.3)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#051203"},"layers":L}
json.dump(scene,open("ep44/scene.json","w")); print(len(L))
