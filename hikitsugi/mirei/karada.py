# ミレイの 体と服。数字は 回る動画(low の 1,62,121,179コマ目)を 方眼で読んだ物
from kit import *
NAVY=(39,40,66);NAVY2=(31,32,54);BLUE=(50,98,146);BLUE2=(38,76,120);GOLD=(196,168,112);CREAM=(236,218,194);WHITE=(246,245,250);SKIN=(253,224,214);BROWN=(126,74,64);BROWN2=(101,56,49);BOOT=(113,63,55);SORA=(156,182,218);BRASS=(198,170,116)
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
HADA=hyo(lambda y:do_r(y,1,.25));BEST=hyo(lambda y:do_r(y,1,.85)+1.6,(2.2,2.))      # 肌の上のブラウス / ベスト
# ---- 2. スカートの表
ys2=np.arange(330,545,1.5)
SK=tab([(330,38,53,-16),(347,39.5,54.5,-16),(360,46,57.5,-24),(375,57,60.5,-37),(390,68,61.5,-47),(410,81,64,-55),(430,94,66.5,-62),(450,106,69,-69),(470,118,72,-76),(490,129,76,-83),(510,139,80,-89),(545,150,86,-97)])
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
t=np.linspace(0,2*np.pi,120,endpoint=False);py=np.r_[np.linspace(218,249,16)];P=HADA.p(np.broadcast_to(t,(16,120)),py[:,None]*np.ones(120),.4);surf(K,'white',P,WHITE,TORSO,P-A_(0,710,-5),True,'blouse_ue')
mado=lambda px:np.where(np.abs(px-360)<29,249+12.5*(1-np.abs((px-360)/29)**1.35),249)      # 胸もとの まどの下の線
py2=np.linspace(0,1,34);X=np.array([360+np.sin(a)*60 if np.cos(a)>0 else 0 for a in t]);top=np.where(np.cos(t)>0,mado(X),249.);Yq=top[None]+(343-top[None])*py2[:,None];P=HADA.p(np.broadcast_to(t,Yq.shape),Yq,.9);surf(K,'white',P,WHITE,TORSO,P-A_(0,650,5),True,'blouse_shita')
t2=np.linspace(-.75,.75,31);py=np.linspace(243,268,14);P=HADA.p(np.broadcast_to(t2,(14,31)),py[:,None]*np.ones(31),-2.2);cl=np.exp(-(P[...,0]/2.2)**2)*ss(246,256,py)[:,None];surf(K,'skin',P,col(SKIN,1-.0*cl),TORSO,(0,0,1),name='mune_hada',ao=1-.62*cl)
for fn_,W_ in((lambda x:249.1+0*x,.42),(lambda x:mado(x)-.1,.42)):x_=np.linspace(331,389,34);himo(K,'linem',HADA.on(np.stack([x_,fn_(x_)],1),'f',1.25),(0,0,1),W_,.2,(206,134,122),TORSO,4,taper=.3+.7*np.sin(np.pi*np.linspace(0,1,34))**.5,name='mado_fuchi')
# ボタンの たて布と 赤いボタン
Q=HADA.on([(360,262+i*5) for i in range(9)],'f',1.6);himo(K,'white',Q,(0,0,1),4.6,.9,WHITE,TORSO,name='mae_tate')
for d_ in(-4.2,4.2,-8.6,8.6):Q=HADA.on([(360+d_*(1 if abs(d_)<5 else 1),263+i*4+abs(d_)*.25) for i in range(8 if abs(d_)<5 else 6)],'f',1.9 if abs(d_)<5 else 1.1);himo(K,'linem',Q,(0,0,1),.3,.18,(190,188,206),TORSO,4,name='mae_sen')
for y in(269.5,283):c=HADA.on([(360,y)],'f',2.5)[0];enban(K,'body',c,(0,.25,1),2.5,1.5,(186,44,72),TORSO,16,'aka_botan')
# 背中の まん中の線
Q=HADA.on([(360,y) for y in np.linspace(231,304,14)],'b',.9);himo(K,'linem',Q,(0,0,-1),.35,.2,(150,146,172),TORSO,4,name='senaka_sen')
# ---- 4. ベスト(胴) 前の はし → 肩 → わき → 後ろ
def best(s):
    f=f2(BEST,[(359.2,301.5),(347,284.5),(337.6,270.5),(330.4,257.5),(326.4,245),(324,234),(321,222.5)]);g=f2(BEST,[(317,224),(309,234),(304.5,247),(302,260)]);side=np.array([(-1.50,273),(-1.72,281)]);b=f2(BEST,[(311.5+111-15,284.5),(395,296),(380,301.8),(360,304.5)],'b');b[:,0]=-(2*np.pi-b[:,0]) if b[0,0]>np.pi else -b[:,0]
    f[:,0]=-np.abs(f[:,0]);g[:,0]=-np.abs(g[:,0]);b[:,0]=-np.abs(b[:,0]);top=np.r_[musubu(f,22),musubu(np.r_[f[-1:],g,side,b],46)[1:]];top[-1,0]=-np.pi-.012;n=len(top);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(BEST.p(top[:,0],top[:,1]),axis=0),axis=1))];L/=L[-1]
    u=np.clip(L*1.0,0,1)**1.35;lo=np.stack([-(np.pi+.012)*u+.05*(1-u),348+6*ss(.10,.30,(np.pi+.012)*u)],1);P,Q=maku(BS,mir(top,-s),mir(lo,-s),46,0);z=Q[...,1];c=np.ones(z.shape);sheet(K,'body',P,NAVY,TORSO,P-A_(0,640,5),1.4,NAVY2,name='best',ns=1.6)
    # すそ(前のとがり・後ろのとがり)
    nn=56;T0=np.stack([-np.linspace(.05 if s<0 else -.02,np.pi,nn),np.full(nn,347.)],1)
    if s<0:F=f2(SOTO,[(358.5,350),(308,431),(292,417),(285,408)]);B=f2(SOTO,[(441,399),(430,403.5),(380,433),(360.5,388)],'b')
    else:F=f2(SOTO,[(361.5,350),(431,436),(443,421),(452,412)]);B=f2(SOTO,[(272,400),(290,406),(334,434),(359.5,388)],'b')
    F[:,0]=-np.abs(F[:,0]);B[:,0]=-np.abs(np.where(B[:,0]>np.pi,2*np.pi-B[:,0],B[:,0]));a=F[1];lo=np.r_[pl([a,F[2],F[3]],14),pl([F[3],B[0]],14)[1:],pl([B[0],B[1],B[2]],17)[1:],pl([B[2],B[3]],14)[1:]];nn=len(lo);u=np.linspace(0,1,nn);T0=np.stack([-(.012+(np.pi)*u**1.15),np.full(nn,347.)],1)
    P,Q=maku(BS,mir(T0,-s),mir(lo,-s),26);bk=ss(2.0,3.0,np.abs(Q[...,0]))*ss(375,435,Q[...,1]);P=P+bk[...,None]*A_(0,2,-11);N=sheet(K,'body',P,col(NAVY,1+.10*ss(350,430,Q[...,1])),W1(hips=1),P-A_(0,540,5),1.6,(30,31,52),name='suso',ns=1.)
    # 金の線(すそに そって)
    def fuchi(c0,c1,ins):
        i=P.shape[0]-1;q=P[int(i*ins[0]),c0:c1] if 0 else None
    R=P.shape[0];k=lambda r,c:P[r,c]+N[r,c]*1.15
    m=14-1;g1=[k(r,1) for r in range(4,R-3)] ;g2=[k(R-3,c) for c in range(1,m)];himo(K,'metal',rs(np.array(g1+g2),60),rs(np.array([N[r,1] for r in range(4,R-3)]+[N[R-3,c] for c in range(1,m)]),60),.55,.35,GOLD,W1(hips=1),6,name='suso_kin')
    bq=range(nn-24,nn-13);g3=[k(R-3,c) for c in bq];himo(K,'metal',np.array(g3),np.array([N[R-3,c] for c in bq]),.5,.35,GOLD,W1(hips=1),6,name='suso_kin_ushiro')
