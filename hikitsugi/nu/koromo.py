# 衣: 絵(正面・横・後ろ)の色分けを 1つの つながった形へ張る。前は正面の絵, 横は横の絵, 後ろは後ろの絵が 外がわになるように 少しずつ ずらす
ss_=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)); yy,xx=np.mgrid[0:1536,0:1024]
def grid_(f,sig=5):
    gx,gy=np.meshgrid(np.arange(0,1024,2.),np.arange(0,1536,2.)); return smp(cv2.GaussianBlur(f(gx,gy).astype(np.float32),(0,0),sig),.5)
_GS={}
def goldm(f,v,mn=40):
    """金の形。ぎざぎざを ならし, 左右が同じ絵(第1・第2)は 左右の平均で きれいにする"""
    if (f,v) not in _GS:
        g=(MK.kin(f,v) if f<3 else MK.kin(f,v,40,17,2)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),1.1)
        if f==2 and v in(0,2): g=(g+cv2.warpAffine(g,np.float32([[-1,0,1022],[0,1,0]]),(1024,1536)))/2
        _GS[f,v]=cv2.morphologyEx((g>.38).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    n,L,st,_=cv2.connectedComponentsWithStats(_GS[f,v]); return np.isin(L,[i for i in range(1,n) if st[i,4]>=mn])
class Koromo:
    def __init__(s,f,Af,Zc,Zf,Zb,C1,wt,cx=511,bx=1022,y0=480,y1=1480,dy1=0,arm=None,sg=1.7,kk=1.05,near=.22,cls=None,ks=.985,suso=None):
        P=lambda t:PC([a for a,_ in t],[b for _,b in t]); s.f,s.C1,s.wt,s.cx,s.bx,s.dy1,s.arm,s.sg,s.kk,s.near,s.ks,s.suso=f,C1,wt,cx,bx,dy1,arm,sg,kk,near,ks,suso; s.Af,s.Zc,s.Zf,s.Zb=P(Af),P(Zc),P(Zf),P(Zb); s.Y=lambda y:np.clip(y,y0,y1); s.C={}; s.rl=26; s.am=160; s.bs=.66; s.cl=cls or MK.cls; s.ex=0
        def hf(x,y):
            o=np.abs(x-cx); Y=s.Y(y); c=s.Zc(Y); z=c+(s.Zf(Y)-c)*np.sqrt(1-np.clip(o/(s.Af(Y)*1.03),0,1)**2.2)
            if arm: z=z-arm[2]*ss_((o-arm[0]+12)/62)*ss_((arm[1]+100-y)/110)
            return z
        def hb(x,y): o=np.abs(x-cx); Y=s.Y(y); c=s.Zc(Y); r=np.clip(o/(s.Af(Y)*1.03),0,1); return c+(s.Zb(Y)-c)*np.sqrt(1-r**2.4)*(1-.16*ss_((r-.74)/.12))
        s.Hf,s.Hb=grid_(hf),grid_(hb,4)
    def pos(s,v,sd=1,off=0):
        if v==0: return lambda x,y:np.stack([x+(512-s.cx),y,s.Hf(x,y)+off],-1)
        if v==2: return lambda x,y:np.stack([s.bx-x+(512-s.cx),y,s.Hb(s.bx-x,y)-off],-1)
        def f(x,y):
            yo=y+s.dy1; z=s.C1-x; Y=s.Y(yo); c,a,b=s.Zc(Y),s.Zf(Y),s.Zb(Y); df=np.clip((z-c)/(a-c),0,.985); db=np.clip((c-z)/(c-b),0,.985); r=np.where(z>c,(1-df**2)**(1/2.2)*(.965-s.near*ss_((z-c+10)/40)),(1-db**2)**(1/2.4)*(1.04-.16*ss_((db-.74)/.14)-.075*ss_((z-c+75)/40))); O=s.Af(Y)*s.ks*r
            if s.suso: O=O*(1-s.suso[1]*ss_((Y-s.suso[0])/190)*ss_((z+430)/150))
            if s.arm: O=np.minimum(O,s.arm[0]+260*ss_((s.arm[3]-z)/80)+300*ss_((yo-s.arm[1])/110))
            return np.stack([512+sd*(O+off),yo,z],-1)
        return f
    def out(s,v,sd=1): n=A_(*{0:(0,0,1.),2:(0,0,-1.),1:(sd,0,0.)}[v]); return lambda x,y:np.broadcast_to(n,(len(x),3))
    def cls(s,v):
        """色分け。金の下は まわりの布の色で うめる"""
        if v not in s.C:
            L=s.cl(s.f,v,3).copy(); g=goldm(s.f,v); K=np.stack([cv2.GaussianBlur(((L==k)&~g).astype(np.float32),(0,0),5) for k in (1,2,3,5)]); F_=np.array([1,2,3,5])[K.argmax(0)]; L=np.where(g|(L==4),F_,L); s.C[v]=cv2.medianBlur(L.astype(np.uint8),7)
        return s.C[v]
    def sil(s,v): a=MK.hsv(s.f,v); return MK.sil(s.f,v)
    def iro(s,v,R,fill,mats,sd=1,step=8,fold=5,base=None,bmi=None,cut=None):
        L=s.cls(v); R=R&s.sil(v); R=R&~cut if cut is not None else R; base=base or NV; bmi=bmi or ND; o=s.out(v,sd); g=suji(s.cx if v!=1 else s.C1,300,3+v)[1]; fo=lambda x,y:fold*g(x,y)*np.clip((y-640)/400,0,1)
        ak=lambda m,mt:akarusa(s.f,v,m,mt,base=s.bs if mt==NV else .66,k=s.kk,sig=s.sg,lo=0.,rad=(s.cx if v!=1 else s.C1+20,330,s.rl)); kiri(B,R|fill,s.pos(v,sd),base,bmi,s.wt,o,ak(R&(L==(2 if base==NK else 1)),base),step=step,fold=fo)
        for i,(k,(mo,mi)) in enumerate(mats.items()):
            m=MK.clean(R&(L==k),1,2,s.am); m=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0; m&=R
            if m.any(): kiri(B,m,s.pos(v,sd,2.6+2.2*i),mo,mi,s.wt,o,ak(R&(L==k),mo),step=step,fold=fo,th=1.2,o=0,c=1)
    def kin(s,v,m,sd=1,mat=None,top=13,step=4.5,off=9,sl=.95,wt=None): g=m&goldm(s.f,v); kinzoku(B,g,s.pos(v,sd,off),s.out(v,sd),wt or s.wt,mat or GD,top,sl,step,akarusa(s.f,v,g,mat or GD,sig=1.8,k=.55))
def karada_kin(f,m,wt,x0,x1,y0,y1,off=7,top=14,sl=1.05,sig=3,v=0,mat=None,flr=-30,step=4.5):
    """体の表面へ 正面の絵の 金の飾りを 立体にのせる (on = 体の表面の高さ)"""
    Z=np.full((768,512),np.nan)
    for iy in range(y0//2,y1//2,2):
        for ix in range(x0//2,x1//2,2):
            r=BT.ray_cast(V((ix*2.+2,iy*2.+2,700)),V((0,0,-1))); Z[iy:iy+2,ix:ix+2]=r[0].z if r[0] is not None else np.nan
    M=(~np.isnan(Z)).astype(np.float32); A=np.nan_to_num(Z).astype(np.float32); num=cv2.GaussianBlur(A,(0,0),sig)+1e-3*cv2.GaussianBlur(A,(0,0),14); den=cv2.GaussianBlur(M,(0,0),sig)+1e-3*cv2.GaussianBlur(M,(0,0),14); H=smp(np.where(den>1e-7,num/np.maximum(den,1e-7),flr),.5); g=m&goldm(f,v,40)
    kinzoku(B,g,lambda x,y:np.stack([x+(512-511.),y,H(x+1.,y)+off],-1),lambda x,y:np.broadcast_to(A_(0,0,1.),(len(x),3)),wt,mat or GD,top,sl,step,akarusa(f,v,g,mat or GD,sig=1.8,k=.55),amin=40)
class Hada:
    """今までに作った形の いちばん手前の面。その上へ 絵の飾りをのせる。動きの重みは 下の形から うつす"""
    def __init__(s,f,v,sd=1,C1=400,cx=511,bx=1022,skip=(),st=2,sig=1.2):
        s.f,s.v,s.sd,s.C1,s.cx,s.bx=f,v,sd,C1,cx,bx; P=[];F=[];W=[];n=0
        for i,q in enumerate(B.P):
            if q[1] in skip or q[1]=='glow' or len(q[2])==0: continue
            w=B.WT.get(i) if isinstance(B.WT,dict) else (B.WT[i] if i<len(B.WT) else None)
            if w is None: w=rigid(B,q[0],len(q[2]))
            P+=[tuple(p) for p in q[2]]; F+=[tuple(a+n for a in g) for g in q[3]]; W.append(np.asarray(w)); n=len(P)
        s.P=np.array(P,float); s.W=np.concatenate(W); s.T=cKDTree(s.P); bt=BVHTree.FromPolygons([V(p) for p in P],F); Z=np.full((1536//st//2,1024//st//2),np.nan); k=st*2
        for iy in range(Z.shape[0]):
            for ix in range(Z.shape[1]):
                x,y=ix*k+k/2,iy*k+k/2; o,d=s.ray(x,y); r=bt.ray_cast(V(o),V(d))
                if r[0] is not None: Z[iy,ix]=r[0].x if v in (1,3) else r[0].z
        s.k=k; M=~np.isnan(Z); s.Z0=Z; A=np.where(M,Z,0).astype(np.float32); m=M.astype(np.float32); G=lambda a,q:cv2.GaussianBlur(a,(0,0),q); num=G(A,sig)+1e-3*G(A,6); den=G(m,sig)+1e-3*G(m,6); s.Z=np.where(den>1e-6,num/np.maximum(den,1e-6),0); gy,gx=np.gradient(np.where(M,Z,np.nan)); g=np.hypot(gx,gy)/k; ok=(np.nan_to_num(g,nan=9)<3.2)&M; s.ok=cv2.resize(ok.astype(np.uint8),(1024,1536),interpolation=cv2.INTER_NEAREST)>0; s.S=smp(s.Z,1/k)
    def ray(s,x,y): return ((s.X(x),y,900),(0,0,-1)) if s.v==0 else ((s.X(x),y,-1200),(0,0,1)) if s.v==2 else ((512+s.sd*900,y,s.C1-x),(-s.sd,0,0))
    def X(s,x): return x+512-s.cx if s.v==0 else s.bx-x+512-s.cx
    def pos(s,off=0):
        h=lambda x,y:s.S(np.asarray(x)-s.k/2,np.asarray(y)-s.k/2)
        if s.v==0: return lambda x,y:np.stack([s.X(x),y*1.,h(x,y)+off],-1)
        if s.v==2: return lambda x,y:np.stack([s.X(x),y*1.,h(x,y)-off],-1)
        return lambda x,y:np.stack([h(x,y)+s.sd*off,y*1.,s.C1-x],-1)
    def out(s): n=A_(*{0:(0,0,1.),2:(0,0,-1.),1:(s.sd,0,0.)}[s.v]); return lambda x,y:np.broadcast_to(n,(len(x),3))
    def wt(s,P): Q=np.array([tuple(p) for p in P],float); d,i=s.T.query(Q,k=4); w=1/(d+1.)**2; w/=w.sum(1,keepdims=True); return (s.W[i]*w[...,None]).sum(1)
    def kin(s,m,g=None,mat=None,off=5,top=12,sl=1.,step=4.5,amin=50): g=(goldm(s.f,s.v,40) if g is None else g)&m&s.ok; kinzoku(B,g,s.pos(off),s.out(),s.wt,mat or GD,top,sl,step,akarusa(s.f,s.v,g,mat or GD,sig=1.8,k=.55),amin=amin)
    def nuri(s,m,mat,mi=None,off=3,sig=2.,k=.8,step=8,amin=200,o=1,c=1,itone=0): m=m&s.ok; kiri(B,m,s.pos(off),mat,mi or mat,s.wt,s.out(),akarusa(s.f,s.v,m,mat,sig=sig,k=k,lo=0.),itone=itone,step=step,th=1.,amin=amin,o=o,c=c)
