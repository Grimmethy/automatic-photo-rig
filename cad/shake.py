"""Digital shake test of the gantry along its travel. The mast is a bending beam on a carriage; the belt and the carriage are springs. Needs numpy (and Pillow for the picture).
Known: sizes, aluminium, masses within reason. ESTIMATED: belt, wheels and joints, so each case is run soft, middle and stiff. Measure the real ones on the first build."""
import math,sys; import numpy as np
E,IN=69e9,.0254; H=22.4*IN; N=16; WEAK,STRONG=.0833*4.162e-7,.3078*4.162e-7      # 1 x 2 in profile; travel bends it the weak way
TIP=9.81*12.5/60                                                                # m/s2 that tips a thin model (25 mm base, weight 60 mm up)
CASES={'soft':(8e3,1500,.01),'middle':(19e3,4000,.02),'stiff':(4e4,2e4,.03)}      # belt N/m, carriage+joint Nm/rad, damping
SQUARE=.55*4.162e-7   # 2 x 2 in profile, about
def model(I=WEAK,belt=19e3,rot=4000,lift=.42,load=.9,arm=1.0,top=.35,rail=.35,base=1.3,ktop=0):
    n=N+1; L=H/N; K=np.zeros((2*n,2*n)); M=np.zeros_like(K); mu=(1.3*H+rail)/H   # kg/m, profile plus lift rail and screw
    k=E*I/L**3*np.array([[12,6*L,-12,6*L],[6*L,4*L*L,-6*L,2*L*L],[-12,-6*L,12,-6*L],[6*L,2*L*L,-6*L,4*L*L]])
    m=mu*L/420*np.array([[156,22*L,54,-13*L],[22*L,4*L*L,13*L,-3*L*L],[54,13*L,156,-22*L],[-13*L,-3*L*L,-22*L,4*L*L]])
    for i in range(N): s=slice(2*i,2*i+4); K[s,s]+=k; M[s,s]+=m
    j=2*round(lift/L); h=.06; M[j,j]+=load+arm; M[j,j+1]+=load*h; M[j+1,j]+=load*h; M[j+1,j+1]+=load*(h*h+.104**2)+arm*.06**2; M[-2,-2]+=top; M[0,0]+=base
    K[0,0]+=belt; K[1,1]+=rot; K[-2,-2]+=ktop; return M,K,j,h
def modes(M,K):
    C=np.linalg.inv(np.linalg.cholesky(M)); w,v=np.linalg.eigh(C@K@C.T); return np.sqrt(np.maximum(w,0)),C.T@v
def push(kind,a=.5,v=.2,d=.6,dt=2e-4,after=2.0):                                 # motor acceleration over time for one move
    T=v/a; run=d/v-T; t=np.arange(0,2*T+run+after,dt); acc=np.where(t<T,a,0)-np.where((t>=T+run)&(t<2*T+run),a,0)
    if kind=='smooth': b=max(1,int(.12/dt)); acc=np.convolve(acc,np.ones(b)/b)[:len(t)]
    return t,acc,2*T+run+(.12 if kind=='smooth' else 0)
def run(case,kind='plain',a=.5,v=.2,lift=.42):
    b,r,z=CASES[case]; M,K,j,h=model(belt=b,rot=r,lift=lift); w,ph=modes(M,K); keep=slice(0,5); w,ph=w[keep],ph[:,keep]; x=np.zeros(len(M)); x[::2]=1
    t,acc,end=push(kind,a,v); dt=t[1]-t[0]; g=ph.T@M@x; q=np.zeros(5); p=np.zeros(5); out=np.zeros((len(t),2)); pt=ph[j]+h*ph[j+1]
    for i,A in enumerate(acc): p+=dt*(-g*A-2*z*w*p-w*w*q); q+=dt*p; out[i]=pt@q,A+pt@(-g*A-2*z*w*p-w*w*q)
    s=np.abs(out[:,0])*1000; late=np.where((t>end)&(s>.25))[0]; return dict(hz=w[0]/6.2832,sway=s.max(),felt=np.abs(out[:,1]).max(),settle=(t[late[-1]]-end) if len(late) else 0.,t=t,x=out[:,0]*1000,end=end)
def selftest():
    M,K,_,_=model(belt=1e12,rot=1e12,load=0,arm=0,top=0,base=0); f=modes(M,K)[0][0]/6.2832; mu=(1.3*H+.35)/H; ref=1.8751**2/6.2832*math.sqrt(E*WEAK/(mu*H**4)); assert abs(f/ref-1)<.01,(f,ref); return f,ref
if __name__=='__main__':
    print('check against the textbook beam: %.1f and %.1f Hz'%selftest()); print(f'a thin model tips at about {TIP:.1f} m/s2\ncase    start   natural  sway  settles  piece feels')
    for a in (.5,1.0):
        for c in CASES:
            for k in ('plain','smooth'): r=run(c,k,a); print(f"{c:7} {a} {k:6} {r['hz']:5.1f} Hz {r['sway']:5.2f} mm {r['settle']:5.2f} s {r['felt']:5.2f} m/s2")
    for z in (.05,.23,.42): print(f'fork at {z*39.37:.0f} in up: {run("middle","plain",lift=z)["hz"]:.1f} Hz')
    for f,kw in(('belt twice as wide',dict(belt=38e3)),('mast 2 in wide along the travel',dict(I=STRONG)),('carriage four times stiffer',dict(rot=16000))): M,K,_,_=model(**kw); print(f'{f}: {modes(M,K)[0][0]/6.2832:.1f} Hz')
    if len(sys.argv)>1:
        from PIL import Image,ImageDraw,ImageFont
        W,Hh=1300,1000; im=Image.new('RGB',(W,Hh),'white'); D=ImageDraw.Draw(im); F=ImageFont.load_default; D.text((40,24),'Shake test: how far the piece sways during one move',font=F(32),fill='black')
        rs=[(c,k,run(c,k)) for c in('soft','middle') for k in('plain','smooth')]; top=max(r['sway'] for *_,r in rs)*1.1
        for i,(c,k,r) in enumerate(rs):
            y=190+i*210; s=90/top; X=lambda t: 330+t*930/r['t'][-1]; D.text((40,y-40),{'soft':'Loose build','middle':'Normal build'}[c],font=F(24),fill='black'); D.text((40,y-6),{'plain':'plain start and stop','smooth':'eased start and stop'}[k],font=F(20),fill='#555555'); D.text((40,y+22),f"up to {r['sway']:.2f} mm",font=F(20),fill='#b00020')
            D.line([330,y,1260,y],fill='#bbbbbb'); D.line([X(r['end']),y-90,X(r['end']),y+90],fill='#2f7d32',width=2); D.line([(X(t),y-v*s) for t,v in zip(r['t'][::25],r['x'][::25])],fill='#1f5fa8',width=2)
        D.text((330,960),'green line: the machine has arrived. Every row has the same scale.',font=F(20),fill='#2f7d32'); im.save(sys.argv[1])
    print('design load 2.7 kg, 0.5 m/s2, plain start:'); 
    for n,kw in (('first frame',dict()),('strong frame: 2x2 mast, two rails, wide belt',dict(I=SQUARE,belt=38e3,rot=12000,base=2.0,rail=.9))):
        for ld in (.9,2.7,5.0): M,K,_,_=model(load=ld,arm=1.2,**kw); f=modes(M,K)[0][0]; print(f'  {n}, {ld} kg: {f/6.2832:.1f} Hz, sway about {2*500/f**2:.2f} mm')