both(best)
for px,py_ in((359.5,312.5),(360,335.5)):c=BEST.on([(px,py_)],'f',1.6)[0];enban(K,'metal',c,(0,.0 if py_>330 else -.25,1),3.9,2.2,BRASS,TORSO,20,'kin_botan')
for L in([(299.5,297),(307,304),(318,308.6),(330,309.3),(343,306),(354,301)],[(420,297),(413,303.5),(402,308.5),(390,309.3),(377,306),(366,301)]):Q=BEST.on(L,'f',1.7);himo(K,'linem',cr(Q,34),(0,0,1),.85,.22,(16,16,32),TORSO,4,taper=.15+.85*np.sin(np.pi*np.linspace(0,1,26))**.7,name='mune_shita')
for L in([(317,343),(330,346),(343,344)],[(403,344),(390,347),(378,345)],[(320,333),(328,336),(338,336)]):Q=BEST.on(L,'f',.8);himo(K,'linem',cr(Q,16),(0,0,1),.4,.2,(22,22,40),TORSO,4,taper=.1+.9*np.sin(np.pi*np.linspace(0,1,16)),name='koshi_shiwa')
# 前の 合わせの線, 背中の 帯とボタン
Q=BEST.on([(363.5,302.5),(366.8,307),(367.6,318),(367.3,333),(365.3,342),(361.5,350)],'f',1.1);himo(K,'body',cr(Q,26),(0,0,1),.75,.45,(52,54,84),TORSO,6,name='awase_fuchi');Q=Q+A_(.9,0,.1);himo(K,'linem',cr(Q,26),(0,0,1),.5,.3,(17,17,33),TORSO,4,name='awase')
for sg in(-1,1):Q=BEST.on([(360+sg*x,y) for x,y in((47,288),(40,303),(34,318),(32,335),(34,350))],'f',1.4);himo(K,'linem',cr(Q,24),(0,0,1),.32,.2,(26,26,44),TORSO,4,name='nuime')
for L in([(360,306),(360,340),(360,386)],[(331.5,300.5),(334,318),(337.5,333)],[(388.5,300.5),(386,318),(383,333)],[(337.5,351),(333,368)],[(383,351),(388,366)]):Q=BEST.on(rs(np.array(L,float),16),'b',.95) if L[-1][1]<370 or 1 else 0;Q=BS.on(rs(np.array(L,float),16),'b',1.0);himo(K,'linem',Q,(0,0,-1),.42,.22,(18,18,34),TORSO,4,name='senaka_nui')
Q=BEST.on([(x,342) for x in np.linspace(335,388,20)],'b',1.5);himo(K,'body',Q,(0,0,-1),5.6,1.2,(46,47,78),TORSO,8,name='senaka_obi')
for x in(342,382):c=BEST.on([(x,342)],'b',2.5)[0];enban(K,'metal',c,(0,0,-1),3.7,2,BRASS,TORSO,18,'senaka_botan')
# ---- 5. えり(ラペル)と 首のうしろの帯
def kara(mat,px,pyv,n=4):pass
def men(M,poly_a,poly_b,nr,off,side='f'):      # 2本の線(絵の画素)の間の面
    a,b=np.asarray(poly_a,float),np.asarray(poly_b,float);t=np.linspace(0,1,nr)[:,None,None];Q=a[None]*(1-t)+b[None]*t;th=np.stack([M.th(q[:,0],q[:,1],side) for q in Q]);o=off(t[...,0]*np.ones(Q.shape[:2])) if callable(off) else off;return M.p(th,Q[...,1],o),Q
