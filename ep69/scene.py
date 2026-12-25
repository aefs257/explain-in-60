import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/becd17d7-ad93-496d-b1f2-050aaaa0b47a.m4a"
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
NAVY="#14062A"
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

YEL="#FFD84D"; WHT="#FFFFFF"; CYN="#7FE7FF"; GRN="#7BEFA0"; RED="#FF4D6A"; ORG="#FF9A4D"; PUR="#C49BFF"; PNK="#FF8FC8"; DRK="#14062A"; SKIN="#F6C9A0"; HAIR="#3B2147"; GOLD="#FFC83D"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#0E3A5C"},{"offset":0.55,"color":"#4E1A66"},{"offset":1,"color":"#B8336A"}]}]}
layer("bg",bg,0,T)
layer("spot",shape(ell(900,900,"#FFFFFF",(0,0),0.07)),0,T,{"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"local s=1+0.05*math.sin(time*1.3); return Vec.v2(s,s)"}},pos=(W/2,1250))
for k in range(10):
    x=60+k*108; y=300+(k*397)%1500
    layer(f"spk{k}",shape(path([(0,-26),(7,-7),(26,0),(7,7),(0,26),(-7,7),(-26,0),(-7,-7)],WHT,0.6)),0,T,{"opacity":{"keyframes":[{"time":0,"value":0.6}],"expression":f"return 0.15+0.6*math.abs(math.sin(time*1.7+{k}))"}},pos=(x,y))
def face(s=1.0,mood="smile",c=SKIN):
    it=ell(300*s,330*s,c)+rr(320*s,120*s,HAIR,60*s,(0,-130*s))+ell(36*s,44*s,DRK,(-60*s,-10*s))+ell(36*s,44*s,DRK,(60*s,-10*s))+ell(12*s,12*s,WHT,(-54*s,-18*s))+ell(12*s,12*s,WHT,(66*s,-18*s))
    if mood=="smile": it+=line([(-60*s,70*s),(0,100*s),(60*s,70*s)],DRK,12*s)+ell(46*s,26*s,PNK,(-95*s,45*s),0.6)+ell(46*s,26*s,PNK,(95*s,45*s),0.6)
    elif mood=="angry": it+=line([(-55*s,95*s),(0,70*s),(55*s,95*s)],DRK,12*s)+line([(-90*s,-55*s),(-30*s,-35*s)],DRK,12*s)+line([(90*s,-55*s),(30*s,-35*s)],DRK,12*s)
    else: it+=line([(-50*s,85*s),(50*s,85*s)],DRK,12*s)
    return it
def halo(s=1.0,c=GOLD): return ring(260*s,70*s,c,18*s)
def angry_bar(fill,c=RED): return rr(620,60,DRK,30,(0,0),0.7)+rr(600*fill,44,c,22,(-300+300*fill,0))
def gavel(s=1.0): return rr(40*s,260*s,"#A0643C",14*s,(0,80*s))+rr(200*s,90*s,"#7A4526",24*s,(0,-60*s))
def scales(s=1.0,c=GOLD): return rr(24*s,300*s,c,8*s,(0,0))+rr(360*s,20*s,c,8*s,(0,-140*s))+line([(-170*s,-140*s),(-230*s,-20*s),(-110*s,-20*s),(-170*s,-140*s)],c,6*s)+line([(170*s,-140*s),(230*s,-20*s),(110*s,-20*s),(170*s,-140*s)],c,6*s)+rr(140*s,20*s,c,10*s,(-170*s,-20*s))+rr(140*s,20*s,c,10*s,(170*s,-20*s))+rr(160*s,30*s,c,10*s,(0,150*s))
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
HALOX="return value+Vec.v2(0,10*math.sin(time*3))"
# ---- HOOK ----
layer("flash",{"kind":"color","color":PNK},0,0.33,{"opacity":{"keyframes":[{"time":0,"value":0.55,"easing":"ease_out"},{"time":0.33,"value":0}]}})
layer("hface",shape(face(1.5)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,1150]}],"expression":"local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),14*math.sin(time*2.5)+k*math.cos(time*77))"}},pos=(W/2,1150))
layer("hhalo",shape(halo(1.5)),0,5.0,{"position":{"keyframes":[{"time":0,"value":[W/2,780]}],"expression":"return value+Vec.v2(0,12*math.sin(time*3))"},"opacity":{"keyframes":[{"time":0,"value":1}],"expression":"if time>2 and time<2.6 then return (math.floor(time*20)%2) end return 1"}},pos=(W/2,780))
layer("hbarlab",txt("ANGER",50,RED,900),0,5.0,{},pos=(W/2,1530))
layer("hbar0",shape(rr(620,60,DRK,30,(0,0),0.7)),0,5.0,{},pos=(W/2,1610))
layer("hbar",shape(rr(600,44,RED,22,(300,0))),0,5.0,{"scale":{"keyframes":[{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":1.8,"value":[0.05,1]}]}},pos=(W/2-300,1610))
layer("flash2",{"kind":"color","color":CYN},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","CAN'T STAY MAD?",0,1.0,420,140,YEL)
HT("ht2","PRETTY FACE?",1.0,2.0,420,150,PNK)
HT("ht3","BRAIN GLITCH!",2.0,3.4,420,160,CYN,0.7)
HT("ht4","IT BACKFIRES?",3.4,5.0,420,150,RED,0.3)
# ---- A 5-14 halo effect ----
T_("a0","THE HALO EFFECT",5.1,14.1,400,120,YEL,wrap=1000)
S_("aface",face(1.1),5.3,14.1,(W/2,1000),{"scale":popin(8.8,0.3)})
layer("ahalo",shape(halo(1.1)),5.6,14.1,{"opacity":fadeio(8.5),"position":{"keyframes":[{"time":0,"value":[W/2,715]}],"expression":HALOX}},pos=(W/2,715))
T_("a1","one good trait → we assume more",6.6,14.1,560,56,WHT,900,pop=False,wrap=1000)
T_("ak","KIND",9.6,14.1,1280,90,GRN)
T_("as","SMART",10.6,14.1,1390,90,CYN)
T_("ah","HONEST",11.6,14.1,1500,90,PNK)
# ---- B 14.2-24 1972 ----
layer("b72",txt("1972",200,YEL,900),14.3,24.1,{"opacity":fadeio(9.8,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,450))
T_("b0","a classic study",15.0,24.1,610,66,WHT,900,pop=False)
S_("bphoto",rr(360,440,WHT,20,(0,0))+rr(320,400,"#2B5C8A",12,(0,0))+face(0.75),15.5,24.1,(W/2,1000),{"scale":popin(8.6,0.3),"rotation":{"keyframes":[{"time":0,"value":-8,"easing":"ease_out"},{"time":0.6,"value":3}]}})
T_("b1","JUST A PHOTO",16.4,24.1,1290,70,CYN,pop=False)
T_("b2","HAPPIER",18.6,24.1,1420,96,GRN)
T_("b3","MORE SUCCESSFUL",20.0,24.1,1540,90,YEL,wrap=1000)
T_("b4","Dion, Berscheid & Walster (1972)",22.0,24.1,1660,38,WHT,800,pop=False,wrap=1000)
# ---- C 24.2-34 reward ----
T_("c0","YOUR BRAIN'S REWARD ZONE",24.3,34.1,400,96,PNK,wrap=1000)
S_("cbrain",ell(520,400,PNK,(0,0))+ell(240,180,"#FF6FB0",(-110,-40),0.7)+ell(240,180,"#FF6FB0",(110,30),0.7)+line([(0,-190),(0,190)],"#B8336A",10),25.0,34.1,(W/2,900),{"scale":popin(9.1,0.3)})
layer("cglow",shape(ell(140,140,YEL,(0,0),0.9)),26.0,34.1,{"opacity":{"keyframes":[{"time":0,"value":0}],"expression":"return 0.4+0.5*math.abs(math.sin(time*4))"},"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":POP},{"time":0.5,"value":[1,1]}]}},pos=(W/2-40,930))
T_("c1","attractive faces can light it up",26.6,34.1,1200,64,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
layer("cforg",txt("FORGIVE FIRST?",120,YEL,900,wrap=1000),29.6,34.1,{"opacity":fadeio(4.5,0.1),"scale":popin(4.5,0.4)},pos=(W/2,1400))
T_("c2","(might — before you even think)",31.0,34.1,1530,46,WHT,800,pop=False,wrap=1000)
# ---- D 34.2-45.6 court ----
T_("d0","EVEN IN COURT",34.3,45.7,400,120,CYN,wrap=1000)
layer("dgav",shape(gavel(1.1)),34.8,45.7,{"opacity":fadeio(10.9),"rotation":{"keyframes":[{"time":0,"value":-40,"easing":"ease_in"},{"time":0.25,"value":10,"easing":"ease_out"},{"time":0.4,"value":0},{"time":8.0,"value":0,"easing":"ease_in"},{"time":8.25,"value":12,"easing":"ease_out"},{"time":8.4,"value":0}]}},pos=(W/2+330,820))
layer("d67",txt("67",220,YEL,900),35.4,45.7,{"opacity":fadeio(10.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2-150,760))
T_("d1","REAL DEFENDANTS",36.0,45.7,960,76,WHT,pop=False,x=W/2-150,wrap=700)
S_("dsc",scales(1.0),38.0,45.7,(W/2,1260),{"scale":popin(7.7,0.3),"rotation":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":2.0,"value":-8}]}})
layer("dlight",txt("LIGHTER SENTENCES",84,GRN,900,wrap=1000),40.5,45.7,{"opacity":fadeio(5.2,0.1),"scale":popin(5.2,0.4)},pos=(W/2,1500))
T_("d2","for the more attractive (on average)",41.6,45.7,1610,50,WHT,800,pop=False,wrap=1000)
T_("d3","Stewart, J. Applied Social Psychology (1980)",43.0,45.7,1700,36,WHT,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 twist ----
T_("e0","BUT WAIT…",45.9,54.3,400,130,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("eface",face(1.0,"angry"),46.3,54.3,(W/2,880),{"scale":popin(8.0,0.3)})
layer("ehalo",shape(halo(1.0,RED)),46.6,54.3,{"opacity":fadeio(7.7),"position":{"keyframes":[{"time":0,"value":[W/2,620]}],"expression":"return value+Vec.v2(8*math.sin(time*25),0)"}},pos=(W/2,620))
T_("e1","used looks to con people?",47.0,54.3,1110,66,WHT,900,pop=False,wrap=1000)
layer("eharsh",txt("JUDGED HARSHER",96,RED,900,wrap=1000),48.2,54.3,{"opacity":fadeio(6.1,0.1),"scale":popin(6.1,0.4)},pos=(W/2,1250))
T_("e2","newer studies: often a SMALL effect",50.2,54.3,1410,52,YEL,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("e3","Sigall & Ostrove (1975)",52.0,54.3,1530,38,WHT,800,pop=False,wrap=1000)
# ---- OUT ----
T_("o1","Can't stay mad?",54.5,60,420,90,WHT,wrap=1040)
T_("o2","IS IT THEM… OR THEIR FACE?",55.5,60,640,104,YEL,wrap=1040)
S_("oface",face(1.1),54.8,60,(W/2,1150),{"scale":popin(5.2,0.3)})
layer("ohalo",shape(halo(1.1)),55.2,60,{"opacity":fadeio(4.8),"position":{"keyframes":[{"time":0,"value":[W/2,865]}],"expression":HALOX}},pos=(W/2,865))
T_("o4","Follow Explain in 60",56.6,60,1500,48,CYN,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0E3A5C"},"layers":L}
json.dump(scene,open("ep69/scene.json","w")); print(len(L))
