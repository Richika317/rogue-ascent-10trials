# どの部品か さがす: python3 sagasu.py glb x y z 半径
import sys,numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
from nui import Nui
n=Nui(sys.argv[1]);p=np.array([float(v) for v in sys.argv[2:5]]);r=float(sys.argv[5])
for t in n.T:
    if t['mat'] in('hair','line','face'):continue
    P=t['a']['POSITION'];q=np.linalg.norm(P-p,axis=1)<r
    for c in np.unique(t['L'][q]):
        k=t['L']==c;C=t['a']['COLOR_0'][k&q][:,:3].mean(0).astype(int);print(t['mn'],t['mat'],c,'数',int(k.sum()),'近',int((k&q).sum()),'色',C,P[k].min(0).round(3),P[k].max(0).round(3))
