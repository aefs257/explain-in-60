import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/6317e767-d6a0-406a-bd53-5f10c7ec9c30.m4a"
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
NAVY="#0B1020"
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

TER="#E07A3F"; SAND="#F2D9A6"; CLAY="#B8865B"; MINT="#5EE6B4"; RED="#FF4D5E"; GRN="#4ADE80"; YEL="#FFD34D"; BLU="#6FA8FF"; FR1="#3E6FD8"; FR3="#E2434B"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-250],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#1E2742"},{"offset":1,"color":"#060810"}]}]}
layer("bg",bg,0,T)
random.seed(14)
for i in range(16):
    x=random.randint(20,1060); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"dot{i}",shape(ell(6,6,SAND,(0,0))),0,T,{"opacity":{"expression":f"return 0.2+0.25*math.sin(time*1.3+{ph:.2f})"},"position":{"expression":f"return Vec.v2({x}+10*math.sin(time*0.4+{i}), {y})"}},pos=(x,y))
def clockface(n=12,r=320,face="#F7EBD3",rim=TER,tick="#2A2016",labels=None):
    it=ell(2*r,2*r,face,(0,0))+ring(2*r,2*r,rim,26,(0,0))
    for i in range(n):
        a=360*i/n; big=(i%(n//4 if n%4==0 else 1)==0) if n==12 else True
        it+=grp(rr(14 if not big else 20,46 if not big else 70,tick,7,(0,-r+60)) if n==12 else rr(12,36,tick,6,(0,-r+44)),(0,0),a)
    it+=ell(36,36,tick,(0,0))
    return it
def hand(id,s,e,pos,ln,wd,c,expr,fi=0.2):
    layer(id,shape(rr(wd,ln,c,wd/2,(0,-ln/2+20))),s,e,{"opacity":fadeio(snap(e)-snap(s),fi),"rotation":{"expression":expr}},pos=pos)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.6))*34; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#7A3410"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.10+0.28*math.min(1,h)"}})
