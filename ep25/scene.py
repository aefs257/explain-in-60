import json, math, random
W,H=1080,1920; T=60; NAVY="#041226"; L=[]
AUDIO="https://gcdn.picsart.com/picsart-mcp/f11e0d7d-591a-4ff3-b0f4-5c0afd790b69.m4a"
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
NAVY="#081020"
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

TEAL="#2EC4B6"; ORG="#FF9F1C"; PINK="#FF3F8E"; WHT="#FFFFFF"; GRY="#7B8BA8"; YEL="#FFD34D"; GRN="#4ADE80"; RED="#FF4D5E"; DK="#121C36"; LAV="#B8A6FF"
bg={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,-200],"endPoint":[0,1300],
    "colorStops":[{"offset":0,"color":"#1A2A55"},{"offset":1,"color":"#050A16"}]}]}
layer("bg",bg,0,T)
def note(c=TEAL,s=1.0): return ell(60*s,46*s,c,(0,0))+rr(10*s,130*s,c,4*s,(26*s,-62*s))+path([(26*s,-128*s),(70*s,-100*s),(70*s,-80*s),(30*s,-100*s)],c)
random.seed(25)
for i in range(12):
    x=random.randint(30,1050); off=random.uniform(0,30); c=random.choice([TEAL,ORG,PINK,LAV])
    layer(f"bgn{i}",shape(note(c,0.5)),0,T,{"opacity":{"keyframes":[{"time":0,"value":0.25}]},"position":{"expression":f"return Vec.v2({x}+20*math.sin(time*0.8+{i}), 1950-((time+{off:.2f})*40)%1750)"},"rotation":{"expression":f"return 12*math.sin(time*1.2+{i})"}},pos=(x,900))
def vinyl(r=300,lbl=ORG):
    it=ell(2*r,2*r,"#0A0A0A",(0,0))
    for k in range(5): it+=ring(2*r-60-k*50,2*r-60-k*50,"#2A2A2A",4,(0,0))
    return it+ell(r*0.7,r*0.7,lbl,(0,0))+ell(30,30,"#0A0A0A",(0,0))+path([(-r*0.5,-r*0.8),(-r*0.2,-r*0.9),(-r*0.35,-r*0.6)],WHT,0.15)
def headside(c="#F2C29B"): return ell(520,600,c,(0,0))+rr(180,200,c,60,(-30,320))+ell(80,120,c,(250,40))+ell(30,30,NAVY,(160,-40))+line([(200,120),(250,130)],NAVY,8)
SHK="local k=math.max(0,0.5-time)*40+math.max(0,0.4-math.abs(time-2.5))*32; return value+Vec.v2(k*math.sin(time*90),k*math.cos(time*77))"
# ---- HOOK 0-5 ----
layer("pulse",{"kind":"color","color":"#5A1D8A"},0,5.0,{"opacity":{"expression":"local p=(time%(60/118))/(60/118); return 0.08+0.25*math.exp(-p*7)"}})
layer("flash",{"kind":"color","color":WHT},0,0.4,{"opacity":{"keyframes":[{"time":0,"value":0.85,"easing":"ease_out"},{"time":0.4,"value":0}]}})
layer("flash2",{"kind":"color","color":PINK},2.5,3.0,{"opacity":{"keyframes":[{"time":0,"value":0.5,"easing":"ease_out"},{"time":0.5,"value":0}]}})
VP=(W/2,1120)
layer("hvin",shape(vinyl()),0,5.0,{"opacity":fadeio(5.0,0.01),"scale":{"keyframes":[{"time":0,"value":[1.6,1.6],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]}]},
    "rotation":{"expression":"if time<2.5 then return time*400 else return 1000+(time-2.5)*40 end"},"position":{"keyframes":[{"time":0,"value":list(VP)}],"expression":SHK}},pos=VP)
crk=[[(-300,-40),(-120,10),(20,-30),(180,20),(300,-10)]]
for i,pts in enumerate(crk):
    layer(f"hcr{i}",{"kind":"shape","items":[{"type":"path","closed":False,"vertices":[{"point":list(p)} for p in pts]},{"type":"trim","start":0,"end":{"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":0.2,"value":1}]}},{"type":"stroke","color":WHT,"width":10}]},2.5,5.0,{"opacity":fadeio(2.5,0.01)},pos=VP)
for i in range(8):
    off=i/8
    layer(f"hnote{i}",shape(note([TEAL,ORG,PINK,LAV][i%4],0.9)),0.3,5.0,{"opacity":fadeio(4.7,0.1),"position":{"expression":f"local th=time*3+{off*6.283:.3f}; return Vec.v2({VP[0]}+380*math.cos(th), {VP[1]}+380*math.sin(th))"},"rotation":{"expression":"return 15*math.sin(time*6)"}},pos=VP)
