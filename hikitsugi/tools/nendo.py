# 髪なしの 灰色の顔 5方向: 上=CC0のお手本 中=公開版 下=今 → python3 nendo.py 出力
import numpy as np,cv2,sys
o=sys.argv[1];sys.argv=['x'];sys.path.insert(0,'/home/claude')
from ago import toru,glb,tehon
P,F,_=glb('/home/claude/game/models/astral.glb',lambda m,n:n=='face');P0,F0,_=glb('/home/claude/pub/models/astral.glb',lambda m,n:n=='face');Pt,Ft=tehon('/tmp/tehon_cc0/Sendagaya_Shino.vrm');R=[]
for (p,f,c) in((Pt,Ft,np.array((0,1.445,.045))),(P0,F0,np.array((0,1.355,.05))),(P,F,np.array((0,1.36,.05)))):R.append(np.concatenate([toru(p,f,c,a,0,S=.085,N=330)[0] for a in(0,30,45,60,90)],1))
cv2.imwrite(o,np.concatenate(R))
