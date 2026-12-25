import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/df2fd0a7-b606-47d5-b7bd-21df78c40562.m4a"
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
NAVY="#1E0D05"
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
# background warm gradient
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#3A1A08"},{"offset":0.55,"color":"#24100A"},{"offset":1,"color":"#14060F"}]}]}
layer("bg",bg,0,T)
# falling autumn leaves
random.seed(12)
for i in range(14):
    x=random.randint(40,1040); per=random.uniform(9,15); off=random.uniform(0,per); c=random.choice(["#E0702E","#C9461E","#F2A23A","#8C3A1A"])
    leaf=G([{"type":"ellipse","size":[34,18]},{"type":"fill","color":c,"opacity":0.55}])
    layer(f"leaf{i}",shape(leaf),0,T,{"position":{"expression":f"local p={per:.2f}; local u=((time+{off:.2f})%p)/p; return Vec.v2({x}+math.sin(time*1.1+{i})*60, -40+u*2000)"},
          "rotation":{"expression":f"return time*{random.randint(40,120)}"}})
drum=(rr(150,46,"#FFF4E0",23,(150,0))+ell(60,60,"#FFF4E0",(225,-22))+ell(60,60,"#FFF4E0",(225,22))+ell(330,230,"#B5651D",(-40,0))+ell(170,90,"#D9893A",(-70,-45),0.7))
# ---- hook 0-4.6 ----
S_("drum",grp(drum,(0,0),-20),0,4.6,(W/2,720),{"position":{"keyframes":[{"time":0,"value":[W/2,720]}],"expression":BOB},"scale":popin(4.6,0.3)})
for i in range(3):
    layer(f"z{i}",txt("Z",60+i*20,"#9FD8FF",900),0.6+i*0.4,4.6,{"opacity":fadeio(4.0-i*0.4),"position":{"expression":f"return Vec.v2(760+{i*50}+20*math.sin(time*2), 560-{i*70}-time*30)"}},pos=(760,560))
T_("h1","Does TURKEY make you SLEEPY?",0.2,4.6,1080,96)
T_("h2","The Thanksgiving myth, explained",1.0,4.6,1260,50,"#FFE08A",800,pop=False)
stamp=layer("stamp",{"kind":"shape","items":[{"type":"rect","size":[300,110],"roundness":14},{"type":"stroke","color":"#FF4D4D","width":10}]},2.6,4.6,{"opacity":fadeio(2.0,0.05),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_in"},{"time":0.2,"value":[1,1]}]}},pos=(W/2,1420))
stamp["transform"]["rotation"]=-12
st2=layer("stamp_t",txt("MYTH?",64,"#FF4D4D",900),2.6,4.6,{"opacity":fadeio(2.0,0.05),"scale":{"keyframes":[{"time":0,"value":[2.2,2.2],"easing":"ease_in"},{"time":0.2,"value":[1,1]}]}},pos=(W/2,1420))
st2["transform"]["rotation"]=-12
# ---- A 4.6-12.1 : tryptophan -> serotonin -> melatonin ----
mol=poly(6,70,"#C79BFF")+ell(26,26,"#C79BFF",(110,-30))+ell(26,26,"#C79BFF",(150,10))+G([{"type":"path","closed":False,"vertices":[{"point":[60,-20]},{"point":[110,-30]},{"point":[150,10]}]},{"type":"stroke","color":"#C79BFF","width":8}])
S_("mol",mol,4.6,12.1,(W/2,560),{"rotation":{"expression":"return 8*math.sin(time*1.5)"},"scale":popin(7.5,0.3)})
for i,(lbl,col) in enumerate([("TRYPTOPHAN","#C79BFF"),("SEROTONIN","#7FD1FF"),("MELATONIN","#FFE08A")]):
    s0=5.0+i*1.3
    S_(f"pill{i}",rr(520,96,"#2E1A10",48,(0,0),0.9),s0,12.1,(W/2,800+i*190),{"scale":popin(12.1-s0,0.3)})
    T_(f"pillt{i}",lbl,s0,12.1,800+i*190,56,col)
    if i<2: T_(f"arr{i}","↓",s0+0.6,12.1,895+i*190,56,"#FFFFFF",pop=False)
moon=ell(120,120,"#FFE08A")+ell(110,110,"#24100A",(36,-18))
S_("moon",moon,8.0,12.1,(W/2+330,1180),{"scale":popin(4.1,0.2)})
T_("a_cap","= the sleep hormone",8.3,12.1,1500,52,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 12.1-20.1 : turkey vs chicken bars ----
T_("b_t","Tryptophan per serving",12.2,20.1,520,58,"#FFE08A",800,pop=False)
for i,(lbl,x,c) in enumerate([("TURKEY",W/2-200,"#D9893A"),("CHICKEN",W/2+200,"#F2C46B")]):
    bar={"kind":"shape","items":[{"type":"rect","size":[230,520],"position":[0,-260],"roundness":20},{"type":"fill","color":c}]}
    layer(f"bar{i}",bar,12.4+i*0.5,20.1,{"opacity":fadeio(7.7-i*0.5,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0],"easing":"ease_out"},{"time":1.0,"value":[1,1]}]}},pos=(x,1240))
    T_(f"barl{i}",lbl,12.4+i*0.5,20.1,1310,52,"#FFFFFF",x=x)
