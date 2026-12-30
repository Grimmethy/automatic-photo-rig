"""The rig's ring light: its sizes and brightness for cadforge's ring_light, which does the drawing (https://github.com/Grimmethy/cadforge, docs/ring-light.md).
Needs a copy of cadforge beside this repo, or its folder in CADFORGE. light.py DATA.npz OUTDIR LIGHTS NAME... (c25 = camera view at 25 degrees; DATA from blend_dump.py). Same scene, paint and light as blend_light.py."""
import os,sys,math,time; from pathlib import Path; import numpy as np
sys.path.insert(0,os.environ.get('CADFORGE') or str(Path(__file__).resolve().parents[2]/'cadforge'))
try: from cadforge.ring_light import Ring,faces,lamps,shade,paint,srgb
except ImportError as e: sys.exit(f'cadforge not found ({e}): git clone https://github.com/Grimmethy/cadforge beside this repo, or set CADFORGE to its folder')
RING=Ring(inner=4.7,outer=6.,up=2.5,glow=tuple(22*np.array([1,.97,.92])),room=tuple(.06*np.array([.9,.95,1])))    # 12 in ring, lens 2.5 in below its middle; brightness is a guess
if __name__=='__main__':
    from PIL import Image
    data,out,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); D=np.load(data); PZ,S=map(float,D['size'])
    a=math.radians(20); Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); G=[k for k in('base','swing','unit')]; T=np.concatenate([D[k]@Rz.T if k=='unit' else D[k] for k in G]).astype(float); col=np.concatenate([D[k+'_c'] for k in G]); gl=np.concatenate([D['unit_i']%2==1 if k=='unit' else np.zeros(len(D[k]),bool) for k in G])
    for name in sys.argv[4:]:
        t0=time.time(); e=math.radians(int(name[1:])); aim=np.array([math.cos(e),0,-math.sin(e)]); look=np.array([0,0,PZ]); lens=look-(S-.02)*aim; N,good=faces(T); im=shade(T,col,paint(gl),N,good,lamps(T,N,good,lens,look,np.array([math.sin(e),0,math.cos(e)]),RING._replace(count=n)),lens,look,20.6,1000,964); np.save(f'{out}/{name}.npy',im.astype('f4')); Image.fromarray((srgb(im*1.4)*255).astype('u1')).save(f'{out}/{name}.png'); print(f'MINE {name} {time.time()-t0:.1f} s, {n} lights',flush=True)
