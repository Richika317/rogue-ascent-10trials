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
JN=[0];BAN=[]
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
        P=me.p(u,v,np.full(u.shape,d));x=P[...,0];E=np.where(x>0,E1,-E0);z=zc+(ze-zc)*np.minimum(1,np.abs(x)/E)**pw;ok=np.isnan(r)&(np.abs(x)<E)&(P[...,2]>z)&(P[...,2]<(-.02 if abs(np.sin(me.r))>.9 else ze+.03));r[ok]=d+.002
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
        C=9 if w.max()*MM<.024 else 13 if w.max()*MM<.040 else 17;s=np.linspace(-1,1,C);s=np.sign(s)*np.abs(s)**.85;q=(s+1)/2;lay=j/len(TAB)*sou*2;W=w*MM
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
        ph=ro.uniform(0,6);tt=t[:,None];p=.70+(k-1)*2.2+0*s
        p=p*np.ones((m,1))-.30*ss(.25,1.,s[None]*-np.sign(ka)[:,None])*np.minimum(1,np.abs(ka)*1.6)[:,None]          # 曲がりの 内がわに 影
        p-=.10*koi*ss(.55,1.,np.abs(s))[None]+.30*ss(.86,1.,np.abs(s))[None]
        nl=1 if W.max()<.03 else 3
        for e in range(nl):      # 細い線
            s0=ro.uniform(-.7,.7);a,b=sorted(ro.uniform(0,1,2));b=max(b,a+.35);cen=s0+.10*np.sin(tt*5+ph+e);p-=.20*(.5+.5*koi)*np.exp(-((s-cen)/.055)**2)*ss(a-.05,a+.08,tt)*(1-ss(b-.10,b+.05,tt))
        for e in range(1 if W.max()<.03 else 2):      # つや: ふくらんだ所に 斜めに切れた 光
            h=(np.argmax(W)/m+ro.uniform(-.12,.10)) if e==0 else ro.uniform(.45,.75);sc=ro.uniform(-.35,.25);z=tt-h-.05*np.sin(s*7+ph)-.04*s;p+=(.34 if e==0 else .20)*np.exp(-(z/.085)**2)*ss(-.75,-.45,s-sc*.3)*(1-ss(.35,.75,s-sc*.3))
        p-=.16*ss(.80,1.,tt)
        if ex:p=np.r_[np.repeat(p[:1],ex,0),p]
        mm_=len(P);p-=(.30*ss(1.165,1.235,P[...,1]) if kage else .26*ss(1.392,1.425,P[...,1]-.10*P[...,0]))
        if yokom:p=p-.22*ss(.45,.85,-N[-p.shape[0]:,:,2])*ss(1.18,1.05,P[...,1])
        # 裏と ふち
        cb_=np.linspace(0,C-1,5 if C==9 else 7).round().astype(int)
        F=n.grid(mm_,C)
        if saki:       # 横の束は 髪の面の はしより 前だけ 残す(後ろの すき間から 見えないように)
            yk=np.clip(P[...,1],_S[0,0],_S[-1,0]);oku_=(P[...,2]<_f[3](yk)+.012)&(P[...,1]<1.10);bad=oku_.reshape(-1);F=F[~bad[F].all(1)];Fb=n.grid(mm_,5 if C==9 else 7);bb=oku_[:,cb_].reshape(-1);Fb=Fb[~bb[Fb].all(1)]
        else:Fb=n.grid(mm_,5 if C==9 else 7)
        o0=len(T_['a']['POSITION']);WT=wy(P[...,1],HK);addw(T_,P,N,iroe(p),WT,F)
        cb=np.linspace(0,C-1,5 if C==9 else 7).round().astype(int);th=np.minimum(.004,W*.16)[:,None]*(1-np.abs(s[cb])**4);Pb=P[:,cb]-(N[:,cb] if (kata or yokom) else f)*(bul[:,cb]*.55+th+(.0012*(1-np.abs(s[cb])**6) if (kata or yokom) else 0))[...,None]
        Pb[:,[0,-1]]=P[:,[0,-1]];addw(T_,Pb,-N[:,cb],iroe(np.clip(p[:,::-1][:,cb]*.94+(.26*ss(1.165,1.235,Pb[...,1]) if kage else 0)*ss(.09,.15,np.abs(Pb[...,0]))-(.08*ss(1.08,1.20,Pb[...,1])*(1-ss(.09,.15,np.abs(Pb[...,0]))) if kage else 0)+(.10 if kata is None else 0)*ss(.10,.16,np.abs(Pb[...,0])),0,1)),wy(Pb[...,1],HK),Fb)
    return own
