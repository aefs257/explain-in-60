import json, math
W,H=1080,1920; T=60
L=[]
def snap(v): return round(v*30)/30
NAVY="#041226"
def ft(id,t,y,size,color="#FFFFFF",weight=800,x=W/2,wrap=920):
    return {"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":color,"alignment":"center","wrapWidth":wrap,"verticalAlign":"center","stroke":{"width":14,"color":NAVY,"order":"fill-over-stroke"}}
def travel(dur,y,enter=1.0,exit=0.8,x=W/2,from_y=2350,to_y=-600):
    d=round(dur,4)
    return {"keyframes":[{"time":0,"value":[x,from_y],"easing":"ease_out"},{"time":enter,"value":[x,y]},{"time":round(d-exit,4),"value":[x,y],"easing":"ease_in"},{"time":d,"value":[x,to_y]}]}
def layer(id,content,start,end,anims=None,pos=(W/2,H/2),extra=None):
    s=snap(start); e=snap(end)
    lay={"id":id,"start":s,"duration":round(e-s,6),"timeMode":"layer","transform":{"position":list(pos)},"content":content}
    if anims: lay["animations"]=anims
    if extra: lay.update(extra)
    L.append(lay); return lay
def shape(items): return {"kind":"shape","items":list(reversed(items)) if all(i.get("type")=="group" for i in items) else items}
def G(x): return [{"type":"group","contents":x}]
def ell(w,h,c,pos=(0,0)): return G([{"type":"ellipse","size":[w,h],"position":list(pos)},{"type":"fill","color":c}])
def rr(w,h,c,r=0,pos=(0,0)): return G([{"type":"rect","size":[w,h],"roundness":r,"position":list(pos)},{"type":"fill","color":c}])
def grp(items,pos=(0,0),rot=0,op=1): return [{"type":"group","contents":list(reversed(items)),"position":list(pos),"rotation":rot,"opacity":op}]
def path(pts,c,closed=True): return G([{"type":"path","closed":closed,"vertices":[{"point":list(p)} for p in pts]},{"type":"fill","color":c}])
def tri(w,h,c,pos=(0,0)):
    x,y=pos; return path([(x,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],c)

# ---------- background: tall gradient scrolling up ----------
BH=H*6
stops=[(0,"#8FE1FF"),(0.08,"#2E9BE6"),(0.22,"#0D5BB5"),(0.4,"#073575"),(0.6,"#031A40"),(0.8,"#010B1E"),(1,"#000208")]
bg={"kind":"shape","items":[{"type":"rect","size":[W,BH],"position":[0,0]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-BH/2],"endPoint":[0,BH/2],"colorStops":[{"offset":o,"color":c} for o,c in stops]}]}
layer("bg",bg,0,T,{"position":{"keyframes":[{"time":0,"value":[W/2,BH/2],"easing":"ease_in_out"},{"time":4,"value":[W/2,BH/2-300],"easing":"linear"},{"time":56,"value":[W/2,H-BH/2],"easing":"linear"},{"time":60,"value":[W/2,H-BH/2]}]}})
# light rays near surface
rays=[]
for i,(x,r) in enumerate([(-300,12),(-60,-6),(220,9),(420,-14)]):
    rays+=grp(rr(90,2600,"#FFFFFF",45),(x,0),r,0.10)
layer("rays",shape(rays),0,16,{"position":{"keyframes":[{"time":0,"value":[W/2,1000],"easing":"ease_in"},{"time":16,"value":[W/2,-1400]}]},"opacity":{"keyframes":[{"time":0,"value":1},{"time":12,"value":0.6,"easing":"ease_in"},{"time":16,"value":0}]}})
# rising bubbles: several small circles looping upward
import random; random.seed(7)
for i in range(16):
    x=random.randint(60,1020); sz=random.randint(10,26); per=random.uniform(4,8); off=random.uniform(0,per)
    layer(f"bub{i}",shape([{"type":"ellipse","size":[sz,sz]},{"type":"stroke","color":"#CFF3FF","width":3}]),3,T,
          {"position":{"expression":f"local p={per:.2f}; local u=((time+{off:.2f})%p)/p; return Vec.v2({x}+math.sin(time*2+{i})*18, 2050-u*2300)"},
           "opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":1,"value":0.55}]}})

