import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/daed3c42-e34e-497b-ac8a-68eed21e26fb.m4a"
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
NAVY="#03101F"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#8FEAFF"; ICE="#BFEFFF"; ICD="#7CCBEB"; GRY="#B9D3E3"; GRN="#5BE38A"; RED="#FF5A6E"; WAT="#3D8DD9"; DRK="#06182E"; CLR="#2C7FB8"; ORG="#FFA24D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#061A30"},{"offset":0.6,"color":"#0E3A60"},{"offset":1,"color":"#1C5C80"}]}]}
layer("bg",bg,0,T)
random.seed(49)
for i in range(18):
    x=random.randint(30,1050); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"flk{i}",txt("*",random.choice([40,60,80]),WHT,900,wrap=100),0,T,{"opacity":{"expression":f"return 0.08+0.2*math.max(0,math.sin(time*1.1+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(10*math.sin(time*0.7+{ph:.2f}),(time*25)%120)"}},pos=(x,y))
def cube(s=1.0,cloud=True):
    it=rr(420*s,420*s,ICE,70*s,(0,0),0.92)+rr(420*s,420*s,ICD,70*s,(16*s,16*s),0.0)
    it+=G([{"type":"rect","size":[420*s,420*s],"roundness":70*s},{"type":"stroke","color":WHT,"width":8*s,"opacity":0.8}])
    if cloud: it+=ell(220*s,200*s,WHT,(0,10*s),0.85)+ell(150*s,130*s,WHT,(-20*s,0),0.6)
    it+=rr(40*s,140*s,WHT,20*s,(-140*s,-90*s),0.7)
    return it
def bubbles(id,s,e,cx,cy,n=14,r=90,seed=1,inward=False,R0=190):
    d=snap(e)-snap(s); rnd=random.Random(seed)
    for i in range(n):
        a=rnd.uniform(0,6.28); rr_=rnd.uniform(0.2,1)*r; ph=rnd.uniform(0,6); sz=rnd.choice([14,18,24])
        if inward:
            x0=cx+math.cos(a)*R0; y0=cy+math.sin(a)*R0; dx=math.cos(a)*(rr_-R0); dy=math.sin(a)*(rr_-R0)
            ex=f"local p=math.min(1,time/3.0); return value+Vec.v2({dx:.1f}*p,{dy:.1f}*p)+Vec.v2(4*math.sin(time*5+{ph:.2f}),0)"
            layer(f"{id}{i}",shape(ring(sz,sz,WHT,4)),s,e,{"opacity":fadeio(d,0.2),"position":{"keyframes":[{"time":0,"value":[x0,y0]}],"expression":ex}},pos=(x0,y0))
        else:
            x=cx+math.cos(a)*rr_; y=cy+math.sin(a)*rr_
            layer(f"{id}{i}",shape(ring(sz,sz,WHT,4)),s,e,{"opacity":fadeio(d,0.2),"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(5*math.sin(time*3+{ph:.2f}),5*math.cos(time*2.5+{ph:.2f}))"}},pos=(x,y))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1150)
