import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/1512f793-6c84-4488-ac5c-7deb2e09ab2e.m4a"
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
NAVY="#0A2530"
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

AQ="#7FE3F0"; AQD="#1C6E80"; BULB="#FFE066"; BULBO="#FFB703"; PINK="#FF8FB1"; GRN="#4ADE80"; RED="#FF4D5E"; WHT="#FFFFFF"; GRY="#9AA7B0"; YEL="#FFD34D"; LAV="#C9B8F0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1F6F80"},{"offset":0.6,"color":"#0F3F4C"},{"offset":1,"color":"#061B22"}]}]}
layer("bg",bg,0,T)
tl=[]
for i in range(1,8): tl+=line([(i*135-W/2,-H/2),(i*135-W/2,H/2)],"#FFFFFF",3)
for j in range(1,15): tl+=line([(-W/2,j*135-H/2),(W/2,j*135-H/2)],"#FFFFFF",3)
layer("tiles",{"kind":"shape","items":[{"type":"group","contents":list(reversed(tl)),"opacity":0.06}]},0,T)
random.seed(18)
for i in range(16):
    x=random.randint(20,1060); off=random.uniform(0,20); sz=random.choice([14,22,30])
    layer(f"foam{i}",shape(ring(sz,sz,"#FFFFFF",3,(0,0),0.4)),0,T,{"position":{"expression":f"return Vec.v2({x}+14*math.sin(time*0.9+{i}), 1950-((time+{off:.2f})*45)%1700)"}},pos=(x,900))
def showerhead(): return rr(24,140,GRY,12,(0,-80))+rr(140,24,GRY,12,(-60,-140))+ell(240,70,"#C7D2DA",(0,10))+rr(240,20,"#8FA0AC",10,(0,36))
def drops(pfx,s,e,cx,top,bot,n=14,col=AQ):
    random.seed(len(pfx)*7)
    d=snap(e)-snap(s)
    for i in range(n):
        x=cx-100+random.randint(0,200); off=random.uniform(0,1); sp=random.uniform(900,1300); spread=(x-cx)*random.uniform(0.6,1.6)
        layer(f"{pfx}{i}",shape(rr(8,38,col,4,(0,0),0.8)),s,e,{"opacity":fadeio(d,0.2),"position":{"expression":f"local u=((time*{sp/(bot-top):.3f})+{off:.2f})%1; return Vec.v2({x}+{spread:.1f}*u, {top}+u*{bot-top})"}},pos=(x,top))
def bulb(on=True):
    c=BULB if on else "#D9DEE2"
    return (ell(300,300,c,(0,0),0.25 if on else 0)+ell(230,230,c,(0,0))+rr(110,70,c,20,(0,110))+rr(100,90,GRY,14,(0,170))+line([(-40,190),(40,190)],"#6E7B84",8)+line([(-40,160),(40,160)],"#6E7B84",8)
            +line([(-30,60),(-20,-10),(0,20),(20,-10),(30,60)],"#C98A00",8)+ell(50,70,"#FFFFFF",(-60,-50),0.6))
def brain(c=PINK): return ell(300,240,c,(0,0))+ell(200,170,c,(-90,-40))+ell(200,170,c,(90,-40))+ell(180,150,c,(-80,60))+ell(180,150,c,(80,60))+line([(0,-120),(10,-40),(-10,40),(0,110)],"#D9668C",8)+line([(-130,-20),(-60,0),(-90,50)],"#D9668C",6)+line([(130,-20),(60,0),(90,50)],"#D9668C",6)
def phone(): return rr(150,280,"#1A1F2B",28,(0,0))+rr(130,240,"#2E6F9E",20,(0,6))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*34; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#B07A00"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.08+0.25*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":BULB},2.5,3.1,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.6,"value":0}]}})
S_("hsh",showerhead(),0,5.0,(W/2,330),fi=0.01)
drops("hdr",0.05,5.0,W/2,380,1080,18)
BP=(W/2,740)
layer("hbulb",shape(bulb(False)),0,2.5,{"opacity":fadeio(2.5,0.01,0.02),"position":{"keyframes":[{"time":0,"value":[W/2,-200],"easing":"ease_in"},{"time":0.45,"value":list(BP),"easing":{"kind":"cubic_bezier","control":[0.3,1.6,0.6,1]}},{"time":0.7,"value":list(BP)}],"expression":SHK},
    "rotation":{"expression":"return 8*math.sin(time*7)*math.exp(-time*0.8)"}},pos=BP)
