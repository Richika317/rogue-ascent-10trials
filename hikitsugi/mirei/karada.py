# ミレイの 体と服。数字は 回る動画(low の 1,62,121,179コマ目)を 方眼で読んだ物
from kit import *
NAVY=(39,40,66);NAVY2=(31,32,54);BLUE=(50,98,146);BLUE2=(38,76,120);GOLD=(196,168,112);CREAM=(236,218,194);WHITE=(246,245,250);SKIN=(253,224,214);BROWN=(126,74,64);BROWN2=(101,56,49);BOOT=(122,72,64);SORA=(156,182,218);BRASS=(198,170,116)
K=Kit()
# ---- 1. 胴の表 (py: 半分の幅, 前z, 後ろz)
DO=tab([(205,15,14,-16),(213,22,13,-22),(219,36,11,-30),(226,48,13,-36),(236,53,20,-39),(250,55,34,-41),(270,55,46,-41),(290,52,52,-38),(310,48,56,-33),(325,44.5,58,-26),(338,42.5,58.5,-20),(347,42.5,58.5,-19),(357,46,58,-23),(370,54,57,-33),(385,62,57,-44),(400,69,56,-52),(430,75,54,-58),(470,79,50,-56)])
ys=np.arange(205,471,1.5);TH=np.linspace(0,2*np.pi,360,endpoint=False)
ZC=lambda py:np.interp(py,[205,225,260,300,345,400,470],[-2,-8,-2,8,17,4,-2])
def ell_r(a,f,b,zc,th,n=2.15):
    s,c=np.abs(np.sin(th)),np.cos(th);d=np.where(c>=0,f-zc,zc-b);return ((s/a)**n+(np.abs(c)/d)**n)**(-1/n)
def totsu(r,k):      # 断面を 外へ 張る(布が くぼみを わたる)
    x=np.stack([np.sin(TH)*r,np.cos(TH)*r],1);h=np.zeros(len(TH));
    d=x@np.stack([np.sin(TH),np.cos(TH)],0)        # [点, 向き]
    H=d.max(0);o=np.full(len(TH),1e9)               # 支える直線の 一番近い所
    c=np.cos(TH[:,None]-TH[None]);q=np.where(c>.02,H[None]/np.maximum(c,.02),1e9);return r*(1-k)+q.min(1)*k
MUNE=dict(c=(28.5,652,41),r=(34.3,34,38.5))
def do_r(py,mune=1,k=.8):
    a,f,b=DO(py);zc=ZC(py);r=ell_r(a,f,b,zc,TH)
    if mune:
        Y=940-py;cx,cy,cz=MUNE['c'];rx,ry,rz=MUNE['r'];v=(Y-cy)/ry;v=v*(.80 if v>0 else 1.38)      # 上は なだらか
        for sg in(1,-1):
            h=1-v*v
            if h<=0:continue
            dx,dz=np.sin(TH)/rx,np.cos(TH)/rz;ox,oz=-sg*cx/rx,(zc-cz)/rz;A=dx*dx+dz*dz;Bq=dx*ox+dz*oz;D=Bq*Bq-A*(ox*ox+oz*oz-h);e=np.where(D>0,(-Bq+np.sqrt(np.maximum(D,0)))/A,0);e=np.maximum(e,0);q=2.2;r=q*np.logaddexp(r/q,e/q)
    return totsu(r,k) if k else r
def hyo(f,sm=(1.2,1.5)):
    T=np.array([f(y) for y in ys]);return Maru(ys,gaussian_filter(T,sm,mode=('nearest','wrap')),ZC)
HADA=hyo(lambda y:do_r(y,1,.25));BEST=hyo(lambda y:do_r(y,1,.85)+1.6)      # 肌の上のブラウス / ベスト
# ---- 2. スカートの表
ys2=np.arange(330,545,1.5)
SK=tab([(330,38,53,-16),(347,39.5,54.5,-16),(360,46,57.5,-24),(375,57,60.5,-37),(390,68,63,-47),(410,81,67,-56),(430,94,71,-64),(450,106,75.5,-71),(470,118,80,-78),(490,129,85,-85),(510,139,90,-91),(545,150,96,-98)])
def sk_r(py,hida=1):
    a,f,b=SK(py);zc=float(ZC(min(py,470)));r=ell_r(a,f,b,zc,TH,2.05);u=ss(385,490,py);return r+hida*u*(2.6*np.sin(TH*11+.6)+1.6*np.sin(TH*17+2.))
