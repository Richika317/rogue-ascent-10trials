# 3形態で共通の道具
from scipy.spatial import ConvexHull
from mathutils import Vector as V2_
B.keep.add(BD)
# 胸のまん中の みぞを なめらかに(細かい折れ目が 黒い点に見えていた)
_mv=np.array([tuple(p) for p in B.P[BD][2]],float); _cy=MN[1]; _ni=[set() for _ in _mv]
for g in B.P[BD][3]:
    for i_ in range(len(g)): _ni[g[i_]].add(g[i_-1]); _ni[g[i_-1]].add(g[i_])
_ww=np.exp(-((_mv[:,0]-X)/13.)**2)*np.clip((86-np.abs(_mv[:,1]-_cy+22))/24,0,1)*(_mv[:,2]>0); _id=np.where(_ww>.02)[0]
for _ in range(30):      # 奥行きだけ ならす(よこへ動かすと 面がうら返る)
    _nw=np.array([_mv[list(_ni[i_]),2].mean() for i_ in _id]); _mv[_id,2]+=(_nw-_mv[_id,2])*_ww[_id]*.7
_ff=[f_ for f_ in B.P[BD][3] if all(abs(_mv[i_][0]-X)<14 and abs(_mv[i_][1]-_cy+22)<86 and _mv[i_][2]>0 for i_ in f_)]
def _ar(f_): p,q,t=_mv[f_[0]],_mv[f_[1]],_mv[f_[2]]; return (q[0]-p[0])*(t[1]-p[1])-(q[1]-p[1])*(t[0]-p[0])
_sg=1 if sum(_ar(f_)>0 for f_ in _ff)*2>len(_ff) else -1
for _ in range(40):      # うら返った 小さな面を のばす
    _bd=[f_ for f_ in _ff if _ar(f_)*_sg<=1e-3]
    if not _bd: break
    for i_ in {i_ for f_ in _bd for i_ in f_}: _mv[i_]=_mv[i_]*.35+_mv[list(_ni[i_])].mean(0)*.65
print('うら返り',len(_bd)); _id=[i_ for i_ in range(len(_mv)) if _mv[i_][2]>0 and abs(_mv[i_][0]-X)<20]
for i_ in _id: B.P[BD][2][i_]=V(_mv[i_])
print('みぞ',len(_id))
BT=BVHTree.FromPolygons([V(p) for p in B.P[BD][2]],B.P[BD][3]); BF0=[tuple(g) for g in B.P[BD][3]]; BVa=np.array([tuple(p) for p in B.P[BD][2]]); KT=cKDTree(BVa); BWa=np.asarray(B.WT[BD]); bw=lambda P:BWa[KT.query(np.array([tuple(p) for p in P]))[1]]; sm_bw=bw
R1=lambda b:(lambda P:rigid(B,b,len(P)))
def flat_(b,mat,T,tone=0,wt=None,vary=.03):
    """とがった多面体: 面ごとに頂点を分けて角をくっきり"""
    vs=[];fs=[];cs=[]
    for i,t in enumerate(T): k=len(vs); vs+=[V(p) for p in t]; fs.append(tuple(range(k,k+len(t)))); cs+=[(1.,.52+tone+vary*((i*7)%5-2)/2,.5)]*len(t)
    B.put(b,mat,vs,fs,cs,False,wt(vs) if wt else rigid(B,b,len(vs))); B.keep.add(len(B.P)-1)
def hull_(b,mat,P,tone=0,wt=None):
    A=np.array(P,float); H=ConvexHull(A); T=[]; c=A.mean(0)
    for s_,e in zip(H.simplices,H.equations): a,d,f=A[s_]; T.append((a,d,f) if np.dot(np.cross(d-a,f-a),e[:3])>0 else (a,f,d))
    flat_(b,mat,T,tone,wt)
def blade(b,P,W,H,n,mat=GD,tone=0,wt=None,seg=7):
    """反った刃: 断面はひし形。P=通る点, W=幅の半分, H=厚みの半分, n=表の向き"""
    Q=cat([tuple(p) for p in P],seg); n=V(n); R=[]; t_=[i/seg for i in range(seg+1)]; g=[i/(len(W)-1) for i in range(len(W))]
    for i,p in enumerate(Q): d=(Q[min(seg,i+1)]-Q[max(0,i-1)]).normalized(); o=(n-d*n.dot(d)).normalized(); s=d.cross(o); w,h=I(t_[i],g,W),I(t_[i],g,H); R.append([p+s*w,p+o*h,p-s*w,p-o*h])
    T=[]
    for i in range(seg):
        for j in range(4): T.append((R[i][j],R[i+1][j],R[i+1][(j+1)%4],R[i][(j+1)%4]))
    T+= [tuple(R[0]),tuple(R[seg][::-1])]; c=sum((x for r in R for x in r),V((0,0,0)))/(len(R)*4); a=T[seg*2]; m=(a[1]-a[0]).cross(a[2]-a[0]); ce=sum(a,V((0,0,0)))/4; q=min(Q,key=lambda p:(p-ce).length); T=T if m.dot(ce-q)>0 else [t[::-1] for t in T]
    flat_(b,mat,T,tone,wt,.0)
def mirr(f):
    for sd,s in ((-1,'R'),(1,'L')): f(sd,s,lambda o,y,z,sd=sd:V((X+sd*o,y,z+(DZ(o,y,z) if z>25 and o<100 else 0))))
def onb(x,y,k=2,sg=1,T=None):
    r=(T or BT).ray_cast(V((x,y,500*sg)),V((0,0,-sg))); return V((x,y,(r[0].z if r[0] is not None else 0)+k*sg))