# ---------- slots ----------
slots=[(4,8,40),(8,13,200),(13,18,332),(18,23,828),(23,28,1000),(28,33,2250),(33,38,3700),(38,43,3800),(43,49,8849),(49,55,10935)]
# counter keys
keys=[(0,0),(4,0)]
for s,e,d in slots:
    keys.append((s+1.2,d)); keys.append((e,d))
keys=sorted(dict(keys).items())
ktab=",".join("{%g,%g}"%(t,d) for t,d in keys)
expr=("local k={"+ktab+"}; local t=time; local d=k[#k][2]; "
      "if t<=k[1][1] then d=k[1][2] end; "
      "for i=1,#k-1 do if t>=k[i][1] and t<k[i+1][1] then local a=(t-k[i][1])/(k[i+1][1]-k[i][1]); a=a*a*(3-2*a); d=k[i][2]+(k[i+1][2]-k[i][2])*a end end; "
      "local n=math.floor(d); local th=math.floor(n/1000); local r=n-th*1000; if th>0 then local rs=tostring(r); if r<10 then rs='00'..rs elseif r<100 then rs='0'..rs end; return tostring(th)..','..rs..' m' end; return tostring(n)..' m'")

BOBX={0:30,1:40,5:25}
ROT={0:"return 6*math.sin(time*3)",1:"return 4*math.sin(time*2)",4:"return 5*math.sin(time*1.6)",5:"return 3*math.sin(time*1.1)",7:"return math.min(time*1.5,6)"}
GROW={3,8}
def slot(idx,illu,label,caption,ill_y=980,cap_color="#FFFFFF"):
    s,e,d=slots[idx]
    dur=snap(e)-snap(s)
    if illu:
        pos=travel(dur,ill_y); pos["expression"]="return value+Vec.v2(%d*math.sin(time*1.3), 14*math.sin(time*2.2))"%BOBX.get(idx,6)
        an={"position":pos}
        if idx in ROT: an["rotation"]={"expression":ROT[idx]}
        if idx in GROW: an["scale"]={"keyframes":[{"time":0,"value":[0.55,0.55],"easing":"ease_out"},{"time":1.2,"value":[1,1]}]}
        layer(f"ill{idx}",shape(illu),s,e,an)
    lab=ft("",label,0,104,"#FFD34D",900)
    layer(f"lab{idx}",lab,s+0.9,e,{"position":travel(dur-0.9,1430,enter=0.01,from_y=1430),
        "scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":{"kind":"cubic_bezier","control":[0.34,1.8,0.64,1]}},{"time":0.4,"value":[1,1]}]}})
    cap=ft("",caption,0,58,cap_color,800); cap["animations"]=[{"preset":"word_lift"}]
    layer(f"cap{idx}",cap,s+1.2,e,{"position":travel(dur-1.2,1585,enter=0.01,from_y=1585)})

# 0 diver 40m
diver=(grp(rr(60,150,"#FFB300",24,(-55,-10)),(0,0),0)+ rr(230,90,"#263238",45,(40,0))+ell(80,80,"#FFCC80",(-110,0))+rr(70,40,"#4FC3F7",14,(-125,-8))
       +grp(tri(90,140,"#00BFA5",(0,0)),(215,-25),70)+grp(tri(90,140,"#00BFA5",(0,0)),(215,25),110))
