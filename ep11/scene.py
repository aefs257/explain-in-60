import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/b900ed54-da6d-4fde-8561-5eb7eb892014.m4a"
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
NAVY="#12061F"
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

CY="#3DE0F5"; PK="#FF4FA3"; BC="#F1E6D0"; YEL="#FFD34D"; RED="#FF4D5E"; GRN="#4ADE80"; LAV="#C9B8F0"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#2A1146"},{"offset":1,"color":"#08020F"}]}]}
layer("bg",bg,0,T)
random.seed(11)
for i in range(18):
    x=random.randint(20,1060); y=random.randint(300,1800); per=random.uniform(10,18); off=random.uniform(0,per); sz=random.choice([8,12,18])
    layer(f"bub{i}",shape(ring(sz,sz,CY,3,(0,0),0.5)),0,T,{"position":{"expression":f"return Vec.v2({x}+18*math.sin(time*0.5+{i}), {y}-((time+{off:.2f})*30)%320)"}},pos=(x,y))
def upper(c=BC): return rr(150,400,c,70,(0,-250))+ell(220,120,c,(0,-70))
def lower(c=BC): return rr(150,400,c,70,(0,250))+ell(220,120,c,(0,70))
def capsule(): return ell(300,300,CY,(0,0),0.28)+ring(320,320,CY,10,(0,0),0.9)
SHK="local k=math.max(0,0.5-time)*40; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def joint(pfx,s,e,pos,sc=1.0,apart=None,shake=False,fi=0.3):
    x,y=pos; d=snap(e)-snap(s)
    sca={"keyframes":[{"time":0,"value":[sc,sc]}]}
    if shake: sca={"keyframes":[{"time":0,"value":[sc*1.7,sc*1.7],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[sc,sc]}]}
    for nm,items,dy in [("cap",capsule(),0),("up",upper(),-1),("lo",lower(),1)]:
        an={"opacity":fadeio(d,fi),"scale":sca}
        if apart and dy:
            t0,t1,g=apart
            an["position"]={"keyframes":[{"time":t0,"value":[x,y],"easing":"ease_in"},{"time":t1,"value":[x,y+dy*g*sc]}]}
        else: an["position"]={"keyframes":[{"time":0,"value":[x,y]}]}
        if shake: an["position"]["expression"]=SHK
        layer(pfx+nm,shape(items),s,e,an,pos=(x,y))
def bubble(id,s,e,pos,sz=170,t0=0):
    d=snap(e)-snap(s)
    layer(id,shape(ell(sz,sz,"#FFFFFF",(0,0),0.25)+ring(sz,sz,"#FFFFFF",8,(0,0))+ell(sz*0.25,sz*0.18,"#FFFFFF",(-sz*0.2,-sz*0.22),0.9)),s,e,
      {"opacity":fadeio(d,0.05),"scale":{"keyframes":[{"time":t0,"value":[0,0],"easing":POP},{"time":t0+0.3,"value":[1,1]}]}},pos=pos)
