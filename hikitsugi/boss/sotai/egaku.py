import numpy as np, ctypes, cv2
_l=ctypes.CDLL('/home/claude/sotai/ras.so')
def tri(F): F=np.asarray(F); return F if F.shape[1]==3 else np.r_[F[:,[0,1,2]],F[:,[0,2,3]]]
def nor(V,T):
    n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); N=np.zeros_like(V)
    for k in range(3): np.add.at(N,T[:,k],n)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
def render(parts,w,h,pf,vd,up,bg=57,ss=2,flat=False):
    """parts=[(V,F,色(0-1) または 頂点色, 光る?)]  pf(V)->(画素xy,奥行き)  vd=見る向き"""
    W,H=w*ss,h*ss; Z=np.full(W*H,1e9,np.float32); O=np.full((W*H,3),bg/255.,np.float32); vd=np.array(vd,float); rt=np.cross(vd,up)
    for p in parts:
        V=np.asarray(p[0],float); T=tri(p[1]); N=nor(V,T); xy,d=pf(V); P=np.c_[xy*ss,d].astype(np.float32); c=np.asarray(p[2],float)
        f=np.abs(N@-vd)*np.sign((N@-vd)+1e-9); fr=np.clip(N@-vd,-1,1); fr=np.abs(fr) if len(p)>4 else np.maximum(fr,0)
        s=(.30+.50*fr**.8+.12*np.clip(N@up,-1,1)-.10*(N@rt)); s=np.ones_like(s) if len(p)>3 and p[3] else np.clip(s,.05,1)
        C=(np.broadcast_to(c,(len(V),3))*s[:,None]).astype(np.float32).copy(); T=T.astype(np.int32).copy()
        q=lambda a:a.ctypes.data_as(ctypes.c_void_p); _l.ras(len(T),q(T),q(P),q(C),W,H,q(Z),q(O))
    im=(np.clip(O.reshape(H,W,3)[...,::-1],0,1)*255).astype(np.uint8); return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA),cv2.resize(((Z.reshape(H,W)<1e8)*255).astype(np.uint8),(w,h),interpolation=cv2.INTER_AREA)
def ortho(yaw,sc,cx,cy,x0=0.):
    """体の座標(x右,y下,z前) を yaw 度まわした所から見る。0=正面 90=体の左がわ"""
    a=np.radians(yaw); vd=np.array([-np.sin(a),0,-np.cos(a)]); rt=np.array([np.cos(a),0,-np.sin(a)])
    return (lambda V:(np.c_[(V@rt)*sc+cx,V[:,1]*sc+cy],V@vd)),vd,np.array([0,-1.,0])
