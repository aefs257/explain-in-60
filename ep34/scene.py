import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f8d30dd8-2c10-4823-9c17-639878b561f9.m4a"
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
NAVY="#04101E"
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

CYN="#4FE3FF"; YEL="#FFE14D"; WHT="#FFFFFF"; RED="#FF4D5E"; GRN="#4ADE80"; ORG="#FF9A3C"; PUR="#A78BFA"; GRY="#9FB2C8"; SKN="#F2C29B"; GLD="#E8B84A"; GLDD="#B8862A"; DK="#0E2440"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#163E66"},{"offset":1,"color":"#020611"}]}]}
layer("bg",bg,0,T)
random.seed(34)
for i in range(20):
    x=random.randint(10,1070); y=random.randint(260,1900); ph=random.uniform(0,6)
    layer(f"nr{i}",shape(ell(10,10,CYN,(0,0))),0,T,{"opacity":{"expression":f"return 0.12+0.35*math.max(0,math.sin(time*2.6+{ph:.2f}))"}},pos=(x,y))
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4,x=W/2,wrap=980):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}}
    if shake: cont["animations"]=[{"preset":"shake","params":{"intensity":shake}}]
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(x,y))
def finger(s=1.0): return rr(520*s,130*s,SKN,65*s,(0,0))+ell(90*s,70*s,"#F8DCC4",(200*s,-10*s),0.9)+rr(120*s,150*s,SKN,50*s,(-230*s,40*s))
def knob(s=1.0): return rr(120*s,420*s,"#8A96A8",30*s,(60*s,0))+ell(200*s,200*s,GLD,(0,0))+ell(140*s,140*s,"#F5D27A",(-14*s,-14*s),0.8)+ring(200*s,200*s,GLDD,8*s,(0,0))
def bolt(s=1.0,c=YEL): return path([(0,-60*s),(30*s,-60*s),(10*s,-10*s),(35*s,-10*s),(-15*s,60*s),(0,5*s),(-25*s,5*s)],c)
def zz(s=1.0,c=YEL,wd=8): return line([(-60*s,0),(-30*s,-25*s),(0,15*s),(30*s,-20*s),(60*s,5*s)],c,wd*s)
def star(r,c,pts=10,ir=0.45): return G([{"type":"polystar","starType":"star","points":pts,"outerRadius":r,"innerRadius":r*ir,"position":[0,0]},{"type":"fill","color":c}])
def minus(s=1.0,c=CYN): return ell(56*s,56*s,c,(0,0),0.9)+rr(30*s,8*s,NAVY,4*s,(0,0))
def keyshape(s=1.0): return ring(130*s,130*s,GLD,30*s,(-170*s,0))+rr(260*s,40*s,GLD,10*s,(10*s,0))+rr(30*s,60*s,GLD,6*s,(60*s,35*s))+rr(30*s,45*s,GLD,6*s,(110*s,28*s))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.5-math.abs(time-2.0))*44; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
KN=(W/2+300,1200)
# ---- HOOK ----
layer("pulse",{"kind":"color","color":"#4FE3FF"},0,5.0,{"opacity":{"expression":"local p=(time%0.5)/0.5; return 0.05+0.18*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.3,"value":0}]}})
layer("hknob",shape(knob(1.1)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(KN)}],"expression":SHK}},pos=KN)
layer("hfing",shape(finger(1.1)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2-420,1200],"easing":"ease_in"},{"time":2.0,"value":[KN[0]-360,1200],"easing":POP},{"time":2.3,"value":[KN[0]-460,1200]}],"expression":SHK}},pos=(W/2-420,1200))
for i in range(6):
    dx=random.randint(-260,200); dy=random.randint(-120,120)
    layer(f"hzz{i}",shape(zz(0.8)),0,2.0,{"opacity":{"expression":f"return math.max(0,math.sin(time*18+{i*1.3}))"},"position":{"keyframes":[{"time":0,"value":[W/2-420+dx,1200+dy],"easing":"ease_in"},{"time":2.0,"value":[KN[0]-360+dx,1200+dy]}]},"rotation":{"keyframes":[{"time":0,"value":random.randint(-40,40)}]}},pos=(W/2-420+dx,1200+dy))