layer("hbulb2",shape(bulb(True)),2.5,5.0,{"opacity":fadeio(2.5,0.01),"scale":{"keyframes":[{"time":0,"value":[1.4,1.4],"easing":POP},{"time":0.3,"value":[1,1]}],"expression":"return value*(1+0.04*math.sin(time*10))"},"position":{"keyframes":[{"time":0,"value":list(BP)}],"expression":SHK}},pos=BP)
layer("hburst",shape(G([{"type":"polystar","starType":"star","points":14,"outerRadius":300,"innerRadius":200},{"type":"fill","color":BULB,"opacity":0.5}])),2.5,5.0,{"opacity":fadeio(2.5,0.02),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.3,"value":[1,1]}]},"rotation":{"expression":"return time*30"}},pos=BP)
L.insert(len(L)-2,L.pop())
for i in range(8):
    a=math.radians(i*45); dx=math.cos(a)*420; dy=math.sin(a)*420
    layer(f"hsh{i}",shape(path([(0,-26),(22,12),(-18,18)],"#FFFFFF",0.9)),2.5,3.8,{"opacity":fadeio(1.3,0.01,0.4),"position":{"keyframes":[{"time":0,"value":list(BP),"easing":"ease_out"},{"time":1.2,"value":[BP[0]+dx,BP[1]+dy]}]},"rotation":{"expression":f"return time*{300+i*60}"}},pos=BP)
cnt="local t=math.min(1,time/1.2); t=1-(1-t)^3; return tostring(math.floor(72*t+0.5))..'%'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":220,"weight":900},"color":BULB,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.2,"value":[1,1],"easing":"ease_out"},{"time":1.35,"value":[1.2,1.2]},{"time":1.6,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,1180))
T_("hlbl","of people get NEW IDEAS in the shower",0.6,5.0,1370,50,WHT,800,pop=False)
q=txt("Why in the SHOWER?!",100,BULB,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1680))
# ---- A 5-14 focus = stuck ----
T_("a0","FOCUSING HARD…",5.1,14.1,420,96,AQ)
S_("abrain",brain(),5.3,14.1,(W/2,900),{"scale":popin(8.8,0.3)})
lp_=ring(560,560,"#FFFFFF",6,(0,0),0.25)
S_("aloop",lp_,5.6,14.1,(W/2,900),{"rotation":{"expression":"return time*20"}})
for i,c in enumerate([RED,YEL,LAV]):
    off=i*2.094
    layer(f"aid{i}",shape(ell(70,70,c,(0,0))+ell(100,100,c,(0,0),0.25)),6.0,14.1,{"opacity":fadeio(8.1,0.3),"position":{"expression":f"local th=time*2.2+{off}; return Vec.v2({W/2}+280*math.cos(th), 900+280*math.sin(th))"}},pos=(W/2,900))