SUK=Maru(ys2,np.array([sk_r(y) for y in ys2]),lambda py:ZC(np.minimum(py,470)));PET=Maru(ys2,np.array([sk_r(y,0)-5 for y in ys2]),SUK.zc)
def soto(py):      # ベストの すそ: 胴と スカートの 外がわ
    a=np.interp(np.arange(360),np.arange(360),BEST.r(TH,np.full(360,min(py,469)))) if py<400 else 0*TH;b=sk_r(py,.35)+3.2+1.8*ss(385,400,py);u=ss(345,385,py);r=np.maximum(a*(1-ss(380,400,py)),0);return np.maximum(r,b) if py>352 else r
ys3=np.arange(330,470,1.5);SOTO=Maru(ys3,gaussian_filter(np.array([soto(y) for y in ys3]),(2,2),mode=('nearest','wrap')),ZC)
class Tunagi:      # 上は ベスト, 下は すそ
    def __init__(s,A,B,y):s.A,s.B,s.y=A,B,y;s.zc=ZC
    def r(s,th,py):py=np.broadcast_to(np.asarray(py,float),np.shape(th));u=ss(s.y-4,s.y+4,py);return s.A.r(th,np.minimum(py,469))*(1-u)+s.B.r(th,np.maximum(py,331))*u
    p=Maru.p;th=Maru.th;on=Maru.on
BS=Tunagi(BEST,SOTO,350)
f2=lambda M,P,side='f':np.stack([M.th(np.array(P,float)[:,0],np.array(P,float)[:,1],side),np.array(P,float)[:,1]],1)
def both(fn):
    for s in(1,-1):fn(s)
