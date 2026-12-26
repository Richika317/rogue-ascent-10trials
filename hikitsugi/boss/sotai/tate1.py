# 体の立体: 資料の1段ずつの寸法 → 輪切り → なめらかにつなぐ → 影の輪郭をはかって寸法を直す(くり返し)
import numpy as np, json, cv2
from karada3d import *
from skimage.measure import marching_cubes
H=.7; XS=np.arange(-1.6,214,H); YS=np.arange(62,464.5,H); ZS=np.arange(-42,54,H)
def tab(p,s=0): a=np.interp(YS,[q[0] for q in p],[q[1] for q in p]); return G1(a,s/H) if s else a
def on(a,s=7): return np.interp(YS,Y,fill(a,s))
i0=lambda y:int(round((y-15)*4))
Wt=W.copy(); Wt[(Y>83)&(Y<117.5)]=nan[0]
for y,w in ((84,9.4),(85.5,11.5),(87,14.5),(88.5,18.5),(90,24),(92,30),(95,35),(100,39.5),(106,42),(112,42.8)): Wt[i0(y)]=w
_n=Y<79
Wt[_n]=8.7; ZF[_n]=12.6-(Y[_n]-79)*.05; ZB[_n]=-11.2-(Y[_n]-79)*.42
LIx,LOx=LI.copy(),LO.copy()
smin=lambda a,b,k:(lambda h:np.minimum(a,b)-h*h*k*.25)(np.maximum(k-np.abs(a-b),0)/k)
def sq(x,z,w,zc,df,db,n): 
    d=np.where(z>zc,df,db); r=(np.abs(x/w)**n+np.abs((z-zc)/d)**n+1e-9)**(1/n); return (r-1)*np.minimum(w,(df+db)/2)
def cap(P,a,b,ra,rb,sq_=(1,1,1)):
    q=np.array(sq_,float); a=np.array(a,float)*q; b=np.array(b,float)*q; X=[P[i]*q[i] for i in range(3)]; ab=b-a; t=np.clip(sum((X[i]-a[i])*ab[i] for i in range(3))/(ab@ab),0,1); return np.sqrt(sum((X[i]-a[i]-t*ab[i])**2 for i in range(3)))-(ra+(rb-ra)*t)
def ell(P,c,r): 
    q=np.sqrt(sum(((P[i]-c[i])/r[i])**2 for i in range(3))+1e-9); return (q-1)*min(r)
class T: pass
t=T(); t.W=on(Wt); t.zf=on(ZF); t.zb=on(ZB)
Ll=LI.copy(); Lo=LO.copy(); k=Y<246; Ll[k]=np.nan; Lo[k]=np.nan
t.li=on(Ll); t.lo=on(Lo); t.up=np.zeros(0)
# 胸をのぞいた前の線
t.cf=np.where(YS<150,tab(((62,13.4),(76,12.8),(82,8.6),(88,8.6),(94,10.5),(100,14),(108,19.5),(118,25),(130,30),(140,33.5),(150,35.4)),2),t.zf)
# もも・腰の継ぎ目より上は横からの線が 腰, 下は 脚
AX=np.array([-215,-207.5]) 
def armtab():
    r=[]
    for x in np.arange(44,164,2.):
        v=[]
        for cx,sg in ((CXF,-1),(CXF,1),(CXB,-1),(CXB,1)):
            c=M[int(70*S):int(130*S),int((cx+sg*x)*S)]; q=runs(c); q and v.append((q[0][0]+70,q[0][1]+70))
        r.append((x,*np.mean(v,0)))
    return np.array(r)
