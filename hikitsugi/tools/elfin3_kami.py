# 後ろ髪: elfin3_tab.py の線の表 + 実測の奥行き → 束の面。色は 束ごとに 明るい所・影・細い線を 計算で描く
from elfin3_tab import *
from scipy.ndimage import gaussian_filter1d as gf1,gaussian_filter as gf2
T_=n.prim('Hair_Back','hairw')
for c in np.unique(T_['L']):       # 古い後ろ髪だけ 外す
    q=T_['L']==c;P=T_['a']['POSITION'][q]
    if P[:,2].min()<-.075 and P[:,1].min()<1.25 and c!=24:T_['keep'][q]=0
HK=[(1.36,{'head':1}),(1.20,{'head':.55,'hair1':.45}),(1.02,{'hair1':1}),(.80,{'hair2':1}),(.55,{'hair3':1}),(.3,{'hair3':1})]
PAL=np.array([(140,120,128),(176,155,162),(207,190,193),(226,212,213),(240,230,230),(252,247,246)],float);PX_=np.array([0,.22,.48,.68,.86,1.])
def iroe(p):p=np.clip(p,0,1);return lin(np.stack([np.interp(p,PX_,PAL[:,k]) for k in range(3)],-1))
PN_=[None];LN_=[None]      # 細い線の こさを ためる(頂点の透明度に入れて, 遠くで なめらかに消す)
def hiku(p,e):e=np.broadcast_to(e,p.shape);LN_[0]=e+0. if LN_[0] is None or LN_[0].shape!=p.shape else LN_[0]+e;return p-e
def addh(P,N,p,W,F):
    o=len(T_['a']['POSITION']);addw(T_,P,N,iroe(p),W,F);l=LN_[0];LN_[0]=None
    PN_[0]=p
    if l is None:return
    if l.shape[0]<P.shape[0]:l=np.r_[np.repeat(l[:1],P.shape[0]-l.shape[0],0),l]
    if l.shape==P.shape[:2]:PN_[0]=p+l*.8
    if l.shape==P.shape[:2]:T_['a']['COLOR_0'][o:,3]=np.round(255*(1-.35*np.clip(l/.62,0,1))).reshape(-1)
JN=[0];BAN=[]
def KAGE(X,Z,mae):      # 後ろの絵(135・180・225度)で読んだ 帽子の影の はし
    X=np.asarray(X);w=ss(-.13,-.05,Z);return (1-w)*(np.interp(X,[-.24,-.154,-.063,.066,.195,.26],[1.215,1.185,1.143,1.112,1.122,1.14])+.004*np.sin(X*60)+.004*np.abs(np.sin(X*110)))+w*mae
def cur(p,m,t=None):p=np.array(p,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];return CubicSpline(s,p)(np.linspace(0,s[-1],m) if t is None else t*s[-1])
def neko(P,k=11):
    if YK[0]:
        a=P[0];b=np.stack([a[:,0]*.35,np.full(len(a),1.450+JN[0]*.0005),.010+a[:,2]*.15],1);t=np.linspace(0,1,k+1)[1:][::-1][:,None,None];ta=P[0]-P[3];ta/=np.linalg.norm(ta,axis=1,keepdims=True)+1e-9;L_=np.linalg.norm(b-a,axis=1)[:,None];c1=a+ta*L_*.42;c2=b+(a-b)*np.array((.45,.06,.45));return np.r_[a*(1-t)**3+3*c1*t*(1-t)**2+3*c2*t*t*(1-t)+b*t**3,P],k
           # はじまりの列から 上へ: 後頭部にそって 帽子の中へ
    a=P[0];ta=(P[0]-P[2]);ta/=np.linalg.norm(ta,axis=1,keepdims=True)+1e-9;b=np.stack([a[:,0]*.62+.003,np.full(len(a),1.455)-.25*a[:,0]**2,np.full(len(a),-.092)+.9*np.abs(a[:,0])**1.5],1);h=(b[:,1]-a[:,1])[:,None];c1=a+ta*h*.45;c2=b+np.array((0,-.09,-.030));t=np.linspace(0,1,k+1)[1:][::-1][:,None,None];return np.r_[a*(1-t)**3+3*c1*t*(1-t)**2+3*c2*t*t*(1-t)+b*t**3,P],k
_S=np.load('kami_men.npz')['S'];_f=[PchipInterpolator(_S[:,0],_S[:,c]) for c in range(1,6)]
_ye=np.array([1.26,1.30,1.34,1.367,1.395,1.431,1.452]);_g=[PchipInterpolator(np.r_[_S[:,0],_ye],np.r_[_S[:,c],e_]) for c,e_ in((1,-np.array([.158,.140,.125,.116,.104,.082,.045])),(2,np.array([.158,.140,.125,.116,.104,.082,.045])),(3,[-.196,-.180,-.150,-.115,-.080,-.028,.0]),(4,[-.075,-.055,-.040,-.030,-.015,.0,.010]),(5,[2.2]*7))]      # 頭の横まで のばした面(横の絵の 後ろの輪かく)
YK=[0]
def tuchi(me,u,v):       # 画素の向きから見て 髪の土台の面に 当たる奥行き
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));y=(YY[me.i]-v)*MM-OF[1];yc=np.clip(y,_S[0,0],_S[-1,0]);E0,E1,zc,ze,pw=[g(yc) for g in _f];r=np.full(u.shape,np.nan);ds=np.arange(.60,-.20,-.004)
    for d in ds:
        P=me.p(u,v,np.full(u.shape,d));x=P[...,0];E=np.where(x>0,E1,-E0);z=zc+(ze-zc)*np.minimum(1,np.abs(x)/E)**(pw+1.0*ss(1.15,1.0,yc));ok=np.isnan(r)&(np.abs(x)<E)&(P[...,2]>z)&(P[...,2]<(-.02 if abs(np.sin(me.r))>.9 else ze+.03));r[ok]=d+.002
    return r
