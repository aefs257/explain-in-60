import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/89fe706d-2b23-429a-a5d5-f1ebf5d0ce48.m4a"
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
NAVY="#000000"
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

YEL="#FFE066"; WHT="#FFFFFF"; CYN="#7DF9FF"; GRY="#B8B8D0"; GRN="#5CFF9D"; RED="#FF5C7A"; ORG="#FFA94D"; PUR="#B98CFF"; PNK="#FF8FE0"; DRK="#05050B"; BODY="#2A2A3A"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#1A1440"},{"offset":0.55,"color":"#0A0A18"},{"offset":1,"color":"#020206"}]}]}
layer("bg",bg,0,T)
def phone(s=1.0): return rr(420*s,820*s,BODY,60*s,(0,0))+rr(60*s,14*s,"#111111",7*s,(0,-375*s))
def screen(s=1.0,c=WHT): return rr(370*s,720*s,c,40*s,(0,10*s))
def uilines(s=1.0,c="#333333"): return rr(260*s,30*s,c,15*s,(0,-220*s))+rr(300*s,20*s,c,10*s,(0,-140*s))+rr(240*s,20*s,c,10*s,(-30*s,-90*s))+rr(300*s,140*s,c,20*s,(0,40*s),0.5)+rr(280*s,20*s,c,10*s,(0,200*s))
def battery(s=1.0,c=GRN,lvl=1.0): return G([{"type":"rect","size":[300*s,150*s],"roundness":24*s},{"type":"stroke","color":WHT,"width":12*s}])+rr(30*s,60*s,WHT,8*s,(170*s,0))+rr(260*s*lvl,110*s,c,14*s,(-130*s+130*s*lvl,0))
def pixgrid(s=1.0,on=True):
    r=[]
    for i in range(4):
        for j in range(4):
            lit=on and (i+j)%3!=0
            r+=rr(90*s,90*s,CYN if lit else "#1A1A26",14*s,(-150*s+i*100*s,-150*s+j*100*s))
    return r
def sunicon(s=1.0,c=YEL):
    r=ell(140*s,140*s,c)
    for k in range(8):
        a=k*math.pi/4; r+=ell(36*s,36*s,c,(120*s*math.cos(a),120*s*math.sin(a)))
    return r