layer("hspark",shape(star(260,YEL,12,0.3)+star(150,WHT,8,0.4)),2.0,3.0,{"opacity":fadeio(1.0,0.01,0.5),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.25,"value":[1.2,1.2]},{"time":1.0,"value":[0.8,0.8]}]},"rotation":{"expression":"return time*200"}},pos=(KN[0]-110,1190))
for i in range(8):
    a=math.radians(i*45)
    layer(f"hbl{i}",shape(bolt(1.2)),2.0,3.2,{"opacity":fadeio(1.2,0.01,0.4),"position":{"keyframes":[{"time":0,"value":[KN[0]-110,1190],"easing":"ease_out"},{"time":0.6,"value":[KN[0]-110+math.cos(a)*340,1190+math.sin(a)*300]}]},"rotation":{"keyframes":[{"time":0,"value":i*45}]}},pos=(KN[0]-110,1190))
layer("flash2",{"kind":"color","color":CYN},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.5,"value":0}]}})
vc="local t=math.min(1,time/1.9); t=1-(1-t)^2; local v=math.floor(35*t+0.5); return tostring(v)..',000 V'"
layer("hvolt",{"kind":"text","text":{"expression":vc},"font":{"family":"inter-variable","size":150,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},0,5.0,
    {"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"rotation":{"keyframes":[{"time":0,"value":-18,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.4,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.3,"value":[1,1]}],"expression":"local p=(time%0.25)/0.25; return value*(1+0.06*math.exp(-p*6))"}},pos=(W/2,800))
T_("hvn","up to — carpet, dry air",0.4,5.0,910,40,GRY,800,pop=False)
HT("ht1","THOUSANDS OF VOLTS?",0,1.0,440,124,YEL)
HT("ht2","ON YOUR BODY",1.0,2.0,440,140,CYN)
HT("ht3","ZAP!",2.0,3.4,440,220,WHT,0.6)
HT("ht4","THE FIX? 1 OBJECT →",3.4,5.0,440,124,GRN,0.3)
# ---- A 5-14 charging ----
T_("a0","CARPET + SHOES",5.1,14.1,400,100,PUR)
carpet=rr(1000,160,"#5B3E8A",20,(0,0))
for k in range(24): carpet+=line([(-480+k*41,-70),(-480+k*41,70)],"#4A2F75",10)
S_("acarp",carpet,5.3,14.1,(W/2,1560),{"scale":popin(8.8,0.4)})
fig=ell(140,140,"#C9D2F0",(0,-330))+rr(200,360,"#C9D2F0",90,(0,-60))+rr(70,280,"#C9D2F0",35,(-50,250))+rr(70,280,"#C9D2F0",35,(50,250))
layer("afig",shape(fig),5.4,14.1,{"opacity":fadeio(8.7,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1110]}],"expression":"return value+Vec.v2(120*math.sin(time*1.6),6*math.abs(math.sin(time*6)))"}},pos=(W/2,1110))
layer("ashoe",shape(rr(130,50,"#1A1A1A",20,(-50,0))+rr(130,50,"#1A1A1A",20,(50,0))),5.4,14.1,{"opacity":fadeio(8.7,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,1475]}],"expression":"return value+Vec.v2(120*math.sin(time*1.6),0)"}},pos=(W/2,1475))
for i in range(10):
    x0=random.randint(100,980)
    layer(f"ael{i}",shape(minus(0.9)),6.2+i*0.35,14.1,{"opacity":fadeio(7.9-i*0.35,0.1),"position":{"keyframes":[{"time":0,"value":[x0,1560],"easing":"ease_out"},{"time":0.7,"value":[W/2+random.randint(-70,70),1000+random.randint(-120,120)]}],"expression":"return value+Vec.v2(120*math.sin((time+%0.2f)*1.6)*math.min(1,time/0.7),0)"%(6.2+i*0.35-5.4)}},pos=(x0,1560))
