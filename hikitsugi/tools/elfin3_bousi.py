# 帽子: 手本の4方向の絵から読んだ点で 一から作る。つば(片がわが上がり 前後が下がる) + うら地(うすい紫のひだ) + 山(うしろ左へ曲がって たれる先) + 緑の帯とリボン + 花 + 金のかざり
for t in n.T:
    if t['mn']=='Hair_Back' and t['mat'] in('body','metal'):t['keep'][:]=0
    if t['mn']=='Hair_Back' and t['mat']=='line':
        for c in np.unique(t['L']):
            q=t['L']==c
            if np.median(t['a']['COLOR_0'][q][:,2])<110 or t['a']['POSITION'][q][:,2].min()<-.08:t['keep'][q]=0
HB=n.prim('Hair_Back','body');HM=n.prim('Hair_Back','metal');HE=n.W({'head':1},1)
CHA=np.array((42,15.2,16.4));CHA2=np.array((30,8,10.));KON=np.array((10.,11,24));URA=np.array((146,152,186.));KING=np.array((150,90,42.));MID=np.array((25,43,24.));MID2=np.array((12,30,15.))
def ha(P,N,C,F,t=HB):P=np.asarray(P,float).reshape(-1,3);C=np.asarray(C,float);C=C.reshape(-1,3) if C.ndim>1 else C;addw(t,P,N,np.broadcast_to(C,P.shape),np.repeat(HE,len(P),0),F)
def men(P,out,col,back=None,th=.003,sh=None,t=None,cl=False):      # 1枚の布(表と裏)
    P=np.asarray(P,float);N=n.gn(P,cl);o=np.broadcast_to(np.asarray(out,float),P.shape);N=np.where((N*o).sum(-1).mean()<0,-N,N);R,K=P.shape[:2];F=n.grid(R,K,cl);sh=np.ones((R,K)) if sh is None else np.broadcast_to(sh,(R,K));ha(P+N*th/2,N,np.asarray(col)*sh[...,None],F,t or HB)
    if back is not None:ha(P-N*th/2,-N,np.asarray(back)*(sh[...,None]*.4+.6),F,t or HB)
    return N
def himo(Q,N,w,h,col,t=None,sides=8,cl=False,taper=None):      # 平たいひも
    k=len(n.new.get('_',[]));n.rt(Q,N,w,h,col,np.repeat(HE,len(Q),0),mat='_',sides=sides,cl=cl,taper=taper)
    for P,N_,C,W,F in n.new['_'][k:]:addw(t or HM,P,N_,C,W,F)
    del n.new['_']
# 形は 手本の24方向の影絵に 計算で合わせた表(awase_bousi.py → bousi_hyo.npy)
import awase_bousi as AB
_d=AB.hodoku(np.load('bousi_hyo.npy'));BC=_d['BC']/1000-OF;RBx,RBz=_d['rb']/1000;KTx,KTz=_d['kt'];_pr=lambda v:CubicSpline(np.r_[AB.az,360],np.r_[v,v[:1]]/1000,bc_type='periodic');_er,_ey=_pr(_d['er']),_pr(_d['ey']);_sg=_d['sg']/1000
def bz(a):r=np.radians(a);x=np.sin(r)*RBx;z=np.cos(r)*RBz;return np.stack([BC[0]+x,BC[1]+KTx*x+KTz*z,BC[2]+z],-1)
def fu(a):a=np.asarray(a,float)%360;r=np.radians(a);e=_er(a);return np.stack([BC[0]+np.sin(r)*e,_ey(a)-OF[1],BC[2]+np.cos(r)*e],-1)
def tuba(a,u):
    a=np.asarray(a,float);r=np.radians(a);A,B_=bz(a),fu(a);u=np.asarray(u,float);sg=_sg[0]+_sg[1]*np.sin(r)+_sg[2]*np.cos(r)+_sg[3]*np.cos(2*r);w=.0035*np.sin(r*5+.7)*np.clip(u,0,1)**1.5*(1-ss(.93,1,u));P=A+(B_-A)*u[...,None];P[...,1]+=-sg*np.sin(np.pi*np.clip(u,0,1))+w+.006*np.exp(-(u/.10)**2);return P
