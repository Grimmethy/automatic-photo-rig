"""Checks and pictures of the photo turntable from its CAD exports. machine_test.py check | pic OUT | eye OUT ELEV  (inches)"""
import sys,math,json; from pathlib import Path; import numpy as np; import formation_test as T
sys.path.insert(0,str(Path(__file__).parent/'machine')); import turntable as m
PAL=np.array([(214,96,77),(67,117,180),(90,165,90),(230,170,50),(140,100,170),(70,170,170),(200,120,160)],float)
def bbox(p):
    k,a=p[3],p[4:]
    if k=='cyl': return np.array([a[0]-a[3],a[1]-a[3],a[2],a[0]+a[3],a[1]+a[3],a[2]+a[4]])
    if k=='cylY': return np.array([a[0]-a[3],a[2],a[1]-a[3],a[0]+a[3],a[2]+a[4],a[1]+a[3]])
    if k=='ringX': return np.array([a[0],a[1]-a[4],a[2]-a[4],a[0]+a[3],a[1]+a[4],a[2]+a[4]])
    if k=='box45': o,s=(a[4]/2+a[6]-.15,1.7) if a[6] else (0,0); q=math.sqrt(.5); h=(a[4]+a[5])/2*q; y,z=a[1]+(o+s)*q,a[2]+(s-o)*q; return np.array([a[0],y-h,z-h,a[0]+a[3],y+h,z+h])
    if k in('lean','stay'):
        t=math.radians(m.LEAN) if k=='lean' else math.atan2(a[1]-a[3],a[0]-a[2]); cx,cz,L,h,y,d=a if k=='lean' else ((a[0]+a[2])/2,(a[1]+a[3])/2,math.hypot(a[0]-a[2],a[1]-a[3]),a[4],a[5],a[6]); X,Z=(L*abs(math.cos(t))+h*abs(math.sin(t)))/2,(L*abs(math.sin(t))+h*abs(math.cos(t)))/2; return np.array([cx-X,y,cz-Z,cx+X,y+d,cz+Z])
    x,y,z,w,d,h=a[:6]; return np.array([x,y,z,x+w,y+d,z+h])
def load(g):                                   # CAD faces of a group, each given to the smallest part that holds it
    old=T.HERE; T.HERE=Path(__file__).parent/'machine'; f=[t/25.4 for t in T.tris(g)]; T.HERE=old; B=[(n,bbox(p)) for n,p in enumerate(m.P) if p[0]==g]; out={}; stray=0
    for t in f:
        lo,hi=t.min((0,1)),t.max((0,1)); c=[(np.prod(b[3:]-b[:3]),n) for n,b in B if (lo>=b[:3]-.02).all() and (hi<=b[3:]+.02).all()]
        if c: out.setdefault(min(c)[1],[]).append(t)
        else: stray+=1
    bad=[m.P[n][1] for n,b in B if n not in out or not(np.allclose(np.concatenate(out[n]).min((0,1)),b[:3],atol=.03) and np.allclose(np.concatenate(out[n]).max((0,1)),b[3:],atol=.03))]
    return {n:np.concatenate(v) for n,v in out.items()},stray,bad
def lift(q,e,s): q=q.copy(); c,n=math.cos(e),math.sin(e); x,z=q[:,0],q[:,2]-m.PZ; return np.c_[x*c+z*n,q[:,1],-x*n+z*c+m.PZ]
def pose(g,q,t,dx=0):                          # t 0 low to 1 high; dx: foot pushed towards the table
    if m.PLAN==m.PLANS['bend']: e=math.radians(5+t*40); return (lift(q+[dx if g=='reach' else 0,0,0],e,m.S) if g in('bend','reach') else q),e,m.S-dx      # t 2.125 is straight up
    x,z=m.T0[0]+dx+t*m.TRAVEL*m.UX,m.T0[1]+t*m.TRAVEL*m.UZ; e=math.atan2(z-m.PZ,-x); d=math.hypot(x,z-m.PZ)-m.BACK
    if g=='head': q=lift(q+[m.S-d,0,0],e,d)
    if g=='car': q=q+[t*m.TRAVEL*m.UX+dx,0,t*m.TRAVEL*m.UZ]
    if g=='rail': q=q+[dx,0,0]
    return q,e,d
