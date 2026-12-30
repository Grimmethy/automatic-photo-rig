"""Writes the CAD faces, colours and the movement of the bent-arm rig for Blender: blend_dump.py OUT.npz"""
import sys,math; import numpy as np; import machine_test as M; from machine_test import m,T
D={}
for g in m.PLAN:
    Ts=[];Cs=[]
    for k,q in M.load(g)[0].items():
        c=m.P[k][2]; big=c=='art'; q,cc=M.split(q,np.zeros((len(q),3)),.25 if big else 99.); mid=q.mean(1)
        col=np.where(mid[:,:1]>11.7,(150.,120,86),M.art(mid)) if big else np.tile([int(c[j:j+2],16) for j in(1,3,5)],(len(q),1)); Ts.append(q); Cs.append(col)
    D[g]=np.concatenate(Ts).astype('f4'); D[g+'_c']=(np.concatenate(Cs)/255).astype('f4')
K=T.kinds(); U=[];C=[];I=[]
for j,(k,o,R) in enumerate(T.setup('u20-two-rings-wide')): U.append((K[k]@R.T+o)/25.4+[0,0,m.TOP]); C.append(np.tile(M.PAL[j%7],(len(K[k]),1))); I.append(np.full(len(K[k]),j))
D['unit']=np.concatenate(U).astype('f4'); D['unit_c']=(np.concatenate(C)/255).astype('f4'); D['unit_i']=np.concatenate(I).astype('i4'); D['size']=np.array([m.PZ,m.S]); np.savez(sys.argv[1],**D); print({k:len(v) for k,v in D.items() if k[-2:] not in('_c','_i')})
