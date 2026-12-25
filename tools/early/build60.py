import json, math, random
W,H=1080,1920; T=60
L=[]
def snap(v): return round(v*30)/30
def fade(dur,fin=0.35,fout=0.35):
    return {"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":fin,"value":1},{"time":round(dur-fout,4),"value":1,"easing":"ease_in"},{"time":round(dur,4),"value":0}]}
def pop():
    return {"keyframes":[{"time":0,"value":[0.6,0.6],"easing":{"kind":"cubic_bezier","control":[0.34,1.56,0.64,1]}},{"time":0.45,"value":[1,1]}]}
def add(lay):
    s=snap(lay["start"]); e=snap(lay["start"]+lay["duration"]); lay["start"]=s; lay["duration"]=round(e-s,6)
    if "opacity" in lay.get("animations",{}) and lay.get("_fade",True): lay["animations"]["opacity"]=fade(lay["duration"])
    lay.pop("_fade",None); L.append(lay)
def text(id,t,start,dur,y,size=80,color="#FFFFFF",weight=800,popin=True,x=W/2,fadeit=True):
    lay={"id":id,"start":start,"duration":dur,"timeMode":"layer","transform":{"position":[x,y]},
      "content":{"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":color,"alignment":"center","wrapWidth":900,"verticalAlign":"center","stroke":{"width":14,"color":"#0B1630","order":"fill-over-stroke"}},
      "animations":{"opacity":{}}}
    if popin: lay["animations"]["scale"]=pop()
    add(lay)
def shape(id,items,start,dur,pos,anims=None):
    lay={"id":id,"start":start,"duration":dur,"timeMode":"layer","transform":{"position":pos},"content":{"kind":"shape","items":items},"animations":{"opacity":{}}}
    if anims: lay["animations"].update(anims)
    add(lay)
def circle(d,c): return [{"type":"ellipse","size":[d,d]},{"type":"fill","color":c}]
def rect(w,h,c,r=0): return [{"type":"rect","size":[w,h],"roundness":r},{"type":"fill","color":c}]
# sky background from 30s to 50s, sunset gradient-ish orange at 50+
L.append({"id":"bg_sky","start":30,"duration":20,"timeMode":"layer","content":{"kind":"color","color":"#3B8EEA"},"animations":{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":1.2,"value":1},{"time":18.8,"value":1,"easing":"ease_in_out"},{"time":20,"value":0}]}}})
L.append({"id":"bg_sunset","start":50,"duration":10,"timeMode":"layer","content":{"kind":"color","color":"#F0743A"},"animations":{"opacity":{"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":1.2,"value":1}]}}})
# 1 hook 0-4
text("hook1","Why is the sky",0,4,760,110)
text("hook2","BLUE?",0.4,3.6,960,230,"#4FB3FF",900)
text("hook3","(no, it's not the ocean)",1.4,2.6,1180,52,"#C9D6F2",600,False)
# 2 sunlight 4-12
shape("sun",circle(300,"#FFD34D"),4,8,[W/2,620],{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.6,"value":[1,1],"easing":"ease_in_out"},{"time":4,"value":[1.06,1.06],"easing":"ease_in_out"},{"time":8,"value":[1,1]}]}})
text("s1","Sunlight looks white…",4,4,1020,84)
text("s2","…but it's ALL colors mixed together",8,4,1020,74,"#FFE08A")
cols=["#FF3B3B","#FF8A1E","#FFD31E","#3DDC5A","#2FB8FF","#3D5BFF","#8E44FF"]
for i,c in enumerate(cols):
    shape(f"band{i}",rect(110,520,c,20),8+i*0.1,4-i*0.1,[W/2-390+i*130,1450],
      {"position":{"keyframes":[{"time":0,"value":[W/2,1450],"easing":"ease_out"},{"time":0.6,"value":[W/2-390+i*130,1450]}]}})
# 3 molecules 12-20
random.seed(3)
for i in range(14):
    x=random.randint(120,960); y=random.randint(380,900); d=8-i*0.1
    shape(f"mol{i}",circle(46,"#9FB4E8"),12+i*0.1,d,[x,y],
      {"position":{"keyframes":[{"time":0,"value":[x,y],"easing":"ease_in_out"},{"time":d/2,"value":[x+random.randint(-40,40),y+random.randint(-40,40)],"easing":"ease_in_out"},{"time":round(snap(12+i*0.1+d)-snap(12+i*0.1),4),"value":[x,y]}]}})
