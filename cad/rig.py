"""Photo rig, the one source of sizes: fork, lift and drives worked out. Inches; x from the left end, y from the person's side towards the wall (turned() gives it as it stands), z up from the counter top. Works like a warehouse stacker: weight rides on a floor track, the top beam only steers.
Each part carries g = the drawing page it belongs to. Run: checks + numbers + PartCAD package in cad/partcad."""
import sys,math; from pathlib import Path; HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE)); sys.dont_write_bytecode=True
import cad_kit as K
COL,LEV,PITCH,LH=9,3,6,7.5; X0,RY=1.25,1.5; SEAT=1.75; TILE,TT=5,.25; TALL=6.5; LY=10.75; TX,TY,TZ=66.5,5.25,3.25; REACH=LY-(RY+2.75)
R12,B12=.315,.512                                  # MGN12 rail height; rail + block height
AL,BL,YE,OR,ST,MO='#aab4bd','#5d8bb0','#f2b84b','#e09a1f','#7d8790','#333333'
P=[]; MOVE=[]
def add(g,n,x,y,z,w,d,h,c,k='box'): P.append(dict(g=g,n=n,x=x,y=y,z=z,w=w,d=d,h=h,c=c,k=k))
seat=lambda c,l:(X0+(c+.5)*PITCH,l*LH+SEAT)
for i in range(COL+1): add('rack wall',f'rack-wall{i}',X0+i*PITCH-.125,RY,.25,.25,5.5,LEV*LH-.25,BL)
add('rack floor','rack-floor',X0-.125,RY,0,COL*PITCH+.25,5.5,.25,BL)
for c in range(COL):
    for l in range(LEV):
        x,z=seat(c,l)
        for s,q in(('l',-2.875),('r',2.125)): add('tile ledge',f'ledge-{s}{c}{l}',x+q,RY,z-.25,.75,5.5,.25,BL)
        if (c,l)!=(4,1): add('tile',f'tile{c}{l}',x-2.5,RY+.25,z,5,5,TT,'#e8e2d2')
