import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/c337b0e4-c35e-4b7b-ae6d-66b2ce98dbdb.m4a"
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
NAVY="#0A0A22"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE0FF"; GRY="#B5B8D6"; GRN="#5BE38A"; RED="#FF4D5E"; PNK="#FF8FB0"; ORG="#FFA24D"; DRK="#0E0F26"; SKN="#F2C29B"; SKD="#D9A27A"; CHR="#3B3F7A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0F1030"},{"offset":0.6,"color":"#2A1E5C"},{"offset":1,"color":"#6E2A36"}]}]}
layer("bg",bg,0,T)
def foot(s=1.0,c=SKN):
    it=rr(170*s,360*s,c,80*s,(0,-60*s))+rr(380*s,170*s,c,85*s,(110*s,90*s))
    for k,(x,r) in enumerate([(270,62),(215,50),(170,44),(130,40),(95,36)]):
        it+=ell(r*s,r*s*1.2,c,((x)*s+20*s,(30-k*4)*s))
    return it+ell(60*s,40*s,SKD,(-30*s,150*s),0.5)
def sparks(id,s,e,cx,cy,n=10,r=260,c=YEL,seed=1):
    d=snap(e)-snap(s); rnd=random.Random(seed)
    for i in range(n):
        a=rnd.uniform(0,6.28); rr_=rnd.uniform(0.5,1)*r; x=cx+math.cos(a)*rr_; y=cy+math.sin(a)*rr_; ph=rnd.uniform(0,1)
        pts=[(-24,0),(-8,-14),(8,10),(24,-4)]
        layer(f"{id}{i}",shape(line(pts,c,8)),s,e,{"opacity":{"expression":f"local p=((time*3)+{ph:.2f})%1; return (p<0.5) and 1 or 0"},"rotation":{"keyframes":[{"time":0,"value":math.degrees(a)}]},"scale":{"expression":f"local p=((time*3)+{ph:.2f})%1; local s=0.6+p; return Vec.v2(s,s)"}},pos=(x,y))
def nerve(id,s,e,y,blocked_at=None,c=YEL,x0=-420,x1=420):
    d=snap(e)-snap(s)
    pts=[(x0+i*(x1-x0)/8,18*math.sin(i*1.4)) for i in range(9)]
    S_(id,line(pts,c,14),s,e,(W/2,y),{"scale":{"keyframes":[{"time":0,"value":[0.05,1],"easing":"ease_out"},{"time":0.8,"value":[1,1]}]}})
    for k in range(4):
        stop=f"math.min(p*{x1-x0},{(blocked_at-x0) if blocked_at is not None else 99999})"
        layer(f"{id}d{k}",shape(ell(40,40,WHT,(0,0))+ell(70,70,c,(0,0),0.35)),s+0.8,e,{"opacity":fadeio(d-0.8,0.1),"position":{"keyframes":[{"time":0,"value":[W/2+x0,y]}],"expression":f"local p=((time*0.5)+{k*0.25})%1; return value+Vec.v2({stop},0)"}},pos=(W/2+x0,y))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.3,"value":0}]}})
FC=(W/2-60,1180)
layer("hfoot",shape(foot(1.3)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(FC)}],"expression":"local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50+((time>2) and 8 or 0); return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=FC)
for i in range(3):
    layer(f"hz{i}",txt("Z",110-i*20,CYN,900,wrap=200),0,2.0,{"opacity":{"expression":f"local p=((time+{i*0.4})%1.2)/1.2; return 1-p*0.8"},"position":{"keyframes":[{"time":0,"value":[W/2+260,900]}],"expression":f"local p=((time+{i*0.4})%1.2)/1.2; return value+Vec.v2(p*120,-p*200)"}},pos=(W/2+260,900))
