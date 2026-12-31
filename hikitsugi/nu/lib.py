# 迷宮の主の共通の道具。px = 正面図の画素 (x 右, y 下, z 手前)。mk2 の板・とげ・星も使う
import sys,os; sys.path.insert(0,'/home/claude/boss')
from mkc import *
import mkc
from scipy.interpolate import PchipInterpolator as PC
from scipy.spatial import ConvexHull,cKDTree
_s=open('/home/claude/boss/mk2.py').read(); GD='r_nuG'; X=512
exec(_s[_s.index('def tri_flat'):_s.index('import mkc; mkc.blade=blade')]); mkc.blade=blade
_t=open('/home/claude/boss/iqc.py').read(); IC='r_iqG'; exec(_t[_t.index('def crystal'):_t.index('def dia(')])
nl=np.linalg.norm; A_=lambda *p:np.array(p,float)
def cr(P,n):
    """Catmull-Rom を 長さで等分"""
    P=np.asarray(P,float); q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); o=[]
    for i in range(1,len(q)-2):
        t=np.linspace(0,1,24,endpoint=False)[:,None]; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.concatenate(o+[P[-1:]]); s=np.r_[0,np.cumsum(nl(np.diff(o,axis=0),axis=1))]; u=np.linspace(0,s[-1],n); return np.stack([np.interp(u,s,o[:,k]) for k in range(o.shape[1])],1)
def unit(v): return v/np.maximum(nl(v,axis=-1,keepdims=True),1e-9)
def gridF(a,b,flip=0):
    I=np.arange(a*b).reshape(a,b); q=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); return q[:,::-1] if flip else q
class Ctx: pass
def segw(B,chains,root=None,pw=3.):
    """骨の鎖からの近さで重みを決める。chains=[[骨..]..], root=(y0,y1,骨): y0 より上は root"""
    ix={n:i for i,n in enumerate(B.order)}; C=[]
    for c in chains:
        p=np.array([tuple(B.N[n][1]) for n in c]); e=p[-1]+(p[-1]-p[-2] if len(p)>1 else A_(0,60,0)); C.append((c,np.vstack([p,e])))
    def f(P):
        P=np.array([tuple(p) for p in P],float); W=np.zeros((len(P),len(B.order))); D=[];T=[]
        for c,p in C:
            d=np.full(len(P),1e9); t_=np.zeros(len(P))
            for i in range(len(c)):
                a,b=p[i],p[i+1]; ab=b-a; t=((P-a)@ab)/max(1e-6,ab@ab); tc=np.clip(t,0,1); q=nl(P-(a+tc[:,None]*ab),axis=1); m=q<d; d=np.where(m,q,d); t_=np.where(m,i+tc,t_)
            D.append(d);T.append(t_)
        D=np.array(D); k=1/(D+12)**pw; k/=k.sum(0)
        for (c,p),g,t in zip(C,k,T):
            t=np.clip(t-.5,0,len(c)-1); i=np.minimum(t.astype(int),len(c)-1); r=t-i; r=r*r*(3-2*r); j=np.minimum(i+1,len(c)-1); I=np.array([ix[n] for n in c]); np.add.at(W,(np.arange(len(P)),I[i]),g*(1-r)); np.add.at(W,(np.arange(len(P)),I[j]),g*r)
        if root:
            y0,y1,b=root; g=np.clip((P[:,1]-y0)/(y1-y0),0,1); g=g*g*(3-2*g); W*=g[:,None]; W[:,ix[b]]+=1-g
        return W
    return f
def put(B,mat,P,F,T,wt,bone='chest',q=.5,smooth=True):
    T=np.broadcast_to(T,(len(P),)); W=wt(P) if callable(wt) else rigid(B,wt,len(P)); B.put(bone,mat,P.tolist(),F.tolist() if hasattr(F,'tolist') else F,[(1.,float(t),q) for t in T],smooth,W); B.keep.add(len(B.P)-1); return len(B.P)-1
