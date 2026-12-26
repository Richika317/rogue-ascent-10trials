# 絵の輪郭を, 曲がった面の上の立体にする道具。fn(x,y) = 絵の点 → 立体の点(px: x 右, y 下, z 手前)
from sdf import *
from trace import *
from mathutils.geometry import delaunay_2d_cdt
import cv2
def nrm(fn,x,y,out,e=2.):
    p=fn(x,y); a=fn(x+e,y)-fn(x-e,y); b=fn(x,y+e)-fn(x,y-e); n=a.cross(b); n=n.normalized() if n.length>1e-6 else V((0,0,1)); return p,(n if n.dot(out(p) if callable(out) else V(out))>=0 else -n)
def dens(P,st):
    o=[]
    for i,p in enumerate(P):
        a=V(p);b=V(P[(i+1)%len(P)]); k=max(1,round((b-a).length/st)); o+=[a.lerp(b,j/k) for j in range(k)]
    return o
def tri(outer,holes,pts,st):
    """輪郭と穴の中を三角形でうめる → 点, 三角形, ふちの点か"""
    L=[dens(outer,st)]+[dens(h,st) for h in holes]; P=[];E=[]
    for q in L: k=len(P); P+=q; E+=[(k+i,k+(i+1)%len(q)) for i in range(len(q))]
    nb=len(P); O=np.array([tuple(p) for p in L[0]],np.float32); H=[np.array([tuple(p) for p in q],np.float32) for q in L[1:]]
    def dist(x,y):
        d=cv2.pointPolygonTest(O,(float(x),float(y)),True)
        for h in H: d=min(d,-cv2.pointPolygonTest(h,(float(x),float(y)),True))
        return d
    G=[V(p) for p in pts if dist(*p)>st*.45]; r=delaunay_2d_cdt(P+G,E,[],0,1e-4); v=[tuple(p) for p in r[0]]
    D=[max(0.,dist(*p)) for p in v]; bd=[any(o<nb for o in q) if q else True for q in r[3]]; D=[0. if b else d for b,d in zip(bd,D)]; F=[]
    for f in r[2]:
        for i in range(1,len(f)-1):
            t=(f[0],f[i],f[i+1]); c=[sum(v[k][j] for k in t)/3 for j in (0,1)]
            if dist(*c)>0 and abs((v[t[1]][0]-v[t[0]][0])*(v[t[2]][1]-v[t[0]][1])-(v[t[2]][0]-v[t[0]][0])*(v[t[1]][1]-v[t[0]][1]))>1e-3: F.append(t)
    return v,F,D,dist
def grid(P,st):
    a=np.array(P); x0,y0=a.min(0); x1,y1=a.max(0); o=[]; r=0; y=y0+st*.5
    while y<y1: o+=[(x+random.Random(int(x*7+y*13)).uniform(-.12,.12)*st,y) for x in np.arange(x0+st*(.25 if r%2 else .75),x1,st)]; y+=st*.87; r+=1
    return o
def relief(B,bone,mat,PL,fn,h=8,bev=6,off=0,back=4,tone=0,step=6,out=(0,0,1),wt=None,e=1.,flip=1):
    """金の飾り・鎧の板: ふちから中へ向かって盛り上がる。PL=[(輪郭,[穴])]"""
    for O,H in PL:
        if len(O)<3: continue
        g=grid(O,step); v,F,D,dist=tri(O,H,g,step)
        if not F: continue
        fr=[];bk=[];cs=[]; T=tone if callable(tone) else (lambda x,y,d:tone)
        for (x,y),d in zip(v,D): p,n=nrm(fn,x,y,out); k=min(1,d/bev)**e; fr.append(p+n*(off+h*k)); bk.append(p+n*(off-back*(1 if d>0 else 0))); cs.append((1.,.5+T(x,y,d),nz(x,y,p.z,.05)))
        N=len(v); Fr=[];Bk=[]
        for t in F:
            a,b,c=[fr[i] for i in t]; m=(b-a).cross(c-a); q=nrm(fn,*v[t[0]],out)[1]; t=t if m.dot(q)>=0 else t[::-1]; Fr.append(t); Bk.append(tuple(N+i for i in t[::-1]))
        w=None if wt is None else np.concatenate([wt(fr)]*2)
        B.put(bone,mat,fr+bk,Fr+Bk,cs+[(1.,.38,.5)]*N,True,w); B.keep.add(len(B.P)-1)