layer("flash2",{"kind":"color","color":YEL},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.5,"value":0}]}})
sparks("hs",2.0,5.0,W/2,1180,14,380,YEL,48)
HT("ht1","FOOT ASLEEP?",0,1.0,440,170,CYN)
HT("ht2","NOT YOUR BLOOD",1.0,2.0,440,140,RED)
HT("ht3","PINS & NEEDLES!",2.0,3.4,440,140,YEL)
HT("ht4","FIX: SECONDS",3.4,5.0,440,150,GRN,0.3)
# ---- A 5-14 myth ----
T_("a0","THE MYTH",5.1,9.0,400,120,PNK)
S_("achair",rr(520,60,CHR,20,(0,0))+rr(50,300,CHR,10,(-220,180))+rr(50,300,CHR,10,(220,180))+rr(60,420,CHR,20,(-245,-200)),5.4,14.1,(W/2,1300),{"scale":popin(8.7,0.3)})
S_("afoot",foot(0.7),5.6,14.1,(W/2-20,1190),{"scale":popin(8.5,0.3)})
S_("ablood",line([(-380,0),(-120,0)],RED,26)+line([(120,0),(380,0)],RED,26),6.0,9.0,(W/2,760),{"scale":popin(3,0.3)})
T_("ax","X",7.0,9.0,760,140,RED,900)
T_("a1","\"cuts off the blood\"",6.4,9.0,900,58,GRY,800,pop=False)
T_("a2","MOSTLY YOUR NERVES",9.1,14.1,400,100,YEL,wrap=1000)
nerve("anv",9.4,14.1,760,None)
T_("a3","doctors say",10.2,14.1,900,50,GRY,800,pop=False)
# ---- B 14.2-24 wires ----
T_("b0","NERVES = WIRES",14.3,24.1,400,110,YEL)
S_("bbrain",ell(220,180,PNK,(0,0))+line([(-60,-20),(0,10),(60,-30)],"#C85A8A",10),14.6,24.1,(W/2+380,760),{"scale":popin(9.5,0.3)})
nerve("bnv",14.8,24.1,760,140,YEL,-420,320)
S_("bpress",rr(220,260,CHR,30,(0,0)),18.6,24.1,(W/2+140,690),{"position":{"keyframes":[{"time":0,"value":[W/2+140,420],"easing":"ease_in"},{"time":0.4,"value":[W/2+140,640]}]}})
T_("bx","BLOCKED",19.4,24.1,960,90,RED,900)
S_("bfoot",foot(0.85,"#C9B9C9"),20.4,24.1,(W/2-40,1380),{"scale":popin(3.7,0.3)})
T_("b1","foot goes NUMB",21.0,24.1,1730,72,CYN,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 waking ----
T_("c0","THEN YOU MOVE",24.3,34.1,400,110,GRN)
S_("cfoot",foot(1.0),24.6,34.1,(W/2-40,1180),{"scale":popin(9.5,0.3),"rotation":{"expression":"return (time>2.5) and 3*math.sin(time*40) or 0"}})
sparks("cs",27.0,34.1,W/2,1180,16,420,YEL,7)
layer("cname",txt("PARESTHESIA",120,YEL,900,wrap=1000),29.0,34.1,{"opacity":fadeio(5.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-200,"easing":"ease_out"},{"time":0.6,"value":-3}]}},pos=(W/2,1620))
T_("c1","nerves wake up",25.8,34.1,620,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("c2","= pins and needles",30.5,34.1,1750,56,GRY,800,pop=False)
# ---- D 34.2-44.5 caveat ----
T_("d0","But wait… BLOOD HELPS TOO",34.3,44.6,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
layer("dart",shape(rr(760,70,RED,35,(0,0))),35.2,44.6,{"opacity":fadeio(9.4,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":2.0,"value":[1,1],"easing":"ease_in_out"},{"time":2.6,"value":[1,0.35]}]}},pos=(W/2,700))
for i in range(5):
    layer(f"dcell{i}",shape(ell(46,30,"#FF8A9A",(0,0))),35.6,44.6,{"opacity":fadeio(9,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-360,700]}],"expression":f"local sp=(time<2.6) and 0.5 or 0.12; local p=((time*sp)+{i*0.2})%1; return value+Vec.v2(p*720,0)"}},pos=(W/2-360,700))
T_("d1","squeezed arteries = less fuel for nerves",37.0,44.6,860,52,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=960)
S_("dcross",rr(220,70,WHT,14,(0,0))+rr(70,220,WHT,14,(0,0)),40.2,44.6,(W/2-300,1330),{"scale":popin(4.4,0.3)})
T_("d2","tingles often, for no reason?",40.6,44.6,1260,54,PNK,900,x=W/2+140,pop=False,wrap=600)
T_("d3","see a DOCTOR",41.4,44.6,1400,76,YEL,900,x=W/2+140,pop=False,wrap=600)
# ---- E 44.7-53.5 fix ----
T_("e0","THE FIX: MOVE IT",44.8,53.6,400,110,GRN,wrap=1000)
S_("efoot",foot(1.0),45.2,53.6,(W/2-40,1000),{"scale":popin(8.4,0.3),"rotation":{"expression":"return 14*math.sin(time*7)"}})
for k,(lbl,y) in enumerate([("shift position",1380),("wiggle & roll",1470)]):
    T_(f"el{k}","✓ "+lbl,46.0+k*1.0,53.6,y,64,WHT,900,pop=False)
layer("e12",txt("1–2 MIN",150,YEL,900,wrap=800),49.0,53.6,{"opacity":fadeio(4.6,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,1730))
T_("e1","usually back in",48.6,53.6,1600,40,GRY,800,pop=False)
# ---- OUT ----
T_("o1","Foot asleep again?",53.8,60,470,80,WHT,wrap=1040)
T_("o2","Don't blame your BLOOD.",55.0,60,640,84,CYN,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,YEL,800,pop=False)
S_("ofoot",foot(1.0),54.2,60,(W/2-40,1300),{"scale":popin(5.8,0.3)})
sparks("os",55.0,60,W/2,1300,8,330,YEL,3)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0F1030"},"layers":L}
json.dump(scene,open("ep48/scene.json","w")); print(len(L))