def tube(B,mat,P,w,wt,th=.6,out=None,tone=0,n=6,seg=14,prof=None,sharp=False,twist=0,tf=None,smooth=True,q=.5,raw=False,suj=0,seed=0):
    """道 P にそう 先の細い管(髪・つの・金の線・爪)。w=半径, prof=[(t,倍)], out=外向き(点→向き or ベクトル)。sharp=上に稜線"""
    Q=np.asarray(P,float) if raw else cr(P,seg); m=len(Q); t=np.linspace(0,1,m); pr=np.array(prof or [(0,.7),(.25,1),(.6,.8),(.85,.4),(1,.02)]); r=w*np.interp(t,pr[:,0],pr[:,1])
    d=unit(np.gradient(Q,axis=0)); o=out(Q) if callable(out) else np.broadcast_to(A_(*(out or (0,0,1))),Q.shape); o=o-d*(o*d).sum(1,keepdims=True); o=unit(o); s=np.cross(d,o)
    if twist: a=twist*t[:,None]; o,s=o*np.cos(a)+s*np.sin(a),s*np.cos(a)-o*np.sin(a)
    if sharp: K=np.array([(-1,0),(0,1),(1,0),(0,-.7)],float)
    else: a=np.arange(n)*2*np.pi/n; K=np.stack([-np.cos(a),np.sin(a)],1)
    V_=Q[:,None]+s[:,None]*(r[:,None]*K[:,0])[...,None]+o[:,None]*(r[:,None]*K[:,1]*th)[...,None]; k=len(K); I=np.arange(m*k).reshape(m,k); F=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4)
    T=.5+(tf(t) if tf else 0)+tone; T=np.repeat(np.broadcast_to(T,(m,)),k)+np.tile(np.where(K[:,1]>.5,.05,np.where(np.abs(K[:,0])>.9,-.06,-.04)),m)
    if suj: rr_=np.random.RandomState(seed or int(abs(Q[-1]).sum()*7)%99991); c1=rr_.rand(k)*2-1; ph=rr_.rand()*6; T=T+np.tile(c1,m)*suj*np.repeat(.75+.25*np.sin(t*7+ph),k)
    F=F.tolist()+[list(range(k))[::-1],[(m-1)*k+i for i in range(k)]]
    return put(B,mat,V_.reshape(-1,3),F,T,wt,q=q,smooth=smooth and not sharp)
class Panel:
    """布: 左のふち L と 右のふち R (点の列 x,y,z)。hem=[(u,h)] は すその形(h=長さの割合)。fold=(深さ, ひだの数, ずれ)"""
    def __init__(s,L,R,hem=None,fold=(6,3,0),bul=0,nu=None,nv=26,axis=(512,-60),M=None,sw=0,st=.10,seed=1):
        s.sw=sw; s.st=st; rs=np.random.RandomState(seed); s.sn=rs.rand(64)*2-1
        s.nv=nv; l,r=cr(L,60),cr(R,60); s.l,s.r=l,r; s.m=cr(M,60) if M is not None else None; s.fold=fold; s.bul=bul; s.axis=axis; s.hem=np.array(hem or [(0,1),(1,1)],float); W=max(nl(l-r,axis=1)); nu=nu or max(6,int(W/9)); u=np.linspace(0,1,nu+1); s.u=np.unique(np.round(np.r_[u,s.hem[:,0]],4)); s.v=np.linspace(0,1,nv)
    def edge(s,E,v): t=np.clip(v,0,1)*59; i=np.minimum(t.astype(int),58); f=(t-i)[...,None]; return E[i]*(1-f)+E[i+1]*f
    def base(s,u,v):
        u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); L,R=s.edge(s.l,v),s.edge(s.r,v); U=u[...,None]
        if s.m is None: return L*(1-U)+R*U
        M=s.edge(s.m,v); return L*(1-U)*(1-2*U)+M*4*U*(1-U)+R*U*(2*U-1)
    def at(s,u,v,h=True):
        u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); vv=v*np.interp(u,s.hem[:,0],s.hem[:,1]) if h else v; P=s.base(u,vv); L_,R_=s.edge(s.l,vv),s.edge(s.r,vv); s.W_=max(1.,nl(s.l-s.r,axis=1).max()*.6); o=P-np.stack([np.full(u.shape,s.axis[0]),P[...,1],np.full(u.shape,s.axis[1])],-1); o[...,1]=0; o=unit(o); a,n,ph=s.fold; g=np.clip(vv*1.25,0,1)**.8*np.clip(nl(L_-R_,axis=-1)/s.W_,0,1)**.7; w=np.sin(2*np.pi*(n*u+ph)+.8*np.sin(3*vv+ph*5)); w=w+.25*np.sin(4*np.pi*(n*u+ph)+1.); s.w_=w*g; tl=np.clip((vv-.72)/.28,0,1.6)**2; P=P+tl[...,None]*(np.asarray(s.sw,float) if np.ndim(s.sw) else np.array([0,0,0.])); return P+o*((a*g*w)+s.bul*4*u*(1-u)*np.clip(nl(L_-R_,axis=-1)/s.W_,0,1))[...,None]
    def put(s,B,mo,mi,wt,tone=0,itone=0,th=1.6,trim=None,tm=GD,k=.10,crease=True,tf=None,tr=(1,1,1),tb=.7):
        U,V_=np.meshgrid(s.u,s.v); P=s.at(U,V_); w=s.w_; a,b=U.shape; du,dv=np.gradient(P,axis=1),np.gradient(P,axis=0); N=unit(np.cross(du,dv)); o=P-np.stack([np.full(U.shape,s.axis[0]),P[...,1],np.full(U.shape,s.axis[1])],-1); fl=(N*o).sum(-1).mean()<0; N=-N if fl else N; s.N=N; s.P=P
        T=.5+tone+k*np.clip(w,-1,1)-(.16*np.clip(-w-.55,0,.5)*2 if crease else 0); T=T+(tf(U,V_) if tf else 0)
        if s.st: 
            q=(U*17+V_*1.5)%63; i=q.astype(int); fr=q-i; sn=s.sn[i]*(1-fr)+s.sn[(i+1)%64]*fr; T=T+s.st*sn*np.clip(V_*3,0,1)
        F=gridF(a,b,fl); Ti=.5+itone-k*w*.8
        put(B,mo,(P+N*th).reshape(-1,3),F,T.reshape(-1),wt,'hips'); put(B,mi,(P-N*th).reshape(-1,3),F[:,::-1],Ti.reshape(-1),wt,'hips')
        # ふちの厚み
        lp=np.r_[np.arange(b),np.arange(1,a)*b+b-1,((a-1)*b+np.arange(b-1))[::-1],(np.arange(1,a-1)*b)[::-1]]; Q=P.reshape(-1,3)[lp]; M_=N.reshape(-1,3)[lp]; n=len(lp); E=np.concatenate([Q+M_*th,Q-M_*th]); FF=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; FF=[f[::-1] for f in FF] if not fl else FF; put(B,mo,E,FF,.44+tone,wt,'hips')
        if trim:
            for e,q in (('L',P[:,0]),('R',P[:,-1]),('H',P[-1])):
                if trim.get(e): r=trim[e]; n_={'L':N[:,0],'R':N[:,-1],'H':N[-1]}[e]; tube(B,tm,q+n_*th*.5,r,wt,.62,out=lambda Q,n_=n_:n_,raw=True,n=5,prof=trim.get('p') or [(0,.6),(.1,1),(.9,1),(1,.4)])
        return s
