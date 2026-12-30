"""light.py against answers worked out by hand. python -m unittest light_test"""
import math,unittest; import numpy as np, light as L
def quad(a,b,c,d): return np.array([[a,b,c],[a,c,d]],float)
def floor(z,h): return quad((-h,-h,z),(h,-h,z),(h,h,z),(-h,h,z))
EYE,LOOK,UPV=np.array([0,0,19.]),np.array([0,0.001,0.]),np.array([0,1.,0])
def draw(T,n=24,gl=False,c=.8): N,g=L.faces(T); return L.shade(T,np.full((len(T),3),c),np.full(len(T),gl),N,g,L.lamps(T,N,g,EYE,LOOK,UPV,n),EYE,LOOK,20.,81,81)
class Light(unittest.TestCase):
    def test_brightness_on_a_flat_floor(self):
        got=(draw(floor(0,30))-draw(floor(0,30),c=.4))[40,40,0];      # the difference of two paints leaves out the sheen, which does not depend on the colour
        t=np.linspace(0,2*math.pi,721)[:-1]; E=0                # sum over the ring by hand, straight above the floor
        for r in np.linspace(L.RI,L.RO,101)[:-1]+(L.RO-L.RI)/200:
            d2=(r*np.cos(t))**2+(r*np.sin(t)+L.UP)**2+19**2; E+=(19**2/d2**2).mean()*2*math.pi*r*(L.RO-L.RI)/100
        al=L.lin(np.array(.8))-L.lin(np.array(.4)); want=al/math.pi*E*L.LE[0]+al*L.SKY[0]; self.assertAlmostEqual(got/want,1,delta=.01)
    def test_a_plate_throws_a_shadow_and_only_there(self):
        open_=draw(floor(0,30),8); im=draw(np.concatenate([floor(0,30),floor(3,1.5)]),8); d=im[...,0]/open_[...,0]; self.assertGreater(d[40,40],1.1); self.assertLess(d[53:60,33:48].min(),.9); self.assertGreater(d[5,5],.97)
    def test_every_pixel_is_filled(self):
        T=floor(0,30); N,g=L.faces(T); F,P=L.fill(T,N,g,EYE,LOOK,20.,81,81); self.assertTrue((F>=0).all()); self.assertLess(abs(P[...,2]).max(),1e-6)
    def test_only_glossy_paint_mirrors_the_ring(self):
        a,b=draw(floor(0,30),4),draw(floor(0,30),4,True); self.assertGreater((b-a).max(),.3); self.assertLess((b-a)[40,40].max(),.2)
if __name__=='__main__': unittest.main()
