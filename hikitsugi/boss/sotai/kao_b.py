# 頭の部品: 耳・首なし・目・まつげ・まゆ・口  (資料の正面の絵から線を読み, 立体の表面にのせる)
import numpy as np, json, cv2
import kao3d as K
from cam import proj
D=json.load(open('cam.json')); f,C,PP=D['f'],D['C'],D['PP']; r=np.load('r.npy'); T3={k:np.array(v) for k,v in json.load(open('ten3d.json')).items()}
R=r.reshape(K.NT,K.NP)
from cam import rot
def radius(P):
    d=P-K.CEN; L=np.linalg.norm(d,axis=-1); t=np.arccos(np.clip(d[...,1]/L,-1,1)); q=np.arctan2(abs(d[...,0]),d[...,2]); ti=np.interp(t,K.th,np.arange(K.NT)); qi=np.interp(q,K.ph,np.arange(K.NP)); 
    from scipy.ndimage import map_coordinates as mc
    return L-mc(R,[ti,qi],order=1,mode='nearest')
def cast(i,xy,side=1,off=0.):
    """絵 i の画素 → 表面の点 (off だけ外へ)"""
    xy=np.atleast_2d(np.asarray(xy,float)); c=C[i]; rt,up,fw=rot(c[0],c[1]); T=np.array(c[3:6]); cam=T-fw*c[2]; ro=c[6]; rt,up=rt*np.cos(ro)+up*np.sin(ro),up*np.cos(ro)-rt*np.sin(ro)
    d=fw+np.outer((xy[:,0]-PP[i][0])/f[i],rt)-np.outer((xy[:,1]-PP[i][1])/f[i],up); m0=(K.CEN-cam)@fw; s=np.linspace(m0-62,m0+45,420)
    O=np.zeros(len(xy)); hit=np.zeros(len(xy),bool); prev=None
    for a,b in zip(s[:-1],s[1:]):
        g0=radius(cam+d*a); g1=radius(cam+d*b); n=(~hit)&(g0>0)&(g1<=0); O[n]=(a+(b-a)*g0/(g0-g1+1e-9))[n]; hit|=n
    P=cam+d*O[:,None]; h=.15
    if off: G=np.stack([radius(P+h*e)-radius(P-h*e) for e in np.eye(3)],-1); P=P+off*G/np.linalg.norm(G,axis=1,keepdims=True)
    return P,hit
def F2(xy): xy=np.asarray(xy,float).copy(); xy[:,0]=2*PP[0][0]-xy[:,0]; return xy      # 左右を入れかえ
def poly(pts,step=2.,off=.3,closed=True):
    """正面の絵の多角形 → 表面にはりついた面"""
    p=np.asarray(pts,float); m=np.zeros((1725,1332),np.uint8); x0,y0=p.min(0)-3; S=8; sz=((p.max(0)-p.min(0)+6)*S).astype(int); m=np.zeros((sz[1],sz[0]),np.uint8); cv2.fillPoly(m,[np.round((p-[x0,y0])*S).astype(np.int32)],255)
    from scipy.spatial import Delaunay
    L=np.r_[p,p[:1]]; dl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; n=max(8,int(dl[-1]/step)); u=np.linspace(0,dl[-1],n,endpoint=False); B=np.c_[np.interp(u,dl,L[:,0]),np.interp(u,dl,L[:,1])]
    gx,gy=np.meshgrid(np.arange(x0,x0+sz[0]/S,step),np.arange(y0,y0+sz[1]/S,step)); G=np.c_[gx.ravel(),gy.ravel()]; ds=cv2.distanceTransform(m,cv2.DIST_L2,5)/S; ii=((G-[x0,y0])*S).astype(int); k=(ii[:,0]<sz[0])&(ii[:,1]<sz[1]); G=G[k]; ii=ii[k]; G=G[ds[ii[:,1],ii[:,0]]>step*.55]
    Q=np.r_[B,G]; t=Delaunay(Q).simplices; c=((Q[t].mean(1)-[x0,y0])*S).astype(int); t=t[m[c[:,1],c[:,0]]>0]; a=Q[t]; ar=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0]); t[ar>0]=t[ar>0][:,::-1]
    P,h=cast(0,F2(Q),off=off); t=t[h[t].all(1)]; return P,t[:,::-1]