def tate(me,TAB,D,ro=np.random.default_rng(7),sou=.0045,arch=.13,urano=True,hiro=1.0,m=46,C=17,dmin=None,kata=None,kage=True,cap=None,koi=1.,men=True,yure=.016,saki=False,moguru=0,dfix=None,yokom=0):
    own=np.zeros(me.d.shape,int)-1;LR=[]
    for j,(nm,l,r,k) in enumerate(TAB):
        L,R=cur(l,m),cur(r,m);ne_=(min(l[0][1],r[0][1])>245) and (kata is None or nm in('LSr','RSr'));c_=(L+R)/2;w_=(.10+.90*ss(0,.17,np.linspace(0,1,m)))[:,None] if ne_ else 1.;L,R=c_+(L-c_)*w_,c_+(R-c_)*w_;LR.append((L,R));cv2.fillPoly(own_:=np.zeros(own.shape,'u1'),[np.r_[L,R[::-1]].round().astype(int)],1);own[own_>0]=j
    ok=(D>-9)
    for j,(nm,l,r,k) in enumerate(TAB):
        JN[0]=j;L,R=LR[j];ne_=(min(l[0][1],r[0][1])>245) and (kata is None or nm in('LSr','RSr'));BAN.append((len(np.unique(T_['L'])),int(T_['L'].max())+1,nm,me.i+1));c=(L+R)/2;w=np.hypot(*(R-L).T);qs=np.linspace(.12,.88,9);V=np.full((m,9),np.nan)
        for i in range(m):
            for e,q in enumerate(qs):
                u,v=(L[i]*(1-q)+R[i]*q).round().astype(int)
                if 0<=u<720 and 0<=v<960 and own[v,u]==j and ok[v,u]:V[i,e]=D[v,u]
        row=np.array([np.median(x[~np.isnan(x)]) if (~np.isnan(x)).sum()>=2 else np.nan for x in V]);g=~np.isnan(row);t=np.linspace(0,1,m)
        if g.sum()<4:row=np.array([np.median([D[int(np.clip(c[i,1]+b,0,959)),int(np.clip(c[i,0]+a,0,719))] for a in range(-4,5,2) for b in range(-4,5,2)]) for i in range(m)])-.012;g=row>-5
        if not g.any():row=np.array([np.median(me.H[int(np.clip(y,0,959)),max(0,int(a)-6):int(a)+7]) for a,y in c]);row=np.where(row>-5,row,-.2)-.05;g=row>-5
        d0=np.interp(t,t[g],row[g])
        d0=np.where(g,d0,d0-.008*np.minimum(1,np.abs(t[:,None]-t[g][None]).min(1)*8));wt=np.r_[1.];d0=gf1(d0,3.2,mode='nearest')      # かくれている所は 少し奥
        sl=np.zeros(m)
        if dfix:d0=dfix((YY[me.i]-c[:,1])*MM-OF[1],me.p(c[:,0],c[:,1],0*t-.2)[:,0])
        for i in range(m):
            x=V[max(0,i-3):i+4];z=~np.isnan(x)
            if z.sum()>12 and w[i]>6:xx=np.broadcast_to(qs-.5,x.shape)[z];sl[i]=np.clip(np.polyfit(xx,x[z],1)[0],-.8*w[i]*MM,.8*w[i]*MM)
        sl=gf1(sl,4,mode='nearest')
        if men:
            b=tuchi(me,np.stack([L[:,0]*.85+R[:,0]*.15,c[:,0],R[:,0]*.85+L[:,0]*.15],1),np.stack([L[:,1]*.85+R[:,1]*.15,c[:,1],R[:,1]*.85+L[:,1]*.15],1));b0=np.nanmedian(np.where(np.isnan(b),np.nanmin(b,axis=1,keepdims=True) if np.isfinite(b).any() else np.nan,b),axis=1);g_=np.isfinite(b0)
            if g_.any():b0=np.interp(t,t[g_],b0[g_]);b0=gf1(b0,2.5,mode='nearest');s2=np.where(np.isfinite(b[:,2]-b[:,0]),b[:,2]-b[:,0],0)/.7;s2=gf1(np.clip(s2,-1.0*w*MM,1.0*w*MM),4,mode='nearest');d0=b0+gf1(np.clip(d0-b0,-yure,yure),3,mode='nearest')*(1-ss(.0,.0001,0)*0);sl=s2
        C=11 if w.max()*MM<.024 else 17 if w.max()*MM<.040 else 23;s=np.linspace(-1,1,C);s=np.sign(s)*np.abs(s)**.85;q=(s+1)/2;lay=j/len(TAB)*sou*2-(.017 if arch>.3 else 0);W=w*MM
        bul=arch*W[:,None]*(1-np.abs(s)**2.6)*np.minimum(1,W[:,None]/.006);u=L[:,None,0]*(1-q)+R[:,None,0]*q;v=L[:,None,1]*(1-q)+R[:,None,1]*q;d=d0[:,None]+sl[:,None]*(q-.5)+bul+lay-arch*W[:,None]*.5;d=d-(.014*(1-ss(0,.15,t[:,None])) if ne_ else 0);d=np.minimum(d,cap((YY[me.i]-v)*MM-OF[1])+lay+bul) if cap else d;P=me.p(u,v,d)
        if moguru:      # 後ろの面にある所は 後ろの束の 下へ もぐる
            yk=np.clip(P[...,1],_S[0,0],_S[-1,0]);d=d-moguru*(1-ss(-.005,.035,P[...,2]-_f[3](yk)))*ss(1.24,1.12,P[...,1]);P=me.p(u,v,d);yk=np.clip(P[...,1],_S[0,0],_S[-1,0]);E0,E1,zc,ze,pw=[g(yk) for g in _f];E=np.where(P[...,0]>0,E1,-E0);zs=zc+(ze-zc)*np.minimum(1,np.abs(P[...,0])/E)**pw;P[...,2]=np.where((np.abs(P[...,0])<E),np.maximum(P[...,2],zs+.006+.5*(bul+lay)),P[...,2])
        if yokom:       # 横の束: 髪の面を 外へ 2.2cm・前へ 2cm ずらした面。横からは一番外, 後ろからは 後ろの束の下
            z_=u*0+me.p(u,v,u*0)[...,2];yk=np.clip((YY[me.i]-v)*MM-OF[1],_S[0,0],1.452);E0,E1,zc,ze,pw=[g(yk) for g in _g];E=E1 if yokom>0 else -E0;ue=ss(1.12,1.24,yk);xs_=E*np.clip((z_-.020*(1-ue)-zc)/np.maximum(ze-zc,.02),0,1)**(1/pw);xn=np.minimum(xs_+.022*(1-ue)+.004*ue,E*np.interp(yk,[.40,.50,.62,1.10,1.22],[.48,.64,.92,.95,1.0]))+(bul+lay)*.8;xn=xn-(.052*ss(1.06,1.20,yk) if nm[0]=='Y' else -.004);xn=np.maximum(xn,np.interp(yk,[.40,.60,.80,1.0],[.13,.17,.15,.0])+(bul+lay)*.8);xn=gf2(xn,(2.5,1.),mode='nearest');P=me.p(u,v,xn);zs=zc+(ze-zc)*np.minimum(1,np.abs(P[...,0])/(E+.045*ss(.95,1.10,yk)))**pw;P[...,2]=np.maximum(P[...,2],zs+(.012+(bul+lay)*.4)*(1-ue));YK[0]=1
        else:YK[0]=0
        P=kata(P,nm) if kata else P;P,ex=neko(P) if min(l[0][1],r[0][1])<=245 else (P,0);N=n.gn(P);f=me.muki();fo=nz(np.stack([P[...,0],0*P[...,0],P[...,2]+(.01 if kata else .06)],-1)) if (kata or yokom) else f;N=(N*np.sign((N*fo).sum()+1e-9)) if (kata or yokom) else np.where((N*fo).sum(-1,keepdims=True)<0,-N,N)
        if ex:bul=np.r_[np.repeat(bul[:1],ex,0),bul];W=np.r_[np.repeat(W[:1],ex),W]
        # 色
        T=np.gradient(gf1(c,2,axis=0),axis=0);an=np.unwrap(np.arctan2(T[:,1],T[:,0]));ka=gf1(np.gradient(an),2.5);ka/=max(.02,np.abs(ka).max());sg=-np.sign(ka)*0+ka        # +: 右へ曲がる
        ph=ro.uniform(0,6);tt=t[:,None];p=.75+(k-1)*2.2+0*s
        p=p*np.ones((m,1))-.37*ss(.22,.34,s[None]*-np.sign(ka)[:,None]+.55*(np.minimum(1,np.abs(ka)*1.8)[:,None]-1))          # 曲がりの 内がわに 影
        Wm=W[-m:];_wl=np.clip(.0018/np.maximum(Wm,.003),.035,.22)[:,None]*2;p=hiku(p,.80*ss(1-_wl*1.35,1-_wl*.6,np.abs(s)[None])*ss(.02,.10,tt))
        p=p-.20*ss(.66,.97,np.abs(s)[None])*ss(.02,.12,tt)*(1-.5*ss(.85,1.,tt))
        nl=1 if W.max()<.03 else 3
        for e in range(nl):      # 細い線
            s0=ro.uniform(-.7,.7);a,b=sorted(ro.uniform(0,1,2));b=max(b,a+.35);cen=s0+.10*np.sin(tt*5+ph+e);p=hiku(p,.32*np.exp(-((s-cen)/np.clip(.0012/np.maximum(Wm,.004),.05,.14)[:,None])**2)*ss(a-.05,a+.08,tt)*(1-ss(b-.10,b+.05,tt)))
        for e in range(1 if W.max()<.03 else 2):      # つや: ふくらんだ所に 斜めに切れた 光
            h=(np.argmax(W)/m+ro.uniform(-.12,.10)) if e==0 else ro.uniform(.45,.75);sc=ro.uniform(-.35,.25);z=tt-h-.05*np.sin(s*7+ph)-.04*s;p+=(.27 if e==0 else .17)*(1-ss(.058,.080,np.abs(z)+.05*np.abs(s-sc)))*ss(-.62,-.45,s-sc*.3)*(1-ss(.35,.54,s-sc*.3))
        p-=.10*ss(.80,1.,tt)
        if ex:p=np.r_[np.repeat(p[:1],ex,0),p]
        mm_=len(P);p-=(.34*ss(-.0030,.0030,P[...,1]-KAGE(P[...,0],P[...,2],1.247+.006*np.sin(P[...,0]*52+1)+.005*np.abs(np.sin(P[...,0]*121)))) if kage else .26*ss(1.392,1.425,P[...,1]-.10*P[...,0]))
        if yokom:p=p-.22*ss(.45,.85,-N[-p.shape[0]:,:,2])*ss(1.18,1.05,P[...,1])
        # 裏と ふち
        cb_=np.linspace(0,C-1,5 if C==11 else 7).round().astype(int)
        F=n.grid(mm_,C)
        if saki:       # 横の束は 髪の面の はしより 前だけ 残す(後ろの すき間から 見えないように)
            yk=np.clip(P[...,1],_S[0,0],_S[-1,0]);oku_=(P[...,2]<_f[3](yk)+.012)&(P[...,1]<1.10);bad=oku_.reshape(-1);F=F[~bad[F].all(1)];Fb=n.grid(mm_,5 if C==11 else 7);bb=oku_[:,cb_].reshape(-1);Fb=Fb[~bb[Fb].all(1)]
        else:Fb=n.grid(mm_,5 if C==11 else 7)
        o0=len(T_['a']['POSITION']);WT=wy(P[...,1],HK);addh(P,N,p,WT,F)
        cb=np.linspace(0,C-1,5 if C==11 else 7).round().astype(int);th=np.minimum(.004,W*.16)[:,None]*(1-np.abs(s[cb])**4);Pb=P[:,cb]-(N[:,cb] if (kata or yokom) else f)*(bul[:,cb]*.55+th+(.0012*(1-np.abs(s[cb])**6) if (kata or yokom) else 0))[...,None]
        Pb[:,[0,-1]]=P[:,[0,-1]];addw(T_,Pb,-N[:,cb],iroe(np.clip(PN_[0][:,::-1][:,cb]*.94+(.26*ss(1.165,1.235,Pb[...,1]) if kage else 0)*ss(.09,.15,np.abs(Pb[...,0]))-(.08*ss(1.08,1.20,Pb[...,1])*(1-ss(.09,.15,np.abs(Pb[...,0]))) if kage else 0)+(.10 if kata is None else 0)*ss(.10,.16,np.abs(Pb[...,0])),0,1)),wy(Pb[...,1],HK),Fb)
    return own
