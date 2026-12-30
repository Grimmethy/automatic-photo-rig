"""Photographs CAD figurines with a virtual camera and counts how much of each one is hidden by the others. mm.
   formation_test.py run NAME...   |  check NAME   |  pic OUT.png"""
import json,math,struct,sys; from pathlib import Path; import numpy as np
HERE=Path(__file__).parent/'figures'; HALF=19.0; EL=(5,15,25,35,45,55); F=json.loads((HERE/'formations.json').read_text())   # HALF: half the lens angle, degrees
def ring(n,r): return [(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),360*i/n-90) for i in range(n)]
def put(n,pos): return [(F[f'u{n}-ring'][i][0],*p) for i,p in enumerate(pos)]
F.update({'u10-ring-small':put(10,ring(10,70)),'u20-ring-small':put(20,ring(20,120)),'u20-two-rings-wide':put(20,ring(7,75)+ring(13,155)),
          'u5-lines-wide':put(5,[(-25,18,0),(25,18,0),(-50,-18,0),(0,-18,0),(50,-18,0)])})
def tris(name):
    g=json.loads((HERE/f'{name}.json').read_text()); raw=(HERE/f'{name}.bin').read_bytes(); o=[]
    def rd(i,n,t):
        a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; s=np.dtype(t).itemsize*n; st=v.get('byteStride',s); b=v.get('byteOffset',0)+a.get('byteOffset',0)
        return np.stack([np.frombuffer(raw,t,n,b+k*st) for k in range(a['count'])]) if st!=s else np.frombuffer(raw,t,n*a['count'],b).reshape(-1,n)
    for m in g['meshes']:
        for p in m['primitives']:
            if p.get('mode',4)==4: o.append(rd(p['attributes']['POSITION'],3,'<f4')[rd(p['indices'],1,{5121:'u1',5123:'<u2',5125:'<u4'}[g['accessors'][p['indices']]['componentType']]).ravel()].reshape(-1,3,3)*1000)
    return o
def rot(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def kinds():
    out={}; base=F['u5-ring']
    for p in tris('u5-ring'):
        c=p.reshape(-1,3).mean(0); i=min(range(5),key=lambda i:abs((math.degrees(math.atan2(c[1],c[0]))-math.degrees(math.atan2(base[i][2],base[i][1]))+180)%360-180)); k,x,y,a=base[i]
        if out.setdefault(k,[i,[]])[0]==i: out[k][1].append((p-[x,y,0])@rot(a))
    return {k:np.concatenate(v[1]) for k,v in out.items()}
def cloud(t,n,rng):
    c=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); A=np.linalg.norm(c,axis=1); i=rng.choice(len(t),n,p=A/A.sum()); u=rng.random((n,2)); u=np.where(u.sum(1,keepdims=True)>1,1-u,u)
    return t[i,0]+u[:,:1]*(t[i,1]-t[i,0])+u[:,1:]*(t[i,2]-t[i,0]), c[i]/A[i,None]
def setup(name,own=0): return [(k,np.array([x,y,0.]),rot(a+own)) for k,x,y,a in F[name]]
def dist(name): return max(300.,(max(math.hypot(x,y) for _,x,y,_ in F[name])+18)/math.sin(math.radians(HALF)))
def shoot(name,C,el,turn,px=1.0,own=0):
    d=dist(name); e,a=math.radians(el),math.radians(turn); w=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); r=np.array([-math.sin(a),math.cos(a),0]); up=np.cross(w,r); eye=np.array([0,0,20.])+d*w
    N=int(2*d*math.tan(math.radians(HALF+6))/px); Z=[]; S=setup(name,own)
    for k,o,R in S:
        q=C[k][0]@R.T+o-eye; dep=-q@w; X=((q@r)/dep*d/px+N/2).astype(int); Y=((q@up)/dep*d/px+N/2).astype(int); ok=(X>=0)&(X<N)&(Y>=0)&(Y<N); z=np.full(N*N,np.inf); key=Y*N+X; s=np.argsort(-dep); s=s[ok[s]]; z[key[s]]=dep[s]
        b=ok&(C[k][0][:,2]>4); m=np.zeros(N*N,bool); m[key[b]]=True; Z.append((z,m,key,dep,ok))
    return Z,N,w,S
