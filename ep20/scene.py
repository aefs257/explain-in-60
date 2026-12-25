import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/c8b961a6-a735-4db3-8e89-b08c4ff5b843.m4a"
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
NAVY="#0E0E14"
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

ORG="#FF7A1A"; STK="#FFE45C"; STK2="#FF9CC2"; STK3="#8CE0FF"; RED="#FF4D5E"; GRN="#4ADE80"; WHT="#FFFFFF"; GRY="#8A8A99"; INK="#1C1C24"; LAV="#C9B8F0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#2A2A36"},{"offset":1,"color":"#0B0B10"}]}]}
layer("bg",bg,0,T)
random.seed(20)
for i in range(10):
    x=random.randint(40,1040); y=random.randint(300,1850); c=random.choice([STK,STK2,STK3]); r=random.randint(-20,20)
    lay=layer(f"note{i}",shape(rr(70,70,c,6,(0,0),0.12)),0,T,{"position":{"expression":f"return Vec.v2({x}, {y}+10*math.sin(time*0.6+{i}))"}},pos=(x,y)); lay["transform"]["rotation"]=r
def note(c,w=300,h=300,lines=3):
    it=rr(w,h,c,10,(0,0))+rr(w,30,c,0,(0,-h/2+15),0.6)
    for k in range(lines): it+=rr(w*0.7,10,INK,5,(0,-h/2+80+k*55),0.35)
    return it
def todo(): 
    it=rr(560,700,"#FAF7EE",20,(0,0))+rr(560,90,ORG,20,(0,-305))
    for k in range(5):
        y=-180+k*110
        it+=ring(50,50,INK,6,(-210,y))+rr(330,14,INK,7,(10,y),0.6)
    return it
def face(c,mood):
    it=ell(220,220,c,(0,0))+ell(26,34,INK,(-45,-25))+ell(26,34,INK,(45,-25))
    if mood=="sad": it+=line([(-50,60),(0,35),(50,60)],INK,10)
    elif mood=="happy": it+=line([(-55,35),(0,70),(55,35)],INK,10)
    else: it+=line([(-50,50),(50,50)],INK,10)
    return it