A=armtab(); A[A[:,0]<58,2]=np.minimum(A[A[:,0]<58,2],116)
def field(B,arm=True):
    X,Yg,Z=np.meshgrid(XS,YS,ZS,indexing='ij',sparse=True); P=(X,Yg,Z); e=lambda a:a[None,:,None]
    zc=(t.cf*.42+t.zb*.58); cl=lambda c0,s0,a,s: e(tab(a,3))*np.exp(-((X-c0)/s0)**2)
    db=(zc-t.zb); D=e(db)-cl(0,4.5,((62,0),(100,0),(112,1.6),(150,2.2),(185,2.),(196,1.),(206,4.5),(236,7.5),(247,8)),0)+cl(20,10,((62,0),(96,0),(108,1.4),(122,1.2),(130,0)),0)
    DF=e(t.cf-zc)-cl(0,3.2,((62,0),(146,0),(156,.9),(205,.9),(218,0)),0)-cl(26,7,((62,0),(172,0),(188,1.6),(210,1.4),(226,0)),0)
    n=e(tab(((62,2),(84,2),(100,2.5),(130,2.35),(165,2.2),(200,2.25),(240,2.3)),3))
    f=sq(X,Z,e(t.W),e(zc),np.maximum(DF,2),np.maximum(D,2),n); f=np.where(Yg>247,np.maximum(f,(Yg-247)*.9),f)
    # 胸
    br=ell(P,(B[0],B[1],B[2]),(B[3],B[4],B[5])); br2=ell(P,(-B[0],B[1],B[2]),(B[3],B[4],B[5])); br=smin(br,br2,2.2); f=smin(f,br,B[6]); f=smin(f,cap(P,(21,B[7],B[8]),(17.2,B[9],B[10]),5,B[11]),9)
    # 脚
    cx=(t.li+t.lo)/2; w=(t.lo-t.li)/2; zf=np.where(YS<246,np.minimum(t.zf,29),t.zf); zb=np.where(YS<246,np.maximum(t.zb,-34),t.zb); zf=np.where(YS<246,np.interp(YS,(190,215,230,246),(20,24,26.2,zf[min(len(YS)-1,np.searchsorted(YS,246))])),zf); 
    if len(YS)>200: lo_=np.where(YS<249,np.minimum(t.lo,t.W-np.interp(YS,(206,249),(3,.6))),t.lo); cx=(t.li+lo_)/2; w=(lo_-t.li)/2
    zm=(zf+zb)/2; hd=(zf-zb)/2; toe=np.clip((YS-446)/8,0,1); cz=cx[None,:,None]+e(toe)*0
    nl=e(tab(((62,2),(330,2.05),(432,2.1),(452,2.6)),4)); g=sq(X-cz,Z,e(w),e(zm),e(hd),e(hd),nl); g=np.where(Yg<206,np.maximum(g,(206-Yg)*.9),g); g=np.maximum(g,(Yg-461.4)*1.)
    f=smin(f,g,3.2); 
    if arm:
        a=np.interp(XS,A[:,0],(A[:,1]+A[:,2])/2); r=np.interp(XS,A[:,0],(A[:,2]-A[:,1])/2); zc_=np.interp(XS,(44,70,110,150,170),(-8,-7,-5.5,-4.5,-4)); rz=r*np.interp(XS,(44,54,70,110,140,165),(1.28,1.22,1.05,.98,1.0,1.18)); ex=lambda q:q[:,None,None]
        h=(np.sqrt(((Yg-ex(a))/ex(r))**2+((Z-ex(zc_))/ex(rz))**2)-1)*ex(np.minimum(r,rz)); h=np.where(X<44,np.maximum(h,(44-X)*.9),h); h=np.where(X>160,np.maximum(h,(X-160)*.9),h); f=smin(f,h,7); f=smin(f,ell(P,(43,104.2,-8),(15,12.2,14.6)),6)
        hd_=np.minimum.reduce([cap(P,(158,103,-4),(180,102.2,-4),5.0,3.2,(1,1.0,.52)),cap(P,(166,103,-4),(183,101.4,-4.5),5.2,3.6,(1,1.,.42))]); 
        for z0,z1,xe,rr in ((8,10,204.5,2.25),(0,-.5,207.3,2.3),(-8,-10.5,205,2.2),(-15,-18.3,199.5,1.95)): hd_=smin(hd_,smin(cap(P,(180,101.4,z0),(191,100.4,(z0+z1)/2),2.9,2.5),cap(P,(191,100.4,(z0+z1)/2),(xe,100.1,z1),2.5,rr*.86),1.),1.6)
        th=smin(cap(P,(165,104.5,3),(175.5,110,14),4.4,4.0),cap(P,(175.5,110,14),(184.5,116.4,20.5),4.0,2.7),2); f=smin(f,smin(hd_,th,4),5)
    # 資料の影に見える形: さ骨・肩甲骨・おしりの下の線・腰骨・ひざ
    bump=lambda c,r,a:a*np.exp(-sum(((P[i]-c[i])/r[i])**2 for i in range(3)))
    f=f-bump((15,93.5,9),(14,2.6,6),1.0)+bump((0,95.5,12),(3.2,2.6,6),1.6)
    f=f-bump((21,121,-20),(9,9,9),1.5)+bump((21,133,-18),(12,3,8),.9)+bump((0,120,-24),(4,26,8),.8)
    f=f+bump((22,247.5,-28),(15,2.6,10),2.0)
    f=f-bump((23,190,24),(4,12,12),.8)+bump((19,214,28),(9,6,9),.6)
    f=f-bump((17.5,333,14),(6,6,7),1.0)+bump((17.5,343,14),(8,3,7),.6)
    return f