slot(0,grp(diver,(0,0),-8),"40 m","Most scuba divers stop here")
# 1 200m fish school
fish=[]
for (x,y,s) in [(-260,-80,1),(-120,20,0.8),(40,-60,1.1),(200,40,0.9),(320,-50,0.7),(-200,120,0.7),(100,140,0.8)]:
    fish+=grp(ell(110,50,"#80DEEA",(0,0))+tri(50,60,"#80DEEA",(0,0))[:0]+path([(50,0),(85,-28),(85,28)],"#80DEEA")+ell(10,10,NAVY,(-35,-6)),(x,y),0,1)
slot(1,fish,"200 m","Sunlight fades — the TWILIGHT ZONE begins")
# 2 record diver 332m
star=G([{"type":"polystar","starType":"star","points":5,"outerRadius":110,"innerRadius":50},{"type":"fill","color":"#FFD34D"}])
slot(2,star+grp(diver,(0,230),-8),"332 m","Deepest scuba dive EVER recorded")
# 3 Burj Khalifa 828m (tall thin, spans height)
burj=[]
for i,(w,h) in enumerate([(200,260),(160,240),(125,220),(95,200),(70,180),(48,160)]):
    y=330-sum(hh for _,hh in [(0,260),(0,240),(0,220),(0,200),(0,180),(0,160)][:i])-h/2
    burj+=rr(w,h,"#B0BEC5",8,(0,y+130))
burj+=rr(12,260,"#CFD8DC",4,(0,-1000+130+260))
slot(3,grp(burj,(0,0),0),"828 m","The Burj Khalifa would disappear completely",ill_y=930)
# 4 anglerfish 1000m
angler=(path([(150,0),(260,-90),(260,90)],"#2B3B50")+ell(320,240,"#2B3B50",(0,0))+ell(30,30,"#FFFFFF",(-80,-40))+ell(14,14,"#000000",(-84,-40))
        +G([{"type":"path","closed":False,"vertices":[{"point":[-60,-110]},{"point":[-130,-230]},{"point":[-210,-180]}]},{"type":"stroke","color":"#7A8CA3","width":8}])
        +path([(-150,40),(-110,60),(-130,80)],"#E0E0E0")+path([(-120,48),(-90,62),(-104,82)],"#E0E0E0"))
slot(4,angler,"1,000 m","The MIDNIGHT ZONE. No sunlight. Ever.")
layer("lure",shape(ell(60,60,"#B9FFF4")),23,28,{"position":travel(snap(28)-snap(23),980-180,x=W/2-210),"opacity":{"expression":"return 0.6+0.4*math.sin(time*6)"},"scale":{"expression":"local s=1+0.25*math.sin(time*6); return Vec.v2(s,s)"}})
# 5 sperm whale 2250m
whale=(rr(520,230,"#546E7A",110,(-40,0))+ell(300,170,"#546E7A",(180,15))+path([(300,10),(420,-90),(400,10),(420,110)],"#546E7A")+ell(18,18,NAVY,(-200,-20))+rr(160,12,"#37474F",6,(-170,70)))
slot(5,whale,"2,250 m","Sperm whales hunt giant squid down here")
# 6 average 3700m
ruler=G([{"type":"rect","size":[900,140],"position":[0,80]},{"type":"fill","color":"#FFFFFF","opacity":0.08}])+rr(900,10,"#FFFFFF",5)
slot(6,ruler,"3,700 m","The AVERAGE depth of the ocean",ill_y=1100)
# 7 titanic 3800m
tit=(path([(-420,0),(-40,0),(-60,90),(-400,90)],"#3E2723")+grp(path([(40,0),(420,-10),(390,90),(60,95)],"#3E2723"),(0,40),8)
     +rr(50,90,"#BF6A2A",6,(-330,-45))+rr(50,90,"#BF6A2A",6,(-230,-45))+rr(50,90,"#BF6A2A",6,(-130,-45))+grp(rr(50,90,"#BF6A2A",6),(160,-10),8)
     +rr(380,30,"#EEE6D8",4,(-230,15))+rr(860,18,"#2C2C2C",9,(0,130)))
