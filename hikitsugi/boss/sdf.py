# 粘土のように盛って, ひとつながりの体を作る道具。px 座標(x 右, y 下, z 手前)
from bk import *
from bk import _ss
from mathutils import Euler
from skimage.measure import marching_cubes
class Clay:
    def __init__(s,cx): s.cx=cx; s.L=[]
    def _p(s,kind,bone,a,k,op,both,lr):
        s.L.append((kind,bone,a,k,op))
    def ell(s,bone,c,r,rot=(0,0,0),k=16,op='+',m=1):
        """m=1: c[0] は中心からの距離で, 左右両方に作る(骨の名前に R/L が付く) / m=0: そのまま"""
        for sd in ((-1,1) if m else (0,)):
            C=np.array([s.cx+(c[0]*sd if m else c[0]),c[1],c[2]],float); R=Euler([radians(rot[0]),radians(rot[1]*(sd or 1)),radians(rot[2]*(sd or 1))],'XYZ').to_matrix(); s.L.append(('e',s.nm(bone,sd),(C,np.array(r,float),np.array(R)),k,op))
    def cap(s,bone,a,b,ra,rb,k=16,op='+',m=1,fl=1):
        for sd in ((-1,1) if m else (0,)):
            f=lambda p:np.array([s.cx+(p[0]*sd if m else p[0]),p[1],p[2]],float); s.L.append(('c',s.nm(bone,sd),(f(a),f(b),ra,rb),k,op))
    def tube(s,bone,S,k=12,m=1,op='+',A=None,B_=None,F=(0,0,1),n=2.,split=None):
        """輪切りの表から作る筒。S=[(軸の位置, 横の中心, 前後の中心, 横の半径, 前の半径, 後ろの半径)…]。A,B_ がなければ軸は y, あれば A→B_ の線"""
        from scipy.interpolate import PchipInterpolator as PC
        S=np.array(S,float); t=np.linspace(S[0,0],S[-1,0],160); T=np.stack([t]+[PC(S[:,0],S[:,i])(t) for i in range(1,6)],1)
        for sd in ((-1,1) if m else (0,)):
            g=sd if m else 1
            if A is None: O=np.array([s.cx,0,0],float); U=np.array([[g,0,0],[0,1,0],[0,0,1]],float)
            else:
                f=lambda p:np.array([s.cx+p[0]*g,p[1],p[2]],float); O=f(A); y=f(B_)-O; y/=np.linalg.norm(y); z=np.array(F,float); z-=y*(z@y); z/=np.linalg.norm(z); x=np.cross(y,z)*g; x=x if x[0]*g>0 else -x; U=np.stack([x,y,z])
            if split is None: s.L.append(('t',s.nm(bone,sd),(O,U,T,n),k,op)); continue
            s.L.append(('t','',(O,U,T,n),k,op)); C_=[-1e9]+[c for c in split[1]]+[1e9]      # 形はひとつながり, 骨だけ分ける
            for b_,lo_,hi_ in zip(split[0],C_,C_[1:]):
                T_=T[(T[:,0]>=lo_-1)&(T[:,0]<=hi_+1)]; s.L.append(('t',s.nm(b_,sd),(O,U,T_,n),k,'w'))
    def chain(s,bones,P,R,k=10,m=1,op='+'):
        for i in range(len(P)-1): s.cap(bones[min(i,len(bones)-1)],P[i],P[i+1],R[i],R[i+1],k,op,m)
    def nm(s,b,sd): return b.replace('*','R' if sd<0 else 'L') if sd else b
    def d(s,q,X):
        kind,_,a,_,_=q
        if kind=='e':
            C,r,R=a; v=(X-C)@R; k0=np.sqrt(((v/r)**2).sum(-1)); k1=np.sqrt(((v/(r*r))**2).sum(-1)); return k0*(k0-1)/np.maximum(k1,1e-6)
        if kind=='t':
            O,U,T,n=a; p=(X-O)@U.T; y=p[...,1]; yc=np.clip(y,T[0,0],T[-1,0]); g=lambda i:np.interp(yc,T[:,0],T[:,i]); w,df,db=g(3),g(4),g(5); u=(p[...,0]-g(1))/w; z=p[...,2]-g(2); v=z/np.where(z>0,df,db); k0=(np.abs(u)**n+np.abs(v)**n)**(1/n); e=(k0-1)*np.minimum(w,np.where(z>0,df,db)); dy=np.abs(y-yc); return np.where(dy>0,np.sqrt(np.maximum(e,0)**2+dy**2),e)
        A,B,ra,rb=a; ba=B-A; t=np.clip(((X-A)@ba)/max(1e-6,ba@ba),0,1); return np.sqrt(((X-A-t[...,None]*ba)**2).sum(-1))-(ra+(rb-ra)*t)
    def box(s,q):
        kind,_,a,k,_=q; r=k+14
        if kind=='e': m=max(a[1]); e=np.abs(a[2])@a[1]; return a[0]-e-r,a[0]+e+r
        if kind=='t':
            O,U,T,n=a; q_=np.array([[c[1]+sx*c[3],c[0],c[2]+dz] for c in T[::8].tolist()+[T[-1].tolist()] for sx in (-1,1) for dz in (c[4],-c[5])])@U+O; return q_.min(0)-r,q_.max(0)+r
        A,B,ra,rb=a; m=max(ra,rb)+r; return np.minimum(A,B)-m,np.maximum(A,B)+m
    def mesh(s,h=4,tris=40000):
        bx=[s.box(q) for q in s.L if q[4]=='+']; lo=np.min([b[0] for b in bx],0); hi=np.max([b[1] for b in bx],0); n=((hi-lo)/h).astype(int)+2; F=np.full(n,60.,np.float32); ax=[lo[i]+np.arange(n[i])*h for i in range(3)]
        for q in s.L:
            if q[4]=='w': continue
            a,b=s.box(q); i0=np.maximum(0,((a-lo)/h).astype(int)); i1=np.minimum(n,((b-lo)/h).astype(int)+2); sl=tuple(slice(i0[i],i1[i]) for i in range(3))
            if min(i1-i0)<=0: continue
            X=np.stack(np.meshgrid(*[ax[i][sl[i]] for i in range(3)],indexing='ij'),-1).astype(np.float32); d=s.d(q,X); f=F[sl]; k=q[3]
            if q[4]=='+': t=np.maximum(k-np.abs(f-d),0)/k; F[sl]=np.minimum(f,d)-t*t*k*.25
            else: d=-d; t=np.maximum(k-np.abs(f-d),0)/k; F[sl]=np.maximum(f,d)+t*t*k*.25
        from scipy.ndimage import gaussian_filter,map_coordinates
        v,f,_,_=marching_cubes(F,0); G=gaussian_filter(F,10/h)-F; G2=gaussian_filter(F,4/h)-F
        me=bpy.data.meshes.new('b'); me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in t) for t in f]); ob=bpy.data.objects.new('b',me); bpy.context.collection.objects.link(ob); print('盛った面',len(f))
        md=ob.modifiers.new('d','DECIMATE'); md.ratio=min(1,tris/len(f)); dg=bpy.context.evaluated_depsgraph_get(); m2=ob.evaluated_get(dg).to_mesh(); v=np.array([tuple(q.co) for q in m2.vertices]); f=[tuple(p.vertices) for p in m2.polygons]; bpy.data.objects.remove(ob)
        c1=map_coordinates(G,v.T,order=1); c2=map_coordinates(G2,v.T,order=1); return lo+v*h,f,np.clip(c1/7,-1,1)*.6+np.clip(c2/2.2,-1,1)*.5   # 出っぱり + / くぼみ -
    def bw(s,V_,order,par,tau=9):
        """点ごとの骨の重み: いちばん近い盛りの骨と, その親子だけをなじませる"""
        ix={n:i for i,n in enumerate(order)}; D=np.full((len(V_),len(order)),1e4)
        for q in s.L:
            if q[4] not in '+w' or not q[1]: continue
            i=ix[q[1]]; D[:,i]=np.minimum(D[:,i],s.d(q,V_))
        b=D.argmin(1); A=np.zeros((len(order),)*2,bool)
        for n in order:
            A[ix[n],ix[n]]=1
            if par[n]: A[ix[n],ix[par[n]]]=A[ix[par[n]],ix[n]]=1
        w=np.exp(-np.clip(D-D.min(1,keepdims=True),0,300)/tau)*A[b]; w[w<.02]=0; return w/w.sum(1,keepdims=True)
