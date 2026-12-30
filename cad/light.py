"""Light for the rig drawings: the ring as many small lights with real shadows, shine (GGX, the formula Blender uses), and a little even light. numpy only.
light.py DATA.npz OUTDIR LIGHTS NAME... (c25 = camera view at 25 degrees; DATA from blend_dump.py). Same scene, paint and light as blend_light.py."""
import sys,math,time; import numpy as np
LE=22*np.array([1,.97,.92]); SKY=.06*np.array([.9,.95,1]); RI,RO,UP=4.7,6.,2.5    # brightness of the ring face; even light; ring sizes and its centre above the lens, inches
def lin(c): return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def frame(eye,look):
    w=eye-look; w=w/np.linalg.norm(w); r=np.cross([0,0,1.],w); r/=np.linalg.norm(r); return w,r,np.cross(w,r)
def faces(T): N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); l=np.linalg.norm(N,axis=1); return N/(l[:,None]+1e-12),l>1e-9
def fill(T,N,good,eye,look,half,W,H,where=True):                                        # exact fill: nearest face at every pixel centre, its depth and (where) the place on it
    w,r,up=frame(eye,look); f=W/2/math.tan(math.radians(half)); ids=np.flatnonzero(good&(((eye-T[:,0])*N).sum(1)>0)); v=T[ids]-eye; d=-(v@w); ok=d.min(1)>.5; ids,v,d=ids[ok],v[ok],d[ok]; X=v@r/d*f+W/2-.5; Y=H/2-v@up/d*f-.5
    x0=np.maximum(np.ceil(X.min(1)),0).astype(int); x1=np.minimum(np.floor(X.max(1)),W-1).astype(int); y0=np.maximum(np.ceil(Y.min(1)),0).astype(int); y1=np.minimum(np.floor(Y.max(1)),H-1).astype(int); ok=(x1>=x0)&(y1>=y0); ids,X,Y,d,x0,x1,y0,y1=[q[ok] for q in(ids,X,Y,d,x0,x1,y0,y1)]
    wd=x1-x0+1; n=wd*(y1-y0+1); A=(X[:,1]-X[:,0])*(Y[:,2]-Y[:,0])-(X[:,2]-X[:,0])*(Y[:,1]-Y[:,0]); z=np.full(H*W,np.inf); F=np.full(H*W,-1); cs=np.cumsum(n); cut=np.unique(np.r_[0,np.searchsorted(cs,np.arange(2e6,cs[-1],2e6)),len(n)])
    for a,b in zip(cut[:-1],cut[1:]):
        i=np.repeat(np.arange(a,b),n[a:b]); k=np.arange(len(i))-np.repeat(cs[a:b]-n[a:b]-(cs[a]-n[a]),n[a:b]); x=x0[i]+k%wd[i]; y=y0[i]+k//wd[i]; s=np.where(np.abs(A[i])<1e-12,np.inf,A[i])
        b1=((x-X[i,0])*(Y[i,2]-Y[i,0])-(X[i,2]-X[i,0])*(y-Y[i,0]))/s; b2=((X[i,1]-X[i,0])*(y-Y[i,0])-(x-X[i,0])*(Y[i,1]-Y[i,0]))/s; g=(b1>=-1e-6)&(b2>=-1e-6)&(b1+b2<=1+1e-6)&np.isfinite(s); i,b1,b2=i[g],b1[g],b2[g]; k=(y*W+x)[g]; dd=1/((1-b1-b2)/d[i,0]+b1/d[i,1]+b2/d[i,2])
        g=dd<z[k]; k,dd,i=k[g],dd[g],i[g]; s=np.argsort(-dd); z[k[s]]=dd[s]; F[k[s]]=ids[i[s]]
    if not where: return z
    y,x=np.divmod(np.arange(H*W),W); zz=np.where(np.isinf(z),0,z)[:,None]; P=eye+zz*(((x+.5-W/2)/f)[:,None]*r+((H/2-y-.5)/f)[:,None]*up-w); return F.reshape(H,W),P.reshape(H,W,3)