slot(7,tit,"3,800 m","The wreck of the TITANIC")
# 8 everest 8849m
ev=(path([(0,-330),(380,300),(-380,300)],"#5D6D7E")+path([(0,-330),(95,-180),(40,-200),(0,-160),(-50,-195),(-95,-180)],"#FFFFFF")+path([(120,-20),(380,300),(200,300)],"#4A5866"))
slot(8,ev,"8,849 m","Mount EVEREST would vanish completely")
# 9 challenger deep
trench=(path([(-540,-300),(-120,250),(0,330),(120,250),(540,-300),(540,400),(-540,400)],"#0A1A2E")
        +rr(110,60,"#FFD34D",30,(0,200))+ell(26,26,"#B3E5FC",(-20,195)))
slot(9,trench,"10,935 m","CHALLENGER DEEP — the deepest point on Earth",ill_y=1000)
pc=ft("","Pressure: over 1,000× the surface",0,56,"#FF8A80",800); pc["animations"]=[{"preset":"shake","params":{"intensity":0.4}}]
layer("press",pc,51.8,55,{"position":travel(snap(55)-snap(51.8),1720,enter=0.01,from_y=1720,to_y=1720),"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1}]}})

# ---------- hook 0-4 ----------
hook_boat=(path([(-170,0),(170,0),(120,70),(-120,70)],"#E53935")+rr(10,220,"#5D4037",3,(0,-110))+path([(10,-210),(150,-20),(10,-20)],"#FFFFFF"))
layer("boat",shape(hook_boat),0,5,{"position":{"keyframes":[{"time":0,"value":[W/2,560],"easing":"ease_in_out"},{"time":2,"value":[W/2,575],"easing":"ease_in_out"},{"time":4,"value":[W/2,560],"easing":"ease_in"},{"time":5,"value":[W/2,-300]}]},"rotation":{"expression":"return 3*math.sin(time*2)"}})
layer("wave",shape([{"type":"rect","size":[W+200,24],"roundness":12},{"type":"fill","color":"#FFFFFF","opacity":0.7}]),0,5,{"position":{"keyframes":[{"time":0,"value":[W/2,640],"easing":"ease_in"},{"time":4,"value":[W/2,640],"easing":"ease_in"},{"time":5,"value":[W/2,-200]}]}})
layer("h1",ft("","How deep is the ocean…",0,96),0,4.2,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.3,"value":1},{"time":3.9,"value":1,"easing":"ease_in"},{"time":4.2,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.6,0.6],"easing":{"kind":"cubic_bezier","control":[0.34,1.56,0.64,1]}},{"time":0.45,"value":[1,1]}]}},pos=(W/2,960))
h2c=ft("","REALLY?",0,200,"#FFD34D",900); h2c["animations"]=[{"preset":"shake","params":{"intensity":0.6}}]
layer("h2",h2c,0.5,4.2,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.3,"value":1},{"time":3.4,"value":1,"easing":"ease_in"},{"time":3.7,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":{"kind":"cubic_bezier","control":[0.34,1.56,0.64,1]}},{"time":0.5,"value":[1,1]}]}},pos=(W/2,1160))
layer("h3",ft("","Let's dive ↓",0,64,"#FFFFFF",800),1.8,4.2,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1},{"time":2.1,"value":1},{"time":2.4,"value":0}]},"position":{"expression":"return value+Vec.v2(0,12*math.sin(time*6))"}},pos=(W/2,1380))