def mir(P): P=np.array(P,float); P=P.copy(); P[...,0]=2*X-P[...,0]; return P
def horn(B,P,w,wt,mat=GD,th=.75,out=(0,0,1),seg=9,tone=0,prof=((0,1),(.3,.82),(.7,.42),(1,.02))):
    seg=min(seg,4 if w<4 else 5 if w<7 else 7) if seg==9 else seg
    return tube(B,mat,P,w,wt,th,out,tone,4,seg,list(prof),sharp=True,smooth=False)
def ringarc(c,rx,ry,a0,a1,n,z): a=np.radians(np.linspace(a0,a1,n)); return np.stack([c[0]+rx*np.sin(a),c[1]-ry*np.cos(a),np.full(n,z)],1)
def annulus(B,mat,c,r0,r1,z0,z1,wt,a0=0,a1=360,n=96,tone=0,bev=2.,jag=None):
    """平たい輪(角をおとす)。r0<r1"""
    a=np.radians(np.linspace(a0,a1,n+1)); J=jag(a) if jag else np.zeros(n+1); sec=[(r0,z0+0),(r0+bev,z1),(r1-bev,z1),(r1,z0+0),(r1-bev,2*z0-z1),(r0+bev,2*z0-z1)]; P=np.stack([np.stack([c[0]+(r+(J if i in(0,1,5) else 0))*np.sin(a),c[1]-(r+(J if i in(0,1,5) else 0))*np.cos(a),np.full(n+1,z)],1) for i,(r,z) in enumerate(sec)],1); k=6; I=np.arange((n+1)*k).reshape(n+1,k); F=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4)
    q=P.reshape(-1,3); f=F[2]; nrm_=np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]]); cen=q.reshape(n+1,k,3)[0].mean(0); F=F if ((q[f].mean(0)-cen)@nrm_)>0 else F[:,::-1]
    return put(B,mat,q,F.tolist(),.5+tone,wt,smooth=False)
def crys(B,c,R,n,wt,mat='r_gemV',up=(0,-1,0),d=10,w=None,tone=0):
    """四方へのびる結晶/金具の星: R=上,右,下,左 の長さ。w=くびれ"""
    star(wt if isinstance(wt,str) else 'chest',tuple(c),R,n,up,w or .24,d,mat,None if isinstance(wt,str) else wt)
def save(B,name,ao=1):
    if ao: B.finish_ao(40)
    B.save3(f'/home/claude/game/out/{name}.glb')

