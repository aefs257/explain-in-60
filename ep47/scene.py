import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/12cdbc42-dc32-4259-b9f1-51d2df29d061.m4a"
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
NAVY="#12081F"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#7FE0FF"; GRY="#B9AFCF"; GRN="#5BE38A"; RED="#FF4D6A"; PNK="#FF8FD0"; ORG="#FFA24D"; DRK="#140A24"; TAG="#FFF3D6"; PUR="#2A1A48"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#170C2C"},{"offset":0.6,"color":"#34195A"},{"offset":1,"color":"#5E2346"}]}]}
layer("bg",bg,0,T)
random.seed(47)
for i in range(14):
    x=random.randint(40,1040); y=random.randint(300,1800); ph=random.uniform(0,6)
    layer(f"coin{i}",txt("$",random.choice([40,54,70]),"#FFE14D",900,wrap=100),0,T,{"opacity":{"expression":f"return 0.06+0.12*math.max(0,math.sin(time*1.2+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(0,18*math.sin(time*0.8+{ph:.2f}))"}},pos=(x,y))
def tag(w=520,h=300,c=TAG):
    return path([(-w/2+90,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2+90,h/2),(-w/2,0)],c)+ell(40,40,DRK,(-w/2+80,0))
def price(id,whole,cents,s,e,x,y,size=150,cw=YEL,cc=GRY,pop=True):
    d=snap(e)-snap(s); an={"opacity":fadeio(d,0.1)}
    if pop: an["scale"]=popin(d,0.4)
    wd=len(whole)*size*0.62
    layer(id+"w",txt(whole,size,cw,900,wrap=600),s,e,dict(an),pos=(x-size*0.25,y))
    layer(id+"c",txt(cents,int(size*0.6),cc,900,wrap=400),s,e,dict(an),pos=(x-size*0.25+wd/2+size*0.42,y-size*0.12))
def dress(s=1.0,c=PNK):
    return path([(-50*s,-140*s),(50*s,-140*s),(70*s,-40*s),(150*s,140*s),(-150*s,140*s),(-70*s,-40*s)],c)+rr(30*s,40*s,c,10*s,(-40*s,-160*s))+rr(30*s,40*s,c,10*s,(40*s,-160*s))