NA,NU=432,51;aa=np.arange(NA)*360/NA;uu=np.r_[np.linspace(0,.72,24),np.linspace(.745,.835,19),.86,.88,.90,.93,.955,.975,.99,1.];A_g,U_g=np.meshgrid(aa,uu);P=tuba(A_g,U_g)
from elfin3_kage import *
Nt=n.gn(P,True);Nt=Nt*np.sign(Nt[...,1].mean());kg=kage_nuri(Me,P,Nt,{k:v for k,v in TUBA.items() if k not in(135,180)},siki=.02);_ob=ss(0,3,(13+5*U_g)-np.abs(A_g-146-4*U_g))*(.62-.20*ss(.5,1,U_g));kg=np.maximum(kg,_ob);sh=1.04*(1-np.interp(kg,[.14,.24,.5,.6,1],[0,.09,.14,.18,.30]))-.24*np.exp(-(U_g/.07)**2);Nt=men(P,(0,1,0),CHA,None,0,sh,cl=True)
Pu=P-Nt*.0045;kon=ss(.806,.815,U_g+.050*(1-np.abs(np.sin(np.radians(A_g)*8+.35*np.sin(np.radians(A_g)*3))))**1.3+.012*np.sin(np.radians(A_g)*5));pl=np.sin(np.radians(A_g)*16+.35*np.sin(np.radians(A_g)*3)*2+np.pi/2)      # うら: ふちは紺, 内がわは うすい紫の ひだ(ふちは 波の形)
cu=URA*(1-.10*ss(.30,.36,pl)[...,None]-.13*np.exp(-((pl-.33)/.07)**2)[...,None])*(1-.22*np.exp(-(U_g/.10)**2))[...,None];cu=cu*(1-kon[...,None])+KON*kon[...,None];ha(Pu-Nt*(.0025*pl*(1-kon)*ss(.05,.3,U_g))[...,None],-Nt,cu,n.grid(NU,NA,True))
Q=tuba(aa,np.ones(NA))-Nt[-1]*.0022;T=nz(np.roll(Q,-1,0)-np.roll(Q,1,0));himo(Q,Nt[-1],.0046,.0040,KING,cl=True,sides=8)
for k in range(46):      # ぬい目
    a=np.linspace(k*360/46,k*360/46+4.6,4);himo(tuba(a,np.full(4,.905))+np.array((0,.0022,0)),(0,1,0),.0010,.0008,np.array((150,96,70.)),t=HB,sides=5)