T_("a1","shoes scrape off ELECTRONS",6.0,14.1,580,60,CYN,900,pop=False)
bat=rr(150,260,"#24324F",20,(0,0))+rr(60,24,"#9FB2C8",6,(0,-142))+G([{"type":"rect","size":[150,260],"roundness":20},{"type":"stroke","color":GRY,"width":8}])
S_("abat",bat,10.4,14.1,(W/2+380,820),{"scale":popin(3.7,0.3)})
layer("abatf",shape([{"type":"rect","size":[110,220],"position":[0,-110],"roundness":10},{"type":"fill","color":YEL}]),10.6,14.1,{"opacity":fadeio(3.5,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.05],"easing":"ease_out"},{"time":2.4,"value":[1,1]}]}},pos=(W/2+380,930))
T_("a2","a tiny battery",11.0,14.1,700,44,YEL,900,x=W/2+380,pop=False,wrap=300)
# ---- B 14.2-24 doorknob ----
T_("b0","THE DOORKNOB",14.3,24.1,400,100,GLD)
S_("bknob",knob(1.0),14.5,24.1,(W/2+300,1000),{"scale":popin(9.6,0.3)})
layer("bfing",shape(finger(1.0)),14.6,24.1,{"opacity":fadeio(9.5,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-500,1000],"easing":"ease_in"},{"time":2.0,"value":[W/2-120,1000],"easing":POP},{"time":2.3,"value":[W/2-200,1000]}]}},pos=(W/2-500,1000))
layer("bspark",shape(star(200,YEL,12,0.3)+star(110,WHT,8,0.4)),16.6,17.6,{"opacity":fadeio(1.0,0.01,0.5),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.25,"value":[1.1,1.1]},{"time":1.0,"value":[0.7,0.7]}]},"rotation":{"expression":"return time*200"}},pos=(W/2+180,990))
layer("bfl",{"kind":"color","color":WHT},16.6,16.9,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.3,"value":0}]}})
T_("b1","SNAP!",16.6,24.1,700,140,YEL,anim=[{"preset":"shake","params":{"intensity":0.4}}])
T_("b2","lasts a SPLIT SECOND",18.6,24.1,1300,62,CYN,900,pop=False)
T_("b3","stings… but usually harmless",20.6,24.1,1460,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 how much ----
T_("c0","HOW MUCH?",24.3,34.1,400,120,YEL)
T_("c1","walking on carpet",24.8,34.1,540,52,GRY,800,pop=False)
for i,(val,lbl,col,y,st) in enumerate([("35,000 V","DRY AIR",YEL,820,25.6),("1,500 V","HUMID AIR",CYN,1250,30.0)]):
    n=35000 if i==0 else 1500
    ex="local t=math.min(1,time/0.9); t=1-(1-t)^3; local v=math.floor(%d*t+0.5); local s=tostring(v); if v>=1000 then s=tostring(math.floor(v/1000))..','..string.format('%%03d',v%%1000) end; return s..' V'"%n
    layer(f"cv{i}",{"kind":"text","text":{"expression":ex},"font":{"family":"inter-variable","size":170 if i==0 else 130,"weight":900},"color":col,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},st,34.1,{"opacity":fadeio(34.1-st,0.1),"scale":popin(34.1-st,0.3),"rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.7,"value":0}]}},pos=(W/2,y))
    T_(f"cl{i}",lbl,st+0.3,34.1,y+130,56,WHT,900,pop=False)
S_("cdrop",ell(44,56,CYN,(0,10))+path([(-21,0),(21,0),(0,-38)],CYN),30.2,34.1,(W/2-190,1380),{"scale":popin(3.9,0.3)})
S_("csun",star(40,ORG,8,0.6),25.8,34.1,(W/2-190,950),{"scale":popin(8.3,0.3)})
T_("c2","(ESD Association figures)",31.6,34.1,1620,40,GRY,800,pop=False)
# ---- D 34.2-44.5 winter ----
T_("d0","But wait… WHY WINTER?",34.3,44.6,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
flake=[]
for k in range(6): flake+=grp(rr(18,240,WHT,9,(0,0))+rr(16,60,WHT,8,(-22,-80))+rr(16,60,WHT,8,(22,-80)),rot=k*60)
layer("dfl",shape(flake),35.0,39.6,{"opacity":fadeio(4.6,0.2),"scale":popin(4.6,0.3),"rotation":{"expression":"return time*20"}},pos=(W/2-250,850))
T_("d1","cold air = LESS moisture",35.6,39.6,1140,56,CYN,900,pop=False)
heater=rr(300,220,"#5A6680",20,(0,0))
for k in range(5): heater+=rr(30,180,"#7E8AA6",10,(-110+k*55,0))
S_("dheat",heater,36.4,39.6,(W/2+250,870),{"scale":popin(3.2,0.3)})
for k in range(3):
    layer(f"dhw{k}",shape(line([(0,0),(15,-30),(0,-60),(15,-90)],ORG,8)),36.8,39.6,{"opacity":{"expression":f"return 0.4+0.6*math.max(0,math.sin(time*5+{k}))"}},pos=(W/2+180+k*70,730))
T_("d2","heaters dry it MORE",37.2,39.6,1280,52,ORG,900,pop=False)
T_("d3","HUMID AIR:",39.8,44.6,620,64,CYN,900)
S_("dsurf",rr(800,60,"#3A4A66",10,(0,0))+rr(800,22,CYN,8,(0,-38),0.6),40.0,44.6,(W/2,1050),{"scale":popin(4.6,0.3)})
T_("d4","thin water film",40.4,44.6,1150,44,CYN,800,pop=False)
for i in range(5):
    layer(f"dm{i}",shape(minus(0.8)),40.6+i*0.3,44.6,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.2,"value":1},{"time":1.4,"value":1},{"time":2.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":[W/2-300+i*60,990],"easing":"ease_in"},{"time":2.0,"value":[W/2+450,990]}]}},pos=(W/2-300+i*60,990))
T_("d5","…leaks your charge away",41.4,44.6,1320,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
T_("d6","dry air? It stays ON YOU",42.8,44.6,1500,56,YEL,900,pop=False)
# ---- E 44.7-53.5 fix ----
T_("e0","THE FIX",44.8,53.6,400,120,GRN)
S_("eknob",knob(0.9),45.0,53.6,(W/2+300,960),{"scale":popin(8.6,0.3)})
layer("ekey",shape(keyshape(1.1)),45.2,53.6,{"opacity":fadeio(8.4,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-460,960],"easing":"ease_in"},{"time":1.8,"value":[W/2-10,960],"easing":POP},{"time":2.1,"value":[W/2-80,960]}]}},pos=(W/2-460,960))
layer("espark",shape(star(140,YEL,12,0.3)+star(80,WHT,8,0.4)),47.0,48.0,{"opacity":fadeio(1.0,0.01,0.5),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.25,"value":[1.1,1.1]},{"time":1.0,"value":[0.7,0.7]}]},"rotation":{"expression":"return time*200"}},pos=(W/2+190,960))
T_("e1","hold a KEY, touch metal first",45.6,53.6,620,60,WHT,900,pop=False)
T_("e2","spark hits the KEY, not your finger",47.6,53.6,1220,54,YEL,900,pop=False)
hum=rr(200,260,"#E6EEF5",40,(0,0))+rr(80,30,"#9FB2C8",10,(0,-145))
S_("ehum",hum,49.8,53.6,(W/2,1500),{"scale":popin(3.8,0.3)})
for k in range(4):
    layer(f"emist{k}",shape(ell(60,40,WHT,(0,0),0.5)),50.0+k*0.3,53.6,{"opacity":{"expression":f"return 0.5*math.max(0,math.sin(time*2+{k}))"},"position":{"keyframes":[{"time":0,"value":[W/2,1350]}],"expression":f"return value+Vec.v2(20*math.sin(time*2+{k}),-((time*60+{k*30})%120))"}},pos=(W/2,1350))
T_("e3","+ a humidifier helps",50.0,53.6,1720,52,CYN,900,pop=False)
# ---- OUT ----
T_("o1","Right now, you might be carrying",53.8,60,540,56,WHT,wrap=1040)
T_("o2","THOUSANDS OF VOLTS",54.4,60,720,100,YEL,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("o3","Grab your keys.",55.4,60,900,72,GRN)
T_("o4","Follow Explain in 60",56.0,60,1030,48,CYN,800,pop=False)
layer("okey",shape(keyshape(1.2)),56.2,60,{"opacity":fadeio(3.8,0.2),"scale":popin(3.8,0.3),"rotation":{"expression":"return 8*math.sin(time*3)"}},pos=(W/2+40,1400))
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#020611"},"layers":L}
json.dump(scene,open("ep34/scene.json","w")); print(len(L))
