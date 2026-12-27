import cv2
from scipy.spatial import cKDTree
hexm=lambda a,b,t:'#%02x%02x%02x'%tuple(int(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (1,3,5))
# ==== 金の飾り: 絵の輪郭 → 中央に稜線の通った多面の板。奥行きは正面と横の絵の両方から決める ====
from mathutils.geometry import delaunay_2d_cdt
from skimage.morphology import skeletonize
from scipy.interpolate import RBFInterpolator
_AX={0:((1,0,0),(0,0,1),X),1:((0,0,-1),(1,0,0),{1:475,2:500,3:470}[AN]),2:((-1,0,0),(0,0,-1),512),3:((0,0,1),(-1,0,0),{1:555,2:535,3:560}[AN])}
def P3(i,u,y,d): U,D,c=_AX[i]; q=u-c; return V((X+q*U[0]+d*D[0],y,q*U[2]+d*D[2]))
_G={}
def comp(i,x,y,near=60):
    """絵 i の (x,y) にある金色のかたまりの輪郭"""
    if i not in _G:
        g=cg(i)['gold'].astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); _G[i]=cv2.connectedComponents(g)[1]
    L=_G[i]; ys,xs=np.nonzero(L); k=((xs-x)**2+(ys-y)**2).argmin(); return L==L[ys[k],xs[k]]
def view3(n,i):
    k=(n,i,'w')
    if k not in _V3: im=np.asarray(Image.open(f'/home/claude/refs/{n}.png').convert('RGB')); _V3[k]=im[:,i*1024:(i+1)*1024].copy()
    return _V3[k]
_V3={}
def cg(i):
    a=cv2.bilateralFilter(view3(n_,i),7,35,5); h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); H,S,Vv=h[...,0]*2,h[...,1],h[...,2]; return dict(gold=(H>=8)&(H<=50)&(S>42)&(Vv>95),blue=(H>=203)&(H<=240)&(S>120)&(Vv>150),navy=(H>=232)&(H<=285)&(S>55)&(Vv<118),H=H,S=S,V=Vv)
def smooth_out(q,sg=9.,ang=52,k=7):
    """輪郭: とがった角は動かさず, 角と角の間だけなめらかにする"""
    q=np.asarray(q,float); n=len(q)
    if n<40: return [tuple(p) for p in q]
    a=np.roll(q,k,0)-q; b=np.roll(q,-k,0)-q; c=(a*b).sum(1)/np.maximum(1e-6,np.hypot(*a.T)*np.hypot(*b.T)); tn=180-np.degrees(np.arccos(np.clip(c,-1,1))); C_=[]
    for i in np.argsort(-tn):
        if tn[i]<ang: break
        if all(min(abs(i-j),n-abs(i-j))>k*1.6 for j in C_): C_.append(int(i))
    if len(C_)<2: C_=[0,n//2]
    C_.sort(); R=[]
    from scipy.ndimage import gaussian_filter1d
    for a_,b_ in zip(C_,C_[1:]+[C_[0]+n]):
        P=q[np.arange(a_,b_+1)%n]; m=len(P); s_=min(sg,m/5)
        if s_>.8: L=P[0]+(P[-1]-P[0])*np.linspace(0,1,m)[:,None]; D=P-L; D=np.concatenate([-D[::-1][:-1],D,-D[::-1][1:]]); D=gaussian_filter1d(D,s_,axis=0)[m-1:2*m-1]; P=L+D
        e=cv2.approxPolyDP(P.astype(np.float32)[:,None],1.1,False)[:,0]; R+=[tuple(map(float,p)) for p in e[:-1]]
    return R
def mask_poly(m,eps=2.0,amin=120,hole=170):
    """金色のかたまり → なめらかな輪郭と穴"""
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); m=cv2.GaussianBlur(cv2.resize(m*255,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR),(0,0),1.6)>127; cs,hr=cv2.findContours(m.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); out=[]
    for ci,(c,h) in enumerate(zip(cs,hr[0])):
        if h[3]>=0 or cv2.contourArea(c)<amin*4: continue
        hs=[cs[j] for j in range(len(cs)) if hr[0][j][3]==ci and cv2.contourArea(cs[j])>hole*4]; f=lambda q:[(x/2,y/2) for x,y in smooth_out(q[:,0],18.,52,13)]; out.append((f(c),[f(q) for q in hs]))
    return out