def yabu(tips,seed=1,nt=2,va=.05):
    """やぶれた すそ。tips=[(u,先の高さ,はばの半分,谷の高さ)] 大きな舌を 細い きざみつきで並べる"""
    r=np.random.RandomState(seed); o=[]
    for i,(u,h,w,v0) in enumerate(tips):
        for sd in (-1,1):
            S=[(1.,v0),(.72,v0+(h-v0)*.16),(.46,v0+(h-v0)*.42),(.22,v0+(h-v0)*.74),(0,h)]
            for a,b in S:
                if sd>0 and a==0: continue
                o.append((u+sd*w*a,b))
            for k in range(nt):
                a=.35+.5*r.rand(); b=np.interp(a,[x[0] for x in S][::-1],[x[1] for x in S][::-1]); d=va*(.4+.6*r.rand()); o+=[(u+sd*w*(a-.05),b-.002),(u+sd*w*a,b-d),(u+sd*w*(a+.045),b+.012)]
    o=sorted((min(1,max(0,a)),b) for a,b in o); q=[]
    for a,b in o:
        if q and a-q[-1][0]<.004: q[-1]=(q[-1][0],max(q[-1][1],b)); continue
        q.append((a,b))
    if q[0][0]>0: q=[(0,q[0][1])]+q
    if q[-1][0]<1: q.append((1,q[-1][1]))
    return q
def shita(B,P,W,mo,mi,wt,axis=(512,-60),notch=3,seed=1,dep=.45,wig=9,fold=None,nu=None,nv=40,turn=0,**k):
    """先の とがった 布の舌: まん中の道 P (x,y,z), 幅の半分 W=[(t,w)]"""
    r=np.random.RandomState(seed); Q=cr(P,60); t=np.linspace(0,1,60); w=np.interp(t,[a for a,_ in W],[b for _,b in W]); d=unit(np.gradient(Q,axis=0)); o=Q-np.stack([np.full(60,axis[0]),Q[:,1],np.full(60,axis[1])],1); o[:,1]=0; o=unit(o-d*(o*d).sum(1,keepdims=True)); s=unit(np.cross(o,d))
    if turn: a=np.radians(turn); s=s*np.cos(a)+o*np.sin(a)
    Q=Q+s*(wig*np.sin(np.pi*(t*1.6+r.rand()*2))*t)[:,None]; E=[]
    for g in (-1,1):
        ww=w.copy()
        for _ in range(notch):
            c=r.uniform(.62,.94); h=r.uniform(.012,.028); D=w[int(c*59)]*r.uniform(.4,1)*dep; ww=ww-D*np.clip(1-np.abs(np.where(t<c,(c-t)/h*.45,(t-c)/h)),0,1)
        E.append(Q+s*(g*np.maximum(ww,.3))[:,None])
    p=Panel(E[0],E[1],None,fold or (max(w)*.10,1.2,r.rand()),nu=nu or max(4,int(max(w)/6)),nv=nv,axis=axis,seed=seed); p.l,p.r=E
    return p.put(B,mo,mi,wt,**k)
import mask as MK
def kiri(B,m,pos,mo,mi,wt,out,tone=None,itone=-.10,step=11,th=1.8,eps=1.,amin=300,fold=None,o=1,c=2,hole=120):
    """絵の りんかく(m) を 曲がった布にする。pos(x,y)→(点) を配列で。fold(x,y)→外向きの出っぱり(px), tone(x,y)→明るさ"""
    m=MK.clean(m,o,c,amin); k0=len(B.P); itone=itone-(.24 if mi in ('r_nuK','r_nuD','r_nuT') else 0)
    for O,H in MK.outl(m,eps,hole):
        if len(O)<3: continue
        v,F,D,_=tri(O,H,grid(O,step),step*.8)
        if not F: continue
        v=np.array([(p[0],p[1]) for p in v],float); D=np.array(D); x,y=v[:,0],v[:,1]; f=lambda x,y:pos(x,y)+ (out(x,y)*(fold(x,y)[:,None]) if fold else 0); P=f(x,y); e=2.; N=np.cross(f(x+e,y)-f(x-e,y),f(x,y+e)-f(x,y-e)); N=unit(N); ou=out(x,y); s=np.sign((N*ou).sum(1)); s[s==0]=1; N=N*s[:,None]
        F=np.array(F); nf=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); fl=(nf*N[F[:,0]]).sum(1)<0; F[fl]=F[fl][:,::-1]; T=.5+(tone(x,y) if tone else 0); th_=th*np.minimum(1,D/4)[:,None]
        put(B,mo,P+N*th_,F,T,wt,'hips'); put(B,mi,P-N*th_,F[:,::-1],T+itone,wt,'hips')
    return k0
def suji(cx,cy,seed=1,amp=.13,n=48,sharp=.7):
    """腰から 放射にのびる 布のすじ: (明るさ, 出っぱり)"""
    r=np.random.RandomState(seed); q=r.rand(200)*2-1; q2=r.rand(200)*2-1
    def f(x,y): a=np.arctan2(np.asarray(x)-cx,np.asarray(y)-cy)*n/np.pi*2+100; i=a.astype(int); t=a-i; t=np.clip((t-.5)/sharp+.5,0,1); return amp*(q[i%200]*(1-t)+q[(i+1)%200]*t)
    def g(x,y): a=np.arctan2(np.asarray(x)-cx,np.asarray(y)-cy); return np.sin(a*46+seed)+.5*np.sin(a*83+seed*2)
    return f,g