def mir(Q,s):Q=np.array(Q,float);Q[...,0]*=s;return Q      # θ の左右
def musubu(A,n):return rs(cr(np.array(A,float),90),n)
# ---- 3. ブラウス(白)
t=np.linspace(0,2*np.pi,120,endpoint=False);py=np.r_[np.linspace(212,249,16)];P=HADA.p(np.broadcast_to(t,(16,120)),py[:,None]*np.ones(120),.4);surf(K,'white',P,WHITE,TORSO,P-A_(0,710,-5),True,'blouse_ue')
mado=lambda px:np.where(np.abs(px-360)<29,249+12.5*(1-np.abs((px-360)/29)**1.35),249)      # 胸もとの まどの下の線
py2=np.linspace(0,1,34);X=np.array([360+np.sin(a)*60 if np.cos(a)>0 else 0 for a in t]);top=np.where(np.cos(t)>0,mado(X),249.);Yq=top[None]+(352-top[None])*py2[:,None];P=HADA.p(np.broadcast_to(t,Yq.shape),Yq,.9);surf(K,'white',P,WHITE,TORSO,P-A_(0,650,5),True,'blouse_shita')
t2=np.linspace(-.75,.75,31);py=np.linspace(243,268,14);P=HADA.p(np.broadcast_to(t2,(14,31)),py[:,None]*np.ones(31),-.9);cl=np.exp(-(P[...,0]/2.2)**2)*ss(246,256,py)[:,None];surf(K,'skin',P,col(SKIN,1-.0*cl),TORSO,(0,0,1),name='mune_hada',ao=1-.62*cl)
# ボタンの たて布と 赤いボタン
Q=HADA.on([(360,262+i*5) for i in range(9)],'f',1.6);himo(K,'white',Q,(0,0,1),4.6,.9,WHITE,TORSO,name='mae_tate')
for y in(269.5,283):c=HADA.on([(360,y)],'f',2.5)[0];enban(K,'body',c,(0,.25,1),2.5,1.5,(186,44,72),TORSO,16,'aka_botan')
# 背中の まん中の線
Q=HADA.on([(360,y) for y in np.linspace(231,304,14)],'b',.9);himo(K,'linem',Q,(0,0,-1),.35,.2,(150,146,172),TORSO,4,name='senaka_sen')
# ---- 4. ベスト(胴) 前の はし → 肩 → わき → 後ろ
def best(s):
    f=f2(BEST,[(359.5,300),(349,284),(340,270),(333,257),(329,245),(326.5,234),(322.5,222.5)]);g=f2(BEST,[(317,224),(309,234),(304.5,247),(302,260)]);side=np.array([(-1.50,273),(-1.72,281)]);b=f2(BEST,[(311.5+111-15,284.5),(395,296),(380,301.8),(360,304.5)],'b');b[:,0]=-(2*np.pi-b[:,0]) if b[0,0]>np.pi else -b[:,0]
    f[:,0]=-np.abs(f[:,0]);g[:,0]=-np.abs(g[:,0]);b[:,0]=-np.abs(b[:,0]);top=np.r_[musubu(f,22),musubu(np.r_[f[-1:],g,side,b],46)[1:]];top[-1,0]=-np.pi;n=len(top);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(BEST.p(top[:,0],top[:,1]),axis=0),axis=1))];L/=L[-1]
    u=np.clip(L*1.0,0,1)**1.35;lo=np.stack([-np.pi*u+.05*(1-u),np.full(n,354.)],1);P,Q=maku(BS,mir(top,-s),mir(lo,-s),30,0);z=Q[...,1];c=np.ones(z.shape);sheet(K,'body',P,NAVY,TORSO,P-A_(0,640,5),1.4,NAVY2,name='best')
    # すそ(前のとがり・後ろのとがり)
    nn=56;T0=np.stack([-np.linspace(.05 if s<0 else -.02,np.pi,nn),np.full(nn,347.)],1)
    if s<0:F=f2(SOTO,[(358.5,350),(308,431),(292,417),(285,408)]);B=f2(SOTO,[(441,399),(430,403.5),(380,433),(360.5,388)],'b')
    else:F=f2(SOTO,[(361.5,350),(431,436),(443,421),(452,412)]);B=f2(SOTO,[(272,400),(290,406),(334,434),(359.5,388)],'b')
    F[:,0]=-np.abs(F[:,0]);B[:,0]=-np.abs(np.where(B[:,0]>np.pi,2*np.pi-B[:,0],B[:,0]));a=F[1];lo=np.r_[pl([a,F[2],F[3]],14),pl([F[3],B[0]],14)[1:],pl([B[0],B[1],B[2]],17)[1:],pl([B[2],B[3]],14)[1:]];nn=len(lo);u=np.linspace(0,1,nn);T0=np.stack([-(.012+(np.pi-.012)*u**1.15),np.full(nn,347.)],1)
    P,Q=maku(BS,mir(T0,-s),mir(lo,-s),26);bk=ss(2.0,3.0,np.abs(Q[...,0]))*ss(375,435,Q[...,1]);P=P+bk[...,None]*A_(0,2,-11);N=sheet(K,'body',P,col(NAVY,1+.10*ss(350,430,Q[...,1])),W1(hips=1),P-A_(0,540,5),1.6,(30,31,52),name='suso')
    # 金の線(すそに そって)
    def fuchi(c0,c1,ins):
        i=P.shape[0]-1;q=P[int(i*ins[0]),c0:c1] if 0 else None
    R=P.shape[0];k=lambda r,c:P[r,c]+N[r,c]*1.15
    m=14-1;g1=[k(r,1) for r in range(4,R-3)] ;g2=[k(R-3,c) for c in range(1,m)];himo(K,'metal',rs(np.array(g1+g2),60),rs(np.array([N[r,1] for r in range(4,R-3)]+[N[R-3,c] for c in range(1,m)]),60),.55,.35,GOLD,W1(hips=1),6,name='suso_kin')
    bq=range(nn-24,nn-13);g3=[k(R-3,c) for c in bq];himo(K,'metal',np.array(g3),np.array([N[R-3,c] for c in bq]),.5,.35,GOLD,W1(hips=1),6,name='suso_kin_ushiro')