O0_=len(T_['a']['POSITION']);me=Me(180);x_=cv2.imread('/tmp/kf_elfin/%03d.png'%(me.i+1))[...,::-1];from hakari import iro as iro_
D=np.where((me.w>.3)&(np.abs(me.d-cv2.medianBlur(me.d,5))<.012),me.d,-10.);D[(me.d>me.H+.03)|(me.d<.09)]=-10
D[cv2.erode((iro_(x_)==5).astype('u1'),np.ones((3,3)))==0]=-10
own=tate(me,TB,D)
# 下じき: 髪の見える所だけの なめらかな面(穴は あけたまま)。束の すき間から 向こうが見えないように
def shita(me,D,mask,oku=.020,st=5,p0=.20):
    w=(D>-9)&mask;Df=np.where(w,D,0.);s=14;num=cv2.GaussianBlur(Df.astype('f4'),(0,0),s);den=cv2.GaussianBlur(w.astype('f4'),(0,0),s);Z=num/np.maximum(den,1e-4)-oku;gy,gx=np.arange(200,760,st),np.arange(80,680,st);U,V=np.meshgrid(gx,gy);sd=cv2.distanceTransform(mask.astype('u1'),cv2.DIST_L2,5)-cv2.distanceTransform(1-mask.astype('u1'),cv2.DIST_L2,5);sd=cv2.GaussianBlur(sd,(0,0),2.5);gyy,gxx=np.gradient(sd);S_=sd[V,U];e=(S_<0)&(S_>-st*1.45);Uf=U+np.where(e,-S_*gxx[V,U],0);Vf=V+np.where(e,-S_*gyy[V,U],0);P=me.p(Uf,Vf,Z[V,U]);M_=((S_>-st*1.45)&(den[V,U]>.02));ix=np.arange(U.size).reshape(U.shape);q=M_[:-1,:-1]&M_[1:,:-1]&M_[:-1,1:]&M_[1:,1:];a,b,c,d=ix[:-1,:-1][q],ix[:-1,1:][q],ix[1:,:-1][q],ix[1:,1:][q];F=np.r_[np.stack([a,b,c],1),np.stack([b,d,c],1)];us=np.unique(F);rm=np.full(U.size,-1);rm[us]=np.arange(len(us));N=n.gn(P);f=me.muki();N=np.where((N*f).sum(-1,keepdims=True)<0,-N,N);p=p0+.10*np.sin(U*.16+np.sin(V*.03)*2)-.10*ss(1.17,1.23,P[...,1])
    for sg,k in((1,0),(-1,.27+.035*np.sin(U*.21+np.sin(V*.035)*2.4))):addw(T_,(P-f*(0 if sg>0 else .003)).reshape(-1,3)[us],(N*sg).reshape(-1,3)[us],iroe(p+k).reshape(-1,3)[us],wy(P[...,1].reshape(-1)[us],HK),rm[F])
def cw(p,w,s=1.):       # まん中の線と幅 → 左の線・右の線
    p=np.array(p,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];t/=t[-1];q=np.linspace(0,1,14);c=CubicSpline(t,p)(q);T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N_=np.stack([T[:,1],-T[:,0]],1);h=(PchipInterpolator(np.linspace(0,1,len(w)),w)(q)*s/2)[:,None];A_,B_=c+N_*h,c-N_*h;return ([tuple(x) for x in A_],[tuple(x) for x in B_]) if A_[:,0].mean()<B_[:,0].mean() else ([tuple(x) for x in B_],[tuple(x) for x in A_])