def smp(Z,k=1.):
    Z=Z.astype(np.float32); return lambda x,y:cv2.remap(Z,(np.asarray(x)*k).astype(np.float32).reshape(-1,1),(np.asarray(y)*k).astype(np.float32).reshape(-1,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).reshape(np.shape(x))
def kinzoku(B,g,pos,out,wt,mat=GD,top=13,slope=.95,step=4.5,tone=None,base=1.4,amin=60,eps=.55,sm=1.0,itone=0):
    """金の飾り: 絵の形 g を まん中が高い 山形(刀のみね)に もり上げる"""
    K=2; G=cv2.GaussianBlur(cv2.resize(g.astype(np.uint8)*255,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC),(0,0),1.1); G=(G>120).astype(np.uint8); D=cv2.GaussianBlur(cv2.distanceTransform(G,cv2.DIST_L2,5),(0,0),sm*K)/K; S=smp(D,K); fo=lambda x,y:base+np.minimum(top,S(x,y)*slope*1.15); kiri(B,g,pos,mat,mat,wt,out,tone,itone=itone,step=step,th=1.2,fold=fo,amin=amin,o=0,c=1,eps=eps,hole=30)
def honegumi(g,mn=9):
    """形の まん中の線(骨組み)を 枝ごとの点の列にする → [(点の列, 始めが先か, 終わりが先か)], 太さの表"""
    from skimage.morphology import skeletonize
    m=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.2)>.45; D=cv2.GaussianBlur(cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5),(0,0),.8); K=skeletonize(m); P=set(map(tuple,np.argwhere(K))); nb=lambda p:[(p[0]+a,p[1]+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b) and (p[0]+a,p[1]+b) in P]; deg={p:len(nb(p)) for p in P}; node={p for p in P if deg[p]!=2}; O=[]; seen=set()
    for n in node:
        for q in nb(n):
            if (n,q) in seen: continue
            c=[n,q]; seen.add((n,q))
            while c[-1] not in node:
                z=[r for r in nb(c[-1]) if r!=c[-2] and r not in c[-3:]]
                if not z: break
                z.sort(key=lambda r:(r not in node,abs(r[0]-c[-1][0])+abs(r[1]-c[-1][1]))); c.append(z[0])
                if len(c)>4000: break
            seen.add((c[-1],c[-2])); e0,e1=deg[c[0]]==1,deg[c[-1]]==1; L=len(c)
            if L<3: continue
            if (e0 or e1) and L<max(mn,D[c[0]]*1.1,D[c[-1]]*1.1): continue      # ひげは すてる
            O.append((np.array([(x,y) for y,x in c],float),e0,e1))
    return O,D
def hagane(B,g,pos,out,wt,mat=GD,wk=1.12,th=.85,wmin=1.6,sig=3.5,seg=11.,tone=None,togari=1.6,lift=0,toge=0):
    """金の飾りを まん中の線にそう 刃(上に稜線)で作る。先は とがらせる。とけて見えない"""
    O,D=honegumi(g); n=0
    for C,e0,e1 in O:
        L=len(C); k=max(4,int(L/seg)+1); pad=int(sig*3); c=np.vstack([2*C[0]-C[1:pad+1][::-1],C,2*C[-1]-C[-pad-1:-1][::-1]]) if L>pad+1 else C
        if L>pad+1: f=lambda a:cv2.GaussianBlur(a.reshape(-1,1).astype(np.float32),(1,0) if 0 else (1,2*pad+1),sig).ravel()[pad:-pad]; c=np.stack([f(c[:,0]),f(c[:,1])],1); c[0],c[-1]=C[0],C[-1]
        w=np.array([D[int(y),int(x)] for x,y in C]); w=cv2.GaussianBlur(w.reshape(-1,1).astype(np.float32),(1,9),2.5).ravel(); u=np.linspace(0,L-1,k); x=np.interp(u,range(L),c[:,0]); y=np.interp(u,range(L),c[:,1]); r=np.interp(u,range(L),w)*wk
        def ext(i,j):
            d=np.array([x[i]-x[j],y[i]-y[j]]); d/=max(1e-6,np.hypot(*d)); q=max(3.,r[i]*togari); return x[i]+d[0]*q,y[i]+d[1]*q
        if e0: a=ext(0,1); x=np.r_[a[0],x]; y=np.r_[a[1],y]; r=np.r_[.05,r]
        if e1: a=ext(-1,-2); x=np.r_[x,a[0]]; y=np.r_[y,a[1]]; r=np.r_[r,.05]
        r=np.maximum(r,wmin*np.where(r<.1,0,1)); r=np.maximum(r,.05); Q=pos(x,y); o=out(x,y); t=np.linspace(0,1,len(x)); s_=np.r_[0,np.cumsum(nl(np.diff(Q,axis=0),axis=1))]; s_/=max(1e-6,s_[-1]); T=(tone(x,y) if tone else 0*x)
        tube(B,mat,Q,1.,wt,th,out=lambda R,o=o:o,raw=True,sharp=True,smooth=False,prof=list(zip(t,r)),tf=lambda t_,T=T:T); n+=1
    return n