both(best)
for px,py_ in((359.5,312.5),(360,335.5)):c=BEST.on([(px,py_)],'f',1.6)[0];enban(K,'metal',c,(0,.0 if py_>330 else -.25,1),3.9,2.2,BRASS,TORSO,20,'kin_botan')
for L in([(303,300),(314,306.5),(330,308.5),(346,305),(357,300)],[(417,300),(406,306.5),(390,308.5),(374,305),(364,300.5)]):Q=BEST.on(L,'f',.9);himo(K,'linem',cr(Q,26),(0,0,1),.5,.2,(20,20,38),TORSO,4,taper=.15+.85*np.sin(np.pi*np.linspace(0,1,26))**.7,name='mune_shita')
for L in([(317,343),(330,346),(343,344)],[(403,344),(390,347),(378,345)],[(320,333),(328,336),(338,336)]):Q=BEST.on(L,'f',.8);himo(K,'linem',cr(Q,16),(0,0,1),.4,.2,(22,22,40),TORSO,4,taper=.1+.9*np.sin(np.pi*np.linspace(0,1,16)),name='koshi_shiwa')
# 前の 合わせの線, 背中の 帯とボタン
Q=BEST.on([(364,303),(367,308),(367.5,320),(367,335),(363,347)],'f',.9);himo(K,'linem',cr(Q,20),(0,0,1),.45,.25,(24,24,42),TORSO,4,name='awase')
for sg in(-1,1):Q=BEST.on([(360+sg*x,y) for x,y in((47,288),(40,303),(34,318),(32,335),(34,350))],'f',.75);himo(K,'linem',cr(Q,24),(0,0,1),.32,.2,(26,26,44),TORSO,4,name='nuime')
Q=BEST.on([(x,342) for x in np.linspace(335,388,20)],'b',1.5);himo(K,'body',Q,(0,0,-1),5.6,1.2,(46,47,78),TORSO,8,name='senaka_obi')
for x in(342,382):c=BEST.on([(x,342)],'b',2.5)[0];enban(K,'metal',c,(0,0,-1),3.7,2,BRASS,TORSO,18,'senaka_botan')
# ---- 5. えり(ラペル)と 首のうしろの帯
def kara(mat,px,pyv,n=4):pass
def men(M,poly_a,poly_b,nr,off,side='f'):      # 2本の線(絵の画素)の間の面
    a,b=np.asarray(poly_a,float),np.asarray(poly_b,float);t=np.linspace(0,1,nr)[:,None,None];Q=a[None]*(1-t)+b[None]*t;th=np.stack([M.th(q[:,0],q[:,1],side) for q in Q]);o=off(t[...,0]*np.ones(Q.shape[:2])) if callable(off) else off;return M.p(th,Q[...,1],o),Q