T_("b_eq","≈",14.4,20.1,980,160,"#FFFFFF")
T_("b_cap","Nobody naps after a chicken sandwich",15.5,20.1,1480,54,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 20.1-32.1 : brain gate ----
T_("c_t","Your BRAIN has a gate",20.2,32.1,470,72,"#FFE08A")
brainzone={"kind":"shape","items":[{"type":"rect","size":[420,820],"roundness":40},{"type":"fill","color":"#E58BB5","opacity":0.16}]}
layer("bz",brainzone,20.3,32.1,{"opacity":fadeio(11.8)},pos=(W-230,1000))
T_("bz_t","BRAIN",20.5,32.1,640,44,"#F7B6D2",pop=False,x=W-230)
for i,(y,h) in enumerate([(760,340),(1250,340)]):
    S_(f"wall{i}",rr(40,h,"#FFE8C2",20),20.4,32.1,(W/2+60,y))
random.seed(5)
cols=["#FF9F43","#3DDC97","#4FB3FF","#FF6B6B"]
for i in range(16):
    y0=random.randint(640,1360); x0=random.randint(60,300); col=cols[i%4]; ph=random.uniform(0,6); sp=random.uniform(1.4,2.2)
    layer(f"aa{i}",shape(ell(46,46,col)),21+i*0.12,32.1,{"opacity":fadeio(11.1-i*0.12),
        "position":{"expression":f"local u=(math.sin(time*{sp:.2f}+{ph:.2f})+1)/2; return Vec.v2({x0}+u*({W/2+20}-{x0}), {y0}+10*math.sin(time*3+{i}))"}},pos=(x0,y0))
for i in range(3):
    layer(f"trp{i}",shape(ell(50,50,"#C79BFF")+ring(70,70,"#C79BFF",4,(0,0),0.6)),23+i*1.6,32.1,{"opacity":fadeio(9.1-i*1.6),
        "position":{"keyframes":[{"time":0,"value":[120,1005],"easing":"ease_in_out"},{"time":2.0,"value":[W/2+60,1005],"easing":"ease_in_out"},{"time":3.0,"value":[W-230,880+i*120]}],"expression":"return value+Vec.v2(0,6*math.sin(time*5))"}},pos=(120,1005))
T_("c_cap","Other amino acids crowd the door. Only a FEW tryptophan get in.",25.5,32.1,1560,52,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 32.1-42.1 : carbs -> insulin key ----
pie=(ell(360,360,"#E0A040")+ell(300,300,"#E0702E")+path([(0,0),(180,-30),(170,70)],"#24100A")+ell(40,40,"#F7C77E",(-80,-60))+ell(40,40,"#F7C77E",(40,80)))
S_("pie",pie,32.2,42.1,(W/2,640),{"scale":popin(9.9,0.2),"rotation":{"expression":"return 6*math.sin(time*1.5)"}})
T_("d_t","CARBS",32.6,42.1,880,110,"#FFE08A")
T_("d_s","pie • stuffing • potatoes",33.2,42.1,1000,50,"#FFFFFF",800,pop=False)
key=(ell(120,120,"#FFD34D")+ell(50,50,"#24100A")+rr(240,34,"#FFD34D",8,(170,0))+rr(30,60,"#FFD34D",4,(250,40))+rr(30,44,"#FFD34D",4,(200,34)))
S_("key",key,35,42.1,(W/2,1220),{"position":{"keyframes":[{"time":0,"value":[-300,1220],"easing":"ease_out"},{"time":1.0,"value":[W/2-60,1220]}],"expression":"return value+Vec.v2(0,10*math.sin(time*3))"},"rotation":{"keyframes":[{"time":0,"value":-30,"easing":"ease_out"},{"time":1.0,"value":0}]}})
T_("d_k","INSULIN",35.4,42.1,1340,54,"#FFD34D")
T_("d_cap","Insulin clears the competition, so tryptophan gets through",37.0,42.1,1520,52,"#FFFFFF",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 42.1-52.1 : calories counter ----
T_("e_w","But wait…",42.2,45.0,560,90,"#FFFFFF")
plate=(ell(420,420,"#F4EDE2")+ell(330,330,"#E8DDCB")+ell(150,110,"#B5651D",(-50,-40))+ell(110,90,"#F2D16B",(80,-50))+ell(120,90,"#7DBA5B",(60,70))+ell(100,80,"#E0702E",(-80,80)))
S_("plate",plate,42.4,52.1,(W/2,700),{"scale":popin(9.7,0.3),"rotation":{"expression":"return time*6"}})
cexpr=("local t=math.min(1,math.max(0,(time-0.2)/2.5)); t=1-(1-t)^3; local n=math.floor(3000*t+0.5); "
       "if n>=1000 then local th=math.floor(n/1000); local r=n-th*1000; local rs=tostring(r); if r<10 then rs='00'..rs elseif r<100 then rs='0'..rs end; return tostring(th)..','..rs..'+' end; return tostring(n)")
layer("cal",{"kind":"text","text":{"expression":cexpr},"font":{"family":"inter-variable","size":220,"weight":900},"color":"#FFD34D","alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},43.6,52.1,{"opacity":fadeio(8.5,0.2)},pos=(W/2,1110))
T_("cal_l","CALORIES in one holiday plate",44.2,52.1,1280,54,"#FFFFFF",800,pop=False)
T_("e_cap","Your body slows down to digest it all",46.5,52.1,1460,56,"#FFE08A",800,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT 52.1-60 : couch + blame the pie ----
couch=(rr(620,150,"#7A3B1F",40,(0,60))+rr(620,120,"#8E4A26",40,(0,-60))+rr(90,220,"#6A321A",40,(-330,40))+rr(90,220,"#6A321A",40,(330,40))
       +ell(140,140,"#F2C9A0",(-200,-30))+rr(380,110,"#4FB3FF",50,(30,-10)))
S_("couch",couch,52.2,60,(W/2,1300),{"scale":popin(7.8,0.4)})
for i in range(3):
    layer(f"zz{i}",txt("Z",56+i*18,"#9FD8FF",900),53+i*0.5,60,{"opacity":fadeio(7-i*0.5),"position":{"expression":f"return Vec.v2(330+{i*50}+18*math.sin(time*2), 1180-{i*60}-time*28)"}},pos=(330,1180))
T_("o1","It's not the turkey.",52.3,60,560,84,"#FFFFFF")
T_("o2","BLAME THE PIE",53.6,60,720,120,"#FFD34D")
T_("o3","Happy Thanksgiving! Follow Explain in 60",55.5,60,1560,52,"#FFFFFF",800,pop=False)
# vignette, audio, HUD
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.75}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#14060F"},"layers":L}
json.dump(scene,open("ep03/scene.json","w")); print(len(L))
