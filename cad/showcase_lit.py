"""The showcase (showcase.py) lit by the rig's own ring light: showcase_lit.py DATA.npz OUTDIR PART PARTS [FRAMES] [LIGHTS]. DATA from blend_dump.py. Finished frames are skipped."""
import sys,math,time; import numpy as np, light as L; from PIL import Image,ImageDraw,ImageFont
data,out,part,parts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); N_=int(sys.argv[5]) if len(sys.argv)>5 else 150; n=int(sys.argv[6]) if len(sys.argv)>6 else 16
D=np.load(data); PZ,S=map(float,D['size']); G=('base','swing','bend','reach','unit'); col=np.concatenate([D[g+'_c'] for g in G]); size=[len(D[g]) for g in G]; gl=np.concatenate([D['unit_i']%2==1 if g=='unit' else np.zeros(k,bool) for g,k in zip(G,size)])
q=D['reach']; nx=L.faces(q.astype(float))[0][:,0]; ring=(np.abs(D['reach_c']-np.array([255,246,208])/255).max(1)<.01)&(nx>.9); coat=L.paint(gl); shine=np.zeros(len(col),bool); a=sum(size[:3]); shine[a:a+size[3]]=ring; print('shining faces',ring.sum(),flush=True)
def rot(a,ax): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]] if ax=='y' else [[c,-s,0],[s,c,0],[0,0,1]])
def ok(p):
    try: Image.open(p).load(); return True
    except OSError: return False
def pic(im,expo,to): return Image.fromarray((L.srgb(im*expo)*255).astype('u1')).resize(to,Image.LANCZOS)
piv=np.array([0,0,PZ]); mid=np.array([-4.,0,8.5])
for i in range(part,N_,parts):
    name=f'{out}/c{i:03d}.png'
    if ok(name): continue
    t0=time.time(); f=i/(N_-1); t=.5-.5*math.cos(4*math.pi*f); a=math.radians(77+206*f); el=math.radians(24); e=math.radians(5+40*t); d=S-5*(.5-.5*math.cos(2*math.pi*f)); R=rot(e,'y'); Z=rot(math.radians(540*f),'z')
    T=np.concatenate([D['base'],D['swing'],np.matmul(D['bend']-piv,R.T)+piv,np.matmul(D['reach']+[S-d,0,0]-piv,R.T)+piv,np.matmul(D['unit'],Z.T)]).astype(float); N,good=L.faces(T)
    aim=np.array([math.cos(e),0,-math.sin(e)]); lens=piv-(d-.05)*aim; lights=L.lamps(T,N,good,lens,piv,np.array([math.sin(e),0,math.cos(e)]),L.RING._replace(count=n))
    eye=mid+75*np.array([math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)]); half=math.degrees(math.atan(math.tan(math.radians(27))*771/1280))      # same scale as showcase.py, which cuts 771 of 1280 dots
    rig=pic(L.shade(T,col,coat,N,good,lights,eye,mid,half,1542,1440,shine,.12),2.2,(771,720)); cam=pic(L.shade(T,col,coat,N,good,lights,lens,piv,20.6,1000,964,shine),1.6*(d/S)**2,(500,482))   # the camera sets its own exposure
    im=Image.new('RGB',(1280,720),rig.getpixel((3,3))); im.paste(rig,(0,0)); im.paste(cam,(776,120)); P=ImageDraw.Draw(im); F=ImageFont.load_default; P.rectangle([775,119,1276,602],outline='#999999',width=2); P.text((776,76),'What its camera sees',font=F(28),fill='white'); P.text((776,614),f'camera at {math.degrees(e):.0f} degrees, arm set to {d:.0f} in',font=F(22),fill='#cccccc'); im.save(name); print('frame',i,'%.1f s'%(time.time()-t0),flush=True)