O0_=len(T_['a']['POSITION']);me=Me(180);x_=cv2.imread('/tmp/kf_elfin/%03d.png'%(me.i+1))[...,::-1];from hakari import iro as iro_
D=np.where((me.w>.3)&(np.abs(me.d-cv2.medianBlur(me.d,5))<.012),me.d,-10.);D[(me.d>me.H+.03)|(me.d<.09)]=-10
D[cv2.erode((iro_(x_)==5).astype('u1'),np.ones((3,3)))==0]=-10
own=tate(me,TB,D,arch=.34,sou=.012)
# 下じき: 髪の見える所だけの なめらかな面(穴は あけたまま)。束の すき間から 向こうが見えないように
def shita(me,D,mask,oku=.020,st=5,p0=.20):
    w=(D>-9)&mask;Df=np.where(w,D,0.);s=14;num=cv2.GaussianBlur(Df.astype('f4'),(0,0),s);den=cv2.GaussianBlur(w.astype('f4'),(0,0),s);Z=num/np.maximum(den,1e-4)-oku;gy,gx=np.arange(200,760,st),np.arange(80,680,st);U,V=np.meshgrid(gx,gy);sd=cv2.distanceTransform(mask.astype('u1'),cv2.DIST_L2,5)-cv2.distanceTransform(1-mask.astype('u1'),cv2.DIST_L2,5);sd=cv2.GaussianBlur(sd,(0,0),2.5);gyy,gxx=np.gradient(sd);S_=sd[V,U];e=(S_<0)&(S_>-st*1.45);Uf=U+np.where(e,-S_*gxx[V,U],0);Vf=V+np.where(e,-S_*gyy[V,U],0);P=me.p(Uf,Vf,Z[V,U]);M_=((S_>-st*1.45)&(den[V,U]>.02));ix=np.arange(U.size).reshape(U.shape);q=M_[:-1,:-1]&M_[1:,:-1]&M_[:-1,1:]&M_[1:,1:];a,b,c,d=ix[:-1,:-1][q],ix[:-1,1:][q],ix[1:,:-1][q],ix[1:,1:][q];F=np.r_[np.stack([a,b,c],1),np.stack([b,d,c],1)];us=np.unique(F);rm=np.full(U.size,-1);rm[us]=np.arange(len(us));N=n.gn(P);f=me.muki();N=np.where((N*f).sum(-1,keepdims=True)<0,-N,N);p=p0+.12+.05*np.sin(U*.16+np.sin(V*.03)*2)-.10*ss(1.17,1.23,P[...,1])
    for sg,k in((1,0),(-1,.10)):addw(T_,(P-f*(0 if sg>0 else .003)).reshape(-1,3)[us],(N*sg).reshape(-1,3)[us],iroe(p+k).reshape(-1,3)[us],wy(P[...,1].reshape(-1)[us],HK),rm[F])