def body(B,clay,mat,h=4,tris=40000,tau=9,tone=None,k=.16):
    v,f,c=clay.mesh(h,tris); w=clay.bw(v,B.order,{n:B.N[n][0] for n in B.order},tau); cs=[(1.,.5+k*float(c[i])+(tone(*v[i]) if tone else 0),nz(*v[i],.03)) for i in range(len(v))]
    B.put(B.order[0],mat,v,f,cs,True,w)
class Boss3(Boss2):
    def __init__(s,*a): super().__init__(*a); s.WT={}; s.keep=set(); s.rimt=.24
    def put(s,bone,mat,vs,fs,cs,smooth=True,w=None):
        s.add(bone,mat,vs,fs,cs,smooth)
        if w is not None: s.WT[len(s.P)-1]=w
    def cw(s,chain,t):
        """t: 0〜len(chain)-1 の位置 → 鎖の骨の重み"""
        w=np.zeros((len(t),len(s.order))); ix={n:i for i,n in enumerate(s.order)}
        for j,x in enumerate(t): x=min(max(x,0),len(chain)-1); i=min(int(x),len(chain)-1); u=x-i; w[j,ix[chain[i]]]+=1-u; w[j,ix[chain[min(i+1,len(chain)-1)]]]+=u
        return w
    def sheet(s,bone,mat,fn,nu,nv,th=5,rim=0,rimh=4,tone=0,smooth=True,cu=False,wt=None,rimv=(1,1),rimu=(1,1),jit=0):
        """fn(u,v)->(点, 外向き)。厚みと, ふちの盛り上がりを持つ板"""
        U=[i/nu for i in range(nu+1)]; W=[j/nv for j in range(nv+1)]
        if rim:
            e=[rim*.75,rim]; 
            W=sorted(set([0]+([*e] if rimv[0] else [])+[x for x in W if (rim if rimv[0] else 0)<x<1-(rim if rimv[1] else 0)]+([1-x for x in e] if rimv[1] else [])+[1]))
            if not cu: U=sorted(set([0]+([*e] if rimu[0] else [])+[x for x in U if (rim if rimu[0] else 0)<x<1-(rim if rimu[1] else 0)]+([1-x for x in e] if rimu[1] else [])+[1]))
        A=[];Bk=[];C=[];T=[]
        for v in W:
            for u in U:
                p,n=fn(u,v); p=V(p); n=V(n).normalized(); r=0
                if rim: 
                    q=min([v if rimv[0] else 9,1-v if rimv[1] else 9]+([] if cu else [u if rimu[0] else 9,1-u if rimu[1] else 9])); r=1 if q<rim*.8 else 0
                g=tone(u,v) if callable(tone) else tone; A.append(p+n*(th+rimh*r)); Bk.append(p); C.append((1.,.5+g+(s.rimt if r else 0),nz(p.x+jit,p.y,p.z,.045))); T.append((u,v))
        a=len(U);b=len(W);N=a*b; I=lambda i,j:j*a+i; fs=[]
        for j in range(b-1):
            for i in range(a-1): fs.append((I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1))); fs.append(tuple(N+k for k in (I(i,j+1),I(i+1,j+1),I(i+1,j),I(i,j))))
        for i in range(a-1): fs.append((I(i,0),N+I(i,0),N+I(i+1,0),I(i+1,0))); fs.append((I(i,b-1),I(i+1,b-1),N+I(i+1,b-1),N+I(i,b-1)))
        if not cu:
            for j in range(b-1): fs.append((I(0,j),I(0,j+1),N+I(0,j+1),N+I(0,j))); fs.append((I(a-1,j),N+I(a-1,j),N+I(a-1,j+1),I(a-1,j+1)))
        w=None
        if wt: w=np.concatenate([wt(T)]*2)
        s.put(bone,mat,A+Bk,fs,C+[(1.,max(0,c[1]-.2),c[2]) for c in C],smooth,w)
    def fur3(s,bone,P,L,w=7,seed=1,tone=(.16,-.10),mat='r_fur',th=2.2,wt=None):
        """P: (根もと, 向き, 外向き, 長さの倍率) の列。毛束を1本ずつ立てる"""
        rg=random.Random(seed)
        for i,(p,d,n,q) in enumerate(P):
            p,d,n=V(p),V(d).normalized(),V(n).normalized(); A=d.cross(n); A=A.normalized() if A.length>.05 else V((1,0,0)); n=A.cross(d); l=L*q; W=w*rg.uniform(.8,1.3); g=.5+tone[0]+(tone[1]-tone[0])*rg.random(); c=rg.uniform(-.18,.18)*l
            f=lambda a,k,b:p+d*l*a+A*(W*k+c*a*a)+n*(b+l*.10*a*(1-a)*2)
            vs=[f(-.12,-.7,-1),f(-.12,.7,-1),f(.40,-1,.5),f(.40,1,.5),f(1,0,-1.5),f(.35,0,W*.55)]
            s.put(bone,mat,vs+[v-n*th for v in vs],[(0,1,5),(1,3,5),(3,4,5),(4,2,5),(2,0,5),(7,6,11),(9,7,11),(10,9,11),(8,10,11),(6,8,11)],[(1.,g-.12,.5),(1.,g-.12,.5),(1.,g,.5),(1.,g-.10,.5),(1.,g+.10,.5),(1.,g+.05,.5)]*2,False,None if wt is None else np.repeat(wt[i][None],12,0))
    def ring(s,A,B,rx,rz,lat,n,rows,down=.8,out=.6,ph=(0,360),seed=2,off=0,jy=5):
        """手足のまわりの毛皮: A で B の向きへ垂れる。lat: 横の向き(+1/-1)"""
        rg=random.Random(seed); A,B=V(A),V(B); ax=(B-A).normalized(); f=V((0,0,1)); f=(f-ax*f.dot(ax)).normalized(); l=V((lat,0,0)); l=(l-ax*l.dot(ax)).normalized(); o=[]
        for j in range(rows):
            for i in range(n):
                a=radians(ph[0]+(ph[1]-ph[0])*(i+rg.random()*.9)/n); e=f*cos(a)+l*sin(a); p=A+f*cos(a)*rz+l*sin(a)*rx+ax*(j*L_ROW+rg.uniform(-jy,jy))+e*(off+(rows-1-j)*2.5); dn=down*rg.uniform(.7,1.2); o.append((p,ax*dn+e*out*rg.uniform(.5,1.3)+ax.cross(e)*rg.uniform(-.35,.35),e+ax*-.2,rg.uniform(.75,1.25)))
        return o
L_ROW=14
# 重みの上書きに対応した書き出し
import bk as _bk
def save3(s,path,**kw):
    WT=s.WT; P0=s.P; P=[];X={}
    src=_bk.save_skin
    # save_skin の weights を差し替えるため, 部品に印を付けて渡す
    s._wt=WT; src(s,path,**kw)
Boss3.save3=save3
