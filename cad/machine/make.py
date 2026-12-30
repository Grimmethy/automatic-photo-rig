"""Writes partcad.yaml and the three groups (still, arm, camera slide) from turntable.py."""
import zlib; from pathlib import Path; from turntable import P
H=Path(__file__).parent; code=(H/'turntable.py').read_text().split('def build')[1]; A={g:'links:\n' for g in dict.fromkeys(p[0] for p in P)}
y='desc: "Photo turntable with camera arm and decorated backstop"\npartcad: ">=0.10.43"\nparts:\n  solid:\n    type: build123d\n    path: turntable.py\n    parameters:\n      i: {type: float, default: 0.0}\n      v: {type: float, default: 0.0}\n'
for k,p in enumerate(P):
    n=p[1].replace(' ','-'); y+=f'  {n}:\n    type: enrich\n    source: :solid\n    with: {{i: {k}.0, v: {zlib.crc32((repr(p)+code).encode())%100000}.0}}\n'; A[p[0]]+=f'  - part: :{n}\n    name: {n}\n    location: [[0, 0, 0], [0, 0, 1], 0]\n'
(H/'partcad.yaml').write_text(y+'assemblies:\n'+''.join(f'  {g}:\n    type: assy\n' for g in A)); [(H/f'{g}.assy').write_text(t) for g,t in A.items()]