def cw(p,w,s=1.):       # まん中の線と幅 → 左の線・右の線
    p=np.array(p,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];t/=t[-1];q=np.linspace(0,1,14);c=CubicSpline(t,p)(q);T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N_=np.stack([T[:,1],-T[:,0]],1);h=(PchipInterpolator(np.linspace(0,1,len(w)),w)(q)*s/2)[:,None];A_,B_=c+N_*h,c-N_*h;return ([tuple(x) for x in A_],[tuple(x) for x in B_]) if A_[:,0].mean()<B_[:,0].mean() else ([tuple(x) for x in B_],[tuple(x) for x in A_])
exec("import re\n"+re.search(r"URr=\[.*?\nURl=\[.*?\)\]\)\]\n",open('elfin_kami2.py').read(),re.S).group(0)) if 0 else None
hm=(np.isin(iro_(x_),(5,))&me.m).astype('u1');hm=cv2.morphologyEx(hm,cv2.MORPH_CLOSE,np.ones((5,5)));hm[own>=0]=1;import scipy.ndimage as ND_;_fh=ND_.binary_fill_holes(hm);_l,_k=ND_.label(_fh&(hm==0));_sz=ND_.sum(np.ones(_l.shape),_l,range(1,_k+1))
for _q in range(_k):
    if _sz[_q]<900:hm[_l==_q+1]=1      # 小さな すき間は ふさぐ(大きい すき間は 手本どおり)