def labels(n,i,pri,grow=2,med=9,line=3):
    """絵を色分けした番号の図。pri=[(番号, マスクを作る関数)] / 線は近い色でうめる"""
    a=view(n,i); c=cls(a); L=np.zeros(a.shape[:2],np.uint8)
    for k,f in pri:
        m=f(c).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(line*2+1,)*2)); L[(m>0)&(L==0)]=k
    from scipy.ndimage import distance_transform_edt as edt
    ix=edt(L==0,return_distances=False,return_indices=True); L=L[ix[0],ix[1]]; return cv2.medianBlur(L,med)
def clothL(n,i,pale=True,med=9):
    """1 紫 2 赤 3 黒 4 うすい紫 5 暗い赤 6 暗い紫"""
    a=view(n,i); h=cv2.cvtColor(cv2.medianBlur(a,7),cv2.COLOR_RGB2HSV).astype(int); H,S,V_=h[...,0]*2,h[...,1],h[...,2]; r=((H>=318)|(H<=8))&(S>85); p=(H>=235)&(H<318)&(S>60); f=lambda c:0
    P=[(2,lambda c:r&(V_>112)),(1,lambda c:p&(V_>98)),(4,lambda c:(S<=62)&(V_>115)&(V_<243)),(5,lambda c:r&(V_>40)&(V_<=112)),(6,lambda c:p&(V_>52)&(V_<=98)),(3,lambda c:V_<=52)]
    return labels(n,i,P if pale else [q for q in P if q[0]!=4],med=med,line=2)
CM={1:('r_vio',.10),2:('r_crim',.10),3:('r_night',-.06),4:('r_pale',.06),5:('r_crim',-.26),6:('r_vio',-.22)}
def sil(n,i,th=16):
    a=view(n,i).astype(int); bg=np.median(a[:30,:30].reshape(-1,3),0); m=(np.abs(a-bg).max(2)>th).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); return m>0
def pmask(sh,*P):
    m=np.zeros(sh,np.uint8); [cv2.fillPoly(m,[np.round(np.array(p)).astype(np.int32)],1) for p in P]; return m>0
