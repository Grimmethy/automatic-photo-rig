"""The machine at work: left the machine, right what its camera sees (cropped). animate.py OUTDIR PART PARTS [FRAMES]. Finished frames are skipped."""
import sys,math,os,time; import numpy as np; from PIL import Image,ImageDraw,ImageFont; os.environ['RIG_PLAN']='rail'; import machine_test as M; from machine_test import m,T
np.seterr(invalid='ignore'); out,part,parts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); N=int(sys.argv[4]) if len(sys.argv)>4 else 150
G={}
for g in m.PLAN:
    Ts=[];Cs=[]
    for k,q in M.load(g)[0].items():
        c=m.P[k][2]; q,cc=M.split(q,np.tile(np.array((-1,-1,-1) if c=='art' else [int(c[j:j+2],16) for j in(1,3,5)],float),(len(q),1))); Ts.append(q); Cs.append(cc)
    G[g]=(np.concatenate(Ts),np.concatenate(Cs))
K=T.kinds(); U=[]; UC=[]
for j,(k,o,R) in enumerate(T.setup('u20-two-rings-wide')): U.append((K[k]@R.T+o)/25.4+[0,0,m.TOP]); UC.append(np.tile(M.PAL[j%7],(len(K[k]),1)))
U=np.concatenate(U); UC=np.concatenate(UC); mark=np.array([[[5.9,-.12,m.TOP+.01],[6.9,-.12,m.TOP+.01],[6.9,.12,m.TOP+.01]],[[5.9,-.12,m.TOP+.01],[6.9,.12,m.TOP+.01],[5.9,.12,m.TOP+.01]]]); U=np.concatenate([U,mark]); UC=np.concatenate([UC,np.full((2,3),230.)])
def crop(e,d):   # half angle that keeps the outer ring in the picture, and the half angle where the backstop ends
    c=math.cos(e); return max(math.degrees(math.atan(6.73*math.sin(a)/(d+6.73*math.cos(a)*c))) for a in np.linspace(0,math.pi,361)), math.degrees(math.atan(11.5/(d*c+11.5)))
def ok(p):
    try: Image.open(p).load(); return True
    except OSError: return False
for n in range(part,N,parts):
    p=f'{out}/f{n:03d}.png'
    if ok(p): continue
    t0=time.time(); f=n/N; t=.5-.5*math.cos(2*math.pi*f); R=T.rot(360*f); Tr=[];Co=[]
    for g,(q,c) in G.items(): Tr.append(M.pose(g,q.reshape(-1,3),t)[0].reshape(-1,3,3)); Co.append(c)
    Tr.append(U@R.T); Co.append(UC); Tr=np.concatenate(Tr); Co=np.concatenate(Co); _,e,d=M.pose('head',np.zeros((1,3)),t)
    need,edge=crop(float(e),float(d)); half=min(need+.3,edge)
    a,_=M.shot(Tr,Co,np.array([-44.,-52,40]),np.array([-5.5,0,9]),20.5,760,640,None); b,_=M.shot(Tr,Co,M.camera(math.degrees(e),d-.05),np.array([0,0,m.PZ]),half,500,482,None)
    im=Image.new('RGB',(1280,720),'white'); im.paste(a,(0,60)); im.paste(b,(770,120)); D=ImageDraw.Draw(im); F=ImageFont.load_default; D.rectangle([769,119,1270,602],outline='#444444',width=2)
    D.text((20,16),'The machine',font=F(28),fill='black'); D.text((770,76),'What its camera sees',font=F(28),fill='black'); D.text((770,614),f'camera at {math.degrees(e):.0f} degrees',font=F(22),fill='#555555'); im.save(p)
    if n%12==0: print('crop %.1f, models need %.1f, backstop ends %.1f;'%(half,need,edge),'frame',n,'%.1f s'%(time.time()-t0),len(Tr),'triangles',flush=True)