S_("ast",rr(420,120,RED,60,(0,0),0.95),9.8,14.1,(W/2,1360),{"scale":popin(4.3,0.3)})
layer("astt",{"kind":"text","text":"STUCK","font":{"family":"inter-variable","size":72,"weight":900},"color":WHT,"alignment":"center","verticalAlign":"center","animations":[{"preset":"shake","params":{"intensity":0.3}}]},9.8,14.1,{"opacity":fadeio(4.3),"scale":popin(4.3,0.3)},pos=(W/2,1360))
T_("a1","Same obvious answers, on repeat",10.6,14.1,1580,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 wander & connect ----
T_("b0","IN THE SHOWER…",14.3,24.1,420,96,AQ)
S_("bph",phone(),14.6,24.1,(W/2+330,640),{"scale":popin(9.5,0.3)})
S_("bphx",line([(-90,-140),(90,140)],RED,22)+line([(-90,140),(90,-140)],RED,22),15.0,24.1,(W/2+330,640),{"scale":{"keyframes":[{"time":0,"value":[2,2],"easing":"ease_in"},{"time":0.2,"value":[1,1]}]}},fi=0.05)
T_("bno","no screen, no task",15.2,24.1,560,48,WHT,800,x=W/2-170,pop=False,wrap=520)
random.seed(4)
nodes=[(W/2-330,900),(W/2-120,800),(W/2+90,900),(W/2+300,820),(W/2-260,1120),(W/2-20,1060),(W/2+220,1140),(W/2-120,1300),(W/2+120,1320)]
cols=[PINK,YEL,LAV,AQ,GRN,BULB,PINK,LAV,YEL]
edges=[(0,1),(1,2),(2,3),(0,4),(4,5),(5,2),(5,6),(3,6),(4,7),(7,8),(8,6),(1,5),(7,5)]
for k,(a_,b_) in enumerate(edges):
    st=16.8+k*0.35
    (x1,y1),(x2,y2)=nodes[a_],nodes[b_]
    layer(f"bed{k}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":[x1-W/2,y1-960]},{"point":[x2-W/2,y2-960]}]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.4,"value":1}]}},{"type":"stroke","color":BULB,"width":8}]},st,24.1,{"opacity":fadeio(24.1-st,0.05)},pos=(W/2,960))
for i,(x,y) in enumerate(nodes):
    st=15.8+i*0.12
    S_(f"bnd{i}",ell(64,64,cols[i],(0,0))+ell(96,96,cols[i],(0,0),0.25),st,24.1,(x,y),{"scale":popin(24.1-st,0.3)})