hm=cv2.erode(hm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)));hm[:int(YY[me.i]-(1.150+OF[1])/MM)]=0;k_=cv2.connectedComponentsWithStats(hm);hm=k_[1]==1+np.argmax(k_[2][1:,4])
if not os.environ.get('NS'):shita(me,D,hm)

for a_,U_ in((225,T225),(135,T135)) if os.environ.get('KA','0')=='1' else ():       # ななめ後ろから 写した束
    m2=Me(a_);xx=cv2.imread('/tmp/kf_elfin/%03d.png'%(m2.i+1))[...,::-1];D2=np.where(m2.w>.25,m2.d,-10.);D2[(m2.d>m2.H+.03)|(m2.d<.05)]=-10;D2[cv2.erode((iro_(xx)==5).astype('u1'),np.ones((3,3)))==0]=-10
    tate(m2,U_,D2,np.random.default_rng(a_),sou=.005)
m0_=Me(0)
# ---- 後ろ頭の 1枚の面: 帽子の下〜耳の高さ。手本は ここが なめらかな 1つのかたまりで 細い線が 数本だけ ----
_m0,_m27=Me(0),Me(270);CZ=-.012
_v0=[113.5,122,135,150,170,200,215,230,245,262];_E=np.array([_m0.p(361-w,v,0.)[0]*-1+.0 for w,v in zip([20,49,58,64,69,73,79,88,99,112],_v0)]);_yv=np.array([_m0.p(361.,v,0.)[1] for v in _v0])
_zf=np.array([_m27.p(x,v,0.)[2] for x,v in zip([380,374,366,360,356,350,352,352,349,344],_v0)]);_o=np.argsort(_yv);EE=PchipInterpolator(_yv[_o],_E[_o]);ZFR=PchipInterpolator(_yv[_o],_zf[_o]);print('後ろ頭: 高さ',_yv.round(3),'はば',_E.round(3),'前のはし z',_zf.round(3))
_KH=lambda t:np.interp(np.abs(t),[0,.3,.6,.80,.92,1],[1.220,1.205,1.200,1.232,1.268,1.292])      # 帽子の影の はし(横は 前が高く 後ろが低い)
def ysue(t):       # 下のはし(とがった毛先の ならび)。t=-1..1(横の前のはし→後ろ→反対)
    k=np.asarray(t)*4.5+.25*np.sin(np.asarray(t)*7);a=np.abs((k%1)-.5)*2;return _KH(t)-.030+.050*a**1.25
def YKA(t):return _KH(t)+.005*np.sin(np.asarray(t)*9+1)+.005*np.abs(np.sin(np.asarray(t)*21))
def men_u(t,y,o=0.):      # 面: t=±1 が 前のはし
    y=np.clip(y,_yv.min(),_yv.max()-1e-4);a=np.asarray(t)*np.pi/2;yk=np.clip(y,1.20,1.452);zc=np.minimum(_g[2](yk),ZFR(y)-.005)-.004;E=EE(y);sx,cx=np.sin(a),np.cos(a);return np.stack([np.sign(sx)*np.abs(sx)**.86*(E+o),y*np.ones_like(a),ZFR(y)+(zc-o-ZFR(y))*np.abs(cx)**.92],-1)