layer("hcube",shape(cube(1.3)),0,2.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"rotation":{"expression":"return 8*math.sin(time*3)"},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
layer("flash2",{"kind":"color","color":CYN},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.5,"value":0}]}})
for k,(dx,dy,rot) in enumerate([(-1,-1,-25),(1,-1,20),(-1,1,15),(1,1,-18)]):
    layer(f"hsh{k}",shape(rr(270,270,ICE,40,(0,0),0.9)+ell(120,110,WHT,(-dx*50,-dy*50),0.8)),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"position":{"keyframes":[{"time":0,"value":[CC[0]+dx*140,CC[1]+dy*140],"easing":"ease_out"},{"time":0.6,"value":[CC[0]+dx*260,CC[1]+dy*230]}]},"rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.6,"value":rot}]}},pos=(CC[0]+dx*140,CC[1]+dy*140))
for i in range(12):
    a=i*0.52
    layer(f"hair{i}",shape(ring(30,30,WHT,5)),2.0,5.0,{"opacity":fadeio(3,0.02,0.3),"position":{"keyframes":[{"time":0,"value":[CC[0],CC[1]],"easing":"ease_out"},{"time":1.0,"value":[CC[0]+math.cos(a)*200,CC[1]+math.sin(a)*200-60]}]}},pos=CC)
HT("ht1","CLOUDY ICE?",0,1.0,440,170,CYN)
HT("ht2","IT'S HIDING AIR",1.0,2.0,440,140,WHT)
HT("ht3","TRAPPED BUBBLES!",2.0,3.4,440,130,YEL)
HT("ht4","BOILING WON'T FIX",3.4,5.0,440,125,RED,0.3)
# ---- A 5-14 outside in ----
T_("a0","IT FREEZES OUTSIDE-IN",5.1,14.1,400,92,CYN,wrap=1000)
S_("atray",rr(520,520,"#1B4F7A",80,(0,0))+G([{"type":"rect","size":[520,520],"roundness":80},{"type":"stroke","color":WHT,"width":8}]),5.4,14.1,(W/2,1050),{"scale":popin(8.7,0.3)})
layer("awater",shape(rr(470,470,WAT,70,(0,0))),5.6,14.1,{"opacity":fadeio(8.5,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":2.0,"value":[1,1],"easing":"ease_in_out"},{"time":7.0,"value":[0.45,0.45]}]}},pos=(W/2,1050))
bubbles("aab",5.8,14.1,W/2,1050,16,200,3)
T_("a1","tap water holds AIR",6.0,14.1,700,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","clear ice shell forms first",9.5,14.1,1440,60,ICE,900,pop=False)
for k,(x,y) in enumerate([(-300,-300),(300,-300),(-300,300),(300,300)]):
    S_(f"aarw{k}",line([(0,0),(-x*0.25,-y*0.25)],YEL,12),9.0,14.1,(W/2+x*0.95,1050+y*0.95),{"scale":popin(5.1,0.3)})
T_("a3","→ freezing moves IN",10.8,14.1,1560,50,YEL,800,pop=False)
# ---- B 14.2-24 trapped ----
T_("b0","NOWHERE TO ESCAPE",14.3,24.1,400,100,YEL,wrap=1000)
S_("bcube",rr(560,560,ICE,90,(0,0),0.92)+G([{"type":"rect","size":[560,560],"roundness":90},{"type":"stroke","color":WHT,"width":8}]),14.6,24.1,(W/2,1050),{"scale":popin(9.5,0.3)})
layer("bwat",shape(rr(220,220,WAT,40,(0,0))),14.8,24.1,{"opacity":fadeio(9.3,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":5.0,"value":[0.15,0.15]}]}},pos=(W/2,1050))
bubbles("bbb",15.2,24.1,W/2,1050,22,90,9,True,250)
T_("b1","air gets PUSHED to the middle",16.0,24.1,700,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","trapped as tiny BUBBLES",20.0,24.1,1440,72,CYN,900,pop=False)
# ---- C 24.2-34 scatter light ----
T_("c0","WHY IT LOOKS WHITE",24.3,34.1,400,100,WHT,wrap=1000)
S_("ccube",cube(1.3),24.6,34.1,(W/2,1080),{"scale":popin(9.5,0.3)})
for k in range(5):
    y0=760+k*60
    S_(f"cray{k}",line([(-420,0),(-160,0)],YEL,10),25.6+k*0.15,34.1,(W/2,y0+300),{"scale":{"keyframes":[{"time":0,"value":[0.05,1],"easing":"ease_out"},{"time":0.6,"value":[1,1]}]}})
    a=-0.9+k*0.45
    S_(f"crs{k}",line([(0,0),(math.cos(a)*300,math.sin(a)*300)],YEL,8),27.0+k*0.15,34.1,(W/2+20,1080),{"scale":popin(7-k*0.15,0.1)})
T_("c1","bubbles SCATTER light",27.6,34.1,1480,72,YEL,900,anim=[{"preset":"word_lift"}],pop=False)
T_("c2","mostly AIR, not dirt",29.6,34.1,1600,62,GRN,900,pop=False)
T_("c3","(minerals might gather too)",31.0,34.1,1700,44,GRY,800,pop=False)
# ---- D 34.2-44.5 boiling myth ----
T_("d0","But wait… BOIL IT FIRST?",34.3,44.6,400,88,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dpot",rr(420,260,"#9AA8B8",30,(0,40))+rr(500,40,"#C8D2DC",20,(0,-100))+rr(80,30,"#C8D2DC",15,(-280,-20))+rr(80,30,"#C8D2DC",15,(280,-20)),35.0,44.6,(W/2-230,860),{"scale":popin(9.6,0.3)})
for i in range(3):
    layer(f"dst{i}",shape(line([(0,0),(15,-40),(-10,-80),(10,-120)],WHT,10)),35.4,40.0,{"opacity":{"expression":f"local p=((time+{i*0.4})%1.2)/1.2; return math.sin(p*3.14)*0.8"},"position":{"keyframes":[{"time":0,"value":[W/2-280+i*80,720]}],"expression":f"local p=((time+{i*0.4})%1.2)/1.2; return value+Vec.v2(0,-p*60)"}},pos=(W/2-280+i*80,720))
S_("dcube",cube(0.8),37.5,44.6,(W/2+330,880),{"scale":popin(7.1,0.3)})
T_("d1","removes SOME air…",36.6,44.6,1130,64,WHT,900,pop=False)
T_("d2","center still HAZY",38.6,44.6,1240,76,RED,900,pop=False)
layer("ddir",txt("DIRECTION",150,YEL,900,wrap=1000),40.8,44.6,{"opacity":fadeio(3.8,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-200,"easing":"ease_out"},{"time":0.6,"value":-3}]}},pos=(W/2,1520))
T_("d3","is the real problem",41.4,44.6,1660,54,GRY,800,pop=False)
# ---- E 44.7-53.5 cooler ----
T_("e0","THE COOLER TRICK",44.8,53.6,400,110,GRN,wrap=1000)
S_("ebox",rr(600,640,"#E45A4A",50,(0,0))+rr(520,560,"#173A5A",30,(0,20)),45.2,53.6,(W/2,1080),{"scale":popin(8.4,0.3)})
layer("ewat",shape(rr(500,520,WAT,24,(0,0))),45.6,53.6,{"opacity":fadeio(8,0.2)},pos=(W/2,1100))
layer("eice",shape(rr(500,520,ICE,24,(0,260),0.95)),46.4,53.6,{"opacity":fadeio(7.2,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.02],"easing":"ease_in_out"},{"time":4.0,"value":[1,0.66]}]}},pos=(W/2,840))
for i in range(6):
    x=W/2-180+i*70
    layer(f"eb{i}",shape(ring(24,24,WHT,4)),47.0+i*0.1,53.6,{"opacity":fadeio(6.6-i*0.1,0.2),"position":{"keyframes":[{"time":0,"value":[x,1050],"easing":"ease_in_out"},{"time":4.0,"value":[x,1290]}]}},pos=(x,1050))
T_("e1","lid OFF → freezes top-down",47.0,53.6,700,60,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("e2","air pushed to the BOTTOM",49.6,53.6,1470,60,CYN,900,pop=False)
T_("e3","top = CRYSTAL CLEAR",50.6,53.6,1600,72,YEL,900,pop=False)
# ---- OUT ----
T_("o1","Cloudy ice again?",53.8,60,470,84,WHT,wrap=1040)
T_("o2","It's just HIDING AIR.",55.0,60,640,90,CYN,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,YEL,800,pop=False)
S_("ocube",cube(1.0),54.2,60,(W/2,1300),{"scale":popin(5.8,0.3),"rotation":{"expression":"return 6*math.sin(time*2)"}})
bubbles("ob",54.6,60,W/2,1310,8,80,5)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#061A30"},"layers":L}
json.dump(scene,open("ep49/scene.json","w")); print(len(L))