def uzu_(x,y,r,a0,mw,n=12):t=np.linspace(0,1,n);a=np.radians(a0)+t*mw*2*np.pi;q=r*(1-.75*t);return np.stack([x+np.cos(a)*q,y+np.sin(a)*q],1)
def eri(s):
    m=lambda L:[(360+(360-x)*-1 if s<0 else 720-x,y) for x,y in L]
    a=musubu(m([(359.5,303.5),(349,284),(340,269.5),(333,256.5),(328.3,247.6)]),30);b=musubu(m([(357.5,305.5),(338,288.5),(319,272),(303,256.4)]),30);P,Q=men(BEST,a,b,9,lambda t:2.2+1.6*t)
    N=sheet(K,'body',P,(43,44,72),TORSO,(0,0,1),1.2,NAVY2,name='eri_shita');k=lambda r,c:P[r,c]+N[r,c]*1.0
    # 金の ふち
    R,C=P.shape[:2];ring=[(1,c) for c in range(3,C-2)]+[(r,C-3) for r in range(2,R-2)]+[(R-2,c) for c in range(C-3,8,-1)];himo(K,'metal',rs(np.array([k(*q) for q in ring]),70),rs(np.array([N[q] for q in ring]),70),.42,.3,GOLD,TORSO,6,name='eri_kin')
    LP=[([(307.5,256.6),(313,258.2),(319,261.6),(326,267.4),(333,275),(341,285.5),(348.5,294.5)],.34)]
    for x_,y_,r_,a_,mw in((314.6,256.2,1.9,150,1.1),(319.2,256.4,2.7,160,1.25),(325.4,255.6,2.5,200,-1.2),(322.6,262.4-.6,1.5,-30,1.),(327.4,262.4,2.2,210,-1.15),(331.4,268.2,2.0,210,-1.15),(326.2,271.2-.6,1.7,-20,1.1),(336.2,275.4,1.8,210,-1.1),(332.6,279.2-.4,1.6,-20,1.1),(341.2,283.2,1.5,210,-1.1),(338.4,287.4-.6,1.3,-20,1.1)):LP.append((uzu_(x_,y_,r_,a_,mw,14),.30))
    for a_,b_,c_ in(((313,258.2),(312.4,255.6),(314.4,253.8)),((319,261.6),(316.2,261.2),(314.2,259.4)),((322,263.8),(323.6,259.6),(323,256)),((326,267.4),(329.6,264.4),(329.4,259.4)),((326,267.4),(322.4,266.8),(320.2,264)),((333,275),(336,271.4),(334.8,266)),((333,275),(329.8,275.4),(327.6,273)),((341,285.5),(343.6,280.4),(340.6,276.4)),((341,285.5),(337.4,284.6),(335.6,281.8))):LP.append(([a_,b_,c_],.28))
    for L_,w_ in LP:
        q_=m([tuple(v) for v in L_]);P_=cr(BEST.on(q_,'f',3.6),30);himo(K,'metal',P_,(-.25*(1 if s<0 else -1),.25,1),w_,.25,(182,154,100),TORSO,4,taper=.35+.65*np.sin(np.pi*np.linspace(.05,.95,30))**.6,name='eri_moyo')
    a=musubu(m([(321.5,221),(325,231),(328.6,240),(330.2,246)]),22);b=musubu(m([(315.8,220.6),(311.8,229.5),(306.5,238.2),(302.6,244.8)]),22);t=np.linspace(0,1,11)[:,None,None];Q=a[None]*(1-t)+b[None]*t;Q[...,1]+=4.4*np.sin(np.pi*t[...,0]**.9)*ss(.35,1,np.linspace(0,1,22))[None]**1.3;th=np.stack([BEST.th(q[:,0],q[:,1],'f') for q in Q]);P=BEST.p(th,Q[...,1],2.6+2.6*t[...,0]);P[...,0]+=np.where(np.abs(Q[...,0]-360)>np.abs(P[...,0]),(Q[...,0]-360)-P[...,0],0);P[...,2]=np.maximum(P[...,2],(6+17*t[...,0])*ss(.15,.8,np.linspace(0,1,22))[None]-30*ss(.5,.1,np.linspace(0,1,22))[None]);P[1:-1,1:-1]=gaussian_filter(P,(1.,1.5,0),mode='nearest')[1:-1,1:-1];N=sheet(K,'body',P,NAVY,TORSO,(0,.25,1),1.2,NAVY2,name='eri_ue',ns=1.8)