def dirn(q,e): c,n=math.cos(e),math.sin(e); return np.c_[q[:,0]*c+q[:,2]*n,q[:,1],-q[:,0]*n+q[:,2]*c]
def art(p):                                    # placeholder picture for the backstop: dusk, moon, spires
    y,z=p[:,1],p[:,2]; t=np.clip((z-2.75)/21,0,1)[:,None]; c=np.array([226,140,92])*(1-t)**1.5+np.array([44,52,96])*(1-(1-t)**1.5); c[np.hypot(y-4.5,z-19)<1.7]=(244,236,208)
    for x0,w,h in((-9.5,2.6,10),(-6.4,1.6,15),(-3.6,2.6,11.5),(-.8,1.4,18),(2.2,2.8,12),(5.6,1.8,16.5),(8.8,2.6,11)): c[(np.abs(y-x0)<w/2*np.clip((h+2.75-z)/3.2,0,1))]=(58,50,78)
    return c
def split(t,c,L=1.5):                          # cut big triangles, so each piece has one size on the picture
    done=[];dc=[]
    while len(t):
        e=np.linalg.norm(t-np.roll(t,-1,1),axis=2); k=e.argmax(1); big=e.max(1)>L; done.append(t[~big]); dc.append(c[~big]); t,k,c=t[big],k[big],c[big]; r=np.arange(len(t)); A,B,C=t[r,k],t[r,(k+1)%3],t[r,(k+2)%3]; M=(A+B)/2; t=np.concatenate([np.stack([A,M,C],1),np.stack([M,B,C],1)]); c=np.concatenate([c,c])
    return np.concatenate(done),np.concatenate(dc)
def scene(t,unit='u20-two-rings-wide',turn=20,dx=0):
    Ts=[];Cs=[]
    for g in m.PLAN:
        for k,q in load(g)[0].items():
            c=m.P[k][2]; col=(-1,-1,-1) if c=='art' else [int(c[j:j+2],16) for j in(1,3,5)]; q,cc=split(q,np.tile(np.array(col,float),(len(q),1))); Ts.append(pose(g,q.reshape(-1,3),t,dx)[0].reshape(-1,3,3)); Cs.append(cc)
    if unit:
        K=T.kinds(); R0=T.rot(turn)
        for j,(k,o,R) in enumerate(T.setup(unit)): t=((K[k]@R.T+o)@R0.T)/25.4+[0,0,m.TOP]; Ts.append(t); Cs.append(np.tile(PAL[j%7],(len(t),1)))
    return np.concatenate(Ts),np.concatenate(Cs)