add('track board','track-board',1.1,LY-1.75,0,75.8,3.5,.25,'#c9a66b'); add('drive belt','drive-belt',1.2,LY-.2,.25,75.6,.4,.06,'#222222')
for s,q in (('a',-1.15),('b',1.15)): add('floor track','floor-track-'+s,1.2,LY+q-.236,.25,75.6,.472,R12,ST)
for i,x in enumerate((0,77)): add('end post',f'post{i}',x,LY-.5,.25,1,1,23.75,AL); add('post foot',f'foot{i}',x,LY-2.5,0,1,5,.25,ST)
add('top beam','top-beam',0,LY-.5,24,78,1,1,AL)
add('turntable base','tt-base',TX-2.25,TY-2.25,0,4.5,4.5,.25,'#4f9a4f'); add('weight sensor','tt-sensor',TX-1.6,TY-.25,.25,3.2,.5,.5,'#c8452f'); add('turntable motor plate','tt-plate',TX-2,TY-2,.75,4,4,.25,'#4f9a4f')
add('motor','tt-motor',TX-.835,TY-.835,1,1.67,1.67,1.34,MO); add('turntable hub','tt-hub',TX-1.375,TY-1.375,2.5,2.75,2.75,TZ-2.5,'#7cbf7c','cyl')
add('backdrop','backdrop',56,1.3,0,20.5,.1,23,'#e4e4e4')
for n,x in(('l',56),('r',76)): add('light','light-'+n,x,2,4,.5,5.5,13,'#fff3b0')
add('light','light-top',57,16.5,22,19,1,1,'#fff3b0')
CY=TY+11.5; add('camera','camera',TX-2,CY,5,4,2,3,'#444444'); add('camera bracket','camera-arm',TX-.5,CY+2,6,1,1.5,1,AL); add('camera post','camera-post',TX-.5,CY+3.5,0,1,1,9,AL)
def crane(tx,z,ext=0):                             # tx tile centre, z tile underside, ext = how far the fork is pushed into the rack
    a=z-.25-B12-.25; o=[]                          # a = underside of the arm
    f=lambda *q,m='x': o.append((m,)+q)            # m: x = travels only, z = travels and lifts, f = fork too
    f('base carriage plate','base-plate',tx+3.15,LY-1.75,.25+B12,5.2,3.5,.25,OR)
    for i,(q,v) in enumerate(((3.2,-1.15),(6.5,-1.15),(3.2,1.15),(6.5,1.15))): f('linear block','base-block%d'%i,tx+q,LY+v-.53,.25+R12+.02,1.79,1.06,B12-R12-.02,ST)
    f('motor','x-motor',tx+6.2,LY-.835,1.012,1.67,1.67,1.34,MO)
    f('mast','mast',tx+3.6,LY-1,1.012,2,2,22.4,YE); f('mast rail','mast-rail',tx+3.6-R12,LY-.236,1.05,R12,.472,19.69,ST)
    f('top guide','top-guide-a',tx+3.35,LY-1,23.412,2.5,.45,1.4,OR); f('top guide','top-guide-b',tx+3.35,LY+.55,23.412,2.5,.45,1.4,OR)
    f('lift motor bracket','lift-bracket',tx+3.6,LY+1,21.6,1.67,1.8,.2,OR); f('motor','lift-motor',tx+3.6,LY+1.05,21.8,1.67,1.67,1.34,MO); f('lift screw','lift-screw',tx+4.277,LY+1.727,1.9,.315,.315,19.7,ST,'cyl')
    f('lift plate','lift-plate',tx+3.6-B12-.25,LY-1.25,a,.25,2.5,4.5,YE,m='z')
    for i,q in enumerate((.6,2.6)): f('linear block','lift-block%d'%i,tx+3.6-B12,LY-.53,a+q,B12-R12-.02,1.06,1.79,ST,m='z')
    f('lift nut bracket','nut-bracket',tx+3.088,LY+1.02,a+3.2,1.9,.23,.6,OR,m='z')
    f('fork arm','fork-arm',tx-.8,7.5,a,3.638,8,.25,YE,m='z'); f('fork rail','fork-rail',tx-.236,7.6,a+.25,.472,7.87,R12,ST,m='z')
    f('fork motor bracket','fork-motor-bracket',tx+2.838,13.5,a,.3,2,1.35,OR,m='z'); f('motor','fork-motor',tx+2.45-.835,13.66,z+.1+.02,1.2,1.67,1.34,MO,m='z')
    f('fork plate','fork-plate',tx-2.1,13.5-ext,z-.25,4.2,1.9,.25,YE,m='f'); f('linear block','fork-block',tx-.53,13.6-ext,a+.25+R12+.02,1.06,1.79,B12-R12-.02,ST,m='f')
    for s,q in(('l',-2),('r',1.5)): f('fork prong','prong-'+s,tx+q,8-ext,z-.25,.5,5.5,.25,YE,m='f')
    return o
