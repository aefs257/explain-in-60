import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/9021d46f-4941-4b73-8e9f-026f8e456086.m4a"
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
NAVY="#03090C"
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

YEL="#FFE14D"; WHT="#FFFFFF"; CYN="#6FF0E0"; GRY="#A9C4C2"; GRN="#5BE38A"; RED="#FF5A6E"; ORG="#FFA24D"; DRK="#03090C"; PH="#1C2A30"; SCR="#0E3A44"; PUR="#9A7BFF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"linear","startPoint":[0,-960],"endPoint":[0,960],
    "colorStops":[{"offset":0,"color":"#06121A"},{"offset":0.6,"color":"#0C2E34"},{"offset":1,"color":"#14463E"}]}]}
layer("bg",bg,0,T)
random.seed(52)
for i in range(16):
    x=random.randint(30,1050); y=random.randint(300,1850); ph=random.uniform(0,6)
    layer(f"bit{i}",txt(random.choice(["0","1"]),random.choice([36,48,60]),CYN,900,wrap=80),0,T,{"opacity":{"expression":f"return 0.06+0.14*math.max(0,math.sin(time*1.3+{ph:.2f}))"},"position":{"keyframes":[{"time":0,"value":[x,y]}],"expression":f"return value+Vec.v2(0,(time*30+{ph*40:.0f})%160)"}},pos=(x,y))
def phone(s=1.0,scr=SCR):
    return rr(420*s,820*s,PH,70*s,(0,0))+rr(380*s,740*s,scr,50*s,(0,0))+rr(120*s,24*s,PH,12*s,(0,-345*s))
def power(s=1.0,c=CYN):
    return G([{"type":"path","closed":False,"vertices":[{"point":[math.cos(a)*90*s,math.sin(a)*90*s]} for a in [math.radians(d) for d in range(-60,241,10)]]},{"type":"stroke","color":c,"width":22*s}])+rr(22*s,110*s,c,11*s,(0,-80*s))
def ram(n=8,full=6,s=1.0,c=PUR):
    it=[]
    for k in range(n):
        it+=rr(70*s,120*s,c if k<full else "#2A3E44",12*s,((k-(n-1)/2)*84*s,0))
    return it
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.45-math.abs(time-2.0))*50; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
def HT(id,t,s,e,y,size=130,c=WHT,shake=0.4):
    d=snap(e)-snap(s)
    cont={"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":900},"color":c,"alignment":"center","wrapWidth":980,"verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"},"animations":[{"preset":"shake","params":{"intensity":shake}}]}
    return layer(id,cont,s,e,{"opacity":{"keyframes":[{"time":0,"value":1},{"time":max(0.01,d-0.04),"value":1},{"time":d,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[1.35,1.35],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.18,"value":[1,1]}]}},pos=(W/2,y))
# ---- HOOK ----
layer("flash",{"kind":"color","color":WHT},0,0.3,{"opacity":{"keyframes":[{"time":0,"value":0.35,"easing":"ease_out"},{"time":0.3,"value":0}]}})
CC=(W/2,1200)
layer("hph",shape(phone(0.9)),0,5.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"rotation":{"expression":"return 5*math.sin(time*3)"},"scale":{"keyframes":[{"time":0,"value":[1.25,1.25],"easing":POP},{"time":0.3,"value":[1,1]}]}},pos=CC)
layer("hup",txt("UPTIME\n23 DAYS",72,RED,900,wrap=320),0,2.0,{"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"scale":{"expression":"local s=1+0.06*math.sin(time*10); return Vec.v2(s,s)"}},pos=CC)
layer("flash2",{"kind":"color","color":"#000000"},2.0,2.6,{"opacity":{"keyframes":[{"time":0,"value":0.7,"easing":"ease_out"},{"time":0.6,"value":0}]}})
layer("hpw",shape(power(1.3)),2.0,5.0,{"opacity":fadeio(3,0.02,0.2),"position":{"keyframes":[{"time":0,"value":list(CC)}],"expression":SHK},"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":"ease_out"},{"time":0.25,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-90,"easing":"ease_out"},{"time":0.4,"value":0}]}},pos=CC)
for k in range(3):
    layer(f"hring{k}",shape(ring(260,260,CYN,8)),2.1+k*0.2,5.0,{"opacity":{"expression":"local p=(time%0.9)/0.9; return 1-p"},"scale":{"expression":"local p=(time%0.9)/0.9; local s=0.6+p*2.4; return Vec.v2(s,s)"}},pos=CC)