def burst(id,s,e,pos,c=YEL,r=200):
    d=snap(e)-snap(s)
    layer(id,shape(G([{"type":"polystar","starType":"star","points":12,"outerRadius":r,"innerRadius":r*0.55},{"type":"fill","color":c}])),s,e,
      {"opacity":fadeio(d,0.02,0.3),"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.25,"value":[1,1]}]},"rotation":{"expression":"return time*40"}},pos=pos)
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#7A0E5A"},0,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; local h=math.exp(-p*9)+0.6*math.exp(-math.max(0,p-0.24)*9)*(p>0.24 and 1 or 0); return 0.10+0.30*math.min(1,h)"}})
layer("flash",{"kind":"color","color":"#FFFFFF"},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.8,"easing":"ease_out"},{"time":0.4,"value":0}]}})
joint("hj",0,5.0,(W/2,1000),1.0,apart=(1.85,2.05,45),shake=True,fi=0.01)
burst("hb",2.0,3.0,(W/2,1000),YEL,230)
bubble("hbub",2.0,5.0,(W/2,1000),150)
ck={"kind":"text","text":"CRACK!","font":{"family":"inter-variable","size":210,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":0.4}}]}
layer("hck",ck,0.05,5.0,{"opacity":fadeio(4.95,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":2.0,"value":[1,1],"easing":"ease_out"},{"time":2.15,"value":[1.2,1.2]},{"time":2.4,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-200,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.5,"value":-8}]}},pos=(W/2,470))
q=txt("Is that your BONES breaking?",84,PK,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.5,5.0,{"opacity":fadeio(2.5,0.05),"scale":popin(2.5,0.3)},pos=(W/2,1560))
# ---- A 5-14 anatomy ----
T_("a0","INSIDE A KNUCKLE",5.2,14.1,420,92,CY)
joint("aj",5.3,14.1,(W/2,1000),0.95)
for i,(lbl,x,y,s,c) in enumerate([("BONE",W/2-300,720,6.6,BC),("CAPSULE",W/2+320,900,8.0,CY),("SYNOVIAL\nFLUID",W/2-350,1060,9.3,CY),("BONE",W/2+300,1280,6.8,BC)]):
    S_(f"ach{i}",rr((260 if "\n" in lbl else len(lbl)*30+70),(130 if "\n" in lbl else 80),"#1B0B2E",40,(0,0),0.95),s,14.1,(x,y),{"scale":popin(14.1-s,0.3)})
    T_(f"al{i}",lbl,s,14.1,y,42,c,800,x=x)
T_("a1","Slippery liquid = smooth gliding",10.8,14.1,1580,56,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-25 bubble forms ----
T_("b0","STRETCH THE JOINT…",14.3,25.1,420,84,"#FFFFFF")
joint("bj",14.4,25.1,(W/2,1020),0.95,apart=(2.0,4.6,55))
for i in range(3):
    layer(f"barr{i}",shape(path([(-40,-50),(40,-50),(40,10),(70,10),(0,70),(-70,10),(-40,10)],RED)),16.6+i*0.4,19.6,{"opacity":fadeio(3.0-i*0.4,0.1),"position":{"keyframes":[{"time":0,"value":[W/2+340,640]},{"time":1.0,"value":[W/2+340,720]}],"expression":"return value+Vec.v2(0,10*math.sin(time*8))"}},pos=(W/2+340,640+i*0))
T_("bp","PRESSURE",16.6,19.6,560,52,RED,x=W/2+300)
burst("bb",19.6,20.6,(W/2,1020),YEL,220)
bubble("bbub",19.6,25.1,(W/2,1020),150)
T_("bpop","POP!",19.6,22.5,700,150,YEL,anim=[{"preset":"shake","params":{"intensity":0.4}}])
T_("b1","A GAS BUBBLE suddenly forms",20.4,25.1,1580,64,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- C 25.2-34 MRI ----
T_("c0","2015 • FILMED IN AN MRI",25.3,34.1,420,74,CY)
mri=ring(720,720,"#8F86A8",70,(0,0))+ring(560,560,"#4A3F63",10,(0,0))+ell(540,540,"#0C0418",(0,0),0.9)
S_("mri",mri,25.4,34.1,(W/2,930),{"scale":popin(8.7,0.3),"rotation":{"expression":"return time*6"}})
joint("cj",25.6,34.1,(W/2,930),0.5,apart=(3.0,3.4,40))
bubble("cbub",25.6,34.1,(W/2,930),80,t0=3.4)
layer("scan",shape(rr(520,8,CY,4,(0,0),0.9)),25.8,34.1,{"opacity":fadeio(8.3),"position":{"keyframes":[{"time":0,"value":[W/2,930]}],"expression":"return Vec.v2(540, 930+240*math.sin(time*2.4))"}},pos=(W/2,930))
cnt="local t=math.min(1,math.max(0,time)/3.0); t=1-(1-t)^3; return tostring(math.floor(310*t+0.5))..' ms'"
layer("ccnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":160,"weight":900},"color":YEL,"alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},26.0,34.1,
    {"opacity":fadeio(8.1,0.1),"scale":{"keyframes":[{"time":3.0,"value":[1,1],"easing":"ease_out"},{"time":3.15,"value":[1.2,1.2],"easing":"ease_in_out"},{"time":3.4,"value":[1,1]}]}},pos=(W/2,1420))
T_("c1","Less than 1/3 of a second",29.4,34.1,1580,60,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-42 cooldown ----
T_("d0","COOLDOWN",34.3,42.1,420,110,PK)
S_("dring",ring(600,600,"#FFFFFF",30,(0,0),0.15),34.4,42.1,(W/2,920),{"scale":popin(7.7,0.3)})
prog={"kind":"shape","items":[{"type":"ellipse","size":[600,600]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0.3,"value":0,"easing":"linear"},{"time":7.0,"value":1}]}},{"type":"stroke","color":PK,"width":30}]}
layer("dprog",prog,34.4,42.1,{"opacity":fadeio(7.7),"rotation":{"keyframes":[{"time":0,"value":-90}]}},pos=(W/2,920))
mcnt="local t=math.min(1,math.max(0,time-0.3)/6.7); return tostring(math.floor(20*t))"
layer("dcnt",{"kind":"text","text":{"expression":mcnt},"font":{"family":"inter-variable","size":220,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","stroke":{"width":16,"color":NAVY,"order":"fill-over-stroke"}},34.4,42.1,{"opacity":fadeio(7.7)},pos=(W/2,890))
T_("dmin","MINUTES",34.6,42.1,1030,52,LAV,800,pop=False)
bubble("dbub",34.4,42.1,(W/2+330,1300),120)
T_("d1","…until the same knuckle can crack again",36.5,42.1,1480,56,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- E 42.2-53.5 arthritis ----
T_("e0","ARTHRITIS?",42.3,53.6,420,120,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}])
def hand(c,flip=1): 
    return rr(170,160,c,50,(0,50))+sum([rr(36,h,c,18,(x*flip,-30-h/2+20)) for x,h in [(-60,110),(-20,140),(20,130),(60,100)]],[])+rr(36,90,c,18,(-105*flip,30))
for i,(lbl,sub,c,fl) in enumerate([("LEFT HAND","cracked for 60 YEARS",YEL,1),("RIGHT HAND","never cracked",LAV,-1)]):
    x=W/2-240+i*480; s=43.8+i*1.6
    S_(f"ec{i}",rr(440,520,"#1B0B2E",40,(0,0),0.95),s,53.6,(x,840),{"scale":popin(53.6-s,0.3)})
    T_(f"el{i}",lbl,s,53.6,630,44,c,900,x=x,pop=False)
    S_(f"eh{i}",hand(c,fl),s+0.1,53.6,(x,800),{"scale":popin(53.6-s,0.3)})
    T_(f"es{i}",sub,s+0.3,53.6,1010,40,"#FFFFFF",800,x=x,wrap=400,pop=False)
    T_(f"eok{i}","NO ARTHRITIS ✓",46.6,53.6,1170,46,GRN,900,x=x)
S_("eig",rr(700,100,YEL,50,(0,0),0.95),48.2,53.6,(W/2,1330),{"scale":popin(5.4,0.3)})
layer("eigt",{"kind":"text","text":"IG NOBEL PRIZE • 2009","font":{"family":"inter-variable","size":50,"weight":900},"color":"#1B0B2E","alignment":"center","verticalAlign":"center"},48.2,53.6,{"opacity":fadeio(5.4),"scale":popin(5.4,0.3)},pos=(W/2,1330))
T_("e1","Bigger studies: NO LINK found",49.5,53.6,1500,62,"#FFFFFF",anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Knuckle cracker?",53.8,60,620,104,"#FFFFFF")
for i,(lbl,c) in enumerate([("YES",GRN),("NO",RED)]):
    S_(f"yn{i}",rr(320,150,c,40,(0,0),0.95),54.6+i*0.4,60,(W/2-200+i*400,880),{"scale":popin(5.4-i*0.4,0.3)})
    T_(f"ynt{i}",lbl,54.6+i*0.4,60,880,80,"#FFFFFF",x=W/2-200+i*400)
T_("o2","Comment below • Follow Explain in 60",55.8,60,1110,52,YEL,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#08020F"},"layers":L}
json.dump(scene,open("ep11/scene.json","w")); print(len(L))