def shot(Tr,Co,eye,look,half,W,H,out):
    from PIL import Image
    rng=np.random.default_rng(2); w=eye-look; w=w/np.linalg.norm(w); r=np.cross([0,0,1.],w); r/=np.linalg.norm(r); up=np.cross(w,r); f=W/2/math.tan(math.radians(half))
    N=np.cross(Tr[:,1]-Tr[:,0],Tr[:,2]-Tr[:,0]); l=np.linalg.norm(N,axis=1); ok=l>1e-9; Tr,Co,N=Tr[ok],Co[ok],N[ok]/l[ok,None]; ok=((eye-Tr[:,0])*N).sum(1)>0; Tr,Co,N=Tr[ok],Co[ok],N[ok]
    d=-((Tr-eye)@w); ok=d.min(1)>1; Tr,Co,N,d=Tr[ok],Co[ok],N[ok],d[ok]; X=(Tr-eye)@r/d*f+W/2; Y=H/2-(Tr-eye)@up/d*f; ok=(X.max(1)>0)&(X.min(1)<W)&(Y.max(1)>0)&(Y.min(1)<H); Tr,Co,N,X,Y=Tr[ok],Co[ok],N[ok],X[ok],Y[ok]
    area=abs((X[:,1]-X[:,0])*(Y[:,2]-Y[:,0])-(X[:,2]-X[:,0])*(Y[:,1]-Y[:,0]))/2; n=np.ceil(area*4+1).astype(int); A=np.full((H*W,3),255.); z=np.full(H*W,np.inf)
    sh=.5+.5*np.clip(N@(w*.5+up*.6+r*.4),0,1)
    for part in np.array_split(np.arange(len(n)),max(1,int(n.sum()/2e6))):
        i=np.repeat(part,n[part]); u=rng.random((len(i),2)); o=u.sum(1)>1; u[o]=1-u[o]; q=Tr[i,0]+u[:,:1]*(Tr[i,1]-Tr[i,0])+u[:,1:]*(Tr[i,2]-Tr[i,0]); c=q-eye; d=-c@w; x=np.floor(c@r/d*f+W/2).astype(int); y=np.floor(H/2-c@up/d*f).astype(int); g=(x>=0)&(x<W)&(y>=0)&(y<H); k=(y*W+x)[g]; q,d,i=q[g],d[g],i[g]; s=np.argsort(-d); s=s[d[s]<z[k[s]]]; col=Co[i[s]]; a=col[:,0]<0
        if a.any(): col[a]=art(q[s][a])
        A[k[s]]=col*np.where(a,1,sh[i[s]])[:,None]; z[k[s]]=d[s]
    A=A.reshape(H,W,3); z=z.reshape(H,W)
    for _ in range(2):
        zn=np.stack([np.roll(z,(a,b),(0,1)) for a in(-1,0,1) for b in(-1,0,1) if a or b]); An=np.stack([np.roll(A,(a,b),(0,1)) for a in(-1,0,1) for b in(-1,0,1) if a or b]); near=np.sort(zn,0)[4]; h=z>near+.6; k=np.abs(zn-near).argmin(0); A[h]=np.take_along_axis(An,k[None,...,None],0)[0][h]; z[h]=near[h]
    im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); im.save(out) if out else None; return im,np.isinf(z).mean()
