# 頭ぜんぶの変形: 高さの直し(YM) → 向き×高さの表(atama_hyo.npz)の分だけ 外/内へ: python3 atama_henkei.py 入.glb 出.glb 表.npz
import sys,os,numpy as np;from glbedit import G;from scipy.ndimage import map_coordinates as mc
g=G(sys.argv[1]);F=np.load(sys.argv[3]) if os.path.exists(sys.argv[3]) else None;hb=g.names.index('head')
YM=np.array([(1.20,.010),(1.27,.011),(1.31,.0165),(1.40,.0165),(1.47,.012),(1.55,.006),(1.60,.002)])
for mn,mat,p in g.prims():
    P,J,W=g.get(p);w=(W*(J==hb)).sum(1)
    if w.max()<.05:continue
    X=P.astype(float);y=X[:,1];dy=np.interp(y,YM[:,0],YM[:,1])
    if mat in('skin','body','line','metal') and mn=='Arm_L':dy=np.where((np.hypot(X[:,0],X[:,2])<.062)&(y<1.33),np.interp(y,[1.25,1.32],[0,.0165]),dy)
    Y=X.copy();Y[:,1]+=dy
    if F is not None:
        r=np.hypot(X[:,0],X[:,2]);t=np.degrees(np.arctan2(X[:,0],X[:,2]))%360;ys=F['ys'];iy=np.clip((Y[:,1]-ys[0])/(ys[1]-ys[0]),0,len(ys)-1);D=np.r_[F['d'],F['d'][:1]];H=np.r_[F['hm'],F['hm'][:1]];d=mc(D,[t/5,iy],order=1);h=np.maximum(mc(H,[t/5,iy],order=1),.05);k=np.clip(r/h,0,1.15);q=(r+d*k**1.2)/np.maximum(r,1e-6);Y[:,0]*=q;Y[:,2]*=q
    P[:]=(X+(Y-X)*w[:,None]).astype('f4');g.fix(p)
g.save(sys.argv[2])