def uzu_(x,y,r,a0,mw,n=12):t=np.linspace(0,1,n);a=np.radians(a0)+t*mw*2*np.pi;q=r*(1-.75*t);return np.stack([x+np.cos(a)*q,y+np.sin(a)*q],1)
def eri(s):
    m=lambda L:[(360+(360-x)*-1 if s<0 else 720-x,y) for x,y in L]
    a=musubu(m([(359.5,303),(349,284),(340,269.5),(333,256.5),(329.5,247)]),26);b=musubu(m([(357,305),(337,287),(318,271),(303,257.5)]),26);b=np.r_[b[:22],pl([b[21],m([(303,257.5)])[0]],5)[1:]];P,Q=men(BEST,a,b,9,lambda t:2.2+1.6*t)
    N=sheet(K,'body',P,(43,44,72),TORSO,(0,0,1),1.2,NAVY2,name='eri_shita');k=lambda r,c:P[r,c]+N[r,c]*1.0
    # 金の ふち
    R,C=P.shape[:2];ring=[(1,c) for c in range(3,C-2)]+[(r,C-3) for r in range(2,R-2)]+[(R-2,c) for c in range(C-3,8,-1)];himo(K,'metal',rs(np.array([k(*q) for q in ring]),70),rs(np.array([N[q] for q in ring]),70),.42,.3,GOLD,TORSO,6,name='eri_kin')
    for L_,w_ in(([(309,257.5),(316,260),(324,265),(332,273),(340,284),(347,292)],.42),(uzu_(317.5,259.2,3.0,120,1.2),.38),(uzu_(325,258.8,2.9,250,-1.2),.38),(uzu_(323.5,270.5-1.5,3.0,-60,1.1),.36),([(324,265),(328,261),(329,257),(327,254.5)],.36),(uzu_(333.5,268,2.8,200,1.1),.34),([(332,273),(334,279),(333,283)],.34),([(340,284),(344,282),(345,278.5)],.32),([(312,258.5),(314,263),(318,265.5)],.32)):
        q_=m([tuple(v) for v in L_]);P_=cr(BEST.on(q_,'f',3.6),30);himo(K,'metal',P_,(-.25*(1 if s<0 else -1),.25,1),w_,.3,GOLD,TORSO,5,taper=.35+.65*np.sin(np.pi*np.linspace(.05,.95,30))**.6,name='eri_moyo')
    a=musubu(m([(321.5,221),(325,231),(328,240.5),(330,248.8)]),18);b=musubu(m([(315.5,220.5),(311.5,229),(307.5,237.5),(304.6,244.8)]),18);P,Q=men(BEST,a,b,9,lambda t:2.8+2.0*t);N=sheet(K,'body',P,NAVY,TORSO,(0,0,1),1.2,NAVY2,name='eri_ue')
both(eri)
# 首の後ろの 帯: 肩(316..322,221)から 後ろへ
th=np.linspace(np.radians(96),np.radians(264),60);yu=np.interp(np.abs(th-np.pi),[0,.6,1.1,1.47],[216.5,216.5,217,218]);yl=np.interp(np.abs(th-np.pi),[0,.5,.9,1.2,1.47],[230,228.5,225.5,223,222]);P,Q=maku(BEST,np.stack([th,yu],1),np.stack([th,yl],1),7,1.0);sheet(K,'body',P,NAVY,TORSO,P-A_(0,700,-5),1.3,NAVY2,name='eri_ushiro')
# ---- 6. 白い えり(前は 下ほど 開く)
ph=np.linspace(np.radians(14),np.radians(346),96);d=np.abs(ph-np.pi)/np.pi;hi=np.sign(np.pi-ph);yf=np.interp(d,[0,.5,.8,.92],[204,205.5,209,214])
def ring(ph,r,rz,y,zc):y=np.broadcast_to(np.asarray(y,float),np.shape(ph));return np.stack([np.sin(ph)*r,940-y,zc+np.cos(ph)*rz],-1)
yo=np.interp(d,[0,.35,.58,.72,.83,.92],[217,219,223,230,238,233]);rows=[]
EZ=-8
for u in(0,.5,1):rows.append(ring(ph,14.8+1.0*u,np.where(np.cos(ph)>0,19,15)+1.0*u,yf+10*(1-u),EZ))
for u in np.linspace(.07,1,9):
    e=u**.85;p2=ph+hi*.52*e*ss(.55,.92,d);ro=np.interp(d,[0,.5,.75,.85,.92],[24,27.5,25.5,24.5,24]);rf=np.where(np.cos(p2)>0,np.interp(d,[.5,.8,.92],[18,24.5,24.5]),21);rows.append(ring(p2,16+(ro-16)*e,np.where(np.cos(ph)>0,20,16)+(rf-np.where(np.cos(ph)>0,20,16))*e,yf+(yo-yf)*u-.9*np.sin(np.pi*u),EZ))
P=np.stack(rows)
for i_ in range(4,len(rows)):      # ブラウスの 上に のせる
    q=P[i_];th=np.arctan2(q[:,0],q[:,2]-ZC(940-q[:,1]));r=np.hypot(q[:,0],q[:,2]-ZC(940-q[:,1]));pyq=940-q[:,1];need=HADA.r(th,np.maximum(pyq,213))+2.6*ss(208,222,pyq);rn=np.where(pyq>211,np.maximum(r,need),r);P[i_,:,0]=np.sin(th)*rn;P[i_,:,2]=ZC(pyq)+np.cos(th)*rn