P=T_['a']['POSITION'].astype(float);nf_=len(P);t_=np.linspace(-1,1,221)[None,:];_v=np.linspace(0,1,52)[:,None];_ye=ysue(t_);Y=_yv.max()-.0002-(_yv.max()-_ye)*_v**1.15;Q=np.broadcast_to(t_,Y.shape)
# 下では 束の 外がわまで 広げる
A0=men_u(Q,Y);R=np.hypot(A0[...,0],A0[...,2]-CZ);ang=np.arctan2(A0[...,0],CZ-A0[...,2]);PP=P[O0_:];pa=np.arctan2(PP[:,0],CZ-PP[:,2]);pr=np.hypot(PP[:,0],CZ-PP[:,2]);b_=(PP[:,1]>1.215)&(PP[:,1]<1.275);FG=np.linspace(-2.,2.,121)
EV=np.array([np.percentile(pr[b_&(np.abs(pa-a)<.06)],96) if (b_&(np.abs(pa-a)<.06)).sum()>8 else 0 for a in FG]);EV=gf1(EV,3,mode='nearest')+.004;k_=ss(1.335,1.262,Y)*(1-.0*np.abs(Q));R2=np.clip(np.interp(ang,FG,EV),R*.97,R+.022);R=R*(1-k_)+R2*k_;R=gf2(R,(2,2),mode='nearest')+.002;P_=np.stack([np.sin(ang)*R,Y,CZ-np.cos(ang)*R],-1)
N=n.gn(P_);N=N*np.sign((N*np.stack([P_[...,0],0*Y,P_[...,2]-CZ],-1)).sum());p=.80-.36*ss(-.0016,.0016,Y-KAGE(P_[...,0],P_[...,2],YKA(Q)));ro=np.random.default_rng(21)
for q0,a0,b0,sg in((-.93,.10,.85,.03),(-.78,.25,.98,-.03),(-.60,.05,.80,.04),(-.40,.35,1.,-.03),(-.2,.2,.75,.03),(0.02,.4,1.,-.03),(.2,.2,.8,.03),(.42,.35,1.,.03),(.62,.05,.8,-.04),(.80,.3,.98,.03),(.93,.1,.85,-.03)):cx_=q0*(.90+.10*_v)+sg*np.sin(_v*3);p=hiku(p,.40*np.exp(-((Q-cx_)/.0050)**2)*ss(a0-.05,a0+.12,_v)*(1-ss(b0-.2,b0+.02,_v)))
p-=.04*ss(-.1,.3,np.sin(Q*27+2*np.sin(_v*2)));p-=.25*np.exp(-((Y-_ye)/.0014)**2)*ss(.3,.8,_v)
WT=np.repeat(n.W({'head':1},1),P_.shape[0]*P_.shape[1],0);_FF=n.grid(52,221)
# 面の下に かくれる 束の上がわを 切り取る
from scipy.spatial import cKDTree
def t_of(X):       # 点 → いちばん近い t
    TT=np.linspace(-1,1,181);H=np.linspace(1.215,_yv.max()-.001,40);G=men_u(*np.meshgrid(TT,H)).reshape(-1,3);G=np.concatenate([G]);_,i=cKDTree(G*np.array((1,.6,1))).query(X*np.array((1,.6,1)));return np.tile(TT,40)[i]
_fa=np.arctan2(P[:,0],CZ-P[:,2]);_fr=np.hypot(P[:,0],CZ-P[:,2]);_ol=np.argsort(ang[-1]);RL_=np.interp(_fa,ang[-1][_ol],R[-1][_ol]);from scipy.interpolate import LinearNDInterpolator as _LNR;_rl=_LNR(np.stack([ang.ravel()*.2,Y.ravel()],1),R.ravel())(np.stack([_fa*.2,P[:,1]],1));RL_=np.where(np.isfinite(_rl),_rl,RL_);tt_=t_of(P);w_=ss(-.085,-.004,P[:,1]-ysue(tt_))*(np.abs(_fa)<1.95);w_[:O0_]=0      # 面のはしへ なめらかに もぐる
RN_=np.where(_fr>RL_-.004,_fr*(1-w_)+(RL_-.004)*w_,_fr);P[:,0]*=RN_/np.maximum(_fr,1e-6);P[:,2]=CZ+(P[:,2]-CZ)*RN_/np.maximum(_fr,1e-6);T_['a']['POSITION'][:]=P.astype('f4')
up=(P[:,1]>ysue(tt_)+.060)&(P[:,2]<ZFR(np.clip(P[:,1],_yv.min(),_yv.max()-1e-4))+.03);up[:O0_]=False
I_=np.asarray(T_['I']).reshape(-1,3);kill=up[I_].all(1);T_['I']=I_[~kill];print('切り取った三角',int(kill.sum()))
US0=len(T_['a']['POSITION']);addh(P_,N,p,WT,_FF);P2=(P_-N*.003)[::3,::4];addw(T_,P2,-N[::3,::4],iroe(p[::3,::4]-.06),WT[:P2.shape[0]*P2.shape[1]],n.grid(*P2.shape[:2]))
US1=len(T_['a']['POSITION'])

