# 素体の仕上げ: 全身の組み立て・見比べの絵・ズレの数字
import numpy as np, cv2, json
import kumi as U, kao_b as H, kao3d as K, karada3d as D
from egaku import *
from cam import proj, rot
F_='/home/claude/film/'
B=np.load('karada.npz'); V=B['V']; T=B['F']; V=np.r_[V,V*[-1,1,1]]; T=np.r_[T,T[:,::-1]+len(B['V'])]
HV=U.toB(U.HX); dz=(31.-18.)/2-(HV[:,2].max()+HV[:,2].min())/2+1.; tb=lambda P:U.toB(P)+[0,0,dz]
G=(.88,.88,.90); P=[(V,T,G)]; 
def two(L,Vv,f,c,*a): L.append((Vv,f,c,*a)); L.append((Vv*[-1,1,1],np.asarray(f)[:,::-1],c,*a))
X,F=K.mesh(H.r); L=[]; two(L,X,F,G); E=H.ear(); two(L,*E,G,False,True)
for n,v,t,c in H.parts(): two(L,v,t,c,n in('lash','lash2','low','lowt','pupil','mouth'),True)
for p in L: P.append((tb(p[0]),np.asarray(p[1])[:,::-1],*p[2:]))
ph=L+[]; two(ph,*H.kubi(),G,False,True)
