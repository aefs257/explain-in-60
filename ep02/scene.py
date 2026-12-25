import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/e2940493-21ed-4905-8482-84ef8936d002.m4a"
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
layer("bg",bg,0,T)
random.seed(4)
for i in range(26):
    x=random.randint(30,1050); sz=random.choice([4,6,8]); per=random.uniform(8,14); off=random.uniform(0,per)
    layer(f"snow{i}",shape(ell(sz,sz,"#CFE6FF")),0,T,{"position":{"expression":f"local p={per:.2f}; local u=((time+{off:.2f})%p)/p; return Vec.v2({x}+math.sin(time*0.7+{i})*22, -40+u*2000)"},"opacity":{"keyframes":[{"time":0,"value":0.45}]}})

# ---- hook 0-5: glowing eyes in the dark ----
random.seed(9)
for i,(x,y) in enumerate([(220,560),(820,640),(560,420),(330,1460),(800,1380),(150,980),(930,1010)]):
    c=random.choice(["#B9FFF4","#9CFF8A","#FFE27A"])
    layer(f"eyes{i}",shape(ell(30,30,c)+ell(30,30,c,(52,0))+ell(90,60,c,(26,0),0.15)),0.2+i*0.25,5.2,
      {"opacity":{"expression":f"local b=(math.floor(time*1.3+{i})%4==0) and 0.1 or 1; return math.min(1,time*3)*b"}},pos=(x,y))
layer("h1",txt("What LIVES down here?",104,"#FFFFFF",900,wrap=900),0,5.1,{"opacity":fadeio(5.1),"scale":popin(5.1,0.5)},pos=(W/2,900))
layer("h2",txt("5 REAL deep-sea monsters",64,"#FFD34D",900,anim=[{"preset":"word_spring"}]),1.4,5.1,{"opacity":fadeio(3.7,0.05)},pos=(W/2,1120))
layer("h3",txt("Part 2",40,"#9FD8FF",800,ls=6),0.3,5.1,{"opacity":fadeio(4.8)},pos=(W/2,740))

# ---- creatures ----
def barreleye():
    body=(path([(170,0),(260,-70),(250,0),(260,70)],"#4E4038")+ell(380,150,"#5B4A3F")+path([(-20,60),(40,120),(60,55)],"#4E4038")
          +ell(10,10,"#111111",(-170,-10))+ell(10,10,"#111111",(-150,-14))+line([(-190,20),(-165,26)],"#2A211C",5))
    dome=ell(250,190,"#9FE8F0",(-60,-95),0.22)+ring(250,190,"#D8FBFF",5,(-60,-95),0.9)
    eyes=ell(120,120,"#39FF88",(-60,-110),0.18)+ell(42,72,"#39FF88",(-82,-110))+ell(42,72,"#39FF88",(-38,-110))+ell(14,24,"#EFFFF4",(-82,-128))+ell(14,24,"#EFFFF4",(-38,-128))
    return body+dome+eyes
def vampire():
    cloak=path([(-260,40),(-200,250),(-110,170),(0,280),(110,170),(200,250),(260,40),(0,0)],"#5E0C1A")
    tips=ell(26,26,"#F2F2F2",(-200,250))+ell(26,26,"#F2F2F2",(0,280))+ell(26,26,"#F2F2F2",(200,250))+ell(22,22,"#F2F2F2",(-110,170))+ell(22,22,"#F2F2F2",(110,170))
    mantle=ell(220,300,"#9E1B32",(0,-110))+ell(90,60,"#B52A43",(-120,-210))+ell(90,60,"#B52A43",(120,-210))
    eyes=ell(70,70,"#6EC6FF",(-55,-60))+ell(70,70,"#6EC6FF",(55,-60))+ell(28,28,"#06121F",(-55,-60))+ell(28,28,"#06121F",(55,-60))
    return cloak+tips+mantle+eyes
def isopod():
    parts=[]
    legs=[]
    for i in range(7): legs+=line([(-180+i*55,40),(-195+i*55,95)],"#8D84A0",8)
    parts+=legs
    for i in range(7):
        parts+=rr(90,150-abs(i-3)*8,"#B8AFC8" if i%2==0 else "#A79EBB",40,(-170+i*55,0))
    parts+=path([(200,-50),(300,0),(200,50)],"#A79EBB")+rr(110,120,"#C3BAD4",50,(-250,0))+ell(22,22,"#1A1626",(-270,-25))
    parts+=line([(-290,-40),(-360,-110),(-400,-100)],"#C3BAD4",6)+line([(-290,-30),(-380,-60),(-420,-30)],"#C3BAD4",6)
    return parts
