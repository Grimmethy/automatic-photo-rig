"""Checks and pictures of the photo turntable from its CAD exports. machine_test.py check | pic OUT | eye OUT ELEV  (inches)"""
import sys,math,json; from pathlib import Path; import numpy as np; import formation_test as T
sys.path.insert(0,str(Path(__file__).parent/'machine')); import turntable as m
PAL=np.array([(214,96,77),(67,117,180),(90,165,90),(230,170,50),(140,100,170),(70,170,170),(200,120,160)],float)
def bbox(p):
    k,a=p[3],p[4:]
    if k=='cyl': return np.array([a[0]-a[3],a[1]-a[3],a[2],a[0]+a[3],a[1]+a[3],a[2]+a[4]])
    if k=='cylY': return np.array([a[0]-a[3],a[2],a[1]-a[3],a[0]+a[3],a[2]+a[4],a[1]+a[3]])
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
def scene(el,s=m.S,unit='u20-two-rings-wide',turn=20):
    Ts=[];Cs=[]; e=math.radians(el)
    for g in('base','arm','slide'):
        for k,t in load(g)[0].items():
            c=m.P[k][2]; col=(-1,-1,-1) if c=='art' else [int(c[j:j+2],16) for j in(1,3,5)]; t,cc=split(t,np.tile(np.array(col,float),(len(t),1)))
            if g=='slide': t=t+[m.S-s,0,0]
            if g!='base': t=lift(t.reshape(-1,3),e,s).reshape(-1,3,3)
            Ts.append(t); Cs.append(cc)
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
    im=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); im.save(out); return im,np.isinf(z).mean()
def camera(el,s): e=math.radians(el); return np.array([-s*math.cos(e),0,m.PZ+s*math.sin(e)])
if __name__=='__main__':
    a=sys.argv[1]
    if a=='check':
        G={g:load(g) for g in('base','arm','slide')}
        for g,(p,st,bad) in G.items(): print(g,len(p),'parts from CAD, stray faces',st,'wrong',bad)
        B=[(p[1],bbox(p)) for p in m.P]; hit=[(x[0],y[0]) for i,x in enumerate(B) for y in B[:i] if (np.minimum(x[1][3:],y[1][3:])-np.maximum(x[1][:3],y[1][:3])>1e-3).all() and {x[0],y[0]}!={'deck front left','hub'}]; print('overlapping boxes',hit)
        rng=np.random.default_rng(1); vox=lambda q:set(map(tuple,np.floor(q/.12).astype(int)))
        st={m.P[k][1]:T.cloud(t,60000,rng)[0] for k,t in G['base'][0].items()}; mv=[(m.P[k][1],g,T.cloud(t,40000,rng)[0]) for g in('arm','slide') for k,t in G[g][0].items()]; V={n:vox(q) for n,q in st.items()}; bad=set(); top=0
        for el in range(0,46,5):
            for s in(12,19,m.S):
                for n,g,q in mv:
                    q=lift(q+([m.S-s,0,0] if g=='slide' else [0,0,0]),math.radians(el),s); top=max(top,q[:,2].max()); v=vox(q)
                    for k,u in V.items():
                        if (n,k)!=('arm hub','arm gearbox') and len(v&u)>2: bad.add((n,k,el,s))
        print('arm touches',sorted({(a,b) for a,b,_,_ in bad}),'(11 heights, 3 camera distances)'); print('highest point %.1f in'%max(top,max(b[5] for _,b in B)))
        load=.5*9.81*(m.S+1)*.0254+.29*9.81*.36+.3*9.81*m.S*.0254; print('arm motor %.1f Nm at the pivot, %.2f Nm at the motor with a 50 to 1 worm gear (40%% efficient)'%(load,load/50/.4))
    if a=='eye': el=float(sys.argv[3]); Q=scene(el); im,e=shot(*Q,camera(el,m.S),np.array([0,0,m.PZ]),16,960,866,sys.argv[2]); print(el,'deg, empty picture %.1f%%'%(100*e))
    if a=='pic': shot(*scene(35),np.array([-42.,-54,40]),np.array([-6.,0,11]),21,1300,1000,sys.argv[2])