both(eri)
# 首の後ろの 帯: 肩(316..322,221)から 後ろへ
th=np.linspace(np.radians(96),np.radians(264),60);yu=np.interp(np.abs(th-np.pi),[0,.6,1.1,1.47],[216.5,216.5,217,218]);yl=PC([0,.3,.6,.9,1.2,1.47],[230,229.4,227.6,225,222.6,221.5])(np.abs(th-np.pi));P,Q=maku(BEST,np.stack([th,yu],1),np.stack([th,yl],1),7,1.0);sheet(K,'body',P,NAVY,TORSO,P-A_(0,700,-5),1.3,NAVY2,name='eri_ushiro')
# ---- 6. 白い えり: 折り目の線と 外のはし を 手本の点で(前の2枚は とがる)
def ring(ph,r,rz,y,zc):y=np.broadcast_to(np.asarray(y,float),np.shape(ph));return np.stack([np.sin(ph)*r,940-y,zc+np.cos(ph)*rz],-1)
EZ=-8;NR=lambda th:np.where(np.cos(th)>0,1/np.sqrt((np.sin(th)/15.4)**2+(np.cos(th)/20.5)**2),15.6)      # 折り目の 半径(EZ から)
def pol(P):return np.arctan2(P[:,0],P[:,2]-EZ),np.hypot(P[:,0],P[:,2]-EZ),940-P[:,1]
def eri_shiro():
    fx=[(359.2,215.6),(354,213.4),(347,211.6)];ox=[(350.5,231.5),(342.3,237.2),(336.2,225.6)]      # E D / 途中 C / A B
    def half(s):
        f=[];o=[]
        for (a,b),(c,d) in zip(fx,ox):
            th=np.arcsin(np.clip((a-360)/15.6,-1,1));f.append((-th*s if 0 else th*s*-1*-1,float(NR(th)),b));p=HADA.on([(c,d)],'f',3.0)[0];o.append((np.arctan2(p[0]*(1 if s>0 else -1)*1,p[2]-EZ),np.hypot(p[0],p[2]-EZ),d))
        f=[(abs(a),b,c) for a,b,c in f];o=[(abs(a),b,c) for a,b,c in o];return f,o
    f,o=half(1);f+=[(1.55,15.6,209),(2.2,15.6,206),(np.pi,15.6,204.3)];o+=[(1.62,25.5,221),(2.3,25,218.4),(np.pi,24.5,217)]
    f,o=np.array(f),np.array(o);n=[7,7,9,8,11];F_h=np.concatenate([pl(f[i:i+2],k)[(0 if i==0 else 1):] for i,k in enumerate(n)]);O_h=np.concatenate([pl(o[i:i+2],k)[(0 if i==0 else 1):] for i,k in enumerate(n)])
    k0=sum(n[:3])-3;F_h[k0:]=gaussian_filter(F_h,(1.6,0),mode='nearest')[k0:];O_h[k0+1:]=gaussian_filter(O_h,(1.6,0),mode='nearest')[k0+1:]
    full=lambda H:np.r_[H*A_(-1,1,1),(A_(2*np.pi,0,0)*0+H)[::-1][1:]] if 0 else np.concatenate([np.stack([-H[:,0],H[:,1],H[:,2]],1),np.stack([2*np.pi*0-(2*np.pi-H[::-1][1:,0]),H[::-1][1:,1],H[::-1][1:,2]],1)])
    Fu,Ou=full(F_h),full(O_h);rows=[]
    for u in(0,.5,1):rows.append(np.stack([Fu[:,0],Fu[:,1]-1.1*(1-u),Fu[:,2]+10*(1-u)],1))
    for u in np.linspace(.08,1,11):e=u**.9;rows.append(np.stack([Fu[:,0]*(1-e)+Ou[:,0]*e,Fu[:,1]*(1-e)+Ou[:,1]*e+1.3*np.sin(np.pi*u),Fu[:,2]*(1-u)+Ou[:,2]*u-1.1*np.sin(np.pi*u)],1))
    Q=np.stack(rows);P=ring(Q[...,0],Q[...,1],Q[...,1],Q[...,2],EZ)
    for i in range(4,len(P)):      # ブラウスの 上に のせる
        q=P[i];zc=ZC(940-q[:,1]);th=np.arctan2(q[:,0],q[:,2]-zc);r=np.hypot(q[:,0],q[:,2]-zc);y=940-q[:,1];rn=np.maximum(r,(HADA.r(th,np.maximum(y,213))+2.4)*ss(213,219,y));P[i,:,0]=np.sin(th)*rn;P[i,:,2]=zc+np.cos(th)*rn
    return P