# 山: まん中の線に そって 輪を重ねる。先は 体の左うしろへ 曲がって たれる
CL=np.r_[[BC],_d['C']/1000-OF];RD=np.r_[1.,min(.97,_d['R'][0]/100),_d['R'][1:]/100]*RBx
from sankaku import san      # 後ろ(180°)と 横(90°)の絵で読んだ 中心と 太さ(画素) → 立体
_yama=[((342,104),(396,96),73,66),((333,78),(406,78),62,56),((307,62),(438,64),40,43),((262,68),(471,71),27,27),((233,62),(492,61),22.5,21),((213,77),(515,78),11.5,11),((197,107),(534,107),3.0,3.0)]      # (後ろの絵, 横の絵, 上下の太さ, 横はば=135°の絵)
CL=np.r_[[BC],[san({180:b_,90:c_})[0] for b_,c_,_,_ in _yama]];RD=np.r_[RBx*1.0,[r_*MM for _,_,r_,_ in _yama]];s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(CL,axis=0),axis=1))];s_/=s_[-1]
KT=150;KA=150;tt=np.linspace(0,1,KT);C0=CubicSpline(s_,CL)(tt);R0=PchipInterpolator(s_,RD)(tt);RL=PchipInterpolator(s_,np.r_[RBx*.88,[r_*MM for *_,r_ in _yama]])(tt)
T=nz(np.gradient(C0,axis=0));n0=nz(np.array((-KTx,1.,-KTz)));w0=(1-ss(.02,.26,tt))[:,None];T=nz(T*(1-w0)+n0*w0);L_=np.array((-.7071,0,-.7071));e1=nz(L_-T*(T@L_)[:,None]);e2=np.cross(e1,T);e2=e2*np.where((e2@np.array((.7071,0,-.7071)))[:1].sum()<0,-1,1);a=np.arange(KA)/KA*2*np.pi;tg=tt[:,None]
siwa=lambda a,t:.075*np.sin(a*3+t*9)*ss(.04,.25,t)+.040*np.sin(t*30+1.6*np.sin(a*2+.5))*ss(.45,.60,t)*(1-ss(.80,.92,t))+.05*np.cos(a*2+t*14)*ss(.1,.4,t)+.03*np.sin(a*5-t*20)*ss(.02,.2,t)
sw=siwa(a[None],tg)*.35;O_=e1[:,None]*(np.cos(a)*RL[:,None]*(1+sw))[...,None]+e2[:,None]*(np.sin(a)*R0[:,None]*(1+sw))[...,None];_h=O_[0];_az=np.degrees(np.arctan2(_h[:,0],_h[:,2]));O0=bz(_az)-BC;wb=ss(0,.20,tt)[:,None,None];P=C0[:,None]+O0[None]*(1-wb)+O_*wb
# 山の 本当の形(50章): 240コマの影から ほり出した立体(bousi_hull.npz)を そのまま1つの面にする。細い先は 影の一番こい所を たどった線。くびれ・2つめの ふくらみは 影から 出る
from scipy.ndimage import distance_transform_edt as _edt,gaussian_filter as _gf,zoom as _zm
from skimage.measure import marching_cubes as _mcb
from scipy.spatial import cKDTree
_hz=np.load('bousi_hull.npz');_hs=float(_hz['xs'][1]-_hz['xs'][0]);_V=np.pad(_hz['V'],((24,6),(4,4),(4,4)));_h0=np.array([_hz['ys'][0]-24*_hs,_hz['zs'][0]-4*_hs,_hz['xs'][0]-4*_hs]);_yy,_zz,_xx=np.meshgrid(*[_h0[k]+np.arange(_V.shape[k])*_hs for k in range(3)],indexing='ij');_dv=(_xx-_zz)*.7071;_ud=ss(195,235,_dv)*(1-ss(1535,1565,_yy));_in=_V>.88+.085*_ud-.13*ss(1600,1632,_yy)-.10*ss(200,240,_dv)*ss(1556,1580,_yy);_sd=_gf((_edt(_in)-_edt(~_in)).astype('f4')*_hs,1.9)
_sd=_zm(_sd,1.,order=1);_g=[(_h0[k]+np.arange(_sd.shape[k])*(_V.shape[k]-1)/(_sd.shape[k]-1)*_hs)/1000-OF[[1,2,0][k]] for k in range(3)];_Y,_Z,_X=np.meshgrid(*_g,indexing='ij');_Q=np.stack([_X,_Y,_Z],-1).reshape(-1,3)
_t0=cKDTree(C0);_d,_i=_t0.query(_Q);_v=_Q-C0[_i];_ra=np.sqrt(((_v*e1[_i]).sum(1)/RL[_i])**2+((_v*e2[_i]).sum(1)/R0[_i])**2);_lim=np.interp(tt[_i],[0,.2,.35,.6,1],[1.03,1.07,1.22,1.45,1.5]);_r1=np.sqrt(R0*RL)[_i];_sd=np.minimum(_sd.ravel(),(_lim-_ra)*_r1*1000)      # つば・花の影を 拾わない
_hh=(_Q-BC)@tn if 'tn' in globals() else (_Q-BC)@nz(np.array((-KTx,1.,-KTz)));_tn=nz(np.array((-KTx,1.,-KTz)));_Qf=_Q-BC-_hh[:,None]*_tn;_el=np.hypot(_Qf[:,0]/RBx,_Qf[:,2]/RBz);_bw=1-ss(.030,.085,_hh);_sd=_sd*(1-_bw)+(1.0-_el*(1+np.clip(_hh,0,1)*1.3))*RBz*1000*_bw;_azq=np.cos(np.arctan2(_Qf[:,0],_Qf[:,2])-np.radians(150));_co=(1-_el*(1+2.9*np.clip(_hh,0,1)))*RBz*1000-400*ss(.075,.16,_hh)-60*(1-ss(-.35,.25,_azq))-60*ss(0,-.01,_hh);_kc=14.;_hm=np.clip(.5+.5*(_sd-_co)/_kc,0,1);_sd=_co*(1-_hm)+_sd*_hm+_kc*_hm*(1-_hm)      # 帯の所は 丸い形。後ろ半分の つけ根は 手本(135・150度)のように 太い すその まま 上がる
_Qh=(_Q+OF)*1000;_dd=(_Qh[:,0]-_Qh[:,2])*.7071;_ww=(_Qh[:,0]+_Qh[:,2])*.7071      # たれる先の 横はば(135〜150度の絵)
_w0=np.interp(_dd,[120,184,250,306,327,344,356,371,396],[-27,-24,-19,-14,-10,-3.5,2,2,1.4]);_hw=np.interp(_dd,[90,130,165,184,215,260,300,335,370,400],[150,88,60,47,38,35,31,27,20,10]);_hw=_hw*(1-ss(150,215,_dd)*(1-np.sqrt(np.clip(1-(np.clip(_Qh[:,1]-1538,0,200)/np.interp(_dd,[150,175,205,235,255],[150,112,86,72,66]))**2,.02,1))));_cl=_hw-np.abs(_ww-_w0);_kk=16.;_hm=np.clip(.5-.5*(_sd-_cl)/_kk,0,1);_c2=_cl*(1-_hm)+_sd*_hm-_kk*_hm*(1-_hm);_up=ss(1496,1522,_Qh[:,1])*ss(100,150,_dd);_sd=_sd*(1-_up)+_c2*_up-13*np.exp(-((_dd-252)/20)**2)*ss(1560,1592,_Qh[:,1])
def saki(P):      # 先の向き: 山から見て 138度・315mm(6方向の絵の 山との差から)。コマごとの横ずれを ふくまない
    d=((P[:,0]+OF[0])-(P[:,2]+OF[2]))*707.1;w=np.clip((d-130)/266,0,1);w=(w*w*(1.5-.5*w))[:,None];return P+w*np.array((-.012,0,-.063))
