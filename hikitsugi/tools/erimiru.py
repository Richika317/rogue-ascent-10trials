# えりの所を 髪・頭なしで 部品ごとに 色を変えて見る(かけら さがし): python3 erimiru.py 出力
import os,sys,json,struct,numpy as np,cv2
o=sys.argv[1];sys.argv=['x'];sys.path.insert(0,'/home/claude')
from ago import glb
P,F,M=glb('/home/claude/game/models/astral.glb',lambda m,n:n in('body','skin','metal'))
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components as cc
k=np.round(P*2e4).astype(int);_,iv=np.unique(k,axis=0,return_inverse=True);iv=iv.ravel();G=iv[F];n=iv.max()+1
L=cc(sp.coo_matrix((np.ones(len(G)*2),(np.r_[G[:,0],G[:,1]],np.r_[G[:,1],G[:,2]])),shape=(n,n)))[1][G[:,0]]
c=P[F].mean(1);bx=[float(v) for v in os.environ.get('BOX','-.06,1.235,-.01,.06,1.305,.3').split(',')];q=(c>bx[:3]).all(1)&(c<bx[3:]).all(1)
for l,m in sorted(((l,(L[q]==l).sum()) for l in np.unique(L[q])),key=lambda t:-t[1])[:40]:
    f=L==l;b=P[F[f]].reshape(-1,3);print(l,m,f.sum(),np.array(M)[f][0],b.min(0).round(3),b.max(0).round(3))