ER=Wrow([(700,{'chest':1}),(724,{'chest':.8,'head':.2}),(740,{'chest':.6,'head':.4})]);sheet(K,'white',P,(232,230,241),ER,P-A_(0,712,-6)+A_(0,6,0),.9,(206,204,220),name='shiro_eri');N=gn(P,out=P-A_(0,712,-6)+A_(0,6,0));R=len(P);pts=[(r,2) for r in range(5,R-2)]+[(R-2,c) for c in range(2,94)]+[(r,93) for r in range(R-3,4,-1)];himo(K,'linem',rs(np.array([P[q]+N[q]*.6 for q in pts]),120),rs(np.array([N[q] for q in pts]),120),.28,.15,(190,186,208),ER,4,name='eri_nui')
Q=[A_(x,940-y,z) for x,y,z in((0,212,10.5),(0,217,12.5),(0,223,14))];himo(K,'body',cr(Q,8),(0,0,1),6.2,.8,(214,200,178),ER,8,name='eri_naka')
# ---- 7. 赤いタイと 緑の石
zt=lambda px,py,off:HADA.on([(px,py)],'f',off)[0]
def katachi(K,mat,L,R,zf,C,W,t,name,nu=9,bul=2.):      # 左右の線の間を ふくらませた 板
    L,R=rs(np.array(L,float),26),rs(np.array(R,float),26);u=np.linspace(0,1,nu);Q=L[:,None]*(1-u[:,None])+R[:,None]*u[:,None];Z=np.array([[zf(x,y)[2] for x,y in r] for r in Q]);P=np.stack([Q[...,0]-360,940-Q[...,1],Z+bul*np.sin(np.pi*u)[None]**.7],-1);return sheet(K,mat,P,C,W,(0,0,1),t,name=name),P
RED=(190,40,62);katachi(K,'body',[(353,221),(346.5,227.5),(350.5,235.5),(356,238)],[(367,221),(373.5,227.5),(369.5,235.5),(364,238)],lambda x,y:zt(360,y,4.6-.16*abs(x-360)),RED,TORSO,1.4,'tai_ue',bul=1.5)
katachi(K,'body',[(355.5,233),(354,239),(351.6,247),(355,254),(359.6,259)],[(364.5,233),(366,239),(368,247),(364.5,254),(360.4,259)],lambda x,y:zt(360,y,5.2),RED,TORSO,1.4,'tai_shita',bul=2.2)
c=zt(360,227.5,7);tama(K,'metal',c,(5.4,6.2,1.6),BRASS,TORSO,name='ishi_waku',n=(8,20));tama(K,'gem',c+A_(0,0,1.0),(3.9,4.8,2.2),(38,150,104),TORSO,name='ishi',n=(9,20));tama(K,'white',c+A_(-1.3,1.9,3.0),(.9,1.1,.35),(255,255,255),TORSO,name='ishi_hikari',n=(6,10))
a=np.linspace(0,2*np.pi,20,endpoint=False);himo(K,'metal',c+np.stack([np.cos(a)*2.1,7.3+np.sin(a)*2.3,0*a],1),(0,0,1),.6,.6,BRASS,TORSO,6,True,name='ishi_wa')
# ---- 8. 首
NK=tab([(172,30,12,-36),(182,25,11,-33),(190,19.5,9,-28),(198,15.5,7.5,-23.5),(206,13.8,6.5,-22),(216,14.2,7,-22.5),(232,16.5,9,-25)]);py=np.linspace(172,232,20);a=np.linspace(0,2*np.pi,32,endpoint=False);P=np.stack([np.stack([np.sin(a)*w,940-y+0*a,np.where(np.cos(a)>0,np.cos(a)*(f-(-8)),np.cos(a)*(-8-b))-8],-1) for y,(w,f,b) in((y,NK(y)) for y in py)]);surf(K,'skin',P,SKIN,Wrow([(700,{'chest':1}),(716,{'chest':1}),(742,{'head':1})]),P-A_(0,725,-8),True,'kubi')
exec(open('/home/claude/mirei/karada2.py').read())