HT("ht1","WHEN DID YOU…",0,1.0,440,150,CYN)
HT("ht2","LAST RESTART?",1.0,2.0,440,150,WHT)
HT("ht3","TURN IT OFF!",2.0,3.4,440,160,YEL)
HT("ht4","EVEN THE NSA SAYS",3.4,5.0,440,130,GRN,0.3)
# ---- A 5-14 clears RAM ----
T_("a0","A RESTART CLEARS RAM",5.1,14.1,400,96,CYN,wrap=1000)
S_("aph",phone(0.75),5.4,14.1,(W/2,1000),{"scale":popin(8.7,0.3)})
layer("aram",shape(ram(6,6,0.75)),6.0,14.1,{"opacity":fadeio(8.1,0.2),"scale":{"keyframes":[{"time":0,"value":[1,1]},{"time":2.5,"value":[1,1],"easing":"ease_in"},{"time":3.0,"value":[0.02,1]}]}},pos=(W/2,960))
layer("aram2",shape(ram(6,0,0.75)),8.6,14.1,{"opacity":fadeio(5.5,0.2)},pos=(W/2,960))
T_("aramt","RAM",6.2,14.1,840,56,WHT,900,pop=False)
T_("a1","every process ENDS",7.0,14.1,1460,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("a2","temporary memory WIPED",9.0,14.1,1570,62,PUR,900,pop=False)
T_("a3","photos & apps stay SAFE",10.8,14.1,1700,56,GRN,900,pop=False)
# ---- B 14.2-24 leaks ----
T_("b0","MEMORY LEAKS PILE UP",14.3,24.1,400,96,ORG,wrap=1000)
for k in range(8):
    layer(f"bblk{k}",shape(rr(70,120,ORG if k%3==0 else PUR,12,(0,0))),14.8+k*0.5,21.0,{"opacity":fadeio(6.2-k*0.5,0.2),"scale":popin(6.2-k*0.5,0.3)},pos=(W/2-294+k*84,880))
for i in range(5):
    layer(f"bdrip{i}",shape(ell(30,40,ORG,(0,0))),16.0+i*0.4,21.0,{"opacity":{"expression":f"local p=((time+{i*0.3})%1.4)/1.4; return 1-p"},"position":{"keyframes":[{"time":0,"value":[W/2-250+i*120,960]}],"expression":f"local p=((time+{i*0.3})%1.4)/1.4; return value+Vec.v2(0,p*200)"}},pos=(W/2-250+i*120,960))
T_("b1","apps grab memory…",15.6,24.1,1180,62,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("b2","…and never give it back",17.2,24.1,1290,62,ORG,900,pop=False)
layer("bpoof",shape(ring(500,200,CYN,10)),21.0,22.0,{"opacity":fadeio(1,0.05,0.5),"scale":{"keyframes":[{"time":0,"value":[0.4,0.4],"easing":"ease_out"},{"time":1.0,"value":[1.4,1.4]}]}},pos=(W/2,880))
layer("bram3",shape(ram(8,0,1.0)),21.0,24.1,{"opacity":fadeio(3.1,0.2)},pos=(W/2,880))
T_("b3","RESTART → cleared",21.4,24.1,1560,80,CYN,900)
# ---- C 24.2-34 NSA ----
T_("c0","A SECURITY REASON",24.3,34.1,400,104,GRN,wrap=1000)
S_("cshield",path([(0,-230),(200,-150),(180,80),(0,230),(-180,80),(-200,-150)],"#1E6A5A")+G([{"type":"path","closed":True,"vertices":[{"point":list(p)} for p in [(0,-230),(200,-150),(180,80),(0,230),(-180,80),(-200,-150)]]},{"type":"stroke","color":GRN,"width":12}]),24.6,34.1,(W/2,920),{"scale":popin(9.5,0.3)})
T_("cnsa","NSA",25.0,34.1,920,110,WHT,900)
T_("c1","US National Security Agency",26.4,34.1,1220,52,GRY,800,pop=False)
T_("c2","off and on…",27.4,34.1,1330,66,WHT,900,pop=False)
layer("cwk",txt("1× A WEEK",170,YEL,900,wrap=1000),28.6,34.1,{"opacity":fadeio(5.5,0.1),"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.5,"value":[1,1]}]},"rotation":{"keyframes":[{"time":0,"value":-360,"easing":"ease_out"},{"time":0.7,"value":-4}]}},pos=(W/2,1530))
for k,d in enumerate(["M","T","W","T","F","S","S"]):
    x=W/2-390+k*130; on=(k==6)
    S_(f"cd{k}",rr(110,110,GRN if on else "#1E3A3E",20,(0,0)),29.4+k*0.08,34.1,(x,1740),{"scale":popin(4.7-k*0.08,0.3)})
    T_(f"cdl{k}",d,29.5+k*0.08,34.1,1740,48,DRK if on else GRY,900,x=x,pop=False,wrap=110)
# ---- D 34.2-44.5 not magic ----
T_("d0","But wait… IT'S NOT MAGIC",34.3,44.6,400,86,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}],wrap=1000)
S_("dph",phone(0.6),35.0,44.6,(W/2-230,1000),{"scale":popin(9.6,0.3)})
layer("dbug",shape(ell(110,140,RED,(0,0))+ell(70,70,RED,(0,-90))+line([(-55,-20),(-100,-50)],RED,10)+line([(55,-20),(100,-50)],RED,10)+line([(-55,30),(-100,60)],RED,10)+line([(55,30),(100,60)],RED,10)),36.6,40.0,{"opacity":{"keyframes":[{"time":0,"value":0},{"time":0.3,"value":1},{"time":2.4,"value":1},{"time":3.4,"value":0}]},"scale":{"keyframes":[{"time":0,"value":[0.3,0.3],"easing":POP},{"time":0.4,"value":[1,1]},{"time":2.4,"value":[1,1],"easing":"ease_in"},{"time":3.4,"value":[0.01,0.01]}]}},pos=(W/2-230,980))
T_("d1","some malware lives in MEMORY",36.4,44.6,1460,56,WHT,900,anim=[{"preset":"word_lift"}],pop=False)
T_("d2","reboot can WIPE it",38.6,44.6,1570,62,GRN,900,pop=False)
T_("d3","…attackers can try again",40.2,44.6,830,54,RED,900,x=W/2+230,pop=False,wrap=480)
S_("dupd",ring(240,240,CYN,14)+path([(110,-20),(150,30),(70,30)],CYN),41.6,44.6,(W/2+230,1060),{"scale":popin(3,0.3),"rotation":{"expression":"return time*90"}})
T_("d4","keep it UPDATED",42.2,44.6,1720,72,YEL,900,pop=False)
# ---- E 44.7-53.5 swipe ----
T_("e0","SWIPING ≠ RESTARTING",44.8,53.6,400,100,ORG,wrap=1000)
for k in range(3):
    layer(f"ecard{k}",shape(rr(300,500,"#2A4A52",40,(0,0))+rr(260,60,"#3E6A74",20,(0,-190))),45.2+k*0.3,48.0+k*0.3,{"opacity":fadeio(2.8,0.2,0.3),"position":{"keyframes":[{"time":0,"value":[W/2-300+k*300,960]},{"time":1.6,"value":[W/2-300+k*300,960],"easing":"ease_in"},{"time":2.4,"value":[W/2-300+k*300,300]}]}},pos=(W/2-300+k*300,960))
T_("e1","closes ONE app",46.6,53.6,1320,64,GRY,900,pop=False)
S_("eph",phone(0.6),48.6,53.6,(W/2,980),{"scale":popin(5,0.3)})
S_("epw",power(0.7,GRN),48.8,53.6,(W/2,980),{"scale":popin(4.8,0.3)})
T_("e2","restart = WHOLE system refresh",49.6,53.6,1460,62,GRN,900,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","Haven't restarted in weeks?",53.8,60,470,74,WHT,wrap=1040)
T_("o2","Do it TONIGHT.",55.0,60,640,110,YEL,wrap=1040)
T_("o4","Follow Explain in 60",56.4,60,800,48,CYN,800,pop=False)
S_("oph",phone(0.75),54.2,60,(W/2,1340),{"scale":popin(5.8,0.3)})
S_("opw",power(0.9),54.6,60,(W/2,1340),{"scale":popin(5.4,0.3),"rotation":{"expression":"return 4*math.sin(time*3)"}})
for _l in L:
    c=_l.get("content",{})
    if c.get("kind")=="text" and c.get("color") in (DRK,):
        c["stroke"]={"width":3,"color":c["color"],"order":"fill-over-stroke"}
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#06121A"},"layers":L}
json.dump(scene,open("ep52/scene.json","w")); print(len(L))