exec("import re\n"+re.search(r"URr=\[.*?\nURl=\[.*?\)\]\)\]\n",open('elfin_kami2.py').read(),re.S).group(0)) if 0 else None
hm=(np.isin(iro_(x_),(5,))&me.m).astype('u1');hm=cv2.morphologyEx(hm,cv2.MORPH_CLOSE,np.ones((5,5)));hm[own>=0]=1;hm=cv2.erode(hm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)));hm[:int(YY[me.i]-(1.150+OF[1])/MM)]=0;k_=cv2.connectedComponentsWithStats(hm);hm=k_[1]==1+np.argmax(k_[2][1:,4]);shita(me,D,hm)

for a_,U_ in((225,T225),(135,T135)) if os.environ.get('KA','0')=='1' else ():       # ななめ後ろから 写した束
    m2=Me(a_);xx=cv2.imread('/tmp/kf_elfin/%03d.png'%(m2.i+1))[...,::-1];D2=np.where(m2.w>.25,m2.d,-10.);D2[(m2.d>m2.H+.03)|(m2.d<.05)]=-10;D2[cv2.erode((iro_(xx)==5).astype('u1'),np.ones((3,3)))==0]=-10
    tate(m2,U_,D2,np.random.default_rng(a_),sou=.005)
# 横から見える束(右=270°, 左=90°): 横の絵で なぞった線
import re as re_
_t=open('elfin_kami2.py').read();exec(_t[_t.index('URr=['):_t.index("PX['r']=PX['l']")])
for a_,U_ in((270,URr),(90,URl)):
    m2=Me(a_);xx=cv2.imread('/tmp/kf_elfin/%03d.png'%(m2.i+1))[...,::-1];D2=np.where(m2.w>.25,m2.d,-10.);D2[(m2.d>m2.H+.03)|(m2.d<.03)]=-10;D2[cv2.erode((iro_(xx)==5).astype('u1'),np.ones((3,3)))==0]=-10
    du=(DX[m2.i]-DX[71 if a_==270 else 187]);TB2=[]
    for j_,(p_,w_,o_,k_,h_) in enumerate(U_):p_=[(x+du,y) for x,y in p_];l_,r_=cw(p_,([1.5]+list(w_) if p_[0][1]>200 else w_),1.12);TB2.append(('Y%d'%j_,l_,r_,k_-.05+(.05 if j_%2 else 0)))
    for nm_,l_,r_,k_ in(('Za',[(378,113),(350,128),(320,149),(300,165),(280,181),(262,200),(245,225),(232,250),(222,285)],[(379,114),(358,132),(335,155),(318,180),(303,205),(290,230),(276,258),(258,280),(224,288)],.97),('Zb',[(378,114),(357,133),(334,156),(316,181),(301,206),(288,231),(274,256),(258,282),(244,312)],[(379,115),(364,138),(350,160),(338,185),(326,212),(309,242),(292,268),(274,292),(246,315)],1.0),('Zc',[(379,115),(363,138),(348,161),(335,186),(323,213),(306,243),(289,269),(275,295),(262,330)],[(379.5,115),(369,133),(360,152),(354,175),(349,193),(340,214),(326,243),(306,275),(264,333)],1.03)):
        if a_==90:l_,r_=[(720-x-DX[m2.i]*0,y) for x,y in r_],[(720-x,y) for x,y in l_]
        TB2.append((nm_,l_,r_,k_))
    tate(m2,TB2,D2,np.random.default_rng(a_),sou=.012,koi=2.2,men=False,dfix=lambda y,x:0*y+.2,yokom=-1 if a_==270 else 1)

# 正面から見える 横の髪: マントの すぐ後ろ
m0_=Me(0);tate(m0_,TM,np.full(m0_.d.shape,-10.),np.random.default_rng(3),sou=.010,kage=False,men=False,koi=1.6,dfix=lambda y,x:-(-_f[3](np.clip(y,_S[0,0],_S[-1,0]))*np.interp(y,[.50,.75],[.90,.97]))+.010*ss(.24,.40,np.abs(x)))
