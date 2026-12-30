"""The view goes round the front of the bent-arm rig, from one edge of the backstop to the other, while the tray turns and the arm swings. showcase.py OUTDIR PART PARTS [FRAMES]. Finished frames are skipped."""
import sys,math,time; import numpy as np; from PIL import Image,ImageDraw,ImageFont; import machine_test as M; from machine_test import m,T
np.seterr(invalid='ignore'); out,part,parts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); N=int(sys.argv[4]) if len(sys.argv)>4 else 180
old=M.art
def art(p): c=old(p); c[p[:,0]>11.7]=(150,120,86); return c      # the back of the panel is plain board
M.art=art; G={}
for g in m.PLAN:
    Ts=[];Cs=[]
    for k,q in M.load(g)[0].items():
        c=m.P[k][2]; q,cc=M.split(q,np.tile(np.array((-1,-1,-1) if c=='art' else [int(c[j:j+2],16) for j in(1,3,5)],float),(len(q),1))); Ts.append(q); Cs.append(cc)
    G[g]=(np.concatenate(Ts),np.concatenate(Cs))
K=T.kinds(); U=[]; UC=[]
for j,(k,o,R) in enumerate(T.setup('u20-two-rings-wide')): U.append((K[k]@R.T+o)/25.4+[0,0,m.TOP]); UC.append(np.tile(M.PAL[j%7],(len(K[k]),1)))
U=np.concatenate(U); UC=np.concatenate(UC); look=np.array([-4.,0,8.5])
def ok(p):
    try: Image.open(p).load(); return True
    except OSError: return False
for n in range(part,round(N*103/180),parts):     # N frames would be the full circle; the part behind the backstop is left out
    rig,eye,both=(f'{out}/{k}{n:03d}.png' for k in 'fec')
    if ok(both): continue
    t0=time.time(); f=n/N+104/180; t=.5-.5*math.cos(4*math.pi*f); a=math.radians(230+360*f); el=math.radians(24); e=5+40*t
    if not(ok(rig) and ok(eye)):
        Tr=np.concatenate([M.pose(g,q.reshape(-1,3),t)[0].reshape(-1,3,3) for g,(q,c) in G.items()]+[np.matmul(U, T.rot(720*f).T)]); Co=np.concatenate([c for q,c in G.values()]+[UC])
        if not ok(rig): M.shot(Tr,Co,look+75*np.array([math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)]),look,27,1280,720,rig)
        M.shot(Tr,Co,M.camera(e,m.S-.05),np.array([0,0,m.PZ]),20.6,500,482,eye)
    im=Image.new('RGB',(1280,720),'white'); im.paste(Image.open(rig).crop((255,0,1026,720)),(0,0)); im.paste(Image.open(eye),(776,120)); D=ImageDraw.Draw(im); F=ImageFont.load_default
    D.rectangle([775,119,1276,602],outline='#444444',width=2); D.text((776,76),'What its camera sees',font=F(28),fill='black'); D.text((776,614),f'camera at {e:.0f} degrees',font=F(22),fill='#555555'); im.save(both)
    if n%15==0: print('frame',n,'%.1f s'%(time.time()-t0),flush=True)