cnt="local t=math.min(1,time/1.4); t=1-(1-t)^3; local v=math.floor(917*t+0.5); return tostring(math.floor(v/10))..'.'..tostring(v%10)..'%'"
layer("hcnt",{"kind":"text","text":{"expression":cnt},"font":{"family":"inter-variable","size":200,"weight":900},"color":TEAL,"alignment":"center","verticalAlign":"center","stroke":{"width":18,"color":NAVY,"order":"fill-over-stroke"}},0.1,5.0,
    {"opacity":fadeio(4.9,0.02),"scale":{"keyframes":[{"time":0,"value":[2.4,2.4],"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.35,"value":[1,1]},{"time":1.4,"value":[1,1],"easing":"ease_out"},{"time":1.55,"value":[1.2,1.2]},{"time":1.8,"value":[1,1]}]},
    "rotation":{"keyframes":[{"time":0,"value":-360,"easing":{"kind":"cubic_bezier","control":[0.2,0.9,0.3,1]}},{"time":0.8,"value":0}]}},pos=(W/2,410))
T_("hlbl","get a song STUCK every week",0.5,5.0,560,52,WHT,pop=False)
q=txt("Why WON'T it stop?!",100,PINK,900,anim=[{"preset":"shake","params":{"intensity":0.5}}])
layer("hq",q,2.6,5.0,{"opacity":fadeio(2.4,0.05),"scale":popin(2.4,0.3)},pos=(W/2,1700))
# ---- A 5-14 earworm survey ----
T_("a0","THE EARWORM",5.1,14.1,420,110,ORG)
worm=sum([ell(90,90,[PINK,ORG,TEAL,LAV,YEL][k%5],(k*70-170,30*math.sin(k))) for k in range(6)],[])+ell(30,30,NAVY,(205,-10))
S_("aworm",worm,5.4,14.1,(W/2,700),{"scale":popin(8.7,0.3),"position":{"keyframes":[{"time":0,"value":[W/2,700]}],"expression":"return value+Vec.v2(20*math.sin(time*2),8*math.sin(time*4))"}})
S_("ach",rr(720,90,DK,45,(0,0),0.95),7.0,14.1,(W/2,880),{"scale":popin(7.1,0.3)})
T_("acht","Finland survey • ~12,000 people",7.0,14.1,880,42,LAV,800,pop=False)
for i,(lbl,pct,c,st) in enumerate([("WEEKLY",0.917,TEAL,8.6),("DAILY",0.332,PINK,10.0)]):
    y=1100+i*190
    S_(f"abg{i}",rr(820,90,DK,45,(0,0),0.95),st,14.1,(W/2,y),{"scale":popin(14.1-st,0.3)})
    layer(f"abar{i}",shape(rr(800*pct,70,c,35,(400*pct,0))),st+0.2,14.1,{"opacity":fadeio(13.9-st),"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":0.9,"value":[1,1]}]}},pos=(W/2-400,y))
    T_(f"abl{i}",f"{lbl}  {pct*100:.1f}%",st+0.4,14.1,y-80,44,c,900,pop=False)