P=eri_shiro();ER=Wrow([(700,{'chest':1}),(724,{'chest':.8,'head':.2}),(740,{'chest':.6,'head':.4})]);o_=P-A_(0,712,EZ)+A_(0,6,0);N=sheet(K,'white',P,(233,231,242),ER,o_,.9,(206,204,220),name='shiro_eri')
R,Cn=P.shape[:2];pts=[(r,1) for r in range(5,R-2)]+[(R-2,c) for c in range(1,Cn-1)]+[(r,Cn-2) for r in range(R-3,4,-1)];himo(K,'linem',rs(np.array([P[q]+N[q]*.65 for q in pts]),150),rs(np.array([N[q] for q in pts]),150),.28,.15,(186,182,206),ER,4,name='eri_nui')
# えりの前の ベージュの ひも(逆V)
for L,w_ in(([(360,214.5),(357.2,218),(354.6,222.5)],2.0),([(360,214.5),(362.8,218),(365.4,222.5)],2.0),([(360,214),(360,219),(360,223)],2.6)):Q=HADA.on(L,'f',4.2);himo(K,'body',cr(Q,10),(0,.2,1),w_,.7,(206,192,170),ER,8,name='eri_himo')
# ---- 7. 赤いタイと 緑の石
zt=lambda px,py,off:HADA.on([(px,py)],'f',off)[0]
def katachi(K,mat,L,R,zf,C,W,t,name,nu=9,bul=2.):      # 左右の線の間を ふくらませた 板
    L,R=rs(np.array(L,float),26),rs(np.array(R,float),26);u=np.linspace(0,1,nu);Q=L[:,None]*(1-u[:,None])+R[:,None]*u[:,None];Z=np.array([[zf(x,y)[2] for x,y in r] for r in Q]);P=np.stack([Q[...,0]-360,940-Q[...,1],Z+bul*np.sin(np.pi*u)[None]**.7],-1);return sheet(K,mat,P,C,W,(0,0,1),t,name=name),P