# ---- 横から見える束(elfin3_yoko.py の表): 髪の かたまりの面に のせる ----
from elfin3_yoko import *
_yo=np.array([.36,.45,.55,.65,.75,.85,.95,1.05,1.15,1.20,1.23,1.26,1.30,1.36,1.40]);_lo=_yo<1.19
_EY=[PchipInterpolator(_yo,np.where(_lo,np.interp(_yo,_S[:,0],q_),EE(np.clip(_yo,_yv.min(),1.45)))) for q_ in(-_S[:,1],_S[:,2])];_yu=[1.05,1.10,1.123,1.155,1.188,1.224,1.26,1.30,1.36,1.40];_eu=np.array([.282,.284,.280,.254,.222,.190,.165,.146,.131,.118])      # 肩の上: 正面の絵の 外のはしから
_EY=[(lambda q_,k_:(lambda y:np.where(np.asarray(y)>1.05,PchipInterpolator(_yu,_eu*k_)(np.clip(y,1.05,1.40)),q_(np.clip(y,.36,1.05)))))(q_,k_) for q_,k_ in zip(_EY,(.96,1.0))]
_ZC=PchipInterpolator(_yo,np.array([_g[2](np.clip(v,_S[0,0],1.45)) for v in _yo]));_ZE=PchipInterpolator(_yo,np.where(_lo,np.interp(_yo,_S[:,0],_S[:,4]),ZFR(np.clip(_yo,_yv.min(),1.45))))
print('横の面: 高さ/はば右/はば左/後ろ/前');print(np.stack([_yo,_EY[0](_yo),_EY[1](_yo),_ZC(_yo),_ZE(_yo)]).round(3))
SB=np.r_[-1,-.965,-.90,-.80,-.66,-.50,-.32,-.12];SB=np.r_[SB,-SB[::-1]]
def nuru2(P,N,g,W,bul,k0,nk,m,ro,kh=None,ura=.18):      # 束1つの 色ぬり: ふちの細い線・中の細い線・片がわの影・帽子の影 + 裏
    C=P.shape[1];t=np.linspace(0,1,m)[:,None];ph=ro.uniform(0,6);k0=k0*1.02-.04;p=k0-(.32 if k0>.55 else .08)*(1-ss(.0,.50,t))-.05*ss(.8,1,t)+0*P[...,0];wl=np.clip(.0017/np.maximum(W,.003),.035,.20)[:,None]*2
    p=p-.16*ss(.66,.97,np.abs(SB)[None])*ss(.02,.14,t)*(1-.5*ss(.85,1.,t))*(k0>.5)
    for s_ in(-1,1):p=hiku(p,.82*ss(1-wl*1.35,1-wl*.6,SB[None]*s_)*(1-.5*ss(.92,1.,t))*ss(.02,.14,t))
    for e in range(nk):
        s0=-.6+1.2*(e+.5+ro.uniform(-.3,.3))/nk;a0=ro.uniform(.10,.45);b0=a0+ro.uniform(.30,.50);p=hiku(p,.34*np.exp(-((SB[None]-s0-.10*np.sin(t*4+ph))/np.clip(.0011/np.maximum(W,.004),.05,.14)[:,None])**2)*ss(a0-.06,a0+.06,t)*(1-ss(b0-.14,b0+.04,t)))
    if k0>.85:sg=1 if ro.uniform()<.5 else -1;p-=.24*ss(.10,.16,SB[None]*sg-.30*np.sin(t*5+ph))*ss(.25,.40,t)*(1-ss(.70,.86,t))      # 束の 片がわの うすい影(はっきり)
    if kh is not None:p-=.34*ss(-.003,.003,P[...,1]-kh)
    addh(P,N,p,wy(P[...,1],HK),n.grid(m,C));cb=np.linspace(0,C-1,7).round().astype(int);th=np.minimum(.0030,W*.13)[:,None]*(1-np.abs(SB[cb])**4);Pb=P[:,cb]-g[:,cb]*(bul[:,cb]*.6+th)[...,None];Pb[:,[0,-1]]=P[:,[0,-1]];addw(T_,Pb,-N[:,cb],iroe(np.clip(np.minimum(PN_[0][:,cb]-ura,.80-ura),.05,1)),wy(Pb[...,1],HK),n.grid(m,7))
_UT=T_['a']['POSITION'][O0_:US0].astype(float);_UK=cKDTree(_UT[:,:2])
def ushiro(x,y,z):      # 正面用の束は 後ろの束の面より 必ず 内がわ(後ろから見て はみ出さない)
    q=_UK.query_ball_point(np.stack([x.ravel(),y.ravel()],1),.018);lim=np.array([_UT[i,2].min() if len(i)>2 else -9. for i in q]).reshape(x.shape);from scipy.ndimage import maximum_filter1d as mx1;d=np.where(lim>-8,np.maximum(lim+.026-z,0),0).max(1);return z+gf1(mx1(d,7,mode='nearest'),4.5,mode='nearest')[:,None]
def shomen(TAB,zf,m=64,dl=.0019,ro=np.random.default_rng(6)):      # 正面の絵の束: z は 高さで決めた面
    me=m0_;q=(SB+1)/2
    for j,(nm,l,r,k0,nk) in enumerate(TAB):
        if nm[0] in 'lr' and (l[0][0]>195 and nm[0]=='l' or nm[0]=='r' and l[0][0]<515):      # マントの後ろへ 根元を のばす(ななめから見た時 とぎれないように)
            ex=lambda c:[(c[0][0]+(c[0][0]-c[1][0])*1.7,c[0][1]+(c[0][1]-c[1][1])*1.7)]+list(c);l,r=ex(l),ex(r)
        L,R=cur(l,m),cur(r,m);u=L[:,None,0]*(1-q)+R[:,None,0]*q;v=L[:,None,1]*(1-q)+R[:,None,1]*q;W=gf1(np.hypot(*(R-L).T)*MM,1.2,mode='nearest');P=me.p(u,v,0*u);t=np.linspace(0,1,m)[:,None];bul=np.minimum(.10*W,.0035)[:,None]*(1-np.abs(SB)**2.2);P[...,2]=zf(P[...,1],np.abs(P[...,0]),t)+dl*(j%18)+bul;P[...,2]=ushiro(P[...,0],P[...,1],gf2(P[...,2],(3,1),mode='nearest'));g=nz(np.stack([.30*np.sign(P[...,0]),0*u,1+0*u],-1));N=n.gn(P);N=N*np.sign((N*g).sum());N=nz(N*.6+g*.4);nuru2(P,N,g,W,bul,k0,nk,m,ro)