def dense(P,st):
    R=[]
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]): n=max(1,int(hypot(c-a,d-b)/st)); R+=[(a+(c-a)*k/n,b+(d-b)*k/n) for k in range(n)]
    return R
def plate_(bone,PL,pos,h=11,th=7,mat=GD,tone=0,wt=None,st=16,sl=.85,rim=2.2,bk=None,dbl=0,tf_=None):
    """pos(x,y,高さ)→3D。ふち0 → 稜線 h。ふちの内側に細い面取り"""
    for out,hs in PL:
        xs=[p[0] for p in out]; ys=[p[1] for p in out]; x0,y0=min(xs)-6,min(ys)-6; sc=2; M=np.zeros((int((max(ys)-y0+8)*sc),int((max(xs)-x0+8)*sc)),np.uint8); T_=lambda q:np.array([[(x-x0)*sc,(y-y0)*sc] for x,y in q],np.int32); cv2.fillPoly(M,[T_(out)],1); [cv2.fillPoly(M,[T_(q)],0) for q in hs]
        D=cv2.distanceTransform(M,cv2.DIST_L2,5)/sc; sk=skeletonize(M>0); yy,xx=np.nonzero(sk); O_=dense(out,st); H_=[dense(q,st) for q in hs]; al=np.array([p for q in [dense(out,3)]+[dense(q,3) for q in hs] for p in q]); K=[]
        for px,py in zip(xx,yy):
            x,y,r=px/sc+x0,py/sc+y0,D[py,px]
            if r<1.0: continue
            v=al-(x,y); d=np.hypot(*v.T); v=v[d<r+1.6]/d[d<r+1.6][:,None]
            if len(v)>1 and (v@v.T).min()<-.30: K.append((r,x,y))
        K.sort(reverse=True); C_=[]
        for r,x,y in K:
            if all(hypot(x-a,y-b)>max(6,min(st*.9,r*1.1)) for _,a,b in C_): C_.append((r,x,y))
        pts=[];ed=[];ht=[]
        for q in [O_]+H_: k=len(pts); pts+=q; ed+=[(k+i,k+(i+1)%len(q)) for i in range(len(q))]; ht+=[0]*len(q)
        nb=len(pts); pts+=[(x,y) for _,x,y in C_]; ht+=[h*(1-exp(-r*sl/h*1.6)) for r,_,_ in C_]
        v,_,f,ov,_,_=delaunay_2d_cdt([V(p).to_2d() if 0 else __import__('mathutils').Vector(p) for p in pts],ed,[],0,1e-4); F=[]
        inM=lambda x,y:M[min(M.shape[0]-1,max(0,int((y-y0)*sc))),min(M.shape[1]-1,max(0,int((x-x0)*sc)))]>0
        for t in f:
            cx,cy=sum(v[i][0] for i in t)/3,sum(v[i][1] for i in t)/3
            if inM(cx,cy): F.append(tuple(t))
        hv=[ht[o[0]] if o else 0 for o in ov]; T3=[pos(p[0],p[1],hv[i]) for i,p in enumerate(v)]; Bk=[pos(p[0],p[1],-(th if bk is None else bk)-(hv[i]*.9 if dbl else 0)) for i,p in enumerate(v)]; vs=[];fs=[];cs=[]; fn=[]
        s0=1
        if F: a=(T3[F[0][1]]-T3[F[0][0]]).cross(T3[F[0][2]]-T3[F[0][0]]); s0=1 if a.dot(pos(*v[F[0][0]],10)-pos(*v[F[0][0]],0))>0 else -1
        FF=[(t if s0>0 else t[::-1]) for t in F]; N_=[((T3[t[1]]-T3[t[0]]).cross(T3[t[2]]-T3[t[0]])).normalized() for t in FF]; adj={}
        for k,t in enumerate(FF): [adj.setdefault(i,[]).append(k) for i in t]
        cache={}
        for k,t in enumerate(FF):      # 角度の近い面だけなめらかにつなぐ → 稜線はくっきり
            q=[]
            for i in t:
                g=tuple(j for j in adj[i] if N_[j].dot(N_[k])>.86); key=(i,g)
                if key not in cache: cache[key]=len(vs); vs.append(T3[i]); cs.append((1.,.50+tone+(.10 if hv[i]>1 else 0)+(tf_(*v[i]) if tf_ else 0),.5))
                q.append(cache[key])
            fs.append(tuple(q))
        E_={}
        for t in FF:
            for a,b in zip(t,t[1:]+t[:1]): E_[(a,b)]=1
        for a,b in E_:
            if (b,a) in E_: continue
            k=len(vs); vs+=[T3[a],T3[b],Bk[b],Bk[a]]; fs.append((k+1,k,k+3,k+2)); cs+=[(1.,.36+tone,.5)]*2+[(1.,.22+tone,.5)]*2
        if dbl:
            for t in FF: k=len(vs); vs+=[Bk[i] for i in t[::-1]]; cs+=[(1.,.46+tone+(tf_(*v[i]) if tf_ else 0),.5) for i in t[::-1]]; fs.append((k,k+1,k+2))
        else: k=len(vs); vs+=Bk; cs+=[(1.,.20+tone,.5)]*len(Bk); fs+=[tuple(k+i for i in t[::-1]) for t in FF]
        B.put(bone,mat,vs,fs,cs,True,wt(vs) if wt else rigid(B,bone,len(vs))); B.keep.add(len(B.P)-1)