# ---------- outro 55-60 ----------
layer("o1",ft("","But what LIVES down here?",0,96,"#FFFFFF",900),55,60,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.4,"value":1}]},"scale":{"keyframes":[{"time":0,"value":[0.6,0.6],"easing":{"kind":"cubic_bezier","control":[0.34,1.56,0.64,1]}},{"time":0.45,"value":[1,1]}]}},pos=(W/2,900))
layer("o2",ft("","Part 2 → follow Explain in 60",0,64,"#FFD34D",800),56,60,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.4,"value":1}]}},pos=(W/2,1120))
for i,(x,y) in enumerate([(300,1450),(760,1500),(520,1650)]):
    layer(f"eye{i}",shape(ell(34,34,"#B9FFF4")+ell(34,34,"#B9FFF4",(60,0))),56.5+i*0.4,60,{"opacity":{"expression":f"return 0.5+0.5*math.sin(time*5+{i})"}},pos=(x,y))


# vignette darkening with depth
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.55,"alpha":0.1},{"offset":1,"alpha":0.95}]}]}
layer("vignette",vig,0,T,{"opacity":{"keyframes":[{"time":0,"value":0.15,"easing":"ease_in_out"},{"time":23,"value":0.7,"easing":"ease_in_out"},{"time":50,"value":1}]}})
# marine snow drifting down in the deep
for i in range(22):
    x=random.randint(30,1050); sz=random.choice([5,6,8]); per=random.uniform(7,12); off=random.uniform(0,per)
    layer(f"snow{i}",shape(ell(sz,sz,"#DDEEFF")),22,T,{"position":{"expression":f"local p={per:.2f}; local u=((time+{off:.2f})%p)/p; return Vec.v2({x}+math.sin(time*0.8+{i})*25, -50+u*2000)"},
      "opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":2,"value":0.5}]}})
# sub searchlight at Challenger Deep
beam={"kind":"shape","items":[{"type":"path","closed":True,"vertices":[{"point":[0,0]},{"point":[-260,520]},{"point":[260,520]}]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,0],"endPoint":[0,520],"colorStops":[{"offset":0,"color":"#FFF6C8"},{"offset":1,"color":"#FFF6C8"}],"alphaStops":[{"offset":0,"alpha":0.55},{"offset":1,"alpha":0}]}]}
layer("beam",beam,50.2,55,{"position":{"keyframes":[{"time":0,"value":[W/2,2350+200],"easing":"ease_out"},{"time":0.8,"value":[W/2,1200]},{"time":4.0,"value":[W/2,1200],"easing":"ease_in"},{"time":4.8,"value":[W/2,-200]}]},"rotation":{"expression":"return 18*math.sin(time*1.2)"}})
# impact flashes on the big reveals
for i,ts in enumerate([3.6,18,38,43,49]):
    layer(f"flash{i}",{"kind":"color","color":"#FFFFFF"},ts,ts+0.5,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.35,"easing":"ease_in"},{"time":0.5,"value":0}]}})
# soundtrack: narration + music + sfx
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":"https://gcdn.picsart.com/picsart-mcp/a063d8e1-da45-432b-a51d-e2c91431aa5b.m4a","duration":60}}})

# ---------- HUD: brand, progress bar, depth counter ----------
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,
      {"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
layer("pill",shape([{"type":"rect","size":[460,130],"roundness":65},{"type":"fill","color":NAVY,"opacity":0.55}]),0,T,pos=(W/2,330))
layer("depthlbl",{"kind":"text","text":"DEPTH","font":{"family":"inter-variable","size":28,"weight":800},"color":"#9FD8FF","alignment":"center","verticalAlign":"center","letterSpacing":5},0,T,pos=(W/2,292))
pk=[{"time":0,"value":[1,1]}]
for ss,ee,dd in slots:
    a=round(ss+1.2,3); pk+= [{"time":a-0.01,"value":[1,1],"easing":"ease_out"},{"time":a+0.12,"value":[1.3,1.3],"easing":"ease_in_out"},{"time":a+0.4,"value":[1,1]}]
layer("depth",{"kind":"text","text":{"expression":expr},"font":{"family":"inter-variable","size":64,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center"},0,T,{"scale":{"keyframes":pk}},pos=(W/2,348))

scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#000208"},"layers":L}
json.dump(scene,open("ocean.json","w")); print(len(L))