def dumbo():
    skirt=path([(-170,40),(-200,180),(-120,130),(-60,200),(0,140),(60,200),(120,130),(200,180),(170,40)],"#E58E78")
    ears=ell(150,90,"#F7B4A2",(-185,-70))+ell(150,90,"#F7B4A2",(185,-70))
    head=ell(300,270,"#F2A08A",(0,-30))+ell(110,70,"#F8C2B2",(-40,-110),0.6)
    eyes=ell(26,30,"#1A0E0B",(-55,10))+ell(26,30,"#1A0E0B",(55,10))
    return skirt+ears+head+eyes
def snailfish():
    tail=path([(60,-70),(420,-8),(430,0),(420,8),(60,80)],"#EBC3C9",0.85)
    head=ell(260,190,"#F6D4D8",(-40,0),0.9)+ell(120,60,"#FBE7EA",(-60,-40),0.6)
    eye=ell(26,26,"#2A1A1C",(-120,-20))+line([(-170,40),(-120,50)],"#C99AA2",5)
    fin=path([(0,80),(120,130),(240,70)],"#E3B4BC",0.7)
    return fin+tail+head+eye
creatures=[
 (5,15,"#1","BARRELEYE FISH","600–800 m","A see-through head with eyes INSIDE",barreleye(),"return 4*math.sin(time*1.4)"),
 (15,25,"#2","VAMPIRE SQUID","600–900 m","Turns itself INSIDE OUT when scared",vampire(),"return 5*math.sin(time*1.8)"),
 (25,35,"#3","GIANT ISOPOD","Up to 2,000+ m","Survived 5 YEARS without eating",isopod(),"return 2*math.sin(time*3)"),
 (35,45,"#4","DUMBO OCTOPUS","Up to ~7,000 m","Swims by flapping its \"ears\"",dumbo(),"return 6*math.sin(time*2.4)"),
 (45,53,"#5","SNAILFISH","8,336 m","The DEEPEST fish ever filmed",snailfish(),"return 5*math.sin(time*2.2)"),
]
glow={"kind":"shape","items":[{"type":"ellipse","size":[900,900]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,450],
   "colorStops":[{"offset":0,"color":"#3C8CD0"},{"offset":1,"color":"#3C8CD0"}],"alphaStops":[{"offset":0,"alpha":0.55},{"offset":0.6,"alpha":0.12},{"offset":1,"alpha":0}]}]}