def yoko(sd,YT,mir=None,m=64,lay0=.004,dl=.0011,ro=np.random.default_rng(4)):      # sd=-1: 体の右(270°) / +1: 体の左(90°)
    me=Me(270 if sd<0 else 90);q=(SB+1)/2;C=len(SB)
    for j,(nm,l,r,k0,nk) in enumerate(YT):
        l,r=(l,r) if mir is None else ([mir(*p) for p in l],[mir(*p) for p in r]);L,R=cur(l,m),cur(r,m);u=L[:,None,0]*(1-q)+R[:,None,0]*q;v=L[:,None,1]*(1-q)+R[:,None,1]*q;W=gf1(np.hypot(*(R-L).T)*MM,1.2,mode='nearest');B_=me.p(u,v,0*u);y,z=B_[...,1],B_[...,2];yc=np.clip(y,.37,1.40);E=(_EY[0] if sd<0 else _EY[1])(yc);zc,ze=_ZC(yc)+.004,_ZE(yc);c=np.clip((ze-z)/np.maximum(ze-zc,.03),-1,1);x=E*(1-np.clip(c*.985,0,1)**3.4)**(1/3.4);x=np.where(c<0,E*(1-.10*np.abs(c)**2),x);x=np.maximum(x,E*.66)*np.interp(y,[.4,.6,.8,1.0,1.15,1.3],[.78,.86,.90,.93,.93,.96]);yb=np.clip(y,_S[0,0],_S[-1,0]);z0_,z1_,pw_=_f[2](yb),_f[3](yb),_f[4](yb)+1.0*ss(1.15,1.0,yb);qm=np.clip((z-.016-z0_)/np.maximum(z1_-z0_,.03),.0,1)**(1/pw_);x=gf2(x,(4,3),mode='nearest');x=gf2(x,(3,2),mode='nearest')
        zs_=z0_+(z1_-z0_)*np.clip(np.abs(x)/E,0,1)**pw_+.012;zs_=np.where(y>1.18,np.minimum(zs_,ze+.0),zs_);bad=zs_-z      # うしろの束の面より 後ろへは 出さない
        if (bad>.004).mean()>.55 and nm!='S0':continue
        B_[...,2]=z=gf2(zs_-.010+np.log1p(np.exp(np.clip((z-zs_+.010)/.010,-30,30)))*.010,(2,1),mode='nearest')
        t=np.linspace(0,1,m)[:,None];tip=ss(.72,1.,t);bul=np.minimum(.10*W,.0045)[:,None]*(1-np.abs(SB)**2.2);o=lay0+dl*(j-len(YT)+1)+bul+.004*tip-.010*(1-ss(0,.12,t));P=B_.copy();P[...,0]=sd*(x+o)
        N=n.gn(P);g=np.stack([sd*np.ones_like(z),0*z,.35*np.clip((z-(ze+zc)/2)/.12,-1,1)],-1);g=nz(g);N=N*np.sign((N*g).sum());N=nz(N*.6+g*.4)
        tk=np.clip(np.abs(1-.30*(np.clip(c,0,1))**1.6),0,1);nuru2(P,N,g,W,bul,k0,nk,m,ro,_KH(tk),.52)
if os.environ.get('NY'):YT=YT[:0]
if os.environ.get('NM'):YM=YM[:0];YK_=YK_[:0]
yoko(-1,YT);_d9=DX[Me(90).i]+DX[Me(270).i]
yoko(1,YT,mir=lambda x,y:(720-x+_d9,y+8*float(np.clip((y-400)/80,0,1))))
shomen(YN,lambda y,x,t:_ZE(np.clip(y,.37,1.4))-.060-.10*(.30-np.clip(x,0,.3))*0,dl=.0024)
shomen(YM,lambda y,x,t:_ZE(np.clip(y,.37,1.4))+.010-.05*np.clip(x-.20,0,.4))
shomen(YK_,lambda y,x,t:np.interp(y,[1.10,1.15,1.20,1.25,1.30,1.36],[-.125,-.110,-.075,-.055,-.045,-.050])-.045*(1-np.clip(x/_EY[0](np.clip(y,.37,1.4)),0,1))-.02*(1-ss(0,.2,t)))
if os.environ.get('DBG'):
    P=T_['a']['POSITION'];I_=np.asarray(T_['I']).reshape(-1,3);I_=I_[T_['keep'][I_].all(1)];LL=T_['L'];print('BAN',BAN[:3],len(BAN),'O0',O0_,'US',US0,US1,len(P))
    for px,py in((500,1250),(350,1200),(1160,1200),(230,1250),(1265,1200),(620,1250),(420,1250)):
        x,y=.26-px/3095,1.28-(py-712)/3095;A,B,C=(P[I_[:,k]][:,:2]-np.array((x,y)) for k in range(3));cr=lambda a,b:a[:,0]*b[:,1]-a[:,1]*b[:,0];a,b,c=cr(A,B),cr(B,C),cr(C,A);h=((a>=0)&(b>=0)&(c>=0))|((a<=0)&(b<=0)&(c<=0));J=np.nonzero(h)[0];z=P[I_[J]].mean(1)[:,2];J=J[np.argsort(z)][:5]
        print(px,py,[(int(I_[j][0]),int(LL[I_[j][0]]),round(float(P[I_[j]].mean(0)[2]),3),T_['a']['NORMAL'][I_[j][0]].round(1).tolist()) for j in J])
