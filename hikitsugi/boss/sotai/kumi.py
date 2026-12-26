# 頭+首+体 を合わせ, 資料と同じ向きで描いてくらべる
import numpy as np, cv2, json
import kao3d as K
from egaku import *
r=np.load('r.npy'); X,F=K.mesh(r); n=len(X); HX=np.r_[X,X*[-1,1,1]]; HF=np.r_[F[:,::-1],F+n]
top=HX[:,1].max(); chin=np.array(json.load(open('ten3d.json'))['chin']); s=(75.0-15.9)/(top-chin[1]); zf,zb=HX[:,2].max(),HX[:,2].min()
def toB(P): P=np.asarray(P,float); return np.c_[P[:,0]*s,15.9+(top-P[:,1])*s,(P[:,2]-HZ)*s]
HZ=(HX[abs(HX[:,1]-10)<30][:,2].max()+HX[:,2].min())/2 - (0.)/s
if __name__=='__main__':
    import karada3d as D
    print('大きさ',round(s,3),'頭の幅',round(np.ptp(HX[:,0])*s,1),'(資料43) 奥行き',round((zf-zb)*s,1),'(資料48)')
    Z0=None
    m=D.M; sy=[ (a/4,b/4) for a,b in [ (np.where(m[int(45*4),455*4:558*4])[0].min()+455*4,np.where(m[int(45*4),455*4:558*4])[0].max()+455*4)]][0]; print('資料の頭の前後', D.ZC-sy[0], D.ZC-sy[1])
    B=np.load('karada.npz'); V=B['V']; T=B['F']; V=np.r_[V,V*[-1,1,1]]; T=np.r_[T,T[:,::-1]+len(B['V'])]
    HV=toB(HX); HV[:,2]+=(D.ZC-sy[0]+D.ZC-sy[1])/2-(HV[:,2].max()+HV[:,2].min())/2+1.; np.savez('atama_b.npz',V=HV,F=HF)
    P=[(V,T,(.88,.88,.88)),(HV,HF,(.88,.88,.88))]; k=2; a=cv2.resize(cv2.imread('/mnt/user-data/uploads/2689bc9b-image.png')[:472],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); a=np.clip((a.astype(float)-60)*1.7,0,255).astype(np.uint8)
    o=np.full_like(a,57)
    for yaw,x0,x1,cx in ((0,0,455,235.55),(90,455,560,512.),(180,560,1024,774.)):
        pf,vd,up=ortho(yaw,k,(cx-x0)*k,0); im,ms=render(P,(x1-x0)*k,472*k,pf,vd,up); o[:,x0*k:x1*k]=im
    mix=cv2.addWeighted(a,.5,o,.5,0); e=cv2.resize(D.M.astype(np.uint8),(a.shape[1],a.shape[0])); c,_=cv2.findContours(e,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); o2=o.copy(); cv2.drawContours(o2,c,-1,(0,220,0),1)
    cv2.imwrite('/tmp/b1.png',cv2.vconcat([a,o2])); w=[]
    for y in range(0,360,45): pf,vd,up=ortho(y,2.2,240,0); w.append(render(P,480,1040,pf,vd,up)[0])
    cv2.imwrite('/tmp/b2.png',cv2.hconcat(w)[:, :])