def eye(s=1.0):
    return ell(200*s,120*s,WHT,(0,0))+ell(80*s,80*s,"#3A7BFF",(0,0))+ell(36*s,36*s,DRK,(0,0))
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.4,"easing":"ease_out"},{"time":0.3,"value":0}]}})
TC=(W/2,1150)
layer("htag",shape(tag(760,420)),0,5.0,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":4.9,"value":1},{"time":5.0,"value":0}]},"position":{"keyframes":[{"time":0,"value":list(TC)}],"expression":SHK},"rotation":{"expression":"return 4*math.sin(time*3)"},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=TC)
layer("hpw",txt("$4",230,DRK,900,wrap=600),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2-60,1150]}],"expression":SHK},"scale":{"expression":"local s=1+0.08*math.sin(time*8); return Vec.v2(s,s)"}},pos=(W/2-60,1150))
layer("hpc",txt(".99",110,"#8A7FA0",900,wrap=400),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2+200,1110]}],"expression":SHK}},pos=(W/2+200,1110))
layer("flash2",{"kind":"color","color":RED},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.5,"value":0}]}})
layer("hstamp",txt("= $5",150,RED,900,wrap=700),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"rotation":{"keyframes":[{"time":0,"value":-12}]},"scale":{"keyframes":[{"time":0,"value":[2.6,2.6],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]}},pos=(W/2+120,1530))
HT("ht1","$4.99 = $4?",0,1.0,440,170,YEL)
HT("ht2","YOUR BRAIN SAYS YES",1.0,2.0,440,130,WHT)
HT("ht3","IT'S A TRICK",2.0,3.4,440,160,RED)
HT("ht4","…THAT SELLS MORE",3.4,5.0,440,130,GRN,0.3)
# ---- A 5-14 left digit ----
T_("a0","LEFT-DIGIT EFFECT",5.1,14.1,400,110,YEL,wrap=1000)
S_("atag",tag(760,420),5.4,14.1,(W/2,1000),{"scale":popin(8.7,0.3)})
price("ap","$4",".99",5.6,14.1,W/2+20,1000,220,DRK,"#8A7FA0")
S_("abox",G([{"type":"rect","size":[230,250],"roundness":30},{"type":"stroke","color":RED,"width":12}]),8.0,14.1,(W/2-25,1000),{"scale":popin(6.1,0.3)})
layer("aeye",shape(eye(1.0)),7.0,14.1,{"opacity":fadeio(7.1,0.2),"position":{"keyframes":[{"time":0,"value":[W/2-300,1420],"easing":"ease_in_out"},{"time":1.2,"value":[W/2-30,1420]},{"time":5.5,"value":[W/2-30,1420],"easing":"ease_in_out"},{"time":6.5,"value":[W/2+200,1420]}]}},pos=(W/2-300,1420))
T_("a1","first digit = BIG impression",8.4,14.1,1620,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","maybe before you finish reading",10.0,14.1,1730,46,GRY,800,pop=False)
# ---- B 14.2-24 2005 study ----
T_("b0","2005 STUDY",14.3,24.1,400,120,CYN)
for k,(y,a,b,ok) in enumerate([(820,"$3.00","$2.99",True),(1260,"$3.60","$3.59",False)]):
    S_(f"bt{k}a",tag(400,220),15.0+k*2.4,24.1,(W/2-230,y),{"scale":popin(9-k*2.4,0.3)})
    T_(f"bt{k}at",a,15.1+k*2.4,24.1,y,90,DRK,900,x=W/2-210,wrap=380)
    S_(f"bt{k}b",tag(400,220),15.4+k*2.4,24.1,(W/2+230,y),{"scale":popin(8.6-k*2.4,0.3)})
    T_(f"bt{k}bt",b,15.5+k*2.4,24.1,y,90,DRK,900,x=W/2+250,wrap=380)
    T_(f"bt{k}l","feels MUCH smaller" if ok else "≈ the same",16.6+k*2.4,24.1,y+170,58,GRN if ok else GRY,900,pop=False)
T_("b1","only when the FIRST digit changes",20.5,24.1,1700,56,YEL,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 catalog ----
T_("c0","SAME DRESS, 3 PRICES",24.3,34.1,400,96,PNK,wrap=1000)
for k,(x,p,h) in enumerate([(W/2-300,"$44",300),(W/2,"$49",480),(W/2+300,"$54",300)]):
    S_(f"cd{k}",dress(0.75,PNK if k==1 else GRY),25.0+k*0.8,34.1,(x,720),{"scale":popin(9.1-k*0.8,0.3)})
    T_(f"cp{k}",p,25.2+k*0.8,34.1,880,80,YEL if k==1 else WHT,900,x=x,wrap=260)
    layer(f"cb{k}",shape(rr(180,h,GRN if k==1 else "#6A5A8A",20,(0,-h/2))),28.0+k*0.15,34.1,{"opacity":fadeio(6.1-k*0.15,0.2),"scale":{"keyframes":[{"time":0,"value":[1,0.02],"easing":"ease_out"},{"time":1.0,"value":[1,1]}]}},pos=(x,1600))
layer("c49",txt("SOLD MOST",96,YEL,900,wrap=700),30.4,34.1,{"opacity":fadeio(3.7,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,1050))
T_("c1","$44 and $54 sold about the SAME",31.4,34.1,1700,50,WHT,800,pop=False)
# ---- D 34.2-44.5 caveat ----
T_("d0","But wait… NOT ALWAYS",34.3,44.6,400,84,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
T_("dyr","2020 STUDY",35.0,44.6,520,64,CYN,900,pop=False)
for k,(y,lbl,c) in enumerate([(860,"next to a higher price",GRN),(1330,"shown ALONE",GRY)]):
    T_(f"dl{k}",lbl,36.4+k*3.0,44.6,y-170,54,c,900,pop=False)
    S_(f"dt{k}",tag(380,200),36.6+k*3.0,44.6,(W/2-200 if k==0 else W/2-200,y),{"scale":popin(8-k*3,0.3)})
    T_(f"dtt{k}","$2.99",36.7+k*3.0,44.6,y,84,DRK,900,x=W/2-180,wrap=360)
    if k==0:
        S_("dt0b",tag(380,200,"#D8CCE8"),36.9,44.6,(W/2+220,y),{"scale":popin(7.7,0.3)})
        T_("dtt0b","$4.00",37.0,44.6,y,84,DRK,900,x=W/2+240,wrap=360)
        T_("dr0","looks cheaper ✓",38.2,44.6,y+150,56,GRN,900,pop=False)
    else:
        T_("dr1","= feels like $3",40.8,44.6,y,70,YEL,900,x=W/2+250,wrap=460)
# ---- E 44.7-53.5 fix ----
T_("e0","THE 2-SECOND FIX",44.8,53.6,400,110,GRN,wrap=1000)
S_("etag",tag(560,300),45.4,53.6,(W/2-200,960),{"scale":popin(8.2,0.3)})
T_("etp","$4.99",45.5,53.6,960,120,DRK,900,x=W/2-170,wrap=520)
S_("earr",line([(-60,0),(60,0)],WHT,16)+line([(30,-40),(70,0),(30,40)],WHT,16),46.8,53.6,(W/2+150,960),{"scale":popin(6.8,0.3)})
layer("e5",txt("$5",190,YEL,900,wrap=400),47.6,53.6,{"opacity":fadeio(6,0.1),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":"ease_out"},{"time":0.2,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-8}]}},pos=(W/2+330,960))
T_("e1","ROUND UP in your head",48.6,53.6,1260,72,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("e2","every single time",49.8,53.6,1380,50,GRY,800,pop=False)
# ---- OUT ----
_fixdark=True
T_("o1","See $4.99?",53.8,60,470,90,WHT,wrap=1040)
T_("o2","Don't think $4.",55.0,60,650,110,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,820,48,CYN,800,pop=False)
S_("otag",tag(700,380),54.2,60,(W/2,1300),{"scale":popin(5.8,0.3),"rotation":{"expression":"return 4*math.sin(time*3)"}})
T_("otp","$4.99",54.3,60,1300,170,DRK,900,x=W/2+30,wrap=640)
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,"#8A7FA0"):
        c["stroke"]={"width":4,"color":c["color"],"order":"fill-over-stroke"}
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#170C2C"},"layers":L}
json.dump(scene,open("ep47/scene.json","w")); print(len(L))