def sp(p,n=6,closed=False):
    from scipy.interpolate import splprep,splev
    p=np.asarray(p,float); p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>1e-6]]; t,_=splprep(p.T,s=0,per=closed,k=min(3,len(p)-1)); return np.array(splev(np.linspace(0,1,len(p)*n),t)).T
# --- 目 (画面の左の目。正面の絵の画素)
UP=[(284,868),(290,861),(300,854),(320,845),(345,840.5),(365,839.5),(400,842),(430,849),(460,858),(490,871),(510,883),(528,894)]     # 上まつげの下のふち
LOW=[(528,898),(518,913),(500,921),(478,930),(455,935),(425,938),(385,938),(355,936),(336,931),(318,914),(300,895),(288,880)]
LT=[(284,868),(281,880),(272,869),(265,850),(262,836),(250,828),(240,812),(255,819),(262,820),(280,816),(300,811),(318,807),(311,800),(302,790),(316,797),(328,804),(360,804.5),(400,808),(430,816),(460,827),(490,843),(512,862),(526,882),(531,895)]    # まつげの上のふち
LINE2=[(398,793),(420,793),(450,798),(480,807),(505,820),(522,834),(531,844),(524,841),(505,829),(480,816),(450,806),(420,800),(400,799)]
LOWL=[(332,924),(345,933),(365,937),(400,939),(430,938.5),(462,935),(486,927),(505,919),(488,932),(465,940),(430,944),(395,945),(360,943),(343,938)]
BROW=[(227,734),(240,718),(262,703),(290,692),(320,688),(370,688),(420,694),(460,701),(500,711),(535,725),(560,740),(569,750),(545,745),(510,734),(470,721),(430,713),(390,709),(340,707),(300,707),(265,716),(242,726)]
MOUTH=[(517,1230.5),(530,1230),(560,1231),(600,1231.5),(649.5,1231.8),(649.5,1235.2),(600,1235),(560,1234.6),(530,1234),(518,1233)]
SLIT=[(573,756),(585,780),(596,812),(604,845),(606,858),(600,848),(590,816),(579,784)]
def circ(cx,cy,rx,ry,n=40): a=np.linspace(0,2*np.pi,n,endpoint=False); return np.c_[cx+rx*np.cos(a),cy+ry*np.sin(a)]
def clip(p,q):
    from shapely.geometry import Polygon
    g=Polygon(p).buffer(0).intersection(Polygon(q).buffer(0)); g=max(g.geoms,key=lambda a:a.area) if g.geom_type!='Polygon' else g; return np.array(g.exterior.coords)[:-1]
eye=np.r_[sp(UP),sp(LOW)]
def ear():
    """耳: ふち(a..j) → 内がわの点 → 頭へのつけ根。うらは つけ根の輪へ"""
    # 頭がわのつけ根(横の絵で読んだ点)
    fr,_=cast(1,[(518,873),(505,884),(497,900),(492,922),(505,965),(525,1020),(531,1060),(541,1095),(560,1115),(590,1123)]); rim=np.array([T3[k] for k in 'abcdefghij'])
    bk,_=cast(1,[(518,873),(552,866),(590,872),(622,905),(650,945),(664,1000),(660,1055),(640,1098),(612,1119),(590,1123)],off=-.3)
    n=44; R_=sp(rim,n//10+1)[:n]; u=np.linspace(0,1,n); cu=lambda q,m:sp(q,8)[np.linspace(0,len(q)*8-1,m).round().astype(int)]
    A=cu(fr,n); B=cu(bk,n)
    IN=np.array([T3[k] for k in ('p13','p12','p11','p21','p31','p41','p42','p43','p44')]); I=cu(IN,n); cen=R_.mean(0)
    rows=[A+(-.4*0)]; 
    for t in (.25,.5,.75,1.): rows.append(A*(1-t)+I*t)
    for t in (.45,.8): rows.append(I*(1-t)+R_*t)
    nr=np.array([.6,.2,.75]); rows.append(R_+nr*.25); out=(R_-cen); out/=np.linalg.norm(out,axis=1,keepdims=True); rows.append(R_+out*.35-nr*.35); rows.append(R_-nr*1.3-out*.4)
    for t in (.3,.6,.85,1.): q=R_-nr*1.6-out*1.0; rows.append(q*(1-t)+B*t)
    G=np.array(rows); m=len(G); V=G.reshape(-1,3); F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(m-1) for j in range(n-1)]; F=np.array(F)
    from scipy.ndimage import gaussian_filter1d as g1
    H_=G.copy(); H_[1:-1]=g1(G,.6,axis=0,mode='nearest')[1:-1]; H_=g1(H_,1.,axis=1,mode='nearest'); return H_.reshape(-1,3),F