T_("b1","Mind WANDERS → new connections",18.0,24.1,1560,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 2022 study ----
T_("c0","2022 STUDY",24.3,34.1,420,110,BULB)
T_("c0s","\"The shower effect\" • Psych. of Aesthetics, Creativity & the Arts",24.8,34.1,540,34,LAV,800,pop=False,wrap=940)
for i,(lbl,sub,c,mk,st) in enumerate([("BORING video","mind-wandering: no boost",GRY,"✗",26.0),("ENGAGING video","mind-wandering: MORE creative ideas",GRN,"✓",27.6)]):
    y=820+i*380
    S_(f"cc{i}",rr(880,300,"#0B2F3A",40,(0,0),0.95)+G([{"type":"rect","size":[880,300],"roundness":40},{"type":"stroke","color":c,"width":8}]),st,34.1,(W/2,y),{"scale":popin(34.1-st,0.3)})
    T_(f"ccm{i}",mk,st+0.2,34.1,y,120,c,x=W/2-340)
    T_(f"ccl{i}",lbl,st+0.2,34.1,y-50,60,WHT,900,x=W/2+60,pop=False,wrap=640)
    T_(f"ccs{i}",sub,st+0.4,34.1,y+50,40,c,800,x=W/2+60,pop=False,wrap=640)
T_("c1","Task: invent new uses for a brick or a paperclip",30.0,34.1,1600,44,WHT,800,pop=False,wrap=940)
# ---- D 34.2-44.5 sweet spot ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
MP=(W/2,1080)
for i,(c,st0) in enumerate([(AQD,0.0),(GRN,1/6),(RED,2/6)]):
    arc={"kind":"shape","items":[{"type":"ellipse","size":[700,700]},{"type":"trim","start":st0,"end":st0+1/6},{"type":"stroke","color":c,"width":70}]}
    layer(f"darc{i}",arc,34.6+i*0.2,44.6,{"opacity":fadeio(10.0-i*0.2),"rotation":{"keyframes":[{"time":0,"value":-90}]}},pos=MP)
# trims start at top (12 o'clock) in this renderer; rotate so arc spans left->top->right
for i in range(3): L[-1-i]["animations"]["rotation"]={"keyframes":[{"time":0,"value":-90}]}
for i,(lbl,x,y,c) in enumerate([("TOO\nBORING",MP[0]-330,MP[1]-120,AQ),("SWEET\nSPOT",MP[0],MP[1]-440,GRN),("TOO\nDEMANDING",MP[0]+330,MP[1]-120,RED)]):
    T_(f"dl{i}",lbl,35.4+i*0.3,44.6,y,42,c,900,x=x,pop=False,wrap=300)
layer("dneedle",shape(rr(20,300,WHT,10,(0,-150))+ell(60,60,WHT,(0,0))),35.6,44.6,{"opacity":fadeio(9.0),"rotation":{"keyframes":[{"time":0,"value":-85,"easing":"ease_in_out"},{"time":1.0,"value":75,"easing":"ease_in_out"},{"time":2.2,"value":-60,"easing":{"kind":"cubic_bezier","control":[0.3,1.5,0.6,1]}},{"time":3.4,"value":0}]}},pos=MP)
S_("dsh",showerhead(),39.0,44.6,(W/2,1300),{"scale":{"keyframes":[{"time":0,"value":[0.6,0.6]}]}})
T_("d1","Shower = just engaging enough",39.4,44.6,1580,62,GRN,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 try it ----
T_("e0","TRY THIS",44.8,53.6,420,110,BULB)
shoe=ell(70,110,WHT,(-50,0))+ell(70,110,WHT,(50,-60))+ell(36,36,WHT,(-50,-75))+ell(36,36,WHT,(50,-135))
plate=ell(180,180,"#E8EEF2",(0,0))+ring(120,120,"#B8C6D0",8,(0,0))
shirt=path([(-90,-80),(-40,-100),(40,-100),(90,-80),(130,-20),(90,10),(70,-20),(70,100),(-70,100),(-70,-20),(-90,10),(-130,-20)],LAV)
for i,(it,lbl,st) in enumerate([(shoe,"A WALK",45.4),(plate,"DISHES",46.2),(shirt,"LAUNDRY",47.0)]):
    x=W/2-320+i*320
    S_(f"eic{i}",ell(250,250,"#0B2F3A",(0,0),0.95)+it,st,53.6,(x,820),{"scale":popin(53.6-st,0.3)})
    T_(f"eil{i}",lbl,st,53.6,1000,44,WHT,900,x=x,pop=False)
S_("eph",phone(),50.4,53.6,(W/2,1300),{"scale":popin(3.2,0.3)})
S_("ephx",line([(-90,-140),(90,140)],RED,22)+line([(-90,140),(90,-140)],RED,22),50.8,53.6,(W/2,1300),{"scale":{"keyframes":[{"time":0,"value":[2,2],"easing":"ease_in"},{"time":0.2,"value":[1,1]}]}},fi=0.05)
T_("e1","…might spark ideas too. Phone away!",48.0,53.6,1580,56,YEL,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Where do YOU get your best ideas?",53.8,60,600,84,WHT)
for i,(lbl,c) in enumerate([("SHOWER",AQD),("BED",LAV),("WALK",GRN)]):
    y=820+i*160
    S_(f"oc{i}",rr(560,120,c,40,(0,0),0.95),54.5+i*0.35,60,(W/2,y),{"scale":popin(5.5-i*0.35,0.3)})
    T_(f"oct{i}",lbl,54.5+i*0.35,60,y,60,WHT,x=W/2)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1360,52,YEL,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#061B22"},"layers":L}
json.dump(scene,open("ep18/scene.json","w")); print(len(L))