_sk=np.array([(214,1558,-232,20),(228,1546,-240,20),(243,1529,-247,18),(255,1514,-252,15),(265,1501,-261,12),(272,1489,-272,9),(281,1480,-279,6),(291,1471,-284,2.6)],float)/1000;_sk[:,:3]-=OF;_w=np.linspace(0,1,120);_s1=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_sk[:,:3],axis=0),axis=1))];_s1/=_s1[-1];_sc=CubicSpline(_s1,_sk[:,:3])(_w);_sr=PchipInterpolator(_s1,_sk[:,3])(_w)
_d2,_i2=cKDTree(_sc).query(_Q);_tb=(_sr[_i2]-_d2)*1000;_k=6.;_hm=np.clip(.5+.5*(_sd-_tb)/_k,0,1);_sd=_tb*(1-_hm)+_sd*_hm+_k*_hm*(1-_hm)      # なめらかに つなぐ
_sd=np.minimum(_sd,_hh*1000+1.);_sd=_sd.reshape(len(_g[0]),len(_g[1]),len(_g[2]));P,F_,_n,_=_mcb(_sd,0.);P=np.stack([np.interp(P[:,2],np.arange(len(_g[2])),_g[2]),np.interp(P[:,0],np.arange(len(_g[0])),_g[0]),np.interp(P[:,1],np.arange(len(_g[1])),_g[1])],-1)
import scipy.sparse as _sp,scipy.sparse.csgraph as _cg
_e=np.r_[F_[:,[0,1]],F_[:,[1,2]],F_[:,[2,0]]];_M=_sp.coo_matrix((np.ones(len(_e)),(_e[:,0],_e[:,1])),shape=(len(P),)*2).tocsr();_M=((_M+_M.T)>0).astype(float);_l=_cg.connected_components(_M)[1];_kp=_l==np.bincount(_l).argmax();_mp=np.cumsum(_kp)-1;F_=_mp[F_[_kp[F_[:,0]]]];P=P[_kp];_M=_M[_kp][:,_kp];_D=np.asarray(_M.sum(1)).ravel()[:,None]
for _q in range(14):P=P+.55*(_M@P/_D-P);P=P-.57*(_M@P/_D-P)
_fn=np.cross(P[F_[:,1]]-P[F_[:,0]],P[F_[:,2]]-P[F_[:,0]]);N=np.zeros_like(P)
for _q in range(3):np.add.at(N,F_[:,_q],_fn)
N=nz(N);_io=np.sign((_fn*(P[F_].mean(1)-C0[_t0.query(P[F_].mean(1))[1]])).sum());N=N*_io;F_=F_ if _io>0 else F_[:,::-1]
for _q in range(4):N=nz(N+_M@N/_D)
kg=kage_nuri(Me,P,N,YAMA);_ks=kg[:,None]
for _q in range(2):_ks=.5*_ks+.5*(_M@_ks/_D)
P=P-N*_ks*.0035;P=saki(P);C0_s=saki(_sc);_YP=P.copy();_YN=N.copy();_hp=(P-BC)@nz(np.array((-KTx,1.,-KTz)));sh=1.10*(1-np.interp(kg,[.16,.24,.5,.6,.8,1],[0,.15,.21,.27,.42,.56]))*(1-.26*(1-ss(.045,.085,_hp+.012*np.sin(np.arctan2(P[:,0]-BC[0],P[:,2]-BC[2])*5))))*(1-.16*ss(.15,.6,-N[:,1]));ha(P,N,CHA*sh[:,None],[tuple(f) for f in F_.tolist()]);_ui=P-N*.004;ha(_ui,-N,CHA*.35,[tuple(f) for f in F_[:,::-1].tolist()]) if 0 else None
print('帽子の山 三角',len(F_),'点',len(P));C0=C0_s
# 緑の帯
b0=bz(aa);tn=nz(np.array((-KTx,1.,-KTz)));h=np.linspace(-.004,.044,6)[:,None,None];ot=nz(b0-BC);wv=.0022*np.sin(np.radians(aa)*4)[None,:,None]*h/.04;P=b0[None]+tn*h+ot[None]*(.0085-.040*np.clip(h,0,1)+.0035*np.sin(np.pi*(h+.004)/.048))+tn*wv;from scipy.spatial import cKDTree
_hc=np.clip(h,0,1);P=BC+(b0[None]-BC)/(1+1.3*_hc)*(1-.10*ss(.034,.050,h))+tn*h+ot[None]*(.0058+.0026*np.sin(np.pi*(h+.004)/.048))+tn*wv      # 帯: 山の つけ根の 丸い形に そのまま そわせる
P=np.stack([gf1(P[i],4,axis=0,mode='wrap') for i in range(6)])
men(P,ot[None]*np.ones((6,1,1)),MID,None,0,1.05-.30*np.abs(np.linspace(-1,1,6))[:,None]**3-.12*np.sin(np.radians(aa)*7)[None]*.6,cl=True)
# リボン(花の うしろ, 左前)
def ribon(c,rg,up,nr,wd,ht,tail,col=MID):
    c=np.array(c,float);rg,up,nr=nz(rg),nz(up),nz(nr)
    for sg in(-1,1):
        U=np.linspace(0,1,15)[None,:];V=np.linspace(-1,1,11)[:,None];h=ht*(.16+.84*ss(0,.85,U))*(1-.30*ss(.70,1,U)**2);X=wd*U*(1-.10*V**4);Y=h*V*.5+.10*ht*np.sin(U*np.pi);Z=.30*ht*np.sqrt(np.clip(1-V**2,0,1))*np.sin(np.pi*np.clip(U,0,1)**.8)**.8;pin=np.exp(-((V-.25-.35*U)/.16)**2)+.8*np.exp(-((V+.45-.1*U)/.14)**2)
        for bk in(1,-.35):men(c+sg*X[...,None]*rg+Y[...,None]*up+(Z*bk)[...,None]*nr,nr*np.sign(bk),col,None,0,np.clip(1.08-.42*pin*(1-U)**.5,.4,1.15)*(1 if bk>0 else .55))
        for L,w,sp in tail[0 if sg<0 else 1]:
            v=np.linspace(0,1,14)[:,None];u=np.linspace(-1,1,7)[None,:];y=-(L+L*.16*u*sg)*v;x=sg*sp*L*v**1.05+u*w*(.45+.75*v**.8);z=-.012*np.sin(np.pi*v)+.005*np.cos(u*2+v*4);men(c+x[...,None]*rg+y[...,None]*up+(z*np.ones_like(x))[...,None]*nr,nr,col,col*.5,.0022,np.clip(1-.25*np.exp(-((u*sg-.1)/.25)**2)+.05*np.sin(v*9),.5,1.1))