cx,cz=seat(4,1)
for m,*q in crane(cx,cz+.25): add(*q); MOVE.append(q[1])
add('tile','tile-carried',cx-2.5,LY-2.5,cz+.25,5,5,TT,'#e8e2d2'); add('example','piece',cx-1,LY-1,cz+.5,2,2,4,'#9a5fb0','cyl'); MOVE+=['tile-carried','piece']
FIX=[p for p in P if p['n'] not in MOVE and p['g']!='tile']
def motion():
    bad=[]; T=[(f'slot{c}{l}',)+seat(c,l) for c in range(COL) for l in range(LEV)]+[('turntable',TX,TZ)]
    for n,x,z in T:
        lo=crane(x,z-.05); hi=crane(x,z+.25,0); vol=[]
        for (m,g,a,X,Y,Z,w,d,h,*_),(_,_,_,_,_,Z2,*_) in zip(lo,hi):
            e=REACH if m=='f' else 0; vol.append((n+':'+a,(X,Y-e,Z,w,d+e,h+Z2-Z)))
        vol.append((n+':load',(x-2.5,LY-2.5-REACH,z,5,5+REACH,TT+TALL+.25))); bad+=K.sweep(vol,FIX)
        own=[dict(n=a,x=X,y=Y,z=Z,w=w,d=d,h=h) for m,g,a,X,Y,Z,w,d,h,*_ in hi]; bad+=[(n,)+q for q in K.overlaps(own)]
        ld=(x-2.5,LY-2.5,z+.25,5,5,TT+TALL); bad+=[(n,'load on own arm',p['n']) for p in own if K.hit(ld,K.box(p))]
    xs=[t[1] for t in T]; a,b=min(xs),max(xs)        # driving, arm at every height
    for (m,g,n,X,Y,Z,w,d,h,*_),(_,_,_,_,_,Z2,*_) in zip(crane(0,SEAT-.05),crane(0,seat(0,2)[1]+.25)): bad+=K.sweep([('drive:'+n,(X+a,Y,Z,w+b-a,d,h+Z2-Z))],FIX)
    bad+=K.sweep([('drive:load',(a-2.5,LY-2.5,SEAT,5+b-a,5,2*LH+.25+TT+TALL)),('spin',(TX-3.54,TY-3.54,TZ,7.08,7.08,TT+TALL))],FIX)
    return bad
def turned(parts=None):
    """As it stands on the counter: sizes above are measured from the person's side, so the rack faces the person and the machine works at the wall."""
    return [dict(p,y=25.5-p['y']-p['d']) for p in (parts or P)]
def numbers():
    g,E=9.81,69e9; load,fork,mast=2.7,1.2,5.0; tot=load+fork+mast; Lb=1.93
    I1=.0442*4.162e-7; print(f'if a 1x1 beam carried half the machine: sag {tot/2*g*Lb**3/(48*E*I1)*1000:.1f} mm (fork has 1.3 mm of room)')
    I=12.7e-3*6.35e-3**3/12; L=.1397; a=L/2; print(f'prong droop at the tip, {load} kg: {load/2*g*a*a*(3*L-a)/(6*E*I)*1000:.2f} mm (1/2 x 1/4 aluminium)')
    M=(load*(REACH+0)*.0254+fork*.05)*g; H=.57; Im=.30*4.162e-7*.9; print(f'mast lean with the fork out: moment {M:.2f} Nm, tip {M*H*H/(2*E*Im)*1000:.2f} mm if held only at the foot')
    F=(load+fork)*(g+.5); lead=.002; eta=.25; print(f'lift: {F:.0f} N, torque {F*lead/(2*math.pi*eta):.3f} Nm, 15 in at 20 mm/s {LH*2*25.4/20:.0f} s')
    Fx=tot*.5+8; travel=(TX-seat(0,0)[0])*.0254; print(f'travel: {Fx:.0f} N, torque {Fx*.00637:.3f} Nm, {travel*39.37:.1f} in at 200 mm/s {travel/.2+.4:.0f} s')
    print(f'fork: {(load+.4)*.5+4:.1f} N, torque {((load+.4)*.5+4)*.00637:.3f} Nm; motor size 17 holds about 0.4 Nm')
    print(f'tip-over: thin model, 25 mm base, middle of weight 60 mm up, falls at {g*12.5/60:.1f} m/s2; machine uses 0.5')
if __name__=='__main__':
    print('overlaps',K.overlaps(P)[:12]); print('outside',K.outside(P,(0,1.25,0),(78,24.25,26))); b=motion(); print('motion',len(b),sorted({(q[0].split(':')[-1] if ':' in q[0] else q[0],)+tuple(q[1:]) for q in b})[:16]); numbers()
    print('parts',len(P),'pages from drawing',len({p['g'] for p in P}-{'example'}),'shapes',K.write_package(HERE/'partcad','rig',turned(),'Automatic photo rig'))