def person(c,op=1): return ell(140,140,c,(0,-150),op)+rr(220,260,c,90,(0,40),op)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*34; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":ORG},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.06+0.22*math.min(1,h)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":RED},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
TP=(W/2,1130)
layer("htodo",shape(todo()),0,2.5,{"opacity":fadeio(2.5,0.01,0.02),"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},"position":{"keyframes":[{"time":0,"value":list(TP)}],"expression":SHK}},pos=TP)
for side in (-1,1):
    half=rr(280,700,"#FAF7EE",20,(side*140,0))+rr(280,90,ORG,10,(side*140,-305))
    for k in range(5): half+=rr(150,14,INK,7,(side*140,-180+k*110),0.6)
    layer(f"hrip{side}",shape(half),2.5,5.0,{"opacity":fadeio(2.5,0.01),"position":{"keyframes":[{"time":0,"value":list(TP),"easing":"ease_out"},{"time":0.6,"value":[TP[0]+side*120,TP[1]+60]}]},
        "rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.6,"value":side*14}]}},pos=TP)
clk=ell(220,220,RED,(0,0))+ell(170,170,WHT,(0,0))+rr(12,70,INK,6,(0,-30))+rr(10,50,INK,5,(22,0))+ell(70,70,RED,(-90,-100))+ell(70,70,RED,(90,-100))+rr(20,40,INK,8,(-70,110))+rr(20,40,INK,8,(70,110))
layer("hclk",shape(clk),0.1,5.0,{"opacity":fadeio(4.9,0.02),"position":{"keyframes":[{"time":0,"value":[W/2+330,700]}],"expression":"local k=12*math.max(0.2,1-time*0.15); return value+Vec.v2(k*math.sin(time*60),math.abs(k*math.cos(time*30))*-1)"},"rotation":{"expression":"return 10*math.sin(time*50)"}},pos=(W/2+330,700))
cnt="local t=math.min(1,time/2.3); t=t*t; local m=math.floor(59*(1-t)); local s=math.floor((59*(1-t)-m)*60); local ss=s<10 and ('0'..tostring(s)) or tostring(s); local mm=m<10 and ('0'..tostring(m)) or tostring(m); return mm..':'..ss"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":200,"weight":900},"color":ORG,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.25}}]},0.05,5.0,
    {"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":2.3,"value":[1,1],"easing":"ease_out"},{"time":2.45,"value":[1.2,1.2]},{"time":2.7,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2-90,430))
T_("hlbl","UNTIL DEADLINE",0.4,5.0,570,56,STK,pop=False,x=W/2-90)
q=txt("Is it really LAZINESS?!",92,STK,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1720))
# ---- A 5-14 emotion problem ----
T_("a0","NOT A TIME PROBLEM",5.1,14.1,420,84,ORG)
cal=rr(300,280,WHT,24,(0,20))+rr(300,70,RED,20,(0,-100))
for r_ in range(3):
    for c_ in range(4): cal+=rr(46,36,"#D9D9E0",6,(-105+c_*70,10+r_*55))
S_("acal",cal,5.4,14.1,(W/2-230,860),{"scale":popin(8.7,0.3)})
S_("acx",line([(-150,-150),(150,150)],RED,24)+line([(-150,150),(150,-150)],RED,24),7.0,14.1,(W/2-230,860),{"scale":{"keyframes":[{"time":0,"value":[2,2],"easing":"ease_in"},{"time":0.2,"value":[1,1]}]}},fi=0.05)
heart=ell(160,160,STK2,(-55,-30))+ell(160,160,STK2,(55,-30))+path([(-130,0),(130,0),(0,150)],STK2)
S_("aht",heart,8.4,14.1,(W/2+230,860),{"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}],"expression":"local p=(time%0.8)/0.8; return value*(1+0.08*math.exp(-p*8))"}})
T_("acl","TIME",5.6,14.1,1110,52,GRY,900,x=W/2-230,pop=False)
T_("ahl","EMOTIONS",8.6,14.1,1110,52,STK2,900,x=W/2+230,pop=False)
S_("aq",rr(880,170,"#2A2A36",30,(0,0),0.95),10.0,14.1,(W/2,1380),{"scale":popin(4.1,0.3)})
T_("aqt","\"An emotion regulation problem\" — Tim Pychyl",10.0,14.1,1380,46,WHT,800,wrap=820,pop=False)
T_("a1","It's about FEELINGS, not the clock",11.0,14.1,1600,52,STK,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 relief loop ----
T_("b0","THE RELIEF LOOP",14.3,24.1,420,96,STK)
LC=(W/2,980); R=330
S_("bring",ring(2*R,2*R,WHT,8,(0,0),0.25),14.4,24.1,LC,{"rotation":{"expression":"return time*15"}})
items=[("TASK",face(STK3,"sad"),"boring / scary",-90,14.6),("AVOID",rr(120,220,INK,20,(0,0))+rr(100,180,"#3A7BD5",14,(0,5)),"scroll, snack, nap",30,16.4),("RELIEF",face(GRN,"happy"),"instant reward",150,19.0)]
for i,(lbl,ic,sub,ang,st) in enumerate(items):
    a=math.radians(ang); x=LC[0]+R*math.cos(a); y=LC[1]+R*math.sin(a)
    S_(f"bi{i}",ell(250,250,"#2A2A36",(0,0),0.95)+[ic][0] if False else ell(250,250,"#2A2A36",(0,0),0.95),st,24.1,(x,y),{"scale":popin(24.1-st,0.3)})
    S_(f"bic{i}",ic,st+0.1,24.1,(x,y),{"scale":{"keyframes":[{"time":0,"value":[0.25,0.25],"easing":POP},{"time":0.4,"value":[0.75,0.75]}]}})
    T_(f"bl{i}",lbl,st,24.1,y+165,46,[STK3,ORG,GRN][i],900,x=x,pop=False)
for i in range(3):
    a=math.radians(-30+i*120)
    S_(f"bar{i}",G([{"type":"polystar","starType":"polygon","points":3,"outerRadius":34},{"type":"fill","color":WHT}]),17.0+i*1.0,24.1,(LC[0]+R*math.cos(a),LC[1]+R*math.sin(a)),{"rotation":{"keyframes":[{"time":0,"value":-30+i*120+90}]}})
T_("b1","Brain learns: AVOID it → feel better",20.6,24.1,1620,54,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 future self stranger ----
T_("c0","YOU vs FUTURE YOU",24.3,34.1,420,96,STK3)
S_("cp1",person(STK),24.6,34.1,(W/2-230,920),{"scale":popin(9.5,0.3)})
T_("cp1l","YOU (now)",24.8,34.1,1180,48,STK,900,x=W/2-230,pop=False)
layer("cp2",shape(person(GRY,0.6)),25.6,34.1,{"opacity":fadeio(8.5,0.6),"position":{"keyframes":[{"time":0,"value":[W/2+230,920]}],"expression":"return value+Vec.v2(6*math.sin(time*1.5),0)"}},pos=(W/2+230,920))
T_("cq","?",26.0,34.1,780,140,WHT,x=W/2+230,anim=[{"preset":"shake","params":{"intensity":0.2}}])
T_("cp2l","FUTURE YOU",25.8,34.1,1180,48,GRY,900,x=W/2+230,pop=False)
T_("cst","…feels like a STRANGER",27.6,34.1,1330,64,WHT)
S_("csc",rr(760,100,"#2A2A36",50,(0,0),0.95),28.8,34.1,(W/2,1490),{"scale":popin(5.3,0.3)})
T_("csct","Brain scans: Hershfield et al., 2009",28.8,34.1,1490,40,LAV,800,pop=False)
S_("cnote",note(STK,240,200,2),30.8,34.1,(W/2+230,1700),{"position":{"keyframes":[{"time":0,"value":[W/2-230,1700],"easing":"ease_in_out"},{"time":1.0,"value":[W/2+230,1700]}]}})
layer("cnl",{"kind":"text","text":"\"Future me will do it\"","font":{"family":"inter-variable","size":34,"weight":900},"color":INK,"alignment":"center","wrapWidth":220,"verticalAlign":"center"},31.0,34.1,{"opacity":fadeio(3.1)},pos=(W/2+230,1700))
L[-1]["animations"]["position"]={"keyframes":[{"time":0,"value":[W/2-230,1700],"easing":"ease_in_out"},{"time":1.0,"value":[W/2+230,1700]}]}
# ---- D 34.2-44.5 relief fades ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
for i,(lbl,c,kf,st) in enumerate([("RELIEF",GRN,[{"time":0,"value":[1,0.9],"easing":"ease_in"},{"time":2.5,"value":[1,0.12]}],35.0),("STRESS",RED,[{"time":0,"value":[1,0.2],"easing":"ease_in"},{"time":6.5,"value":[1,1]}],35.6)]):
    x=W/2-200+i*400
    S_(f"dbx{i}",G([{"type":"rect","size":[220,620],"roundness":26},{"type":"stroke","color":WHT,"width":8}]),st,44.6,(x,1020),{"scale":popin(44.6-st,0.3)})
    layer(f"dfl{i}",shape(rr(180,580,c,20,(0,-290))),st+0.3,44.6,{"opacity":fadeio(44.3-st),"scale":{"keyframes":kf}},pos=(x,1310))
    T_(f"dl{i}",lbl,st,44.6,1390,52,c,900,x=x,pop=False)
S_("dclk",clk,39.0,44.6,(W/2,640),{"scale":{"keyframes":[{"time":0,"value":[0.5,0.5],"easing":"ease_in"},{"time":5.0,"value":[0.9,0.9]}]},"rotation":{"expression":"return 8*math.sin(time*40)"}})
T_("d1","Deadline gets closer… feelings get WORSE",40.4,44.6,1580,52,ORG,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 fix the feeling ----
T_("e0","FIX THE FEELING",44.8,53.6,420,96,GRN)
for i in range(4):
    st=45.8+i*0.5
    S_(f"est{i}",rr(200,60+i*90,[STK,STK2,STK3,GRN][i],10,(0,-(60+i*90)/2)),st,53.6,(W/2-330+i*200,1120),{"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":0.4,"value":[1,1]}]}})
S_("efig",person(WHT),47.6,53.6,(W/2-330,940),{"scale":{"keyframes":[{"time":0,"value":[0.35,0.35]}]}})
T_("e1","Make step ONE tiny",46.4,53.6,1240,62,STK,900)
S_("eheart",heart,49.6,53.6,(W/2,1440),{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.5,"value":[0.6,0.6]}],"expression":"local p=(time%0.8)/0.8; return value*(1+0.08*math.exp(-p*8))"}})
T_("e2","Go easy on yourself — it MIGHT help you start",50.0,53.6,1650,50,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","What are you putting off RIGHT NOW?",53.8,60,620,80,WHT)
for i,(lbl,c,r) in enumerate([("homework",STK,-6),("chores",STK2,4),("gym",STK3,-3)]):
    x=W/2-300+i*300; st=54.5+i*0.35
    lay=S_(f"on{i}",note(c,240,200,1),st,60,(x,920),{"scale":popin(60-st,0.3)}); lay["transform"]["rotation"]=r
    layer(f"ont{i}",{"kind":"text","text":lbl,"font":{"family":"inter-variable","size":44,"weight":900},"color":INK,"alignment":"center","verticalAlign":"center"},st,60,{"opacity":fadeio(60-st)},pos=(x,900))
T_("o2","Comment below • Follow Explain in 60",55.8,60,1180,52,STK,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0B0B10"},"layers":L}
json.dump(scene,open("ep20/scene.json","w")); print(len(L))