def gline(P,w,sg=1,k=2.5,mat=GD,b='chest',mir=True,wt=None,seg=None,th=.75):
    """体の上をはう金の線"""
    for sd in ((-1,1) if mir else (1,)):
        Q=[onb(X+sd*x,y,k,sg) for x,y in cat2(P,seg or max(4,len(P)*3))]; m=len(Q); B.rod(b,mat,[tuple(q) for q in Q],[(max(.7,I(i/(m-1),[0,.12,.5,.88,1],[.25,.9,1,.8,.12])*w),max(.7,I(i/(m-1),[0,.12,.5,.88,1],[.25,.9,1,.8,.12])*w*th)) for i in range(m)],.02,6,1); q=len(B.P)-1; B.WT[q]=(wt or bw)(B.P[q][2]); B.keep.add(q)
def cat2(P,n): return [(p.x,p.y) for p in cat([(a,b,0.) for a,b in P],n)]
sx_=flex(B,[(sd*a,[f'{c}{i}{s}' for i in (1,2,3,4)]) for sd,s in ((1,'L'),(-1,'R')) for c,a in (('sF',38),('sS',88),('sB',150))],-20,(cr-120,cr-10,'hips'))
def cloth_(PL,pos,mat,inner,wt=sx_,step=17,tone=lambda x,y:0.,fold=None,th=6.):
    """破れた布: 絵のりんかくのまま, 中は細かい網にしてひだを付ける。表と裏"""
    for out,hs in PL:
        xs,ys=[p[0] for p in out],[p[1] for p in out]; x0,y0=min(xs)-4,min(ys)-4; M=np.zeros((int(max(ys)-y0+6)*2,int(max(xs)-x0+6)*2),np.uint8); T_=lambda q:np.array([[(x-x0)*2,(y-y0)*2] for x,y in q],np.int32); cv2.fillPoly(M,[T_(out)],1); [cv2.fillPoly(M,[T_(q)],0) for q in hs]; D=cv2.distanceTransform(M,cv2.DIST_L2,5)/2
        pts=[];ed=[]
        for q in [dense(out,step*.8)]+[dense(q,step*.8) for q in hs]: k=len(pts); pts+=q; ed+=[(k+i,k+(i+1)%len(q)) for i in range(len(q))]
        ny,nx=int((max(ys)-y0)/step)+1,int((max(xs)-x0)/step)+1
        for j in range(ny):
            for i in range(nx):
                x,y=x0+(i+.5*(j%2))*step,y0+j*step; a,b_=int((y-y0)*2),int((x-x0)*2)
                if 0<=a<M.shape[0] and 0<=b_<M.shape[1] and D[a,b_]>step*.42: pts.append((x,y))
        v,_,f,ov,_,_=delaunay_2d_cdt([V2_(p) for p in pts],ed,[],0,1e-4); F=[]
        for t in f:
            cx,cy=sum(v[i][0] for i in t)/len(t),sum(v[i][1] for i in t)/len(t); a,b_=int((cy-y0)*2),int((cx-x0)*2)
            if 0<=a<M.shape[0] and 0<=b_<M.shape[1] and M[a,b_]: F.append(tuple(t))
        if not F: continue
        P=[pos(p[0],p[1]) for p in v]; N=[V((0,0,0)) for _ in P]
        for t in F:
            n=(P[t[1]]-P[t[0]]).cross(P[t[2]]-P[t[0]])
            for i in t: N[i]+=n
        out_=sum(n.dot(p-V((X,p.y,-60))) for n,p in zip(N,P)); 
        if out_<0: F=[t[::-1] for t in F]; N=[-n for n in N]
        N=[n.normalized() if n.length>1e-6 else V((0,0,1)) for n in N]; W=wt(P); fl=fold or (lambda x,y:0.)
        B.put('hips',mat,P,F,[(1.,.55+tone(p[0],p[1])+fl(p[0],p[1])*.8,.5) for p in v],True,W); B.keep.add(len(B.P)-1); B.put('hips',inner,[p-n*th for p,n in zip(P,N)],[t[::-1] for t in F],[(1.,.36+tone(p[0],p[1])*.5-fl(p[0],p[1])*.6,.5) for p in v],True,W); B.keep.add(len(B.P)-1)
def gem_(b,p,w,h,d,mat,n=(0,0,1),wt=None,fr=.28,frm=GD):
    dia(B,b,*p,w,h,d,mat,fr,frm,n,wt)
def shoe(cz=0):
    """かかとの高い とがったくつ(両足)"""
    C=Clay(X); a,t=an_,to; o=[33,40,33][AN-1]; q=(t-a)/148
    C.cap('shin*',(o,a-34,-8),(o,a+20,-6),29,31,k=10); C.cap('foot*',(o,a+20,-6),(o,a+66*q,14),30,27,k=14); C.cap('foot*',(o,a+66*q,14),(o-2,t-20,62),27,21,k=14); C.cap('toe*',(o-2,t-18,60),(o-4,t-6,112),19,9,k=10); C.cap('toe*',(o-4,t-6,110),(o-5,t+2,140),8,2.5,k=5); C.cap('foot*',(o,a+40*q,-20),(o,a+76*q,-34),23,18,k=12); C.cap('foot*',(o,a+76*q,-38),(o,t+3,-36),13,5.5,k=7)
    body(B,C,KU if AN!=2 else SI,2.4,9000,8,lambda x,y,z:.02,.05); B.keep.add(len(B.P)-1)
    q_=B.P[BD]; F=[f for f in q_[3] if not all(q_[2][i].y>an_+6 for i in f)]; B.P[BD]=(q_[0],q_[1],q_[2],F,q_[4],q_[5])