def seen(name,C,el,turn,own=0):
    Z=shoot(name,C,el,turn,own=own)[0]; near=np.min([z for z,*_ in Z],0); return np.array([(near[m]>=z[m]-1).mean() for z,m,*_ in Z])
def touch(name,C,own=0):
    V=[set(map(tuple,np.floor((C[k][0]@R.T+o)/1.5).astype(int))) for k,o,R in setup(name,own)]; return [(i+1,j+1) for i in range(len(V)) for j in range(i) if len(V[i]&V[j])>3]
if __name__=='__main__':
    K=kinds(); rng=np.random.default_rng(1); m=sys.argv[1]
    if m=='check':
        T=np.concatenate(tris(sys.argv[2])).reshape(-1,3); have=set(map(tuple,np.round(T/.2).astype(int))); miss=0; tot=0
        for k,o,R in setup(sys.argv[2]):
            v=np.unique(np.round(K[k].reshape(-1,3),3),axis=0)@R.T+o; q=np.round(v/.2).astype(int); tot+=len(v); miss+=sum(not any((a+i,b+j,c+l) in have for i in(-1,0,1) for j in(-1,0,1) for l in(-1,0,1)) for a,b,c in q[::7])
        print(sys.argv[2],'CAD file agrees with the test layout' if not miss else f'{miss} POINTS DIFFER','; points',len(T)); sys.exit(bool(miss))
    if m=='run':
        C={k:cloud(t,30000,rng) for k,t in K.items()}
        one=shoot('u5-ring',C,15,0)[0]; assert all(x[1].sum()>300 for x in one)
        for n in sys.argv[2:]:
            own=n.endswith('+own'); b=n.replace('+own',''); w=2*(max(math.hypot(x,y) for _,x,y,_ in F[b])+16)/25.4; r=[]
            for el in EL:
                s=np.array([seen(b,C,el,90,own=t) if own else seen(b,C,el,t) for t in np.arange(16)*22.5]); r.append(f'{el}:{np.median(s.min(1))*100:.0f}/{s.min()*100:.0f}/{s.mean()*100:.0f}')
            print(f'{n:20s} {w:4.1f} in, camera {dist(b)/25.4:4.1f} in, touching {touch(b,C) if not own else sorted({p for t in range(0,360,45) for p in touch(b,C,t)})} | '+'  '.join(r),flush=True)
    if m=='pic':
        from PIL import Image,ImageDraw,ImageFont
        C={k:cloud(t,260000,rng) for k,t in K.items()}; W=430; im=Image.new('RGB',(3*W+40,2*W+150),'white'); D=ImageDraw.Draw(im); f=ImageFont.load_default
        PAL=[(214,96,77),(67,117,180),(90,165,90),(230,170,50),(140,100,170),(70,170,170),(200,120,160)]
        D.text((20,12),'What the camera sees, seen from the same turn of the table',font=f(28),fill='black')
        for c,n in enumerate((5,10,20)):
            for r,(name,el,t) in enumerate(((f'u{n}-lines',5,60),(f'u{n}-ring',(35,45,45)[c],60))):
                px=2*dist(name)*math.tan(math.radians(HALF+6))/W; Z,N,w,S=shoot(name,C,el,t,px=px); A=np.full((N*N,3),236,np.uint8); best=np.full(N*N,np.inf)
                for i,((z,_,key,dep,ok),(k,o,R)) in enumerate(zip(Z,S)):
                    nn=C[k][1]@R.T; nn*=np.sign(nn@w)[:,None]; sh=.45+.55*np.clip(nn@(w*.6+np.array([0,0,.8])),0,1); s=np.where(ok)[0]; s=s[dep[s]<=z[key[s]]+.02]; s=s[dep[s]<best[key[s]]]; best[key[s]]=dep[s]; A[key[s]]=np.clip(np.array(PAL[i%7])*sh[s,None],0,255)
                P=Image.fromarray(A.reshape(N,N,3)[::-1]).resize((W-10,W-10)); y=60+r*(W+40); im.paste(P,(20+c*W,y+30)); D.text((20+c*W,y),f'{n} in '+('staggered lines, eye level' if r==0 else f'a ring, camera at {el} degrees'),font=f(20),fill='black')
        im.save(sys.argv[2])