text("m1","Air is packed with tiny molecules",12,8,1180,80)
text("m2","(mostly nitrogen & oxygen)",13,7,1380,54,"#C9D6F2",600,False)
# 4 scattering 20-30
shape("redray",rect(1000,18,"#FF4B4B",9),20,10,[W/2,560],{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":1,"value":[1,1]}]}})
text("r1","Red light: long waves → passes straight through",20.3,9.7,470,52,"#FF9C9C",700,False)
for i in range(10):
    a=math.radians(i*36); dx=math.cos(a)*330; dy=math.sin(a)*330
    shape(f"blue{i}",circle(40,"#36A2FF"),22,8,[W/2,1000],
      {"position":{"keyframes":[{"time":0,"value":[W/2,1000],"easing":"ease_out"},{"time":1.2,"value":[W/2+dx,1000+dy]}]}})
text("b1","Blue light: short waves → gets SCATTERED everywhere",22,8,1460,60,"#8ED0FF")
text("b2","~5× more than red!",24,6,1620,66,"#FFFFFF",900)
# 5 payoff 30-38
text("p1","So blue light bounces all across the sky…",30.5,3.5,860,82)
text("p2","…and hits your eyes from EVERY direction",34,4,860,82)
text("p3","That's why the sky looks blue",30.5,7.5,1480,76,"#FFE08A",900,False)
# 6 twist 38-50
text("v1","But wait…",38,2.5,760,110,"#FFFFFF",900)
text("v2","VIOLET scatters even MORE.",39,5,960,92,"#C79BFF",900)
text("v3","So why isn't the sky purple?",40.5,3.5,1180,64)
shape("violetdot",circle(160,"#8E44FF"),38.5,5.5,[W/2,480],{"scale":{"keyframes":[{"time":0,"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.34,1.56,0.64,1]}},{"time":0.6,"value":[1,1]}]}})
text("w1","1. The Sun sends out less violet light",44,6,820,72)
text("w2","2. Your eyes are far more sensitive to blue",45.5,4.5,1080,72,"#FFE08A")
text("w3","Result: we see BLUE",47,3,1380,90,"#FFFFFF",900)
# 7 outro 50-60
shape("setsun",circle(340,"#FFD34D"),50,10,[W/2,1500],{"position":{"keyframes":[{"time":0,"value":[W/2,1300],"easing":"ease_in_out"},{"time":10,"value":[W/2,1700]}]}})
text("o1","Then why are sunsets ORANGE?",50.5,9.5,760,96,"#FFFFFF",900)
text("o2","Part 2 → follow Explain in 60",52.5,7.5,1020,66,"#FFFFFF",800,False)
# branding + 60s progress bar (top)
L.append({"id":"brand","start":0,"duration":T,"timeMode":"layer","transform":{"position":[W/2,170]},"content":{"kind":"text","text":"EXPLAIN IN 60","font":{"family":"inter-variable","size":40,"weight":900},"color":"#FFFFFF","alignment":"center","verticalAlign":"center","letterSpacing":6,"stroke":{"width":10,"color":"#0B1630","order":"fill-over-stroke"}}})
L.append({"id":"bar_bg","start":0,"duration":T,"timeMode":"layer","transform":{"position":[W/2,230]},"content":{"kind":"shape","items":[{"type":"rect","size":[900,14],"roundness":7},{"type":"fill","color":"#FFFFFF","opacity":0.2}]}})
L.append({"id":"bar","start":0,"duration":T,"timeMode":"layer","transform":{"position":[W/2,230],"anchor":[0,0]},
  "content":{"kind":"shape","items":[{"type":"rect","size":[900,14],"position":[450,0],"roundness":7},{"type":"fill","color":"#FFD34D"}]},
  "animations":{"position":{"keyframes":[{"time":0,"value":[W/2-450,230],"easing":"linear"},{"time":T,"value":[W/2-450,230]}]},
                "scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"linear"},{"time":T,"value":[1,1]}]}}})
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0B1630"},"layers":L}
json.dump(scene,open("sky60.json","w")); print(len(L))
