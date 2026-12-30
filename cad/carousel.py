"""Vertical preview of a turning formation: carousel.py NAME OUTDIR PART PARTS. One full turn, camera rises and comes back so it loops."""
import sys,math; import numpy as np; from PIL import Image; from formation_test import *
name,out,part,parts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); W,H,N=540,960,120
rng=np.random.default_rng(1); K=kinds(); C={k:cloud(t,90000,rng) for k,t in K.items()}; S=setup(name)
PAL=np.array([(214,96,77),(67,117,180),(90,165,90),(230,170,50),(140,100,170),(70,170,170),(200,120,160)],float)
P=np.concatenate([C[k][0]@R.T+o for k,o,R in S]); M=np.concatenate([C[k][1]@R.T for k,o,R in S]); L=np.repeat(np.arange(len(S)),90000)
RAD=max(math.hypot(x,y) for _,x,y,_ in F[name])+22; u=rng.random((900000,2)); q=np.sqrt(u[:,0])*RAD; a=u[:,1]*2*math.pi   # tray
P=np.r_[P,np.c_[q*np.cos(a),q*np.sin(a),np.full(len(q),-.5)]]; M=np.r_[M,np.tile([0,0,1.],(len(q),1))]; col=np.r_[PAL[L%7],np.tile([92,96,104.],(len(q),1))]
half=math.radians(15); D=RAD/math.sin(half); f=(W/2)/math.tan(half)
def done(n):
    try: Image.open(f'{out}/f{n:03d}.png').load(); return True
    except OSError: return False
for n in range(part,N,parts):
    if done(n): continue
    t=n/N; e=math.radians(26-14*math.cos(2*math.pi*t)); b=2*math.pi*t; w=np.array([math.cos(e)*math.cos(b),math.cos(e)*math.sin(b),math.sin(e)]); r=np.array([-math.sin(b),math.cos(b),0]); up=np.cross(w,r)
    c=P-np.array([0,0,15.])-D*w; ok=((M*-c).sum(1)>0); c=c[ok]; d=-c@w; X=(c@r/d*f+W/2).astype(int); Y=(H/2-c@up/d*f).astype(int); g=(X>=0)&(X<W)&(Y>=0)&(Y<H)
    sh=.4+.6*np.clip(M[ok]@(w*.55+up*.6+r*.35),0,1); s=np.where(g)[0]; s=s[np.argsort(-d[s])]; A=np.full((H*W,3),236.); z=np.full(H*W,np.inf); k=Y[s]*W+X[s]; A[k]=(col[ok]*sh[:,None])[s]; z[k]=d[s]
    A=A.reshape(H,W,3); z=z.reshape(H,W)
    for ax,st in((0,1),(0,-1),(1,1),(1,-1)):                       # close pin holes with the nearer neighbour
        zn=np.roll(z,st,ax); h=np.isinf(z)&np.isfinite(zn)&np.isfinite(np.roll(z,-st,ax)); A[h]=np.roll(A,st,ax)[h]; z[h]=zn[h]
    Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(f'{out}/f{n:03d}.png')