RED=(190,40,62);katachi(K,'body',[(353,221),(346.5,227.5),(350.5,235.5),(356,238)],[(367,221),(373.5,227.5),(369.5,235.5),(364,238)],lambda x,y:zt(360,y,4.6-.16*abs(x-360)),RED,TORSO,1.4,'tai_ue',bul=1.5)
katachi(K,'body',[(356.6,233),(356,238),(353.6,243),(352,248),(355,253.6),(359.7,259)],[(363.4,233),(364,238),(366.4,243),(368,248),(365,253.6),(360.3,259)],lambda x,y:zt(360,y,5.2),RED,TORSO,1.4,'tai_shita',bul=2.2)
for L_ in([(355.6,249.6),(357.6,252),(360,249.8),(362.4,252),(364.4,249.6)],[(357.6,252.6),(360,255.2),(362.4,252.6)]):P_=np.array([zt(360,y_,8.4) for _,y_ in L_]);P_[:,0]=np.array([x_ for x_,_ in L_])-360;himo(K,'linem',pl(P_,16),(0,0,1),.38,.2,(236,150,160),TORSO,4,name='tai_moyo')
c=zt(360,227.5,7);tama(K,'metal',c,(5.4,6.2,1.6),BRASS,TORSO,name='ishi_waku',n=(8,20));tama(K,'gem',c+A_(0,0,1.0),(3.9,4.8,2.2),(38,150,104),TORSO,name='ishi',n=(9,20));tama(K,'white',c+A_(-1.3,1.9,3.0),(.9,1.1,.35),(255,255,255),TORSO,name='ishi_hikari',n=(6,10))
a=np.linspace(0,2*np.pi,20,endpoint=False);himo(K,'metal',c+np.stack([np.cos(a)*2.1,7.3+np.sin(a)*2.3,0*a],1),(0,0,1),.6,.6,BRASS,TORSO,6,True,name='ishi_wa')
# ---- 8. 首
NK=tab([(172,30,12,-36),(182,25,11,-33),(190,19.5,9,-28),(198,15.5,7.5,-23.5),(206,13.8,6.5,-22),(216,14.2,7,-22.5),(232,16.5,9,-25)]);py=np.linspace(172,232,20);a=np.linspace(0,2*np.pi,32,endpoint=False);P=np.stack([np.stack([np.sin(a)*w,940-y+0*a,np.where(np.cos(a)>0,np.cos(a)*(f-(-8)),np.cos(a)*(-8-b))-8],-1) for y,(w,f,b) in((y,NK(y)) for y in py)]);surf(K,'skin',P,SKIN,Wrow([(700,{'chest':1}),(716,{'chest':1}),(742,{'head':1})]),P-A_(0,725,-8),True,'kubi')
exec(open('/home/claude/mirei/karada2.py').read())