def tk(a,h,o):     # 帯の上の点
    b=bz(np.array(a,float));return b+tn*h+nz(b-BC)*o
a0=31.;c=tk(a0,.018,.030);nr=nz(tk(a0,.016,.05)-tk(a0,.016,0.)+np.array((0,.012,0)));up=nz(tn-nr*np.dot(tn,nr));rg=nz(np.cross(up,nr));MD2=np.array((29,50,28.))
nf=nz(np.array((.74,.30,.60)));uf=nz(np.array((0,1.,0))-nf*nf[1]);rf=nz(np.cross(uf,nf));KN=np.array((.1452,1.4579,-.0076))+nf*.004      # 花の うしろの 結び目(sankaku.py: 手本の3〜5コマから 計算した場所)
from scipy.interpolate import LinearNDInterpolator as LN0_
_G=np.meshgrid(np.arange(0,360,3.),np.linspace(0,1.,24));_Q=tuba(*_G).reshape(-1,3);_LN=LN0_(_Q[:,[0,2]],_Q[:,1])
def waloop(K,dr,hh,L,wd,wdir):       # リボンの輪: 帯が 結び目から出て 丸く もどる
    th=np.linspace(0,2*np.pi,41);s_=(1-np.cos(th))/2;ofs=np.sin(th)*hh*(.35+.65*np.sin(th/2)**1.2);P0=K+dr*(L*s_)[:,None]+uo*ofs[:,None];g=np.linspace(-1,1,7);wk=wd*(.24+.76*np.sin(th/2)**1.1);P=P0[:,None]+wdir*(g*wk[:,None]/2)[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.0045),P[...,1]);N=n.gn(P);cen=K+dr*L*.52;o=P-cen;N=np.where((N*o).sum(-1,keepdims=True)<0,-N,N);sh=np.clip(1.10-.35*np.exp(-(s_/.16)**2)[:,None]-.10*np.abs(g)**4+.08*np.sin(th)[:,None],.5,1.2);F=n.grid(41,7);ha(P,N,MD2*sh[...,None],F);ha(P-N*.0016,-N,MD2*.42*np.ones(P.shape),F)