def yaiba_(B,P,W,pos,out,wt,mat=GD,th=.85,n=None,tone=None,lift=0):
    """手でなぞった 1本の刃: P=(x,y)の列, W=その所の半分の太さ"""
    P=np.array(P,float); Q=cr(np.c_[P,W],n or max(6,len(P)*3)); x,y,r=Q[:,0],Q[:,1],np.maximum(Q[:,2],.05); R=pos(x,y); o=out(x,y); R=R+o*lift; t=np.linspace(0,1,len(x)); s_=np.r_[0,np.cumsum(nl(np.diff(R,axis=0),axis=1))]; s_/=s_[-1]; T=tone(x,y) if tone else 0*x
    return tube(B,mat,R,1.,wt,th,out=lambda q,o=o:o,raw=True,sharp=True,smooth=False,prof=list(zip(t,r)),tf=lambda t_:T)
RL={}
def ramp_lum(n):
    if n not in RL:
        import re; s=open('/home/claude/game/js/cel.js').read(); m=re.search(re.escape(n)+r":\[([^\]]*)\]",s).group(1); c=[h.strip("' ") for h in m.split(',')]; RL[n]=np.array([.3*int(h[1:3],16)+.59*int(h[3:5],16)+.11*int(h[5:7],16) for h in c])
    return RL[n]
def akarusa(f,v,m,mat,sig=3.4,base=.66,mirr=None,k=1.,lo=.12,hi=.95,rad=None):
    """絵の その布の 明るい所・暗い所(ひだの位置)を なめらかにして読む → 明るさの差"""
    a=MK.hsv(f,v)[3]; L=(a[...,0]*.3+a[...,1]*.59+a[...,2]*.11).astype(np.float32); M=cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32); num=np.zeros_like(L); den=np.zeros_like(L)
    for s_,w in ((sig,1.),(9,1e-2),(40,1e-4)): num+=w*cv2.GaussianBlur(L*M,(0,0),s_); den+=w*cv2.GaussianBlur(M,(0,0),s_)
    if rad:      # 布: 腰から のびる 向きにだけ ならす → まだらが消えて ひだの筋になる
        cx,cy,rl=rad; f_=cv2.WARP_POLAR_LINEAR|cv2.INTER_LINEAR; pl=lambda q:cv2.warpPolar(q,(1400,3600),(float(cx),float(cy)),1400,f_); un=lambda q:cv2.warpPolar(q,(L.shape[1],L.shape[0]),(float(cx),float(cy)),1400,f_|cv2.WARP_INVERSE_MAP); a_,b_=pl(L*M),pl(M); num2=un(cv2.GaussianBlur(a_,(0,0),sigmaX=rl,sigmaY=2.2)); den2=un(cv2.GaussianBlur(b_,(0,0),sigmaX=rl,sigmaY=2.2)); num,den=num2+1e-3*num,den2+1e-3*den
    Z=num/np.maximum(den,1e-9); R=ramp_lum(mat); t=np.interp(Z,R,np.linspace(0,1,len(R))); G=np.clip((t-base)/1.1*k,lo-.5,hi-.5)
    def T(x,y): xi=np.clip(np.round(x).astype(int),0,L.shape[1]-1); yi=np.clip(np.round(y).astype(int),0,L.shape[0]-1); return G[yi,xi]
    return T