T_("a1","Over 90% get one EVERY WEEK",11.2,14.1,1580,58,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- B 14.2-24 involuntary imagery ----
T_("b0","\"INVOLUNTARY MUSICAL IMAGERY\"",14.3,24.1,420,58,TEAL)
HP=(W/2-40,1000)
S_("bhead",headside("#E9B894"),14.5,24.1,HP,{"scale":popin(9.6,0.3)})
S_("bvin",vinyl(140,PINK),15.2,24.1,(HP[0]-20,HP[1]-80),{"rotation":{"expression":"return time*200"}})
for i in range(4):
    off=i/4
    layer(f"bnote{i}",shape(note([TEAL,ORG,PINK,LAV][i],0.6)),15.8,24.1,{"opacity":fadeio(8.3,0.2),"position":{"expression":f"local th=time*2+{off*6.283:.3f}; return Vec.v2({HP[0]-20}+200*math.cos(th), {HP[1]-80}+160*math.sin(th))"}},pos=HP)
knob=ell(180,180,DK,(0,0))+ring(180,180,ORG,10,(0,0))+rr(14,70,ORG,7,(0,-40))
S_("bknob",knob,19.6,24.1,(W/2+320,760),{"scale":popin(4.5,0.3),"rotation":{"expression":"return -120+80*math.sin(time*1.5)"}})
T_("bkl","TEMPO",19.6,24.1,890,40,ORG,900,x=W/2+320,pop=False)
T_("b1","Your brain hits REPLAY on its own",20.0,24.1,1600,56,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- C 24.2-34 inner voice ----
T_("c0","YOUR INNER VOICE",24.3,34.1,420,96,LAV)
S_("chead",headside("#E9B894"),24.5,34.1,(W/2-140,1050),{"scale":popin(9.6,0.3)})
bub={"kind":"shape","items":[{"type":"ellipse","size":[420,260]},{"type":"stroke","color":WHT,"width":8}]}
layer("cbub",bub,25.6,34.1,{"opacity":fadeio(8.5,0.3),"scale":popin(8.5,0.3)},pos=(W/2+250,720))
T_("cbt","la la la…",25.8,34.1,720,48,LAV,900,x=W/2+250,pop=False)
for i,(x,y,s_) in enumerate([(W/2+120,880,30),(W/2+80,950,20)]):
    S_(f"cdot{i}",ring(s_,s_,WHT,6,(0,0)),25.6,34.1,(x,y))
T_("c1","Silent \"speech\" MIGHT keep the loop going",28.0,34.1,1580,52,WHT,anim=[{"preset":"word_lift"}],pop=False)
# ---- D 34.2-44.5 gum study ----
T_("d0","But wait…",34.3,44.6,420,110,WHT,anim=[{"preset":"shake","params":{"intensity":0.3}}])
gum=rr(360,140,"#6ED3FF",20,(0,0))+rr(360,40,WHT,10,(0,-50))+rr(120,140,"#4AB8E8",0,(0,0),0.6)
S_("dgum",gum,35.2,44.6,(W/2-200,820),{"scale":popin(9.4,0.3),"rotation":{"keyframes":[{"time":0,"value":-10}]}})
jaw=ell(240,160,"#E9B894",(0,0))+rr(160,30,"#C0504D",15,(0,10))
layer("djaw",shape(jaw),36.0,44.6,{"opacity":fadeio(8.6,0.3),"scale":{"keyframes":[{"time":0,"value":[1,1]}],"expression":"return Vec.v2(1, 1+0.15*math.abs(math.sin(time*7)))"}},pos=(W/2+220,820))
T_("dchew","CHEW CHEW",36.4,44.6,1000,56,TEAL,900,x=W/2+220,pop=False)
S_("dch",rr(820,100,DK,50,(0,0),0.95),37.4,44.6,(W/2,1180),{"scale":popin(7.2,0.3)})
T_("dcht","University of Reading • 98 volunteers",37.4,44.6,1180,42,LAV,800,pop=False)
T_("d1","Gum = FEWER replays of the song",39.4,44.6,1580,60,TEAL,anim=[{"preset":"word_lift"}],pop=False)
# ---- E 44.7-53.5 tapping less ----
T_("e0","GUM vs TAPPING",44.8,53.6,420,100,ORG)
for i,(lbl,n,c,st) in enumerate([("NOTHING",6,GRY,45.4),("FINGER TAP",4,LAV,46.4),("CHEWING GUM",2,TEAL,47.4)]):
    y=700+i*220
    S_(f"ebg{i}",rr(860,170,DK,40,(0,0),0.95),st,53.6,(W/2,y),{"scale":popin(53.6-st,0.3)})
    T_(f"el{i}",lbl,st,53.6,y,44,c,900,x=W/2-240,pop=False,wrap=380)
    for k in range(n):
        S_(f"en{i}{k}",note(c,0.45),st+0.1+k*0.08,53.6,(W/2+40+k*60,y+20))
ink_=T_("e1","Fewer notes = fewer replays",48.6,53.6,1400,46,WHT,800,pop=False)
T_("e2","Gum MIGHT be your off switch",49.8,53.6,1600,62,TEAL,anim=[{"preset":"word_lift"}],pop=False)
# ---- OUT ----
T_("o1","What song is stuck in YOUR head?",53.8,60,600,84,WHT)
S_("ovin",vinyl(200,PINK),54.4,60,(W/2,1000),{"rotation":{"expression":"return time*120"},"scale":popin(5.6,0.3)})
T_("o2","Comment below • Follow Explain in 60",55.8,60,1360,52,ORG,800,pop=False)
vig={"kind":"shape","items":[{"type":"rect","size":[W,H]},{"type":"gradientFill","gradientType":"radial","startPoint":[0,0],"endPoint":[0,1150],
  "colorStops":[{"offset":0,"color":"#000000"},{"offset":1,"color":"#000000"}],"alphaStops":[{"offset":0,"alpha":0},{"offset":0.6,"alpha":0.08},{"offset":1,"alpha":0.7}]}]}
layer("vignette",vig,0,T)
L.append({"id":"soundtrack","start":0,"duration":T,"content":{"kind":"audio","asset":{"type":"audio","uri":AUDIO,"duration":60}}})
layer("brand",{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":NAVY,"order":"fill-over-stroke"}},0,T,pos=(W/2,150))
layer("bar_bg",shape([{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.25}]),0,T,pos=(W/2,210))
layer("bar",shape([{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]),0,T,{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}},pos=(W/2-450,210))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#050A16"},"layers":L}
json.dump(scene,open("ep25/scene.json","w")); print(len(L))