uo=nz(nf*.95+uf*.15);WS=np.array((.2244,1.4485,-.0859))-KN;waloop(KN+uf*.004,nz(WS),.020,np.linalg.norm(WS),.056,nz(uf*.97-nf*.25))
for tip_,w0_,ang,fk in(((.0950,1.4178,.0860),.052,-.30,.0),((.2024,1.3754,.0065),.060,.45,.0)):      # たれ(先の場所も 計算した点)
    dv=np.array(tip_)-KN;L=np.linalg.norm(dv);dv=dv/L;ot_=nz(np.array((dv[0]*.2+.6,.45,dv[2]*.2+.6)));sv=nz(np.cross(ot_,dv));no=nz(np.cross(dv,sv));no=no if np.dot(no,ot_)>0 else -no;v=np.linspace(0,1,14)[:,None];g=np.linspace(-1,1,9)[None,:];P=KN+dv*(v*L*(1+ang*g*v*.35-.10*v))[...,None]+sv*(g*w0_*(.30+.70*v**.75)*.55)[...,None]+no*(.008*np.sin(np.pi*v)+.004*np.sin(g*2.4+1)*v)[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.0045),P[...,1]);men(P,no,MD2,MD2*.45,.0018,np.clip(1.04-.34*np.exp(-(v/.20)**2)-.20*np.exp(-((g-.10)/.20)**2)*(1-v*.5)+.06*g,.5,1.12))