class Robe:
    """絵の りんかくを 腰から広がる だ円すいの面へ。Aw=横の半分, Zc=まん中, Zf=前, Zb=後ろ (y の表)"""
    def __init__(s,f,cx,C1,Aw,Zc,Zf,Zb,wt,dy1=0,k=.92,bx=None,tip=None):
        s.tip=tip
        P=lambda t:PC([a for a,_ in t],[b for _,b in t]); s.f,s.cx,s.C1,s.dy1,s.k,s.wt=f,cx,C1,dy1,k,wt; s.Aw,s.Zc,s.Zf,s.Zb=P(Aw),P(Zc),P(Zf),P(Zb); s.bx=bx or 2*cx
    def z(s,x,y,back=0,ex=2.2):
        r=np.clip(np.abs(x-s.cx)/(s.Aw(y)*1.04),0,1); c=s.Zc(y); return c+((s.Zb if back else s.Zf)(y)-c)*np.sqrt(1-r**ex)
    def pos(s,v,sd=1,off=0):
        if v==0: return lambda x,y:np.stack([x+(512-s.cx),y,s.z(x,y)+off],-1)
        if v==2: return lambda x,y:np.stack([s.bx-x+(512-s.cx),y,s.z(s.bx-x,y,1)-off],-1)
        def f(x,y):
            y=y+s.dy1; z=s.C1-x; c,a,b=s.Zc(y),s.Zf(y),s.Zb(y); q=np.where(z>c,.30+.70*np.sqrt(1-np.clip((z-c)/(a-c+30),0,1)**2),.48+.52*np.sqrt(1-np.clip((c-z)/(c-b+30),0,1)**2)); O=s.Aw(y)*s.k*q
            if s.tip: w=np.clip((y-s.tip[0])/s.tip[1],0,1); w=w*w*(3-2*w); O=O*(1-w)+np.interp(z,s.tip[2],s.tip[3])*w
            return np.stack([512+sd*(O+off),y,z],-1)
        return f
    def out(s,v,sd=1): n=A_(*{0:(0,0,1.),2:(0,0,-1.),1:(sd,0,0.)}[v]); return lambda x,y:np.broadcast_to(n,(len(x),3))
    def nuno(s,B,v,reg_,fill,mats,sd=1,step=9,fold=6,minus=None,base='V',offs=None,top=0):
        """reg_=布のある所, fill=ほかの物の下も うめる所。mats={色番号:(材質,裏)}"""
        L=MK.cls(s.f,v); S=MK.sil(s.f,v); R=reg_&S; R=R&~minus if minus is not None else R; o=s.out(v,sd); g=suji(s.cx if v!=1 else s.C1,300,3+v)[1]; fo=lambda x,y:fold*g(x,y)*np.clip((y-600)/400,0,1); full=R|fill; m0=mats[base]; KK=getattr(s,'kk',.75); SG_=getattr(s,'sg',3.4)
        d=np.isin(L,[k for k in mats if k!=base and mats[k][0]==m0[0]]+[1]); ak=akarusa(s.f,v,R&(d if d.any() else R),m0[0],k=KK,sig=SG_); kiri(B,full,s.pos(v,sd),*m0,s.wt,o,ak,step=step,fold=fo)
        for i,(k,(mo,mi)) in enumerate(mats.items()):
            if k==base or mo==m0[0]: continue
            m=MK.clean(R&(L==k),1,3,260); 
            if m.any(): kiri(B,m,s.pos(v,sd,2.5+2*i),mo,mi,s.wt,o,akarusa(s.f,v,m,mo,k=KK,sig=SG_),step=step,fold=fo,th=1.2)
