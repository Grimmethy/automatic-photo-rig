"""Stand-in figurine on a 32 mm base, own simple design. v: 0 rifle, 1 sword and shield, 2 heavy gun, 3 banner. Millimetres, faces +Y."""
from build123d import *
v = 0.0
k = int(round(v))
def at(x, y, z, s, rx=0, ry=0, rz=0): return Pos(x, y, z) * Rot(rx, ry, rz) * s
P = [at(0, 0, 1.75, Cylinder(16, 3.5)),
     at(-5.5, 1.5, 11, Box(6, 7, 16), rx=6), at(5.5, -1.5, 11, Box(6, 7, 16), rx=-6),
     at(0, 0, 20, Box(14, 9, 5)), at(0, 0, 27.5, Box(16, 11, 12)), at(0, 0.5, 37, Sphere(4.6)),
     at(0, -7.5, 28, Box(12, 5, 12)), at(-10.5, 0, 31, Sphere(5.2)), at(10.5, 0, 31, Sphere(5.2))]
if k == 0:
    P += [at(-10, 5, 25, Box(4.5, 13, 4.5), rx=-15), at(9, 5, 25, Box(4.5, 13, 4.5), rx=-15), at(0, 12, 24, Box(26, 3.5, 5), ry=-20)]
elif k == 1:
    P += [at(-11, 6, 25, Box(4.5, 13, 4.5)), at(-11, 13, 24, Box(14, 2, 20)), at(12, 2, 37, Box(4.5, 5, 13), rx=-10), at(13, 5, 53, Box(3.5, 1.5, 24), rx=-15)]
elif k == 2:
    P += [at(9, 4, 23, Box(4.5, 13, 4.5)), at(-9, 4, 23, Box(4.5, 13, 4.5)), at(7, 12, 21, Box(8, 32, 8)), at(-3, 8, 21, Box(14, 6, 5))]
else:
    P += [at(-12, 3, 24, Box(4.5, 8, 14)), at(12, 3, 34, Box(4.5, 6, 12)), at(13, 5, 39, Cylinder(1.2, 70)), at(3, 5, 62, Box(20, 1.2, 22))]
result = P[0]
for q in P[1:]: result = result + q
show_object(result) if 'show_object' in globals() else None