himo(np.array([KN-uf*.013+nf*.004,KN+nf*.008,KN+uf*.013+nf*.004]),nf,.012,.005,MD2*.95,t=HB,sides=8)
MID_=MID
# 花(白いゆり): 花びら6まい + 黄色いしべ + 葉
fc=np.array((.1120,1.4888,.0140))+nf*.020;rg0,up0,nr0=rg,up,nr;rg,up,nr=rf,uf,nf
for i in range(6):
    th=np.radians(i*60+3);L=.064 if i%2 else .068;v=np.linspace(0,1,14)[:,None];u=np.linspace(-1,1,9)[None,:];w=L*.30*np.sin(np.pi*np.clip(v,0,1)**.72)**.85*(1-.12*v);d=rg*np.cos(th)+up*np.sin(th);s=-rg*np.sin(th)+up*np.cos(th);hgt=.010*np.sin(np.pi*v*.9)-.016*v**2.4+(.004 if i%2 else 0)-.0035*(1-u*u)*np.sin(np.pi*v);P=fc+(d*(v*L)[...,None])+s*(u*w)[...,None]+nr*(hgt*np.ones_like(u))[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.006),P[...,1]);men(P,nr,np.array((226,220,206.)),np.array((190,186,176.)),.0012,np.clip(1.0-.22*np.exp(-(u/.10)**2)*(1-v*.6)-.30*np.exp(-(v/.16)**2),.5,1.05))
for i in range(6):
    th=np.radians(i*60+40);d=rg*np.cos(th)+up*np.sin(th);t=np.linspace(0,1,6)[:,None];Q=fc+d*(.013*t)+nr*(.004+.018*t-.004*t*t);himo(Q,d,.0008,.0008,np.array((214,196,120.)),t=HB,sides=5);himo(np.array([Q[-1]-d*.002,Q[-1]+d*.002]),nr,.0018,.0016,np.array((196,150,64.)),t=HB,sides=5)
for th,L in((172,.074),(150,.058),(200,.064)):
    r=np.radians(th);d=rg*np.cos(r)+up*np.sin(r);s=np.cross(nr,d);v=np.linspace(0,1,10)[:,None];u=np.linspace(-1,1,5)[None,:];P=fc-nr*.006+d*(v*L)[...,None]+s*(u*L*.24*np.sin(np.pi*v**.8))[...,None]+nr*(.010*np.sin(np.pi*v)-.004*np.abs(u))[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.004),P[...,1]);men(P,nr,np.array((74,104,38.)),np.array((40,62,24.)),.0012,1.05-.25*np.exp(-(u/.15)**2)*np.ones_like(v))
