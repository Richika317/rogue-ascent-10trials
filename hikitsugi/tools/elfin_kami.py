# エルフィンの髪を横に広げ、帽子のつばを広げる(動画に合わせる): python3 elfin_kami.py 入力.glb 出力.glb [髪の倍率=1] [つばの倍率=1]
import sys,numpy as np; sys.path.insert(0,'/home/claude')
from glbedit import G
src,dst=sys.argv[1],sys.argv[2]; KH=float(sys.argv[3]) if len(sys.argv)>3 else 1; KB=float(sys.argv[4]) if len(sys.argv)>4 else 1
g=G(src); hat=[p for mn,mat,p in g.prims() if mn=='Hair_Back' and mat in('body','line','metal')]
A=np.concatenate([g.get(p)[0] for mn,mat,p in g.prims() if mn=='Hair_Back' and mat=='body']); cx,cz=float(np.median(A[A[:,1]>1.5,0])),float(np.median(A[A[:,1]>1.5,2])); print('帽子の軸',round(cx,3),round(cz,3))
for mn,mat,p in g.prims():
    if mn!='Hair_Back': continue
    P,J,W=g.get(p); x,y,z=[P[:,i].astype(float) for i in range(3)]
    if mat=='hairw':
        f=1+KH*(np.interp(y,[.55,.9,1.15,1.3],[1.45,1.40,1.10,1.0])-1); fz=1+KH*(np.interp(y,[.55,.9,1.2],[1.12,1.10,1.0])-1)
        back=np.clip((-z+.02)/.06,0,1)                       # 前にたれた束は 広げない
        P[:,0]=x*(1+(f-1)*back); P[:,2]=np.where(z<0,z*(1+(fz-1)*back),z)
    else:
        r=np.hypot(x-cx,z-cz); s=1+KB*.22*np.clip((r-.11)/.10,0,1)*np.clip((1.52-y)/.06,0,1)       # つば(軸から遠く、低い所)だけ 外へ
        P[:,0]=cx+(x-cx)*s; P[:,2]=cz+(z-cz)*s
    g.fix(p)
g.save(dst); print('保存',dst)
