"""The photo turntable, every part. Inches: x along the counter (camera at -x, backstop at +x), y to the wall, z up from the counter; 0,0 is the middle of the tray."""
i = 0.0                                        # which part
v = 0.0                                        # changes with the sizes, so an old shape is never reused
TOP = 3.55; PZ = TOP + .8                      # tray surface; pivot = middle height of a model
S = 19.0                                       # camera distance for twenty models (slides in to 12 for five)
W = 11.5                                       # half of the 23 in counter depth
import math, os
BACK = 2.6; RING = 12.0                        # tilt axis behind the lens; ring light across
def tip(e, d=21.6): e = math.radians(e); return -d*math.cos(e), PZ + d*math.sin(e)
T0, T1 = tip(7.5), tip(45)                       # the tilt axis runs on a straight line between these two
TRAVEL = math.dist(T0, T1); UX, UZ = (T1[0]-T0[0])/TRAVEL, (T1[1]-T0[1])/TRAVEL; LEAN = math.degrees(math.atan2(UZ, UX))
def on(u, n, t=T0): return t[0]+u*UX-n*UZ, t[1]+u*UZ+n*UX      # u up the rail, n away from the models
def lean(u0, u1, n0, n1, y, d): return ('lean', *on((u0+u1)/2, (n0+n1)/2), u1-u0, n1-n0, y, d)
LOW = -(T0[1]-1.32-.8*UX)/UZ                  # where the rail meets its foot
BX, BZ = on(LOW+11, 0); FX = on(LOW, 0)[0]-1.6   # brace top; back end of the machine
PLANS = {'rail': ('base','tracks','rail','car','head'), 'bend': ('base','swing','bend','reach')}   # ('base','swing','lights','arm','slide') was the first one
PLAN = PLANS[os.environ.get('RIG_PLAN', 'bend')]
UP = 2.5; CY, CZ = 5.25, PZ+UP-5.25             # bent arm: ring centre above the lens; middle of the ring's control box, at its lower corner
P = [ # group, name, colour, shape...
 ('base','base board','#8a6f4d','box',-9,-W,0,21.9,2*W,.5),
 ('base','bearing post','#9aa3ad','cyl',0,0,.5,1.9,1.55), ('base','big pulley','#333333','cyl',0,0,2.05,3,.4), ('base','hub','#9aa3ad','cyl',0,0,2.45,1.3,.4),
 ('base','platter','#5b6a7a','cyl',0,0,2.85,5.5,.35), ('base','tray','#4a4f55','cyl',0,0,3.2,7,.35),
 ('base','tray motor','#222222','box',-5.43,2.67,.5,1.66,1.66,1.55), ('base','tray motor pulley','#9aa3ad','cyl',-4.6,3.5,2.05,.32,.4),
 ('base','control box','#2f5d8a','box',-8.4,-8,.5,3,4.5,1.7),
 ('base','deck front left','#6b5f4e','ring',-8.5,-9,2.5,10.5,17.1,.25), ('base','deck back','#6b5f4e','box',2,-W,2.5,9.5,2*W,.25),
 ('base','skirt person side','#8a6f4d','box',-8.5,-9,.5,10.5,.5,2), ('base','skirt camera side','#8a6f4d','box',-9,-9,.5,.5,17.1,2.25), ('base','skirt back a','#8a6f4d','box',2.5,-W,.5,9,.5,2), ('base','skirt back b','#8a6f4d','box',2.5,W-.5,.5,9,.5,2),
 ('base','art panel','art','box',11.5,-W,.5,.25,2*W,24), ('base','upright a','#9aa3ad','box',11.75,-W,.5,.8,.8,24), ('base','upright b','#9aa3ad','box',11.75,W-.8,.5,.8,.8,24), ('base','top rail','#9aa3ad','box',11.75,-W+.8,23.7,.8,2*W-1.6,.8),
 ('lights','light arm a','#9aa3ad','box',-4,-6.4,24.5,18.25,.8,.8), ('lights','light arm b','#9aa3ad','box',-4,W-.8,24.5,18.25,.8,.8), ('lights','light front','#fff3b0','box',-4,-6.4,23.9,1.2,17.9,.6), ('lights','light back','#fff3b0','box',5,-6.4,23.9,1.2,17.9,.6),
 ('base','ruin wall tall','#8d8f94','arch',9.9,-10.5,2.75,.9,8.6,12.5,2), ('base','ruin wall low','#7f8288','arch',9.9,2.2,2.75,.9,8.2,8.2,2),
 ('base','pillar foot','#a3a5aa','box',7.3,-9.6,2.75,1.8,1.8,.6), ('base','pillar','#a3a5aa','cyl',8.2,-8.7,3.35,.65,8.4), ('base','pillar head','#a3a5aa','box',7.35,-9.55,11.75,1.7,1.7,.5),
 ('base','broken pillar foot','#a3a5aa','box',7.2,7.6,2.75,1.8,1.8,.6), ('base','broken pillar','#a3a5aa','cyl',8.1,8.5,3.35,.65,2.6),
 ('base','rubble a','#77797e','box',7.9,-4,2.75,1.3,1.6,.7), ('base','rubble b','#8d8f94','box',7.6,1.2,2.75,1,1.2,.5), ('base','rubble c','#77797e','box',8.3,4.4,2.75,1.2,1,.9), ('base','rubble d','#8d8f94','box',8.0,-6.6,2.75,.8,1.2,.4),
 ('swing','arm bracket','#9aa3ad','box',1.3,9.5,.5,.5,2,4.85), ('swing','arm gearbox','#444a52','box',-1,9.5,PZ-1,2.3,2,2), ('swing','arm motor','#222222','box',-1.2,9.26,PZ-3.4,2.24,2.24,2.2),
 ('arm','arm hub','#f0a020','cylY',0,PZ,9.1,1,.4), ('arm','arm beam','#f2b84b','box',-S-2.9,8.3,PZ-.8,S+3.9,.8,1.6),
 ('slide','slide clamp','#d9822b','box',-S-2.8,7.9,PZ-.9,2,.4,1.8), ('slide','cross bar','#f2b84b','box',-S-2.2,-.8,PZ-.4,.8,8.7,.8), ('slide','camera','#1c1c1c','box',-S-1.4,-1.85,PZ-.6,1.4,3.7,1.2),
 ('tracks','base extension','#8a6f4d','box',FX,-4,0,-9-FX,4+W,.5), ('tracks','track a','#9aa3ad','box',FX,5.9,.5,-9.05-FX,.6,.4), ('tracks','track b','#9aa3ad','box',FX,9.6,.5,-9.05-FX,.6,.4),
 ('rail','rail foot','#8a6f4d','box',FX,5.5,.9,8,5,.4), ('rail','lift rail','#9aa3ad',*lean(LOW,TRAVEL+1.4,-.8,.8,7,.8)), ('rail','rail brace','#9aa3ad','stay',BX,BZ,FX+7.2,1.75,.8,7,.8), ('rail','lift motor','#222222',*lean(LOW+1.2,LOW+3,-.83,.83,7.9,1.66)),
 ('car','carriage','#d9822b',*lean(-1.6,1.2,-1.1,1.1,6.4,.5)), ('car','tilt motor','#222222',*lean(-.75,.75,-.75,.75,4.9,1.5)),
 ('head','ring light','#fff6d0','ringX',-S-.9,0,PZ,.9,RING/2,RING/2-1.3), ('head','cam','#1c1c1c','box',-S-1.4,-1.95,PZ-1.1,1.4,3.9,2.2), ('head','ring control box','#1f2430','box',-S-1.2,-8.9,PZ-1.6,1.2,2.85,3.2), ('head','ring screw plate','#f2b84b','box',-S-1.9,-9.2,PZ-.6,1.9,.3,1.2), ('head','ring arm','#f2b84b','box',-S-1.9,-8.9,PZ-.4,.5,8.9,.8), ('head','tilt arm','#f2b84b','box',-S-3,1.2,PZ-.4,.8,3.7,.8), ('head','tilt block','#f2b84b','box',-S-3.1,-1.2,PZ-.5,1.7,2.4,1),
 ('bend','bent arm hub','#f0a020','cylY',0,PZ,9,1,.5), ('bend','inner bar','#c98a2b','box',-15,8.75,PZ-.75,16,.25,1.5),   # two bolt holes, 4 in apart
 ('reach','outer bar','#f2b84b','slot',-S-2.4,8.5,PZ-.75,16.4,.25,1.5,0,.8,15.9), ('reach','bent arm corner','#f2b84b','box',-S-2.4,8.25,PZ-1.5,1.15,.25,1.5), ('reach','camera bar','#f2b84b','slot',-S-2.4,-2,PZ-1.5,1.15,10.25,.4,1,.5,3.5),
 ('bend','bolt a','#d0d4da','cylY',-14,PZ,8,.125,1.2), ('bend','bolt b','#d0d4da','cylY',-10,PZ,8,.125,1.2), ('bend','wingnut a','#d8dce2','cylY',-14,PZ,8.1,.5,.35), ('bend','wingnut b','#d8dce2','cylY',-10,PZ,8.1,.5,.35),
 ('reach','low camera','#1c1c1c','box',-S-2.2,-1.95,PZ-1.1,2.2,3.9,2.2), ('reach','turned ring light','#fff6d0','ringX',-S-.9,0,PZ+UP,.9,RING/2,RING/2-1.3), ('reach','turned ring control box','#1f2430','box45',-S-1.2,CY,CZ,1.2,2.85,3.2,0), ('reach','ring lug','#f2b84b','box45',-S-1.1,CY,CZ,1,.3,5.2,1.58),
]
def build(p):
    from build123d import Box, Cylinder, Pos, Rot
    k, a = p[3], [v*25.4 for v in p[4:]]            # inches to millimetres
    b = lambda x,y,z,w,d,h: Pos(x+w/2, y+d/2, z+h/2) * Box(w, d, h)
    if k == 'box': r = b(*a)
    elif k == 'cyl': r = Pos(a[0], a[1], a[2]+a[4]/2) * Cylinder(a[3], a[4])
    elif k == 'cylY': r = Pos(a[0], a[2]+a[4]/2, a[1]) * Rot(90, 0, 0) * Cylinder(a[3], a[4])
    elif k == 'ringX': r = Pos(a[0]+a[3]/2, a[1], a[2]) * Rot(0, 90, 0) * (Cylinder(a[4], a[3]) - Cylinder(a[5], a[3]*2))
    elif k == 'slot':                          # flat bar with a groove for a 1/4 in bolt; a[6] 0 along x (bolt across), 1 along y (bolt up); from a[7] to a[8]
        u, v = a[7], a[8]-a[7]; r = b(*a[:6]) - (b(a[0]+u, a[1]-25, a[2]+a[5]/2-3.5, v, 100, 7) if p[10] == 0 else b(a[0]+a[3]/2-3.5, a[1]+u, a[2]-25, 7, v, 100))
    elif k == 'box45':                         # turned 45 degrees about x: a[4] outward from the ring, a[5] along it; a[6] > 0 sits outside the control box
        o = a[4]/2 + a[6] - .15*25.4 if a[6] else 0; s = 1.7*25.4 if a[6] else 0; q = math.sqrt(.5)
        r = Pos(a[0]+a[3]/2, a[1]+(o+s)*q, a[2]+(s-o)*q) * Rot(45, 0, 0) * Box(a[3], a[5], a[4])
    elif k == 'lean': r = Pos(a[0], a[4]+a[5]/2, a[1]) * Rot(0, -LEAN, 0) * Box(a[2], a[5], a[3])
    elif k == 'stay': r = Pos((a[0]+a[2])/2, a[5]+a[6]/2, (a[1]+a[3])/2) * Rot(0, -math.degrees(math.atan2(a[1]-a[3], a[0]-a[2])), 0) * Box(math.hypot(a[0]-a[2], a[1]-a[3]), a[6], a[4])
    elif k == 'ring': r = b(*a) - Pos(0, 0, a[2]) * Cylinder(1.6*25.4, 50)
    else:                                      # ruined wall with pointed windows and a broken top
        x,y,z,w,d,h = a[:6]; n = p[10]; r = b(x,y,z,w,d,h)
        for j in range(n):
            c = y + d*(j+.5)/n; q = d/n*.27
            r -= b(x-25, c-q, z+h*.2, w+50, 2*q, h*.32)
            r -= Pos(0, 0, 0) * (Pos(x+w/2, c-q*.45, z+h*.52) * Rot(0, 90, 0) * Cylinder(q*1.45, w+50) & Pos(x+w/2, c+q*.45, z+h*.52) * Rot(0, 90, 0) * Cylinder(q*1.45, w+50))
        for u,v,t in ((0,.18,.16),(.18,.14,.05),(.55,.12,.1),(.67,.15,.26),(.82,.18,.4)): r -= b(x-25, y+d*u-.02, z+h*(1-t), w+50, d*v+.04, h)
    return r
if 'show_object' in globals():
    result = build(P[int(round(i))]); show_object(result)