def kubi():
    """首: 横の絵の前と後ろの線 → 輪"""
    from scipy.optimize import least_squares
    def onmid(p): s=least_squares(lambda q:proj(C[1],f[1],PP[1],np.array([[0,q[0],q[1]]]))[0]-np.array(p),[-30,-5]).x; return s
    fr=sp([(655,1300),(690,1362),(735,1450),(768,1550),(790,1630),(808,1705)],4); bk=sp([(1095,1110),(1072,1165),(1082,1260),(1112,1355),(1150,1450),(1210,1578)],4); V=[];n=40
    for i,(a,b) in enumerate(zip(fr,bk)):
        a,b=onmid(a),onmid(b); m=(a+b)/2; h=(a-b)/2; hw=np.interp(i/(len(fr)-1),(0,.3,.75,1),(10.4,10.4,10.6,10.9)); t=np.linspace(0,np.pi,n); V+=[np.c_[hw*np.sin(t),m[0]+h[0]*np.cos(t),m[1]+h[1]*np.cos(t)]]
    V=np.array(V); m=len(V); return V.reshape(-1,3),np.array([(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(m-1) for j in range(n-1)])
W=(.97,.97,.98); IR=(.62,.66,.78); BK=(.05,.05,.06); GR=(.55,.58,.68)
def parts():
    o=[]; add=lambda n,p,c,off,step=2.:o.append((n,*poly(p,step,off),c))
    add('white',eye,W,.12); i=clip(circ(423,893,66,64),eye); add('iris',i,IR,.2); add('irisR',clip(circ(423,893,66,64),eye),(.45,.49,.62),.17); add('iris2',clip(circ(423,893,58,57),eye),IR,.24); add('pupil',circ(424,893,15,15,24),BK,.3); add('lash',np.r_[LT,sp(UP)[::-1]],BK,.55); add('lash2',LINE2,BK,.35); add('low',LOWL,BK,.35)
    for q in ([(279,884),(290,879),(293,891),(280,890)],[(291,900),(300,894),(304,905),(291,902)],[(312,926),(317,912),(320,926)],[(323,937),(335,928),(336,938)]): add('lowt',q,BK,.3,1.5)
    add('brow',BROW,GR,.45); add('mouth',MOUTH,BK,.35,1.5); add('slit',SLIT,(.35,.33,.36),.3,1.5); return o
if __name__=='__main__':
    X,F=K.mesh(r); from egaku import *
    P=[]; add=lambda V,F_,c,*a:(P.append((V,F_,c,*a)),P.append((V*[-1,1,1],np.asarray(F_)[:,::-1],c,*a)))
    G=(.88,.88,.90); add(X,F,G); add(*kubi(),G,False,True); E=ear(); add(E[0],E[1],G,False,True); [add(V,t,c,n in('lash','lash2','low','lowt','pupil','mouth')) for n,V,t,c in parts()]
    nb=json.load(open('kubi.json')) if 0 else None
    np.save('/tmp/none.npy',0); SZ={'S':(1,1404),'F':(0,1332),'Q':(2,1179)}; rows=[]
    for v in 'SFQ':
        i,w=SZ[v]; rt,up,fw=rot(C[i][0],C[i][1]); T=np.array(C[i][3:6]); pf=lambda V:(proj(C[i],f[i],PP[i],V),(V-T)@fw); a=cv2.imread({'F':'atama1.png','S':'atama0.png','Q':'atama2.png'}[v]); im,ms=render(P,w,1725,pf,fw,up,ss=2); rows.append(cv2.vconcat([a,im,cv2.addWeighted(a,.5,im,.5,0)]))
    o=cv2.hconcat(rows); cv2.imwrite('/tmp/k3_full.png',o); cv2.imwrite('/tmp/k3.png',cv2.resize(o[1725:],None,fx=.48,fy=.48,interpolation=cv2.INTER_AREA))