for n,(s,e,num,name,depth,fact,art,rot) in enumerate(creatures):
    d=snap(e)-snap(s)
    layer(f"glow{n}",glow,s,e,{"opacity":fadeio(d,0.6,0.4),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.8,"value":[1,1],"easing":"ease_in_out"},{"time":d/2,"value":[1.08,1.08],"easing":"ease_in_out"},{"time":d,"value":[1,1]}]}},pos=(W/2,880))
    if n==1:  # vampire squid: cloak flip mid-way
        sc={"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]},{"time":5.0,"value":[1,1],"easing":"ease_in_out"},{"time":5.4,"value":[1,-1]},{"time":7.4,"value":[1,-1],"easing":"ease_in_out"},{"time":7.8,"value":[1,1]}]}
    else:
        sc={"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]}
    layer(f"cr{n}",shape(art),s+0.1,e,{"opacity":fadeio(d-0.1,0.4,0.35),"scale":sc,"rotation":{"expression":rot},
        "position":{"keyframes":[{"time":0,"value":[W/2,880]}],"expression":"return value+Vec.v2(18*math.sin(time*0.9), 16*math.sin(time*1.7))"}},pos=(W/2,880))
    if n==0:
        layer("eyeglow",shape(ell(170,170,"#39FF88",(0,0),0.25)),s+0.1,e,{"opacity":{"expression":"return (0.35+0.35*math.sin(time*4))*math.min(1,time*2)*math.min(1,(9.9-time)*3)"},
            "position":{"keyframes":[{"time":0,"value":[W/2-60,770]}],"expression":"return value+Vec.v2(18*math.sin(time*0.9), 16*math.sin(time*1.7))"}},pos=(W/2-60,770))
    layer(f"num{n}",txt(num,70,"#9FD8FF",900),s+0.5,e,{"opacity":fadeio(d-0.5),"scale":popin(d,0.2)},pos=(W/2,1290))
    layer(f"name{n}",txt(name,92,"#FFD34D",900),s+0.7,e,{"opacity":fadeio(d-0.7),"scale":popin(d,0.2)},pos=(W/2,1390))
    layer(f"chip{n}",shape(rr(330,64,"#0B2E52",32,(0,0),0.85)),s+0.9,e,{"opacity":fadeio(d-0.9)},pos=(W/2,1490))
    layer(f"dep{n}",txt("↓ "+depth,40,"#9FD8FF",800),s+0.9,e,{"opacity":fadeio(d-0.9)},pos=(W/2,1490))
    layer(f"fact{n}",txt(fact,58,"#FFFFFF",800,anim=[{"preset":"word_lift"}]),s+1.4,e,{"opacity":fadeio(d-1.4,0.05)},pos=(W/2,1610))
    layer(f"cnt{n}",{"kind":"text","text":f"CREATURE {n+1}/5","font":{"family":"inter-variable","size":36,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":4},s,e,
          {"scale":{"keyframes":[{"time":0,"value":[1.4,1.4],"easing":"ease_out"},{"time":0.35,"value":[1,1]}]}},pos=(W/2,330))
# ---- twist 53-57.5: counter 0 -> 1,121 ----
layer("tw0",txt("But wait…",80,"#FFFFFF",900),53,57.5,{"opacity":fadeio(4.5),"scale":popin(4.5,0.4)},pos=(W/2,640))
expr=("local t=math.min(1,math.max(0,(time-0.2)/1.6)); t=1-(1-t)^3; local n=math.floor(1121*t+0.5); "
      "if n>=1000 then local r=n-1000; local rs=tostring(r); if r<10 then rs='00'..rs elseif r<100 then rs='0'..rs end; return '1,'..rs end; return tostring(n)")
layer("tw1",{"kind":"text","text":{"expression":expr},"font":{"family":"inter-variable","size":260,"weight":900},"color":"#FFD34D","alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},53.3,57.5,
      {"opacity":fadeio(4.2,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":1.8,"value":[1,1],"easing":"ease_out"},{"time":2.0,"value":[1.15,1.15],"easing":"ease_in_out"},{"time":2.3,"value":[1,1]}]}},pos=(W/2,900))
layer("tw2",txt("NEW ocean species found in ONE year",64,"#FFFFFF",900,anim=[{"preset":"word_lift"}]),54.4,57.5,{"opacity":fadeio(3.1,0.05)},pos=(W/2,1130))
layer("tw3",txt("(Ocean Census, 2025–26)",38,"#9FD8FF",700),55,57.5,{"opacity":fadeio(2.5)},pos=(W/2,1260))
layer("twflash",{"kind":"color","color":"#FFFFFF"},53,53.5,{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.08,"value":0.3,"easing":"ease_in"},{"time":0.5,"value":0}]}})
# ---- outro 57.5-60 ----
layer("o1",txt("The deep isn't done yet.",84,"#FFFFFF",900),57.5,60,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1}]},"scale":popin(2.5,0.5)},pos=(W/2,880))
layer("o2",txt("Follow Explain in 60",64,"#FFD34D",900),58,60,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1}]}},pos=(W/2,1080))
# ---- vignette ----
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.55,"alpha":0.1},{"offset":1,"alpha":0.9}]}]}
layer("vignette",vig,0,T)
# ---- audio ----
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
# ---- HUD ----
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
layer("pill",shape([{"type":"rect","size":[420,80],"roundness":40},{"type":"fill","color":NAVY,"opacity":0.6}]),5,53,pos=(W/2,330))
# move creature counters on top of the pill
cnts=[l for l in L if l["id"].startswith("cnt")]; L[:]=[l for l in L if not l["id"].startswith("cnt")]+cnts
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#000207"},"layers":L}
json.dump(scene,open("ep02/scene.json","w")); print(len(L))
