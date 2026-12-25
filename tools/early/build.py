import json
W,H=1080,1920
L=[]
def fade(t0,dur,fin=0.35,fout=0.35):
    return {"keyframes":[{"time":0,"value":0,"easing":"ease_out"},{"time":fin,"value":1},{"time":dur-fout,"value":1,"easing":"ease_in"},{"time":dur,"value":0}]}
def pop(dur):
    return {"keyframes":[{"time":0,"value":[0.6,0.6],"easing":{"kind":"cubic_bezier","control":[0.34,1.56,0.64,1]}},{"time":0.45,"value":[1,1]}]}
def text(id,t,start,dur,y,size=96,color="#FFFFFF",weight=800,popin=True,x=W/2):
    lay={"id":id,"start":start,"duration":dur,"timeMode":"layer",
      "transform":{"position":[x,y]},
      "content":{"kind":"text","text":t,"font":{"family":"inter-variable","size":size,"weight":weight},"color":color,"alignment":"center","wrapWidth":900,"verticalAlign":"center","stroke":{"width":14,"color":"#0B1630","order":"fill-over-stroke"}},
      "animations":{"opacity":fade(start,dur)}}
    if popin: lay["animations"]["scale"]=pop(dur)
    return lay
def shape(id,items,start,dur,pos,anims=None):
    lay={"id":id,"start":start,"duration":dur,"timeMode":"layer","transform":{"position":pos},
         "content":{"kind":"shape","items":items},"animations":{"opacity":fade(start,dur)}}
    if anims: lay["animations"].update(anims)
    return lay
def circle(d,color): return [{"type":"ellipse","size":[d,d]},{"type":"fill","color":color}]
def rect(w,h,color,r=0): return [{"type":"rect","size":[w,h],"roundness":r},{"type":"fill","color":color}]
T=36
# background: navy -> sky blue at 25s
L.append({"id":"bg_sky","start":25,"duration":T-25,"timeMode":"layer","content":{"kind":"color","color":"#3B8EEA"},"animations":{"opacity":{"keyframes":[{"time":0,"value":0},{"time":1.2,"value":1}]}}})
# hook 0-4
L.append(text("hook1","Why is the sky",0,4,760,110))
L.append(text("hook2","BLUE?",0.4,3.6,960,230,"#4FB3FF",900))
L.append(text("hook3","(not because it reflects the ocean)",1.4,2.6,1180,48,"#C9D6F2",600,False))
# sunlight 4-10
L.append(shape("sun",circle(300,"#FFD34D"),4,6,[W/2,620],{"scale":{"keyframes":[{"time":0,"value":[0.2,0.2],"easing":"ease_out"},{"time":0.6,"value":[1,1]},{"time":3,"value":[1.06,1.06],"easing":"ease_in_out"},{"time":6,"value":[1,1]}]}}))
L.append(text("s1","Sunlight looks white…",4,3,1020,80))
L.append(text("s2","…but it's ALL colors mixed together",7,3,1020,72,"#FFE08A"))
cols=["#FF3B3B","#FF8A1E","#FFD31E","#3DDC5A","#2FB8FF","#3D5BFF","#8E44FF"]
for i,c in enumerate(cols):
    L.append(shape(f"band{i}",rect(110,520,c,20),7+i*0.12,3-i*0.12,[W/2-390+i*130,1450],
      {"position":{"keyframes":[{"time":0,"value":[W/2,1450],"easing":"ease_out"},{"time":0.6,"value":[W/2-390+i*130,1450]}]}}))
# molecules 10-17
import random; random.seed(3)
for i in range(14):
    x=random.randint(120,960); y=random.randint(380,900)
    L.append(shape(f"mol{i}",circle(46,"#9FB4E8"),10+i*0.08,7-i*0.08,[x,y],
      {"position":{"keyframes":[{"time":0,"value":[x,y],"easing":"ease_in_out"},{"time":3.5,"value":[x+random.randint(-30,30),y+random.randint(-30,30)],"easing":"ease_in_out"},{"time":7-i*0.08,"value":[x,y]}]}}))
L.append(text("m1","Air is packed with tiny molecules",10,7,1180,78))
L.append(text("m2","(nitrogen & oxygen)",11,6,1380,52,"#C9D6F2",600,False))
# scattering 17-25
L.append(shape("redray",rect(1000,18,"#FF4B4B",9),17,8,[W/2,560],{"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_out"},{"time":1,"value":[1,1]}]}}))
L.append(text("r1","Red light: long waves → passes straight through",17.3,7.7,470,50,"#FF9C9C",700,False))
for i in range(10):
    ang=i*36
    import math
    dx=math.cos(math.radians(ang))*330; dy=math.sin(math.radians(ang))*330
    L.append(shape(f"blue{i}",circle(40,"#36A2FF"),19+i*0.05,6-i*0.05,[W/2,980],
      {"position":{"keyframes":[{"time":0,"value":[W/2,980],"easing":"ease_out"},{"time":1.2,"value":[W/2+dx,980+dy]}]}}))
L.append(text("b1","Blue light: short waves → gets SCATTERED everywhere",19,6,1440,58,"#8ED0FF",800))
L.append(text("b2","~5× more than red!",20.5,4.5,1600,64,"#FFFFFF",900))
# payoff 25-31
L.append(text("p1","So blue light bounces all across the sky…",25.5,2.8,880,80))
L.append(text("p2","…and reaches your eyes from EVERY direction",28.3,2.7,880,80,"#FFFFFF"))
L.append(text("p3","That's why the sky looks blue",25.5,5.5,1500,72,"#FFE08A",900,False))
# outro 31-36
L.append(text("o1","Then why are sunsets ORANGE?",31,5,820,92,"#FFB347",900))
L.append(text("o2","Follow for part 2",32,4,1120,72))
scene={"version":"1.0","composition":{"width":W,"height":H,"fps":30,"duration":T,"background":"#0B1630"},"layers":L[1:]+[] }
# background layer must be bottom: put bg_sky first in list? decide order: layers[0] top or bottom unknown
scene["layers"]=[L[0]]+L[1:]
json.dump(scene,open("sky.json","w"))
print(len(scene["layers"]))
def snap(v): return round(v*30)/30
for l in scene["layers"]:
    s=snap(l["start"]); e=snap(l["start"]+l["duration"]); l["start"]=s; l["duration"]=round(e-s,6)
json.dump(scene,open("sky.json","w"))