if __name__=='__main__':
    import sys
    B=json.load(open('mune.json')); YT={q:np.interp(YS,Y,q_) for q,q_ in dict(W=fill(Wt,6),zf=fill(ZF,5),zb=fill(ZB,6),li=fill(Ll,6),lo=fill(Lo,6)).items()}; A0=A.copy(); A0[:,1:]=[G1(A0[:,k],1.) for k in (1,2)] if 0 else np.c_[G1(A0[:,1],1.,mode='nearest'),G1(A0[:,2],1.,mode='nearest')]
    for it in range(int(sys.argv[1]) if len(sys.argv)>1 else 8):
        f=field(B); s=f<0; e={}; eA=[]
        body=s[XS<43]; wx=np.array([ (np.where(body[:,j].any(1))[0].max() if body[:,j].any() else 0) for j in range(len(YS))])
        def edge(j,axis,which,mask=None):    # 0 の位置を小数で
            q=f[:,j] if mask is None else np.where(mask[:,None],f[:,j],9); m=q.min(axis=1) if axis==0 else q.min(axis=0); G=XS if axis==0 else ZS; k=np.where(m<0)[0]
            if not len(k): return np.nan
            i=k.max() if which=='hi' else k.min(); o=i+1 if which=='hi' else i-1
            if o<0 or o>=len(G): return G[i]
            return G[i]+(G[o]-G[i])*(m[i]/(m[i]-m[o]))
        for j,y in enumerate(YS):
            pass
        zfm=np.array([edge(j,1,'hi',XS<60) for j in range(len(YS))]); zbm=np.array([edge(j,1,'lo',XS<60) for j in range(len(YS))]); wm=np.array([edge(j,0,'hi') for j in range(len(YS))]); lim=np.array([edge(j,0,'lo') for j in range(len(YS))])
        d=dict(zf=YT['zf']-zfm,zb=YT['zb']-zbm,W=YT['W']-wm,lo=YT['lo']-wm,li=YT['li']-lim); lg=YS>249; tr=((YS>119)&(YS<246))|(YS<82)
        ok=(YS>63)&(YS<460); bz=(YS>96)&(YS<146); sh=(YS>84)&(YS<118)
        print(it,'平均ずれ(画素) 前',np.nanmean(abs(d['zf'][ok])).round(2),'後',np.nanmean(abs(d['zb'][ok])).round(2),'胴の幅',np.nanmean(abs(d['W'][tr])).round(2),'脚の外',np.nanmean(abs(d['lo'][lg&ok])).round(2),'脚の内',np.nanmean(abs(d['li'][lg&ok])).round(2),'| 最大 前',YS[ok][np.nanargmax(abs(d['zf'][ok]))].round(),np.nanmax(abs(d['zf'][ok])).round(1),'後',YS[ok][np.nanargmax(abs(d['zb'][ok]))].round(),np.nanmax(abs(d['zb'][ok])).round(1),'胸',d['zf'][bz][::12].round(1))
        for i,x in enumerate(A[:,0]):
            if x<58: continue
            col=f[np.searchsorted(XS,x)].min(1); k=np.where(col<0)[0]
            if len(k): lo,hi=k.min(),k.max(); a_=YS[lo]-H*col[lo]/(col[lo]-col[lo-1]); b_=YS[hi]+H*col[hi]/(col[hi]-col[hi+1]); eA.append((A0[i,1]-a_,A0[i,2]-b_)); A[i,1:]+=.7*np.array(eA[-1])*(x<158)
        print('   腕 上下',np.abs(eA).mean(0).round(2)); n0=lambda q,m:G1(np.where(m,np.nan_to_num(q),0),1.)
        t.cf+=.8*n0(d['zf'],~bz&(YS<246)); t.zf+=.8*n0(d['zf'],YS>=246); t.zb+=.8*n0(d['zb'],~sh); t.W+=.8*n0(d['W'],tr); t.lo+=.8*n0(d['lo'],lg); t.li+=.8*n0(d['li'],lg)
    V,F,_,_=marching_cubes(np.concatenate([f],0),0,spacing=(H,H,H)); V=V+[XS[0],YS[0],ZS[0]]; V[:,0]=np.where(abs(V[:,0])<.0,0,V[:,0])
    # 細かいざらつきを取る(大きさは変えない)
    from scipy.sparse import csr_matrix,diags
    E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]; E=np.r_[E,E[:,::-1]]; L=csr_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(len(V),)*2); L.data[:]=1; L=diags(1/np.maximum(1,np.asarray(L.sum(1)).ravel()))@L; fx=(abs(V[:,0])<1.2)
    for q in range(16):
        for lam in (.5,-.52): V=V+lam*(L@V-V)
    np.savez('karada.npz',V=V,F=F); print('胴の幅のずれ',[(int(a),round(float(b),1)) for a,b in zip(YS[tr][::5],d['W'][tr][::5])]); print(V.shape,F.shape)