ALLT=None
def allT():
    global ALLT
    if ALLT is None:
        vs=[];fs=[]
        for q in B.P: k=len(vs); vs+=q[2]; fs+=[tuple(k+i for i in g) for g in q[3]]
        ALLT=BVHTree.FromPolygons(vs,fs)
    return ALLT
def depth(i,PTS=None,PL=None,off=6,T=None,far=900,pc=70,quad=True,lim=None):
    """PTS=[(画面x,y,奥行き)…] を通るなめらかな面 / PL の下にある体の面に合わせた2次の面"""
    if PTS: A=np.array(PTS,float); f=RBFInterpolator(A[:,:2],A[:,2],kernel='thin_plate_spline',smoothing=20); return lambda x,y:float(f([[x,y]])[0])+off
    T=T or BT; S=[]; U,D,c=_AX[i]
    for out,_ in PL:
        for x,y in [p for p in dense(out,9)]+[tuple(np.array(out).mean(0))]:
            r=T.ray_cast(P3(i,x,y,far),V((-D[0],0,-D[2])))
            if r[0] is not None and r[3]<far*2 and (lim is None or lim[0]<far-r[3]<lim[1]): S.append((x,y,far-r[3]))
    A=np.array(S); m=A[:,:2].mean(0); q=(A[:,:2]-m)/100; G=np.stack([np.ones(len(q)),q[:,0],q[:,1]]+([q[:,0]**2,q[:,0]*q[:,1],q[:,1]**2] if quad and len(q)>14 else []),1); w=np.ones(len(q))
    for _ in range(12): co=np.linalg.lstsq(G*w[:,None],A[:,2]*w,rcond=None)[0]; e_=A[:,2]-G@co; w=np.where(e_>0,1.6,.7)/np.maximum(1,np.abs(e_)/18)**.5
    lo,hi=q.min(0)-.12,q.max(0)+.12
    def g(x,y):
        a,b=np.clip((x-m[0])/100,lo[0],hi[0]),np.clip((y-m[1])/100,lo[1],hi[1]); return float((np.array([1,a,b,a*a,a*b,b*b])[:len(co)]*co).sum())+off
    return g
def nz_(i,f,x,y):
    e_=6.; a=P3(i,x+e_,y,f(x+e_,y))-P3(i,x-e_,y,f(x-e_,y)); b=P3(i,x,y+e_,f(x,y+e_))-P3(i,x,y-e_,f(x,y-e_)); n=a.cross(b); D=V(_AX[i][1]); n=n if n.dot(D)>0 else -n; return n.normalized()
def put_gold(i,PL,f,bone,mir=True,h=11,th=7,wt=None,tone=0,st=16,mat=GD,tf=None,dbl=0,tf_=None):
    """絵 i の輪郭 PL を面 f に置く。mir: 反対側にも"""
    def pos(x,y,z): return P3(i,x,y,f(x,y))+nz_(i,f,x,y)*z
    for g in ((1,-1) if mir else (1,)):
        p2=(lambda x,y,z:pos(x,y,z)) if g>0 else (lambda x,y,z:(lambda q:V((2*X-q.x,q.y,q.z)))(pos(x,y,z)))
        if tf: p3=p2; p2=lambda x,y,z,p3=p3:tf(p3(x,y,z))
        b=bone if g>0 or not isinstance(bone,str) else (bone[:-1]+{'L':'R','R':'L'}[bone[-1]] if bone[-1] in 'LR' and bone!='chest' and bone[:3] in ('leg','shi','foo','toe') else bone); k0=len(B.P); plate_(b,PL,p2,h,th,mat,tone,wt,st,dbl=dbl,tf_=tf_)