layer("flash",{"kind":"color","color":"#FFFFFF"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":"#FFFFFF"},2.6,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.4,"value":0}]}})
CPOS=(W/2,1020)
for nm,items in [("hclock",clockface())]:
    layer(nm,shape(items),0,5.0,{"opacity":fadeio(5.0,0.01),"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},
        "position":{"keyframes":[{"time":0,"value":list(CPOS)}],"expression":SHK}},pos=CPOS)
hand("hhr",0,5.0,CPOS,190,26,"#2A2016","return math.min(time,2.6)*120",0.01)
hand("hmn",0,5.0,CPOS,270,16,"#2A2016","return math.min(time,2.6)*900",0.01)
hand("hsc",0,5.0,CPOS,290,8,RED,"return math.min(time,2.6)*2400",0.01)
cracks=[[(0,0),(-60,-90),(-40,-160),(-120,-260)],[(0,0),(110,-40),(170,-120),(260,-150)],[(0,0),(40,120),(120,170),(150,270)],[(0,0),(-100,60),(-200,40),(-270,120)]]
for i,pts in enumerate(cracks):
    layer(f"hcr{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},
        {"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.25,"value":1}]}},{"type":"stroke","color":"#FFFFFF","width":7}]},2.6,5.0,{"opacity":fadeio(2.4,0.01)},pos=CPOS)
for i in range(6):
    a=math.radians(i*60+20); dx=math.cos(a)*520; dy=math.sin(a)*520
    layer(f"hsh{i}",shape(path([(0,-30),(26,14),(-20,22)],"#DDEBFF",0.85)),2.6,4.0,{"opacity":fadeio(1.4,0.01,0.4),
        "position":{"keyframes":[{"time":0,"value":list(CPOS),"easing":"ease_out"},{"time":1.2,"value":[CPOS[0]+dx,CPOS[1]+dy]}]},"rotation":{"expression":f"return time*{300+i*80}"}},pos=CPOS)
cnt="local t=math.min(1,time/1.4); t=1-(1-t)^3; return tostring(math.floor(100-40*t+0.5))"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":230,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.05,5.0,
    {"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.4,"value":[1,1],"easing":"ease_out"},{"time":1.55,"value":[1.22,1.22]},{"time":1.8,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2-230,420))
T_("hlbl","SECONDS",0.4,5.0,430,72,"#FFFFFF",x=W/2+180,pop=False)
q=txt("Why not 100?!",110,RED,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1600))
# ---- A 5-14 Babylon ----
T_("a0","BASE 60",5.1,14.1,420,130,TER)
T_("a0s","Sumer → Babylon • ~4,000 years ago",5.6,14.1,560,46,SAND,800,pop=False)
tab=rr(620,720,CLAY,60,(0,0))+rr(560,660,"#C99A6E",50,(0,0),0.6)
S_("atab",tab,5.4,14.1,(W/2,1080),{"scale":popin(8.7,0.3),"rotation":{"keyframes":[{"time":0,"value":-3}]}})
random.seed(5)
for r_ in range(5):
    for c_ in range(4):
        st=6.0+(r_*4+c_)*0.12
        x=W/2-180+c_*120; y=830+r_*120
        wd=[]
        for k in range(random.randint(1,3)):
            wd+=path([(k*30-20,-26),(k*30+6,-26),(k*30-7,26)],"#5A3B22")
        layer(f"cw{r_}{c_}",shape(wd),st,14.1,{"opacity":fadeio(14.1-st,0.05),"scale":popin(14.1-st,0.2)},pos=(x,y))
for i in range(6):
    x=120+i*170; y=700+(i%2)*80
    S_(f"ast{i}",G([{"type":"polystar","starType":"star","points":4,"outerRadius":22,"innerRadius":6},{"type":"fill","color":SAND}]),10.0+i*0.2,14.1,(x if i<3 else x+0,y-60 if i%3 else y),{"rotation":{"expression":"return time*40"}})
T_("a1","Used to track the SKY",10.4,14.1,1560,60,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 divisors ----
T_("b0","60 SPLITS PERFECTLY",14.3,24.1,420,80,MINT)
divs=["2","3","4","5","6","10","12","15","20","30"]
for i,d in enumerate(divs):
    r_,c_=divmod(i,5); x=W/2-400+c_*200; y=660+r_*190; st=15.6+i*0.42
    S_(f"bd{i}",ell(160,160,"#1E2742",(0,0))+ring(160,160,MINT,8,(0,0)),st,24.1,(x,y),{"scale":popin(24.1-st,0.3)})
    T_(f"bdt{i}",f"÷{d}",st,24.1,y,54,"#FFFFFF",x=x)
S_("bbad",rr(860,170,"#2A1015",40,(0,0),0.95),21.6,24.1,(W/2,1230),{"scale":popin(2.5,0.3)})
T_("bbadt","100 ÷ 3 = 33.333…",21.6,24.1,1230,76,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("b1","Halves, thirds, quarters… all clean",17.0,24.1,1560,56,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 Latin names ----
T_("c0","GREEK → LATIN",24.3,34.1,420,100,YEL)
for i,(lat,eng,st) in enumerate([("pars minuta PRIMA","= MINUTE",26.6),("pars minuta SECUNDA","= SECOND",29.6)]):
    y=760+i*380
    S_(f"cc{i}",rr(860,300,"#1E2742",40,(0,0),0.95),st,34.1,(W/2,y),{"scale":popin(34.1-st,0.3)})
    T_(f"ccl{i}",lat,st,34.1,y-60,52,SAND,800,pop=False)
    T_(f"cce{i}",eng,st+0.6,34.1,y+50,96,[MINT,YEL][i])
T_("c1","\"first small part\" & \"second small part\"",31.0,34.1,1560,46,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 French decimal time ----
T_("d0","But wait…",34.3,44.6,420,110,"#FFFFFF",anim=[{"preset":"shake","params":{"intensity":0.3}}])
T_("d0s","FRANCE • 1793",35.0,44.6,540,60,BLU,900,pop=False)
for i,c in enumerate([FR1,"#FFFFFF",FR3]):
    S_(f"dfl{i}",rr(60,40,c,0,(0,0)),35.0,44.6,(W/2+270+i*60,540),{"scale":popin(9.6,0.3)})
DPOS=(W/2,1000)
S_("dclk",clockface(10,300,"#F7EBD3",BLU),35.4,44.6,DPOS,{"scale":popin(9.2,0.3)})
for i in range(10):
    a=math.radians(i*36-90); x=DPOS[0]+math.cos(a)*170; y=DPOS[1]+math.sin(a)*170
    layer(f"dn{i}",{"kind":"text","text":str(10 if i==0 else i),"font":{"family":"inter-variable","size":46,"weight":900},"color":"#2A2016","alignment":"center","verticalAlign":"center"},35.6+i*0.08,44.6,{"opacity":fadeio(44.6-35.6-i*0.08)},pos=(x,y))
hand("dmn",35.4,44.6,DPOS,240,14,"#2A2016","return time*60")
T_("d1","10 h × 100 min × 100 s",37.4,44.6,1420,64,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
st_=40.8
layer("dxs",{"kind":"shape","items":[{"type":"rect","size":[680,130],"roundness":14},{"type":"stroke","color":RED,"width":12}]},st_,44.6,{"opacity":fadeio(3.8,0.05),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_in"},{"time":0.18,"value":[1,1]}]}},pos=(W/2,1600))
layer("dxt",{"kind":"text","text":"DIDN'T LAST","font":{"family":"inter-variable","size":80,"weight":900},"color":RED,"alignment":"center","verticalAlign":"center","letterSpacing":4},st_,44.6,{"opacity":fadeio(3.8,0.05),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_in"},{"time":0.18,"value":[1,1]}]}},pos=(W/2,1600))
L[-1]["transform"]["rotation"]=-5; L[-2]["transform"]["rotation"]=-5
# ---- E 44.7-53.5 cesium ----
T_("e0","TODAY: 1 SECOND =",44.8,53.6,420,84,MINT)
APOS=(W/2,1000)
S_("enuc",ell(120,120,YEL,(0,0))+ell(160,160,YEL,(0,0),0.25),45.0,53.6,APOS,{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}],"expression":"return value*(1+0.06*math.sin(time*12))"}})
for i,rot in enumerate([0,60,120]):
    layer(f"eorb{i}",shape(ring(560,200,BLU,6,(0,0),0.8)),45.1,53.6,{"opacity":fadeio(8.5,0.3),"rotation":{"keyframes":[{"time":0,"value":rot}]}},pos=APOS)
    a0=i*2.1
    layer(f"eel{i}",shape(ell(34,34,MINT,(0,0))),45.1,53.6,{"opacity":fadeio(8.5,0.3),"position":{"keyframes":[{"time":0,"value":list(APOS)}],
        "expression":f"local th=time*4+{a0}; local x=280*math.cos(th); local y=100*math.sin(th); local r=math.rad({rot}); return Vec.v2({APOS[0]}+x*math.cos(r)-y*math.sin(r), {APOS[1]}+x*math.sin(r)+y*math.cos(r))"}},pos=APOS)
num=("local t=math.min(1,math.max(0,time)/2.6); t=1-(1-t)^3; local n=math.floor(9192631770*t); "
     "local function p(x) if x<10 then return '00'..tostring(x) elseif x<100 then return '0'..tostring(x) else return tostring(x) end end; "
     "local a=math.floor(n/1000000000); local b=math.floor(n/1000000)%1000; local c=math.floor(n/1000)%1000; local d=n%1000; "
     "if a>0 then return tostring(a)..','..p(b)..','..p(c)..','..p(d) elseif b>0 then return tostring(b)..','..p(c)..','..p(d) elseif c>0 then return tostring(c)..','..p(d) else return tostring(d) end")
layer("ecnt",{"kind":"text","text":{"expression":num},"font":{"family":"inter-variable","size":104,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":14,"color":NAVY,"order":"fill-over-stroke"}},45.4,53.6,
    {"opacity":fadeio(8.2,0.1),"scale":{"keyframes":[{"time":2.6,"value":[1,1],"easing":"ease_out"},{"time":2.75,"value":[1.15,1.15],"easing":"ease_in_out"},{"time":3.0,"value":[1,1]}]}},pos=(W/2,580))
T_("e1","ticks of a CESIUM atom",46.4,53.6,700,58,"#FFFFFF",800,pop=False)
T_("e2","The most precise clocks on Earth",49.6,53.6,1500,56,SAND,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Switch to decimal time?",53.8,60,600,96,"#FFFFFF")
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,900),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,900,80,"#FFFFFF",x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1120,52,YEL,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#060810"},"layers":L}
json.dump(scene,open("ep14/scene.json","w")); print(len(L))