TOG="return (math.floor(time*1.7)%2==0) and 1 or 0"
SHK="local k=math.max(0,0.5-time)*35+math.max(0,0.45-math.abs(time-2.0))*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
def phoneset(id,s,e,pos,sc=1.0,mode="toggle",extra=None):
    ex=dict(extra or {})
    layer(id+"p",shape(phone(sc)),s,e,ex,pos=pos)
    layer(id+"k",shape(screen(sc,"#000000")),s,e,ex,pos=pos)
    layer(id+"ku",shape(uilines(sc,"#3A3A55")),s,e,ex,pos=pos)
    if mode!="dark":
        ex2=dict(ex); ex2["opacity"]={"expression":TOG} if mode=="toggle" else {"keyframes":[{"time":0,"value":1}]}
        layer(id+"w",shape(screen(sc,WHT)+uilines(sc,"#C9C9D9")),s,e,ex2,pos=pos)
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.33,{"opacity":{"keyframes":[{"time":0,"value":0.6,"easing":"ease_out"},{"time":0.33,"value":0}]}})
phoneset("hph",0,2.0,(W/2-150,1150),1.0,"toggle",{"position":{"keyframes":[{"time":0,"value":[W/2-150,1150]}],"expression":SHK}})
phoneset("hph2",2.0,5.0,(W/2-150,1150),1.0,"dark",{"position":{"keyframes":[{"time":0,"value":[W/2-150,1150]}],"expression":"local k=math.max(0,0.45-time)*60; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"}})
layer("hbat",shape(battery(0.8,GRN,0.9)),0,2.0,{},pos=(W/2+300,1000))
layer("hbat2",shape(battery(0.8,RED,0.25)),2.0,5.0,{"scale":{"keyframes":[{"time":0,"value":[1.3,1.3],"easing":POP},{"time":0.3,"value":[1,1]}]},"opacity":{"expression":"return (math.floor(time*4)%2==0) and 1 or 0.5"}},pos=(W/2+300,1000))
layer("flash2",{"kind":"color","color":PUR},2.0,2.5,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.1,"value":0.1},{"time":0.2,"value":0.5},{"time":0.5,"value":0}]}})
HT("ht1","DARK MODE…",0,1.0,420,170,PUR)
HT("ht2","SAVES BATTERY?",1.0,2.0,420,140,WHT)
HT("ht3","NOT ALWAYS!",2.0,3.4,420,170,RED,0.7)
HT("ht4","IT DEPENDS…",3.4,5.0,420,160,CYN,0.3)
# ---- A 5-14 OLED ----
T_("a0","OLED SCREENS",5.1,14.1,400,120,CYN,wrap=1000)
S_("apix",pixgrid(1.3,True),5.4,9.6,(W/2,900),{"scale":popin(4.2,0.3)})
S_("apix2",pixgrid(1.3,False),9.6,14.1,(W/2,900),{"opacity":fadeio(4.5,0.05)})
T_("a1","every pixel makes its own light",6.4,14.1,1300,64,WHT,900,pop=False,wrap=1000)
layer("aoff",txt("BLACK = PIXEL OFF",104,GRN,900,wrap=1000),9.8,14.1,{"opacity":fadeio(4.3,0.1),"scale":popin(4.3,0.4)},pos=(W/2,1520))
# ---- B 14.2-24 LCD ----
T_("b0","LCD SCREENS",14.3,24.1,400,120,ORG,wrap=1000)
S_("bback",rr(560,560,YEL,30,(0,0),0.9),14.6,24.1,(W/2+40,940),{"scale":popin(9.5,0.3),"opacity":{"expression":"return 0.75+0.15*math.sin(time*6)"}})
S_("bpix",pixgrid(1.3,False),15.2,24.1,(W/2-30,880),{"scale":popin(8.9,0.3)})
T_("b1","one backlight behind everything",16.2,24.1,1320,64,WHT,900,pop=False,wrap=1000)
layer("blit",txt("SAVES VERY LITTLE",104,RED,900,wrap=1000),19.6,24.1,{"opacity":fadeio(4.5,0.1),"scale":popin(4.5,0.4)},pos=(W/2,1540))
# ---- C 24.2-34 Purdue ----
T_("c0","PURDUE STUDY · 2021",24.3,34.1,400,96,PUR,wrap=1000)
S_("csun",sunicon(0.6,GRY),24.8,34.1,(W/2-370,640),{"scale":popin(9.3,0.3)})
T_("c1","30–50% brightness",25.0,34.1,640,72,WHT,900,x=W/2+90,pop=False,wrap=700)
layer("c39",txt("3–9%",250,YEL,900,wrap=1000),27.0,34.1,{"opacity":fadeio(7.1,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1000))
T_("c2","power saved, on average",28.0,34.1,1210,64,WHT,900,pop=False,wrap=1000)
S_("cbat",battery(0.9,GRN,0.55),29.5,34.1,(W/2,1460),{"scale":popin(4.6,0.3)})
T_("c3","barely noticeable",30.5,34.1,1680,64,GRY,800,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- D 34.2-45.6 full brightness ----
T_("d0","BUT WAIT… FULL BRIGHTNESS",34.3,45.7,400,90,RED,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dsun",sunicon(1.0,YEL),35.0,45.7,(W/2,720),{"scale":popin(10.7,0.3),"rotation":{"expression":"return time*40"}})
layer("d47",txt("UP TO 47%",150,GRN,900,wrap=1000),36.4,45.7,{"opacity":fadeio(9.3,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.6,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":360,"easing":"ease_out"},{"time":0.8,"value":-3}]}},pos=(W/2,1080))
T_("d1","less power used",37.6,45.7,1250,72,WHT,900,pop=False,wrap=1000)
T_("d2","brighter screen = BIGGER WIN",40.0,45.7,1460,72,YEL,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
T_("d3","Purdue University · MobiSys 2021",42.2,45.7,1620,40,GRY,800,pop=False,wrap=1000)
# ---- E 45.8-54.2 ----
T_("e0","THE REAL TRICK",45.9,54.3,400,120,GRN,wrap=1000)
phoneset("eph",46.3,54.3,(W/2-180,1000),0.8,"dark",{"opacity":fadeio(8.0)})
T_("e1","DARK MODE ✓",47.0,54.3,860,76,PUR,900,x=W/2+220,pop=False,wrap=480)
S_("esun",sunicon(0.5,YEL),48.8,54.3,(W/2+220,1060),{"scale":{"keyframes":[{"time":0,"value":[1.2,1.2],"easing":"ease_in_out"},{"time":1.5,"value":[0.6,0.6]}]}})
T_("e2","+ DIM IT",49.0,54.3,1240,76,YEL,900,x=W/2+220,pop=False,wrap=480)
T_("e3","brightness matters a lot",51.0,54.3,1580,70,WHT,900,anim=[{"preset":"word_lift"}],pop=False,wrap=1000)
# ---- OUT ----
T_("o1","So yes, your dark mode…",54.5,60,420,76,WHT,wrap=1040)
T_("o2","CAN SAVE BATTERY.",55.5,60,600,120,PUR,wrap=1040)
T_("o3","just not always",56.3,60,780,64,GRY,800,pop=False)
T_("o4","Follow Explain in 60",56.9,60,900,48,CYN,800,pop=False)
phoneset("oph",54.8,60,(W/2,1420),0.6,"toggle",{"opacity":fadeio(5.2,0.2)})
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0A0A18"},"layers":L}
json.dump(scene,open("ep67/scene.json","w")); print(len(L))