# 先の かざり: 輪と ひし形
tip=C0[-1];a=np.arange(16)/16*2*np.pi;rc=tip+np.array((0,-.010,0));hd=nz(np.array((.7,0,.7)));himo(rc+np.outer(np.cos(a),(0,.0125,0))+np.outer(np.sin(a),hd*.0105),nz(np.cross(hd,(0,1.,0))),.0022,.0022,KING*.95,cl=True,sides=7)
kc=rc+np.array((0,-.036,0))
for i in range(4):
    p0,p1=[kc+np.array((np.cos(b_)*.0125,.006,np.sin(b_)*.0125)) for b_ in(i*np.pi/2,(i+1)*np.pi/2)]
    for tipy,kk in((.022,1.15),(-.030,.78)):f=np.array([kc+np.array((0,tipy,0)),p0,p1]);m=nz(np.cross(f[1]-f[0],f[2]-f[0]));m=m if np.dot(m,f.mean(0)-kc)>0 else -m;ha(f,np.tile(m,(3,1)),KING*kk*(1.15 if i%2 else .85),[(0,1,2)],HM)

# 帽子の 中(暗い): 下から のぞいても 山の内がわを 見せない
r_=np.linspace(0,1.0,6)[:,None,None];_c=(Pu[1]).mean(0);ha(_c+(Pu[1][None]-_c)*r_-tn*.0005,np.tile((0,-1.,0),(6*NA,1)),URA*(.80-.04*r_)*np.ones((6,NA,1)),n.grid(6,NA,True))
# 頭のてっぺん: 束の根元が 丸い頭の面から とげのように 出ないように(横の絵の 後ろへ下がる線まで おさえる)
P=T_['a']['POSITION'].astype(float);ymx=np.where(P[:,2]<.035,1.4600-.67*(.035-P[:,2]),1.4600);ymx=np.maximum(ymx+.012,1.36);_no=np.ones(len(P),bool);_no[US0:US1]=False;q=(P[:,1]>ymx)&_no;P[q,1]=ymx[q]-.0015;f_=men_f(P,.004);q2=_no&(P[:,1]>1.375)&(P[:,2]>-.055)&(f_>1);Q_,_=noseru(P[q2],np.full(int(q2.sum()),.003));P[q2]=Q_;T_['a']['POSITION'][:]=P.astype('f4');print('頭の面へ もどした髪の点',int(q.sum()),int(q2.sum()))
# 髪が つばを つきぬけないように: つばの面の高さの地図を作り, それより上に出た髪の点を すぐ下へ
from scipy.interpolate import LinearNDInterpolator as LN_,NearestNDInterpolator as NN_
A2,U2=np.meshgrid(np.arange(0,360,2.),np.linspace(0,1.,24));G_=tuba(A2,U2).reshape(-1,3);lo=LN_(G_[:,[0,2]],G_[:,1]);ne_=NN_(G_[:,[0,2]],G_[:,1])
P=T_['a']['POSITION'];xz=P[:,[0,2]].astype(float);sd=NN_(G_[:,[0,2]],np.arange(len(G_)));dd=np.linalg.norm(G_[sd(xz).astype(int)][:,[0,2]]-xz,axis=1);yb=lo(xz);nr_=np.isnan(yb);yb=np.where(nr_,ne_(xz),yb)-.012;q=(P[:,1]>yb)&((~nr_)|(dd<.016));d=P-BC;ins=np.hypot(d[:,0],d[:,2])<.125;q&=~ins;P[q,1]=yb[q];print('つばの下へ下げた髪の点',int(q.sum()))
# 山の中の髪は 帯の高さより 上へ出さない(山のしわの すき間から見えるため)
P=T_['a']['POSITION'];d=P-BC;h=d@tn;q=(h>.004)&(np.linalg.norm(d,axis=1)<.21);P[q]-=(np.outer(h-.004,tn)[q]).astype('f4');print('山の中へ入れた髪の点',int(q.sum()))
if os.environ.get('MIRU'):print('BC',BC.round(4),'c',c.round(4),'fc',fc.round(4),'KN',KN.round(4),'RB',RBx,RBz,'tn',tn,'bz0..90',[bz(np.array(float(a))).round(3).tolist() for a in(0,30,45,60,90)])
if os.environ.get('MIRU'):print('RD',(RD*1000).round().tolist(),'CL',(CL*1000).round().tolist())
if os.environ.get('NB'):       # 確かめ用: 帽子を消す
    for t_ in(HB,HM):t_['keep'][t_['a']['POSITION'][:,1]>1.32]=0