def half(PL,i=0,side=1):
    """正面の絵の片側だけ(まん中で切る)"""
    return PL
def cut(m,*box):
    r=np.zeros_like(m); x0,y0,x1,y1=box; r[y0:y1,x0:x1]=m[y0:y1,x0:x1]; return r
sm_bw=lambda P:bw(P)
def poly_m(*Ps,blur=5.):
    m=np.zeros((1536,1024),np.uint8)
    for P in Ps: cv2.fillPoly(m,[np.array([(int(x),int(y)) for x,y in P],np.int32)],255)
    return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),blur)-.5
def paint(tests,mat,col=None,out=0.,qi=None):
    """体の面を線で切り分けて塗る: tests=[(絵, なめらかな面(>0が中), 面の向きの下限)]"""
    qi=BD if qi is None else qi; q=B.P[qi]; vs,fs,cs=list(q[2]),q[3],list(q[4]); W=[w for w in np.asarray(B.WT[qi])]; N=[V((0,0,0)) for _ in vs]
    for t in fs:
        n=(vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]])
        for a in t: N[a]+=n
    ph=[]
    for p,n in zip(vs,N):
        n=n.normalized(); o=1 if p.x>=X else -1; c=V((X+abs(p.x-X),p.y,p.z)); n=V((n.x*o,n.y,n.z)); b=-.5
        for i,m,lo in tests:
            U,D,cx=_AX[i]; u=cx+(c.x-X)*U[0]+c.z*U[2]; y=c.y; d=n.dot(V(D))
            if i==0 and c.z<-40: continue
            if 1<=u<1022 and 1<=y<1534: iu,iy=int(u),int(y); fu,fy=u-iu,y-iy; v=(m[iy,iu]*(1-fu)+m[iy,iu+1]*fu)*(1-fy)+(m[iy+1,iu]*(1-fu)+m[iy+1,iu+1]*fu)*fy; b=max(b,min(v,(d-lo)*2.5))
        ph.append(b)
    keep=[];hit=[]; ec={}
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in ec: t=ph[a]/(ph[a]-ph[b]); ec[k]=len(vs); vs.append(vs[a].lerp(vs[b],t)); cs.append(tuple(x+(y-x)*t for x,y in zip(cs[a],cs[b]))); W.append(W[a]*(1-t)+W[b]*t); ph.append(0.); N.append(N[a].lerp(N[b],t))
        return ec[k]
    for t in fs:
        s_=[ph[a]>0 for a in t]
        if all(s_): hit.append(t); continue
        if not any(s_): keep.append(t); continue
        k=s_.index(True) if sum(s_)==1 else s_.index(False); a,b,c=t[k],t[(k+1)%3],t[(k+2)%3]; m1,m2=mid(a,b),mid(a,c); one,two=(hit,keep) if sum(s_)==1 else (keep,hit); one.append((a,m1,m2)); two+=[(m1,b,c),(m1,c,m2)]
    W=np.array(W); mk=lambda F:(lambda ix:(ix,{a:b for b,a in enumerate(ix)}))(sorted({i for t in F for i in t})); ix,mp=mk(keep); B.P[qi]=(q[0],q[1],[vs[i] for i in ix],[tuple(mp[i] for i in t) for t in keep],[cs[i] for i in ix],q[5]); B.WT[qi]=W[ix]; B.keep.add(qi)
    if hit:
        ix,mp=mk(hit); B.put(q[0],mat,[vs[i]+N[i].normalized()*out*min(1,max(0,ph[i])*4) for i in ix],[tuple(mp[i] for i in t) for t in hit],[lin(col(ph[i])) if col else (1.,.46+.30*(cs[i][1]-.5),cs[i][2]) for i in ix],True,W[ix]); B.keep.add(len(B.P)-1); return len(B.P)-1
def crack(i,L,fd,bone,mat,h=8,wt=None):
    for P in L: put_gold(i,[(P,[])],fd,bone,h=h,th=6,wt=wt,tone=.10,st=40,mat=mat)
