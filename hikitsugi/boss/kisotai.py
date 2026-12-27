# 資料どおりの素体を, ボスの大きさ・骨に合わせて置く (人の形のボス共通)
import pickle, numpy as np, bpy
from math import *
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from scipy.interpolate import PchipInterpolator as PC
D=pickle.load(open('/home/claude/sotai/sotai.pkl','rb'))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
class So:
    def __init__(s,cx,k,Y,ZO,SHO,ELB,WRI,sx=1.):
        """k=倍率, Y=[(資料のy, ボスのy)…], ZO=[(ボスのy, 前後のずらし)…]。SHO/ELB/WRI=右左どちらも同じ形の (よこ,y,z)"""
        s.cx,s.k=cx,k; s.fy=PC([a for a,_ in Y],[b for _,b in Y],extrapolate=True); s.zo=ZO; s.J=[np.array(q,float) for q in (SHO,ELB,WRI)]; s.sx=sx
    def z0(s,y): return np.interp(y,[a for a,_ in s.zo],[b for _,b in s.zo])
    def head(s,P):
        """頭は形をくずさず, 大きさだけ変える"""
        P=np.asarray(P,float); y=s.fy(75.)+(P[:,1]-75.)*s.k; return np.c_[s.cx+P[:,0]*s.k,y,P[:,2]*s.k+s.zo[0][1]]
    def torso(s,P): y=s.fy(P[:,1]); return np.c_[P[:,0]*s.k*s.sx,y,P[:,2]*s.k+s.z0(y)]
    def half(s,tris=9000,wr=161.):
        """体の右半分(x>0): 点・面・骨の重み{骨:重み}"""
        v,f=D['body']; me=bpy.data.meshes.new('q'); keep=(v[f][:,:,0].max(1)<wr); f=f[keep]; u,inv=np.unique(f,return_inverse=True); v=v[u]; f=inv.reshape(-1,3); me.from_pydata([tuple(p) for p in v],[],[tuple(map(int,t)) for t in f]); ob=bpy.data.objects.new('q',me); bpy.context.collection.objects.link(ob); md=ob.modifiers.new('d','DECIMATE'); md.ratio=min(1,tris/len(f)); m2=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=np.array([tuple(q.co) for q in m2.vertices]); f=[tuple(p.vertices) for p in m2.polygons]; bpy.data.objects.remove(ob); v[abs(v[:,0])<.9,0]=0
        P=s.torso(v); x=v[:,0]; aw=ss(33,52,x)*(v[:,1]<126); S0=s.torso(np.array([[43.,103.5,-7.5]]))[0]; eL,wL=106.,161.; up=(s.J[1]-s.J[0]); fo=(s.J[2]-s.J[1])
        def frame(d): d=d/np.linalg.norm(d); f_=np.array([0,0,1.])-d*d[2]; f_/=np.linalg.norm(f_); n=np.cross(d,f_); n=n if n[1]<0 else -n; return d,f_,n     # n=資料の上がわ
        def pose(d,a,l0,l1):     # 資料の腕の区間 l0..l1 を a から d へ
            e,f_,n=frame(d); t=(x-l0)/(l1-l0); return a+np.outer(t,d)+np.outer((v[:,2]+7.-np.interp(x,(44,110,170),(0,1.5,3)))*s.k,f_)+np.outer(-(v[:,1]-np.interp(x,(43,70,110,161),(104,103.5,102.5,102.8)))*s.k,-(-n))
        A=pose(up,s.J[0],43.,eL); B_=pose(fo,s.J[1],eL,wL); bl=ss(eL-7,eL+7,x)[:,None]; A=A*(1-bl)+B_*bl; P=P*(1-aw[:,None])+A*aw[:,None]
        return P,f,v,aw,bl[:,0]
    def weights(s,B,P,sd,v,aw,bl,Yb,Yk,Ya):
        """Yb=[(y,骨)…] 首から腰, Yk=ひざの y, Ya=足首の y"""
        S='L' if sd>0 else 'R'; W=np.zeros((len(P),len(B.order))); ix={n:i for i,n in enumerate(B.order)}; y=P[:,1]; T=np.zeros_like(W); ys=[a for a,_ in Yb]
        t=np.interp(y,ys,range(len(ys)))
        for i,(_,b) in enumerate(Yb): T[:,ix[b]]+=np.clip(1-abs(t-i),0,1)
        cl=ss(20,42,v[:,0])*ss(112,96,-(-v[:,1]))*0+ss(18,42,v[:,0])*(1-ss(98,122,v[:,1]))*(v[:,1]>84); T=T*(1-.75*cl[:,None]); T[:,ix['clav'+S]]+=.75*cl
        h=Yb[-1][0]; lg=ss(h+15,h+105,y)*(1-.5*(1-ss(0,9,abs(P[:,0])))*(1-ss(h+90,h+130,y))); L=np.zeros_like(W); kn=ss(Yk-42,Yk+42,y); an=ss(Ya-34,Ya+30,y); to=ss(26,52,P[:,2]-s.z0(1390)-0)*ss(Ya+40,Ya+70,y)
        L[:,ix['leg'+S]]=1-kn; L[:,ix['shin'+S]]=kn*(1-an); L[:,ix['foot'+S]]=kn*an*(1-to); L[:,ix['toe'+S]]=kn*an*to; T=T*(1-lg[:,None])+L*lg[:,None]
        A=np.zeros_like(W); A[:,ix['arm'+S]]=1-bl; A[:,ix['fore'+S]]=bl; W=T*(1-aw[:,None])+A*aw[:,None]; return W/W.sum(1,keepdims=True)
    def put(s,B,mat,Yb,Yk,Ya,tris=9000,tone=lambda p:0.):
        P,f,v,aw,bl=s.half(tris); vs=[];fs=[];Ws=[]; q=V((0,0,0))
        for sd in (1,-1):
            n=len(vs); vs+=[V((s.cx+sd*p[0],p[1],p[2])) for p in P]; fs+=[tuple(n+i for i in (t if sd>0 else t[::-1])) for t in f]; Ws.append(s.weights(B,P*[sd,1,1],sd,v,aw,bl,Yb,Yk,Ya))
        # 外向きをそろえる
        c=sum(((vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]])).dot(vs[t[0]]-V((s.cx,vs[t[0]].y,s.z0(vs[t[0]].y)))) for t in fs[:4000]); fs=fs if c>0 else [t[::-1] for t in fs]
        W=np.concatenate(Ws); s.W=W; s.vs,s.fs,s.src=vs,fs,np.concatenate([v,v]); s.aw=np.concatenate([aw,aw]); B.put(B.order[0],mat,vs,fs,[(1.,.5+tone(p),.5) for p in vs],True,W); s.T=BVHTree.FromPolygons(vs,fs); s.kb=len(B.P)-1; return s.kb
    def putHead(s,B,mat,rigid,tone=lambda p:0.):
        H,F=D['head']; P=s.head(H); vs=[];fs=[]
        for sd in (1,-1): n=len(vs); vs+=[V((s.cx+sd*(p[0]-s.cx),p[1],p[2])) for p in P]; fs+=[tuple(n+int(i) for i in (t if sd>0 else t[::-1])) for t in F]
        c=sum(((vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]])).dot(vs[t[0]]-V((s.cx,s.fy(45.),s.zo[0][1]+10))) for t in fs[1000:2500]); fs=fs if c>0 else [t[::-1] for t in fs]
        B.put('head',mat,vs,fs,[(1.,.5+tone(p),.5) for p in vs],True,rigid(B,'head',len(vs))); s.HT=BVHTree.FromPolygons(vs,fs); s.kh=len(B.P)-1
        E,F=D['ear']; P=s.head(E); c=P.mean(0)
        for sd in (1,-1):
            w=[V((s.cx+sd*(p[0]-s.cx),p[1],p[2])) for p in P]; g=[tuple(int(i) for i in (t if sd>0 else t[::-1])) for t in F]; B.put('head',mat,w,g,[(1.,.5,.5)]*len(w),True,rigid(B,'head',len(w))); B.keep.add(len(B.P)-1); B.put('head',mat,w,[t[::-1] for t in g],[(1.,.42,.5)]*len(w),True,rigid(B,'head',len(w))); B.keep.add(len(B.P)-1)
    def putFace(s,B,rigid,lin,cols,out=(0,0,0),mw=1):
        """目・まつげ・まゆ・口。cols[名前]=(色 または f(u,v)→色)。u,v は その部品の中の位置 0..1"""
        for n,v,t,_ in D['parts']:
            if cols.get(n) is None: continue
            P=s.head(v); P[:,2]+=1.1 if n in('mouth','slit') else .35; P[:,1]+=np.where(P[:,1]>P[:,1].mean(),.45,-.2) if n=='mouth' else 0; lo,hi=P.min(0),P.max(0); c=cols[n]
            if n=='mouth' and mw!=1:      # 口の幅だけ変えて, 顔の面にのせ直す
                P[:,0]=s.cx+(P[:,0]-s.cx)*mw
                for p in P:
                    h=s.HT.ray_cast(V((p[0],p[1],400)),V((0,0,-1)))
                    if h[0] is not None: p[2]=h[0].z+1.3
            for sd in (1,-1):
                w=[V((s.cx+sd*(p[0]-s.cx),p[1],p[2])) for p in P]; g=[tuple(int(i) for i in (q if sd>0 else q[::-1])) for q in t]; k=sum(((w[q[1]]-w[q[0]]).cross(w[q[2]]-w[q[0]])).z for q in g[:60]); g=g if k>0 else [q[::-1] for q in g]
                B.put('head','glow',w,g,[lin(c((p[0]-lo[0])/(hi[0]-lo[0]),(p[1]-lo[1])/(hi[1]-lo[1])) if callable(c) else c) for p in P],False,rigid(B,'head',len(w))); B.keep.add(len(B.P)-1)