def yoroi(B,AP,U,Vv,Rf,t0,t1,a0,a1,wt,mat,lift=6,rim=GD,rw=3.4,tip=.55,tone=0,nu=9,nv=8,ridge=.10,hem=None,kage=0):
    """手足の丸みに そう 鎧の板。t=手足にそう位置(0〜1), a=まわりの角(度)。先は とがる。ふちは金"""
    n=len(AP); u=np.linspace(0,1,nu); v=np.linspace(0,1,nv); UU,VV=np.meshgrid(u,v); h=(1-tip)+tip*(1-np.abs(2*u-1)**1.3) if hem is None else np.interp(u,[a for a,_ in hem],[b for _,b in hem]); t=t0+(t1-t0)*VV*h[None]; a=np.radians(a0+(a1-a0)*UU); x=np.clip(t,0,1)*(n-1); i=np.minimum(x.astype(int),n-2); f=(x-i)[...,None]; L=lambda M:M[i]*(1-f)+M[i+1]*f; e=np.cos(a)[...,None]*L(U)+np.sin(a)[...,None]*L(Vv); r=Rf(np.clip(t,0,1))+lift+lift*1.3*(1-np.abs(2*UU-1)**2)*(.5+.5*VV); P=L(AP)+e*r[...,None]; q=P.reshape(-1,3); F=gridF(nv,nu); c=F[len(F)//2]; F=F[:,::-1] if np.dot(np.cross(q[c[1]]-q[c[0]],q[c[2]]-q[c[0]]),e.reshape(-1,3)[c[0]])<0 else F
    T=.5+tone+ridge*(1-np.abs(2*UU-1))*1.4-.05-kage*(1-VV)**1.6; put(B,mat,q,F,T.reshape(-1),wt); put(B,mat,(P-e*4).reshape(-1,3),F[:,::-1],.3,wt)
    if rim:
        E=np.concatenate([P[:,0],P[-1,1:],P[::-1,-1][1:]]); O=np.concatenate([e[:,0],e[-1,1:],e[::-1,-1][1:]]); tube(B,rim,E,rw,wt,.8,out=lambda Q:O,raw=True,n=5,prof=[(0,.5),(.1,1),(.9,1),(1,.5)])
    return P,e
def kao(B,yt,ye,yc,W,z0,D,mat='r_nuS',tone=0,nose=7,mw=8,smile=1.2):
    """顔の面を 1枚で張る。yt=ひたいの上, ye=目, yc=あごの先, W=ほおの半分, z0=耳の奥ゆき, D=前への出っぱり → 面の高さを返す関数"""
    H=yc-ye; ys=[yt,ye-H*.35,ye,ye+H*.30,ye+H*.55,ye+H*.78,ye+H*.93,yc]; wf=PC(ys,[W*.92,W*1.02,W*1.0,W*.94,W*.80,W*.55,W*.30,W*.06]); df=PC(ys,[D*.80,D*.98,D*.96,D*.99,D*.98,D*.97,D*.93,D*.72])
    ny=PC([yt,ye-H*.05,ye+H*.22,ye+H*.40,ye+H*.48,yc],[0,.18,.62,1.,.12,0]); sk=lambda y:1.5*np.exp(-((y-ye)/(H*.13))**2)
    def zf(x,y):
        x=np.abs(np.asarray(x,float)-512); y=np.asarray(y,float); r=np.clip(x/wf(y),0,1); z=z0+df(y)*(1-r**2.6)**.52; z=z+nose*ny(y)*np.exp(-(x/(W*.115))**2)-sk(y)*np.exp(-((x-W*.52)/(W*.26))**2)+1.4*np.exp(-((y-(ye+H*.62))/(H*.05))**2-(x/(W*.22))**2); return z
    yy=np.linspace(yt,yc,46); u=np.linspace(-1,1,45); u=np.sign(u)*np.abs(u)**1.25; P=np.array([[(512+a*wf(y)*.999,y,0) for a in u] for y in yy]); P[...,2]=zf(P[...,0],P[...,1]); F=gridF(46,45); q=P.reshape(-1,3); f=F[900]; F=F[:,::-1] if np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]])[2]<0 else F
    x=np.abs(q[:,0]-512); T=.5+tone-.10*np.clip((q[:,1]-(ye+H*.80))/(H*.2),0,1)*0-.12*np.clip((x/ (W*.98)-.72)/.28,0,1)-.10*np.exp(-((q[:,1]-(ye+H*.45))/(H*.035))**2-(x/(W*.10))**2)-.09*np.exp(-((q[:,1]-(ye-H*.13))/(H*.10))**2)*np.exp(-((x-W*.5)/(W*.4))**2); put(B,mat,q,F,T,'head'); fc=lambda k:(lambda x,y:V((x,y,float(zf(x,y))+k)))
    ym=ye+H*.63; hd=lambda P:rigid(B,'head',len(P)); m=line_([(512-mw,ym-smile),(512-mw*.35,ym+.4),(512,ym-.1),(512+mw*.35,ym+.4),(512+mw,ym-smile)],[.3,1.0,.8,1.0,.3],14); glowline(B,'head',[(m,[])],fc(.5),lin('#5c3c5c'),.8,0,2,wt=hd); m=line_([(512-mw*.3,ym+3.4),(512,ym+3.9),(512+mw*.3,ym+3.4)],[.1,.6,.1],8); glowline(B,'head',[(m,[])],fc(.4),lin('#a88aa4'),.6,0,2,wt=hd)
    return fc,wf
_i=open('/home/claude/boss/iqc.py').read(); exec(_i[_i.index('def line_'):_i.index('EH=1.')])
def me(B,fc,cx,y,ex,w,h,cols,sl=1.5,lash='#1a0c24'):
    """光る切れ長の目: 白目の光 → ひとみ → 上まつげ。ex=まん中から目まで"""
    hd=lambda P:rigid(B,'head',len(P))
    for sd in (-1,1):
        def G(P,c,k,st=2.5): P=[(cx+sd*(ex+a),y+b) for a,b in P][::1 if sd>0 else -1]; glowline(B,'head',[(P,[])],fc(k),lin(c),.8,0,st,wt=hd)
        G([(-w,h*.45),(-w*.55,-h*.45),(0,-h*.80),(w*.5,-h*.85-sl*.4),(w,-h*.5-sl),(w*.72,h*.15-sl*.3),(w*.2,h*.62),(-w*.45,h*.72)],cols[0],.8)
        G([(cos(t)*h*.86,sin(t)*h*.86-h*.08) for t in np.linspace(0,2*pi,13)[:-1]],cols[1],1.5,2); G([(cos(t)*h*.40,sin(t)*h*.42-h*.12) for t in np.linspace(0,2*pi,9)[:-1]],cols[2],2.2,1.6)
        L=[(-w*1.08,h*.40),(-w*.6,-h*.55),(0,-h*.98),(w*.55,-h*1.0-sl*.4),(w*1.2,-h*.75-sl*1.4)]; G(line_(L,[.5,1.8,2.2,2.2,.3],14),lash,2.6,2)