def card(B,bone,m,L,mats,fn,wt,out=(0,0,1),step=15,es=8,back='r_night',th=2.5,fold=None,tone=None,amin=260,eps=1.6,hole=70,xf=None,bt=0,off=0):
    """布: マスク m の形を面 fn に張る。L=色分けの図, mats={番号:素材}。表と裏は別の素材"""
    for O,H in polys(m,close=2,open_=1,amin=amin,eps=eps,hole=hole):
        ex=[]
        x0,y0=[int(max(0,min(p[k] for p in O))) for k in (0,1)]; x1,y1=[int(max(p[k] for p in O))+2 for k in (0,1)]; sub=L[y0:y1,x0:x1]
        for k in np.unique(sub):
            C,_=cv2.findContours((sub==k).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
            for c in C:
                if len(c)>30: ex+=[(float(p[0][0])+x0,float(p[0][1])+y0) for p in c[::es]]
        seen=set(); g=[]
        for p in ex+grid(O,step):
            q=(int(p[0]/es*1.25),int(p[1]/es*1.25))
            if q not in seen: seen.add(q); g.append(p)
        v,F,D,_=tri(O,H,g,es*1.2)
        if not F: continue
        q=[nrm(fn,x,y,out) for x,y in v]; w=wt([p for p,_ in q]); by={}
        for t in F:
            a,b,c=[q[i][0] for i in t]; t=t if (b-a).cross(c-a).dot(q[t[0]][1])>=0 else t[::-1]; cx,cy=[int(sum(v[i][j] for i in t)/3) for j in (0,1)]; by.setdefault(mats[int(L[min(L.shape[0]-1,cy),min(L.shape[1]-1,cx)])],[]).append(t)
        NN=[V((0,0,0)) for _ in v]
        for t in F: 
            a,b,c=[q[i][0] for i in t]; m_=(b-a).cross(c-a); m_=m_ if m_.dot(q[t[0]][1])>=0 else -m_
            for i in t: NN[i]+=m_
        def emit(mat,T,o,rv,tn):
            ids=sorted({i for t in T for i in t}); ix={i:j for j,i in enumerate(ids)}
            B.put(bone,mat,[q[i][0]+q[i][1]*(o+off) for i in ids],[tuple(ix[i] for i in (t[::-1] if rv else t)) for t in T],[(1.,.5+tn+(tone(*v[i],mat) if tone and not rv else 0),nz(v[i][0],v[i][1],0,.03)) for i in ids],True,w[ids]); B.keep.add(len(B.P)-1)
        for mat,T in by.items(): emit(mat[0],T,0,False,mat[1])
        A=[]; [A.append(t) for T in by.values() for t in T]; bk_=back if isinstance(back,tuple) else (back,bt); emit(bk_[0],A,-th,True,bk_[1])
def rigid(B,b,n): w=np.zeros((n,len(B.order))); w[:,B.order.index(b)]=1; return w
def flex(B,chs,cz=0,root=None):
    """布の重み: chs=[(角度(0=前 90=左 180=後ろ), 骨の鎖)]。角度のとなりどうしと, 高さでなじませる"""
    ix={n:i for i,n in enumerate(B.order)}; J=[(a,c,[B.N[b][1].y for b in c]) for a,c in chs]
    def f(P):
        W=np.zeros((len(P),len(B.order)))
        for k,p in enumerate(P):
            an=degrees(atan2(p.x-B.cx,p.z-cz)); d=sorted(((abs((an-a+180)%360-180),i) for i,(a,_,_) in enumerate(J)))[:2]; u=[1/(d[0][0]+6),1/(d[-1][0]+6)] if len(d)>1 else [1]; s=sum(u)
            for (dd,i),uu in zip(d,u):
                a,c,Y=J[i]; t=float(np.interp(p.y,Y,range(len(Y)))); j=min(int(t),len(Y)-1); r=t-j; W[k,ix[c[j]]]+=uu/s*(1-r); W[k,ix[c[min(j+1,len(c)-1)]]]+=uu/s*r
            if root:
                y0,y1,b=root; g=1-sst(y0,y1,p.y); W[k]*=1-g; W[k,ix[b]]+=g
        return W
    return f
def xform(B,k0,M,o):
    """k0 からあとの部品を動かす: M(3x3) をかけて o を足す"""
    for k in range(k0,len(B.P)): q=B.P[k]; B.P[k]=(q[0],q[1],[V(np.array(M)@np.array(tuple(p)))+V(o) for p in q[2]],*q[3:])
def rotm(rx=0,ry=0,rz=0,s=1): return np.array(Euler([radians(rx),radians(ry),radians(rz)],'XYZ').to_matrix())*s
def skull(B,bone,jaw,M,o,mat='r_boneS',eye=(.62,.16,1.6),h=2.2,tris=26000,ec=((.45,.08,.95),(1.,.75,1.)),jy=0,fang=0):
    """がいこつの頭。目の高さ=0, あごの先=66, 前が +z"""
    k0=len(B.P); K=Clay(0); hd='H'; e=lambda c,r,rot=(0,0,0),k=8,op='+',m=1,b=hd:K.ell(b,c,r,rot,k,op,m); c_=lambda a,b_,ra,rb,k=6,op='+',m=1,b=hd:K.cap(b,a,b_,ra,rb,k,op,m)
    e((0,-26,-12),(41,40,52),m=0,k=14); e((0,-16,18),(35,28,28),m=0,k=16)                       # 頭
    c_((4,-3,47),(20,-13,43),7,7.5); c_((20,-14,42),(34,-20,26),7,6); c_((32,-14,28),(36,6,20),5.5,5.5); c_((36,8,18),(20,19,35),6.5,7); c_((37,7,16),(41,6,-14),5,4.5)      # まゆ・ほお骨
    e((0,17,33),(17,18,15),m=0,k=12); e((0,28,33),(18,9,14),m=0,k=8); c_((0,-10,43),(0,3,46),5,4,m=0)
    e((18,0,40),(12.8,9.2,16),(0,14,-24),k=4,op='-'); e((40,30,14),(12,20,20),k=7,op='-'); e((4.5,14,48),(4.2,8.5,9),(0,0,16),k=2.5,op='-'); e((35,24,10),(9,15,20),k=6,op='-'); e((44,-14,2),(9,17,20),k=12,op='-')
    v,f,c=K.mesh(h,tris); B.put(bone,mat,v,f,[(1.,.56+.30*float(c[i]),nz(*v[i],.06)) for i in range(len(v))],True,rigid(B,bone,len(v)))
    k1=len(B.P); K=Clay(0); K.ell(jaw,(0,56,32),(14,9,12),m=0,k=8); K.cap(jaw,(32,18,2),(27,42,7),4.5,5.5,k=8); K.cap(jaw,(27,42,7),(9,60,33),6,7,k=8); K.cap(jaw,(0,46,36),(15,45,28),7,6,k=6)
    v,f,c=K.mesh(h,tris//3); B.put(jaw,mat,v,f,[(1.,.55+.30*float(c[i]),nz(*v[i],.06)) for i in range(len(v))],True,rigid(B,jaw,len(v)))
    for sd in (-1,1):
        for i,(x,z) in enumerate(((3.2,46.5),(9.3,44.5),(14.6,40),(18.4,33.5))):
            q=fang if i==2 else 0; B.cone(bone,mat,[(x*sd,29+i*1.2,z),(x*sd,34+i*1.4,z+.6),(x*sd,38.5+q+i*1.6,z)],3.7,.12,6); B.cone(jaw,mat,[(x*sd,46+i*1.2,z-2),(x*sd,41+i*1.4,z-1.4),(x*sd,37.5-q*.6+i*1.6,z-2)],3.4,.05,6)
        B.blob(bone,'r_night',(18*sd,-1,29),(13,10,8),-.3); B.blob(bone,'r_night',(4.5*sd,14,38),(4.5,8,5),-.3)
        for r,cl,z in ((1,ec[0],36),(.55,ec[1],39.5)):
            B.blob(bone,'glow',(17*sd,.5,z),(9.6*r,5.2*r,4.5),0,((cos(.58),-sd*sin(.58),0),(sd*sin(.58),cos(.58),0),(0,0,1))); q=B.P[-1]; B.P[-1]=(q[0],q[1],q[2],q[3],[cl]*len(q[4]),q[5])
    B.blob(bone,'r_night',(0,34,18),(24,14,20),-.3)
    for k in range(k0,len(B.P)): B.WT[k]=rigid(B,B.P[k][0],len(B.P[k][2]))
    xform(B,k0,M,o)
def glow(B,bone,c,r,col,ax=None,seg=14,rg=8): B.blob(bone,'glow',c,r,0,ax,seg,rg); q=B.P[-1]; B.P[-1]=(q[0],q[1],q[2],q[3],[col]*len(q[4]),q[5]); B.WT[len(B.P)-1]=rigid(B,bone,len(q[2]))
def gem(B,bone,mat,x,y,z,w,h,d,n=(0,0,1),up=(0,-1,0),back=.5):
    """ひし形の宝石: 前にとがる"""
    n=V(n).normalized(); u=V(up); u=(u-n*u.dot(n)).normalized(); s=u.cross(n); c=V((x,y,z)); R=[c+s*w,c+u*h,c-s*w,c-u*h]; I_=[c+n*d+(r-c)*.42 for r in R]; vs=[];fs=[];cs=[]
    for i in range(4):
        a,b,a2,b2=R[i],R[(i+1)%4],I_[i],I_[(i+1)%4]; k=len(vs); g=(.18,.02,-.16,-.02)[i]; vs+=[a,b,b2,a2]; fs.append((k,k+1,k+2,k+3)); cs+=[(1.,.42+g,.5),(1.,.42+g,.5),(1.,.60+g,.5),(1.,.60+g,.5)]
        k=len(vs); vs+=[a2,b2,c+n*d*1.12]; fs.append((k,k+1,k+2)); cs+=[(1.,.66+g*.5,.5)]*2+[(1.,1.,.5)]; k=len(vs); vs+=[b,a,c-n*d*back]; fs.append((k,k+1,k+2)); cs+=[(1.,.3,.5)]*3
    B.put(bone,mat,vs,fs,cs,False,rigid(B,bone,len(vs)))
def chainlink(B,bone,P,r,tk,mat='r_chain',wt=None):
    """くさり: P の道に輪を並べる"""
    n=max(2,int(sum((V(a)-V(b)).length for a,b in zip(P,P[1:]))/(r*2.0))); Q=cat(P,n)
    for i in range(n):
        a,b=Q[i],Q[i+1]; d=(b-a).normalized(); s=V((0,0,1)) if i%2 else V((1,.3,0)); s=(s-d*s.dot(d)).normalized(); c=(a+b)/2; R=[c+d*cos(t)*r*1.35+s*sin(t)*r*.85 for t in [2*pi*k/12 for k in range(13)]]
        B.rod(bone,mat,[tuple(p) for p in R],[(tk,tk)]*13,.05,6,1); m=len(B.P[-1][2]); B.WT[len(B.P)-1]=wt([c]*m) if wt else rigid(B,bone,m)
def bone_rod(B,b,p,q,r,mat='r_boneS',kn=1.55,t=.02,w=None):
    """両はしが太い骨"""
    B.rod(b,mat,[tuple(x) for x in cat([p,q],9)],[(r*k,r*k) for k in (kn*.75,kn,kn*.85,1.05,.95,.92,.95,1.05,kn*.85,kn*.72)],t,10,1)

def rowmax(m,f,ys,win=70):
    """高さごとの, 中心からいちばん遠い布のはし(なめらかに)"""
    h=[];
    for y in range(m.shape[0]): x=np.where(m[y])[0]; h.append(max(abs(f(x[0])),abs(f(x[-1]))) if len(x) else 0)
    from scipy.ndimage import maximum_filter1d,gaussian_filter1d
    return gaussian_filter1d(maximum_filter1d(np.array(h,float),win),win/2.2)