def shade(T,col,gloss,eye,look,upv,half,W,H,n):
    N,good=faces(T); F,P=fill(T,N,good,eye,look,half,W,H); m=F>=0; p=P[m]; nn=N[F[m]]; alb=lin(col[F[m]]); g=gloss[F[m]]; aim=(look-eye)/np.linalg.norm(look-eye); side=np.cross(aim,upv); c=eye+UP*upv; dA=math.pi*(RO**2-RI**2)/n; E=np.zeros(len(p)); spec=np.zeros(len(p)); vw=eye-p; vw/=np.linalg.norm(vw,axis=1)[:,None]; cv=np.maximum((vw*nn).sum(1),1e-3); al=np.where(g,.22,.85)**2; f0=np.where(g,.04,.024); R=900; f=R/2/math.tan(math.radians(48))
    for k in range(n):
        a=2*math.pi*(k+.5)/n; rad=math.sqrt((RI**2+RO**2)/2); s=c+rad*(math.cos(a)*side+math.sin(a)*upv); w,r,up=frame(s,look)
        def spot(q): v=q-s; d=-(v@w); d1=np.where(d>.1,d,np.inf); return np.floor(v@r/d1*f+R/2).astype(int),np.floor(R/2-v@up/d1*f).astype(int),d
        Z=fill(T,N,good,s,look,48,R,R,False)        # what this light can see
        v=s-p; dist=np.linalg.norm(v,axis=1); v/=dist[:,None]; cs=np.maximum((v*nn).sum(1),0); cl=np.maximum(-(v@aim),0); x,y,d=spot(p+nn*.06); ok=(x>=0)&(x<R)&(y>=0)&(y<R)&(d>.1); lit=np.ones(len(p)); lit[ok]=d[ok]<Z[(y*R+x)[ok]]+.1+.1*(1-cs[ok]); e=lit*cs*cl/dist**2*dA; E+=e; h=v+vw; h/=np.linalg.norm(h,axis=1)[:,None]; nh=(nn*h).sum(1); D=al**2/(math.pi*(nh**2*(al**2-1)+1)**2); g1=lambda c:2*c/(c+np.sqrt(al**2+(1-al**2)*c*c)+1e-9); spec+=e*D*g1(cs)*g1(cv)*(f0+(1-f0)*(1-(vw*h).sum(1).clip(0,1))**5)/(4*np.maximum(cs*cv,1e-4))
    out=alb/math.pi*E[:,None]*LE+alb*SKY
    out+=spec[:,None]*LE; img=np.zeros((H,W,3)); img[:]=SKY; img[m]=out; return img
if __name__=='__main__':
    from PIL import Image
    data,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); D=np.load(data); PZ,S=map(float,D['size'])
    a=math.radians(20); Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); G=[k for k in('base','swing','unit')]; T=np.concatenate([D[k]@Rz.T if k=='unit' else D[k] for k in G]).astype(float); col=np.concatenate([D[k+'_c'] for k in G]); gl=np.concatenate([D['unit_i']%2==1 if k=='unit' else np.zeros(len(D[k]),bool) for k in G])
    for name in sys.argv[4:]:
        t0=time.time(); e=math.radians(int(name[1:])); aim=np.array([math.cos(e),0,-math.sin(e)]); look=np.array([0,0,PZ]); im=shade(T,col,gl,look-(S-.02)*aim,look,np.array([math.sin(e),0,math.cos(e)]),20.6,1000,964,n); np.save(f'{out}/{name}.npy',im.astype('f4')); Image.fromarray((srgb(im*1.4)*255).astype('u1')).save(f'{out}/{name}.png'); print(f'MINE {name} {time.time()-t0:.1f} s, {n} lights',flush=True)