def camera(el,s): e=math.radians(el); return np.array([-s*math.cos(e),0,m.PZ+s*math.sin(e)])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='bend':                              # bent arm: parts against CAD, then every 5 degrees from 5 to 90 against the still parts
        G={g:load(g) for g in m.PLAN}; rng=np.random.default_rng(1); vox=lambda q:np.unique((np.floor(q/.1).astype(np.int64)+2000)@np.array([16000000,4000,1]))   # one number per 0.1 in cell
        for g,(p,st,bad) in G.items(): print(g,len(p),'parts from CAD, stray faces',st,'wrong',bad)
        B=[(p[1],bbox(p)) for p in m.P if p[0] in('base','swing')]; print('overlapping boxes',[(x[0],y[0]) for i,x in enumerate(B) for y in B[:i] if (np.minimum(x[1][3:],y[1][3:])-np.maximum(x[1][:3],y[1][:3])>1e-3).all() and {x[0],y[0]}!={'deck front left','hub'}])
        still={m.P[k][1]:vox(T.cloud(t,40000,rng)[0]) for g in('base','swing') for k,t in G[g][0].items()}; K=T.kinds(); u=np.concatenate([((K[k]@R.T+o)/25.4+[0,0,m.TOP]).reshape(-1,3) for k,o,R in T.setup('u20-two-rings-wide')]); r=np.hypot(u[:,0],u[:,1]).max(); print('models reach %.1f in from the middle'%r)
        C={(g,m.P[k][1]):T.cloud(t,40000,rng)[0] for g in('bend','reach') for k,t in G[g][0].items()}; bad={}; s=float(sys.argv[2]) if len(sys.argv)>2 else m.S; print(f'camera at {s} in')
        for el in range(5,91,5):
            t=(el-5)/40; Q={n:pose(g,q,t,m.S-s)[0] for (g,n),q in C.items()}; A=np.concatenate(list(Q.values())); near=np.hypot(A[:,0],A[:,1])[A[:,2]<m.TOP+3.5]
            for n,q in Q.items():
                v=vox(q)
                for k,w in still.items():
                    if (n,k)!=('bent arm hub','arm gearbox') and np.isin(v,w,assume_unique=True).sum()>2: bad.setdefault((n,k),[]).append(el)
            print(f'{el} deg: from {A[:,2].min():.1f} to {A[:,2].max():.1f} in high, sticks out to x {A[:,0].min():.1f}, whole machine {13-0.45-min(-9,A[:,0].min()):.1f} in long, nearest low part {near.min() if len(near) else 99:.1f} in from the middle')
        print('touches',bad)
    if a=='check':
        G={g:load(g) for g in m.PLAN}; rng=np.random.default_rng(1); vox=lambda q:set(map(tuple,np.floor(q/.1).astype(int)))
        for g,(p,st,bad) in G.items(): print(g,len(p),'parts from CAD, stray faces',st,'wrong',bad)
        B=[(p[1],bbox(p)) for p in m.P if p[0]=='base']; print('overlapping boxes',[(x[0],y[0]) for i,x in enumerate(B) for y in B[:i] if (np.minimum(x[1][3:],y[1][3:])-np.maximum(x[1][:3],y[1][:3])>1e-3).all() and {x[0],y[0]}!={'deck front left','hub'}])
        C={g:{m.P[k][1]:T.cloud(t,40000,rng)[0] for k,t in p.items()} for g,(p,_,_) in G.items()}; base={n:vox(q) for g in('base','tracks') for n,q in C[g].items()}; meant={('carriage','lift rail'),('tilt arm','tilt motor'),('rail foot','track a'),('rail foot','track b')}; bad={}
        for dx in([float(v) for v in sys.argv[2:]] or (0,3,6)):
            for t in np.linspace(0,1,9):
                V={g:{n:vox(pose(g,q,t,dx)[0]) for n,q in C[g].items()} for g in('rail','car','head')}; q,e,d=pose('head',np.concatenate(list(C['head'].values())),t,dx)
                if e>math.radians(46): continue               # the program stops the camera at 45
                if t in(0,.5,1) or e>math.radians(41): print(f'foot {dx} in closer, rail at {t:.1f}: camera {math.degrees(e):.0f} deg, {d:.1f} in away, head from {q[:,2].min():.1f} to {q[:,2].max():.1f} in high')
                for g,h in(('head','base'),('head','rail'),('head','car'),('car','rail'),('car','base'),('rail','base')):
                    for n,u in V[g].items():
                        for k,w in(base if h=='base' else V[h]).items():
                            if (n,k) not in meant and len(u&w)>2: bad.setdefault((n,k),[]).append((dx,round(float(t),2)))
        print('touches',bad); print('length %.1f in, still parts up to %.1f in high'%(max(bbox(p)[3] for p in m.P if p[0]=='base')-m.FX,max(bbox(p)[5] for p in m.P if p[0] in('base','rail'))))
    if a=='eye': t=float(sys.argv[3]); _,e,d=pose('head',np.zeros((1,3)),t); im,h=shot(*scene(t),camera(math.degrees(e),d-.05),np.array([0,0,m.PZ]),20.6,960,926,sys.argv[2]); print('%.0f deg, empty picture %.1f%%'%(math.degrees(e),100*h))
    if a=='pic': shot(*scene(.6),np.array([-44.,-52,40]),np.array([-4.5,0,9.5]),21,1300,1000,sys.argv[2])
    if a=='view': shot(*scene(float(sys.argv[3]),*([sys.argv[7],20,m.S-float(sys.argv[6])] if len(sys.argv)>6 else [])),np.array([-44.,-52,40]),np.array([-3.5,0,9.5]),20,int(sys.argv[4]),int(sys.argv[5]),sys.argv[2])
