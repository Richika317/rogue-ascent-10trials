# ---- 9. そで(2つの ふくらみ)  X=まん中からの距離 : 上の py, 下の py, 前後の半径, 前後の中心
SO=tab([(49,238,270,15,-10),(53,230,280,23,-10),(58,223,287,30,-10),(67,218.5,291,35.5,-10),(82,221,294,38,-10),(98,222.5,295,38,-9),(112,222,291,36,-9),(122,229,283,29,-9),(129,238.5,278,21.5,-9),(135,237,281,23.5,-9),(146,232,288,31,-9),(162,226,293,36.5,-9),(180,222,299,40,-9),(198,219,304,42.5,-9),(208,220,306,43,-9),(214,224,305,42,-9)])
ARM=lambda s:Wrow([(40,{'chest':1}),(58,{'chest':.55,'arm'+s:.45}),(80,{'arm'+s:1}),(134,{'arm'+s:1}),(166,{'arm'+s:.5,'fore'+s:.5}),(196,{'fore'+s:1}),(252,{'fore'+s:1}),(276,{'hand'+s:1}),(400,{'hand'+s:1})],lambda P:np.abs(P[:,0]))
rg=np.random.default_rng(4)
def sode(sg,s):
    x=np.r_[np.linspace(49,122,36),np.linspace(124,135,9),np.linspace(138,214,34)];n=112;a=np.linspace(0,2*np.pi,n,endpoint=False);u,d,rz,zc=SO(x);cy=940-(u+d)/2;ry=(d-u)/2
    g1=np.exp(-((x-128)/15.)**2);g0=np.exp(-((x-46)/17.)**2);ph=rg.uniform(0,6.28,8);A,X=np.meshgrid(a,x);pt=lambda k,p:np.abs(np.sin(A*k/2+p))*2-1
    hd=(.115*g1[:,None]*(.6*pt(17,ph[0])+.5*pt(11,ph[1]))+.08*g0[:,None]*(.7*pt(15,ph[2])+.4*pt(9,ph[3])));big=.050*(np.sin(A*3+ph[4]+X*.05)*np.sin((X-46)/82*np.pi)*(X<128)+np.sin(A*4+ph[5]-X*.045)*ss(135,175,X)*(X>128)+.8*np.sin(A*7+ph[6]+X*.03)*ss(150,212,X))
    k=1+hd+big;P=np.stack([X,cy[:,None]+np.cos(A)*ry[:,None]*k,zc[:,None]+np.sin(A)*rz[:,None]*k],-1);P[...,0]+=ss(180,214,X)*(3.5*np.sin(A*5+ph[7])-2);P[...,0]*=sg
    o=P-np.stack([P[...,0],np.broadcast_to(cy[:,None],X.shape),np.broadcast_to(zc[:,None],X.shape)],-1);ao=1-.45*ss(0,-.11,hd);N=surf(K,'white',P,WHITE,ARM(s),o,True,'sode',ao)
    for i in range(15):      # よせた所から のびる しわの線
        a_=i/15*6.283+rg.uniform(-.1,.1);d_=rg.choice([-1,1]);l_=rg.uniform(10,30);x0=128+d_*rg.uniform(1,4);X_s=x0+d_*np.linspace(0,l_,14);ii=np.interp(X_s,x,np.arange(len(x)));jj=(a_+rg.uniform(-.12,.12)*np.linspace(0,1,14))/6.2832*n;g=lambda A:np.stack([map_coordinates(A[...,e],[ii,jj],order=1,mode='grid-wrap') for e in range(3)],1);nn=nz(g(N));himo(K,'linem',g(P)+nn*.25,nn,.42,.2,(176,172,200),ARM(s),4,taper=np.linspace(1,.05,14),name='sode_shiwa')
    for i in range(7):
        a_=i/7*6.283+.4;X_s=54+np.linspace(0,rg.uniform(10,22),12);ii=np.interp(X_s,x,np.arange(len(x)));jj=(a_+.08*np.linspace(0,1,12))/6.2832*n;g=lambda A:np.stack([map_coordinates(A[...,e],[ii,jj],order=1,mode='grid-wrap') for e in range(3)],1);nn=nz(g(N));himo(K,'linem',g(P)+nn*.25,nn,.42,.2,(176,172,200),ARM(s),4,taper=np.linspace(1,.05,12),name='sode_shiwa')
    # 口: 内がわへ 折り返して 奥は暗く
    r=[P[-1]]
    for q,dx in((.985,1.0),(.95,-1),(.86,-16),(.68,-34),(.36,-46)):c_=A_(0,cy[-1],zc[-1]);e=P[-1].copy();e[:,1:]=c_[1:]+(e[:,1:]-c_[1:])*q;e[:,0]+=sg*dx;r.append(e)
    I=np.stack(r);sh=np.array([1,1,.93,.8,.66,.55]);surf(K,'white',I,np.array(WHITE)*sh[:,None,None]*np.ones((6,n,1)),ARM(s),-(I-A_(0,cy[-1],zc[-1]))*A_(0,1,1)+A_(sg*.3,0,0),True,'sode_ura',ao=np.broadcast_to(np.array([1,1,.8,.55,.35,.2])[:,None],(6,n)))
    R=cr(P[-3],200,True);himo(K,'linem',R+nz(R-A_(0,cy[-3],zc[-3])*1-A_(1,0,0)*R[:,:1])*.6,nz(R*A_(0,1,1)-A_(0,cy[-3],zc[-3])),.35,.2,(196,193,212),ARM(s),4,True,name='sode_nui')
sode(1,'L');sode(-1,'R')
# ---- 10. 手(粘土のように 盛る → 1つの面)
from skimage.measure import marching_cubes
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cone(p,a,b,ra,rb):a,b=np.array(a,float),np.array(b,float);d=b-a;L=d@d;t=np.clip(((p-a)@d)/L,0,1);return np.linalg.norm(p-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
YUBI={1:[(312,683.5,10),(332,684,11),(343.5,683,11.2),(353,681.6,11.2)],2:[(312,684.2,.5),(334,684.7,.5),(346.5,683.7,.5),(357,682,.5)],3:[(312,683.5,-8.5),(332,684,-9.5),(343.5,683,-10),(353.5,681.4,-10.2)],4:[(310,682.3,-16.5),(327,682.7,-18.5),(336.5,681.7,-19.5),(344.5,680.3,-20.2)]}
YR={1:(4.75,4.3,3.9,3.1),2:(4.85,4.4,4.0,3.15),3:(4.7,4.25,3.8,3.05),4:(4.1,3.7,3.35,2.7)}
def te_make(h=.95):
    lo,hi=A_(176,655,-36),A_(364,706,36);n=((hi-lo)/h).astype(int);g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).astype('f4')
    # 前腕 → 手首
    q=g.copy();f=cone(q,(170,682.5,-9),(222,682.5,-9),15.2,13.2);f=smin(f,cone(q,(222,682.5,-9),(262,682.5,-8),13.2,9.0),6);z=g.copy();z[...,1]=(z[...,1]-682.5)*1.16+682.5;f=smin(f,cone(z,(258,682.5,-8),(276,682.5,-7),9.6,9.8),5)
    # 手のひら: 平たい 角の丸い箱
    def box(p,c,b,r):d=np.abs(p-np.array(c,float))-np.array(b,float)+r;return np.linalg.norm(np.maximum(d,0),axis=-1)+np.minimum(d.max(-1),0)-r
    wz=g.copy();k=np.clip((g[...,0]-276)/34,0,1);wz[...,2]=(g[...,2]+4)/(0.78+.24*k)-4;f=smin(f,box(wz,(294,682.6,-4),(21,6.2,17.5),6.0),7)
    f=smin(f,cone(g,(280,679,4),(300,677.5,13),7.6,6.0),6)          # 親指のつけ根
    th=[(286,678.6,7),(303,676,22),(316,675.6,28.5),(326,676,31.5)];t=1e3
    for i,(ra,rb) in enumerate(((6.6,5.3),(5.3,4.8),(4.8,3.6))):t=smin(t,cone(g,th[i],th[i+1],ra,rb),1.6) if i else cone(g,th[0],th[1],ra,rb)
    f=smin(f,t,4.5)
    for i in YUBI:
        P=YUBI[i];r=YR[i];q=None
        for j in range(3):c=cone(g,P[j],P[j+1],r[j],r[j+1]);q=c if q is None else smin(q,c,1.)
        f=smin(f,q,2.6)
    # となりの指が くっつかないように 指の間は 上で 切らない(すき間は 半径で できている)
    v,fc,nn,_=marching_cubes(gaussian_filter(f,.55),0,spacing=(h,)*3);return v+lo,fc,-nn
V,FC,NN=te_make();m=V[:,0]>178;NN=nz(NN)
if (NN*(V-V.mean(0)))[V[:,0]>355].sum()<0:NN=-NN
def te_w(s):
    def f(P):
        x=np.abs(P[:,0]);Q=P.copy();Q[:,0]=x;r=ARM(s)(P);pal=ss(268,284,x);r*=(1-pal)[:,None];r[:,BI['palm'+s]]+=pal
        ds=[];tt=[]
        for i in YUBI:
            p=np.array(YUBI[i],float);d=np.linalg.norm(Q[:,1:]-np.stack([np.interp(x,p[:,0],p[:,e]) for e in(1,2)],1),axis=1);ds.append(d)
        ds=np.array(ds);k=ds.argmin(0)
        for i in YUBI:
            p=np.array(YUBI[i],float);w=(k==i-1);a=ss(p[0,0]-5,p[0,0]+5,x)*w;b=ss(p[1,0]-4,p[1,0]+4,x)*w;c=ss(p[2,0]-3,p[2,0]+3,x)*w;r*=(1-a)[:,None];r[:,BI[f'fg{s}{i}1']]+=a*(1-b);r[:,BI[f'fg{s}{i}2']]+=a*b*(1-c);r[:,BI[f'fg{s}{i}3']]+=a*b*c
        e=A_(326,676,31.5)-A_(282,679,6);u=((Q-A_(282,679,6))@e)/(e@e);dd=np.linalg.norm(Q-A_(282,679,6)-np.clip(u,0,1)[:,None]*e,axis=1);th=ss(11,7.5,dd)*ss(-.05,.28,u)*ss(8,14,Q[:,2]+ss(.1,.5,u)*3);b=ss(.48,.66,u)*th;r*=(1-th)[:,None];r[:,BI[f'fg{s}01']]+=th*(1-b);r[:,BI[f'fg{s}02']]+=b;return r
    return f
for sg,s in((1,'L'),(-1,'R')):
    Q=V*A_(sg,1,1);tip=ss(338,356,V[:,0]);c=np.array(SKIN)*(1-.0*tip[:,None])+np.array([-2,-14,-12])*tip[:,None]*.6;K.add('skin',Q,NN*A_(sg,1,1),c,te_w(s),FC,'te')
    # つめ
    for i in YUBI:
        p=A_(*YUBI[i][3])*A_(sg,1,1);tama(K,'skin',p+A_(-sg*.6,1.7,0),(3.1,1.25,2.0),(255,206,200),W1(**{f'fg{s}{i}3':1}),Rz(-sg*9),(6,12),2.4,'tsume')
    d=nz(A_(10*sg,.4,3));up=A_(0,1,0);tama(K,'skin',A_(326*sg,677.6,31.4),(3.5,1.3,2.5),(255,206,200),W1(**{f'fg{s}02':1}),Ry(-sg*17),(6,12),2.4,'tsume')
    # 手首の 白いフリルと 革のひも(原作の絵は 両手)
    for x0,x1,f0 in((252,259.5,1),(277,269.5,-1)):
        n=132;a=np.linspace(0,2*np.pi,n,endpoint=False);u=np.linspace(0,1,7)[:,None];wv=np.sin(a*11)*.5+np.sin(a*7+1)*.35;r=(10.6+ (u**1.3)*4.6)+wv*2.3*u**1.2;X=x1+(x0-x1)*u+np.cos(a*11+.8)*.9*u;P=np.stack([X*sg*np.ones((7,n)),682.5+np.cos(a)*r*.96,-8+np.sin(a)*r*1.05],-1);sheet(K,'white',P,WHITE,ARM(s),(P-A_(0,682.5,-8))*A_(0,1,1)+A_(-f0*sg*2,0,0),.6,(212,209,226),True,name='tekubi',edge=True)
    a=np.linspace(0,2*np.pi,40,endpoint=False);himo(K,'body',np.stack([np.full(40,264.5*sg),682.5+np.cos(a)*11,-8+np.sin(a)*12],1),np.stack([0*a,np.cos(a),np.sin(a)],1),3.6,1.2,(112,66,56),ARM(s),8,True,name='tekubi_kawa');tama(K,'metal',A_(264.5*sg,682.5+8.2,-8+9.6),(3,2.6,2.6),BRASS,ARM(s),Rx(45),(7,10),3,'tekubi_kanagu')
# ---- 11. スカート(青): 5枚の はぎれ + 奥の暗い布。 はしは 絵の画素
HIPS=W1(hips=1)
def legw(P):      # すそは 少しだけ 足に ついていく
    r=np.zeros((len(P),len(NB)));y=940-P[:,1];k=ss(420,500,y)*.22;l=ss(-40,40,P[:,0]);r[:,BI['hips']]=1-k;r[:,BI['legL']]=k*l;r[:,BI['legR']]=k*(1-l);return r
pz=lambda L,sd='f':f2(SUK,L,sd)
def wrapth(a):a=np.array(a,float);return a
VINE=[]
def karakusa(M,org,ux,uy,S_,off,C,W,rev=1):      # 金の から草: 曲線を (θ,py) に のせる。S_=[(点の列, 太さ)]
    for L,w in S_:
        L=cr(np.array(L,float),30);th=org[0]+(L[:,0]*ux[0]*rev+L[:,1]*uy[0]);y=org[1]+(L[:,0]*ux[1]*rev+L[:,1]*uy[1]);P=M.p(th,y,off);N=nz(P-np.stack([0*y,P[:,1],M.zc(y)*np.ones(30)],1));t=np.linspace(0,1,30);himo(K,'metal',P,N,w,.35,C,W,5,taper=.35+.65*np.sin(np.pi*np.clip(t*.92+.06,0,1))**.6,name='karakusa')
def uzu(x,y,r,a0,mawari,n=12,sg=1):      # うずまき: 外から 中へ
    t=np.linspace(0,1,n);a=np.radians(a0)+sg*t*mawari*2*np.pi;q=r*(1-.78*t);return np.stack([x+np.cos(a)*q,y+np.sin(a)*q],1)
KADO=[(np.r_[[(1,-2),(5,-7),(11,-9)],uzu(17,-13,6,70,-1.15)[::1]],.95),(np.r_[[(3,-5),(3,-13)],uzu(8,-20,5.2,160,1.1)],.9),([(11,-9),(19,-5),(27,-6),(33,-3)],.8),([(8,-8),(9,-16),(15,-24),(13,-31)],.75),([(14,-25),(20,-27),(22,-23)],.7),([(24,-6),(28,-12),(33,-11)],.65),([(3,-13),(1,-22),(4,-29)],.65)]
def panel(L0,L1,nc,name,off=1.2,c=BLUE,hem=None,kado=(1,1),naka=None,border=1,sd0='f',sd1='f',nr=34,lift=None):
    """L0,L1: 左右の はしの線(θ,py の列: 上→下)  hem(u)=すその 上げ下げ"""
    A,B=rs(L0,nr),rs(L1,nr);u=np.linspace(0,1,nc);Q=A[:,None]*(1-u[:,None])+B[:,None]*u[:,None];t=np.linspace(0,1,nr)[:,None]
    if hem is not None:Q[...,1]+=hem(u)[None]*ss(.25,1,t)
    P=SUK.p(Q[...,0],Q[...,1],off+(0 if lift is None else lift(u)[None]*t**1.5));out=P-np.stack([0*Q[...,0],P[...,1],SUK.zc(Q[...,1])],-1);d=ss(.55,1,t)*np.ones_like(Q[...,0]);N=sheet(K,'body',P,col(c,1+.06*d),legw,out,1.5,BLUE2,name=name);R=nr
    if border:
        k=lambda r,q:P[r,q]+N[r,q]*1.1;dx=np.linalg.norm(P[-1,1]-P[-1,0]);ic=max(1,int(round(4.5/dx)));dy=np.linalg.norm(P[-1,0]-P[-2,0]);ir=R-1-max(1,int(round(6/dy)));r0=int(nr*(.30 if border==1 else border))
        pts=[(r,ic) for r in range(r0,ir)]+[(ir,q) for q in range(ic,nc-ic)]+[(r,nc-1-ic) for r in range(ir,r0,-1)];H=rs(np.array([k(*q) for q in pts]),150);Nq=nz(rs(np.array([N[q] for q in pts]),150));e=np.linspace(0,1,150);himo(K,'metal',H,Nq,1.25,.4,GOLD,legw,6,taper=np.minimum(1,np.minimum(e,1-e)*14+.15),name=name+'_kin')
        for side,on in((0,kado[0]),(1,kado[1])):
            if not on:continue
            q=Q[ir,ic if side==0 else nc-1-ic];du=(Q[ir,min(nc-1,ic+3)]-Q[ir,ic]) if side==0 else (Q[ir,nc-1-ic-3]-Q[ir,nc-1-ic]);ln=np.linalg.norm(SUK.p(np.array([q[0]]),np.array([q[1]]))-SUK.p(np.array([q[0]+du[0]]),np.array([q[1]+du[1]])));dv=(Q[ir-4,ic if side==0 else nc-1-ic]-q);lv=np.linalg.norm(P[ir-4,0]-P[ir,0]);w_=np.linalg.norm(P[-1,0]-P[-1,-1]);sc=on*min(1,w_/62);karakusa(SUK,q,du/ln*sc,-dv/lv*sc,KADO,off+2.0,GOLD,legw)
    return P,Q,N
hm=lambda *a:(lambda u:np.interp(u,np.linspace(0,1,len(a)),a))
f_=lambda L:pz(L);b_=lambda L:pz(L,'b')
top=353
# 奥の布(暗い青)
a=np.linspace(0,2*np.pi,120,endpoint=False);py=np.linspace(353,474,26);P=SUK.p(np.broadcast_to(a,(26,120)),py[:,None]*np.ones(120),-3.0);hole=None;sheet(K,'body',P,(34,66,104),legw,P-A_(0,540,5),1.2,(28,52,84),True,name='oku_nuno')
# 前の まん中: 左はし(313→316) 右はし(424→417)
panel(f_([(334,top),(318,400),(313,440),(311.5,484)]),f_([(388,top),(414,400),(424,442),(419,485)]),40,'mae',1.6,hem=hm(2,0,3,9,5,1),lift=lambda u:3*np.exp(-((u-.46)/.06)**2),kado=(1,.62))
# 前の まん中の布の から草(原作: 365 のあたりの たて模様)
TATE=[(np.r_[[(0,0),(2,-9),(-2,-18)],uzu(-7,-22,4.5,10,-1.0)],.85),([(2,-9),(6,-18),(4,-28),(7,-36)],.9),(np.r_[[(5,-20),(10,-24)],uzu(14,-20,4,200,1.0)],.75),([(-2,-16),(-3,-26),(1,-33)],.7),([(4,-28),(-1,-34),(-2,-40)],.65)]
q=f_([(371,478)])[0];e=f_([(376,478)])[0]-q;karakusa(SUK,q,A_(e[0]/5,0),A_(0,1),TATE,4.2,GOLD,legw)
# 本人の右(絵の左)の横 → 後ろ / 左の横 → 後ろ
def yoko(s):
    m=(lambda L:f_(L)) if s<0 else (lambda L:f_(L))
    if s<0:L1=m([(322,top),(312,395),(305.5,430),(296,481)]);L0=b_([(414,top),(440,400),(458,440),(477,490)]);L0[:,0]-=0;L1[:,0]=L1[:,0]%(2*np.pi)
    else:L0=m([(398,top),(416,395),(428,436),(449,488)]);L1=b_([(306,top),(280,400),(262,440),(243,490)])
    if s<0:panel(L0,L1,44,'migi',1.2,hem=hm(-8,-14,-9,0,-3,0),kado=(.8,1))
    else:panel(L0,L1,44,'hidari',1.2,hem=hm(0,-3,-8,-15,-10,-4),kado=(1,.8))
yoko(-1);yoko(1)
panel(b_([(404,top),(428,400),(442,440),(456,498)]),b_([(322,top),(300,400),(284,440),(268,498)]),48,'ushiro',2.6,hem=hm(-2,2,4,4,2,-2),kado=(.9,.9))
q=b_([(360,494)])[0];karakusa(SUK,q,A_(e[0]/5*.9,0),A_(0,1.15),TATE,4.6,GOLD,legw);karakusa(SUK,q,A_(-e[0]/5*.9,0),A_(0,1.15),TATE[:4],4.6,GOLD,legw)
# ---- 12. クリーム色の ペチコートと ひだ
n=420;a=np.linspace(0,2*np.pi,n,endpoint=False);py=np.linspace(430,484,10);P=PET.p(np.broadcast_to(a,(10,n)),py[:,None]*np.ones(n),0);surf(K,'cream',P,col(CREAM,.93*np.ones((10,n))),legw,P-A_(0,480,5),True,'pechi')
def frill(y0,y1,amp,k,flare,off,name,ph=0,c=CREAM,dip=0):
    u=np.linspace(0,1,15)[:,None];w=np.sin(a*k+ph+.9*np.sin(a*5+ph))+.45*np.sin(a*(k*1.62)+2*ph);w2=np.cos(a*k+ph+.9*np.sin(a*5+ph));sd=np.sin(a)**2;Y=y0+(y1-y0)*u+dip*sd*u-dip*.0+3.6*w2*u**1.5;r=off+flare*u**1.35+amp*w*u**1.1;P=PET.p(a[None]+.016*np.sin(a*k+ph+1.6)*u,np.minimum(Y,543.),r);sh=1-.10*ss(.3,-1.3,w)[None]*np.ones_like(u);ao=1-.72*ss(.0,-1.2,w)[None]*(1-.45*u)-.25*(1-u)**3
    sheet(K,'cream',P,col(c,sh),legw,P-A_(0,450,5),.9,np.array(c)*.80,True,name=name,ao=ao)
    N=gn(P,True,P-A_(0,450,5));mi=[i for i in range(n) if w[i]<w[i-1] and w[i]<=w[(i+1)%n]]
    for i in mi:
        e=slice(3 if i%2 else 6,15);himo(K,'linem',P[e,i]+N[e,i]*.7,N[e,i],.45,.2,(150,122,98),legw,4,taper=np.linspace(.05,1,15-e.start),name='hida_sen')
frill(483,511,8.5,17,9,2.5,'frill',.4,dip=-5);frill(478,517,5,13,0,-9,'frill_oku',1.9,np.array(CREAM)*.86,dip=3)
a=np.linspace(0,2*np.pi,160,endpoint=False);Q=PET.p(a,483+0*a,2.3);himo(K,'cream',Q,nz((Q-A_(0,455,5))*A_(1,0,1)),1.6,1.0,CREAM,legw,6,True,name='frill_wa')
# ---- 13. ベルト(右が高く 左へ下がる)
class Oshi:      # ベスト・すそ・スカートの いちばん外
    zc=staticmethod(ZC)
    def r(s,th,py):py=np.broadcast_to(np.asarray(py,float),np.shape(th));return np.maximum(BS.r(th,np.minimum(py,468)),SUK.r(th,py)+1.4)
    p=Maru.p;th=Maru.th;on=Maru.on
OS=Oshi()
def belty(th):      # 輪の高さ(py): 前 X-50→362, X+80→404 / 後ろ X-45→365, X+70→395
    x=np.sin(th)*BEST.r(th,np.full(np.shape(th),360.))*1.25;return np.where(np.cos(th)>0,380.5+x*.335,378.5+x*.27)
n=200;a=np.linspace(0,2*np.pi,n,endpoint=False);yb=gaussian_filter(belty(a),4,mode='wrap');wd=7.2;rows=[]
rr=np.maximum(gaussian_filter(OS.r(a,yb-5),5,mode='wrap'),gaussian_filter(OS.r(a,yb+6),5,mode='wrap')-3)+2.2
def belt_p(th,dy,off=0):t=np.mod(th,2*np.pi)/(2*np.pi)*n;r=np.interp(t,np.arange(n+1),np.r_[rr,rr[:1]])+off+.25*dy;y=np.interp(t,np.arange(n+1),np.r_[yb,yb[:1]])+dy;return np.stack([np.sin(th)*r,940-y,ZC(y)+np.cos(th)*r],-1)
P=np.stack([belt_p(a,d,o) for d,o in((-wd,-.9),(-wd+.9,.5),(-wd*.4,.8),(wd*.4,.8),(wd-.9,.5),(wd,-.9))]);surf(K,'leather',P,BROWN,W1(hips=1),(P-A_(0,560,8))*A_(1,0,1),True,'belt')
bth=lambda px,sd='f':float(OS.th([px],[float(380+(px-360)*.33)],sd)[0])
def bn(t):e=1e-3;q=belt_p(np.array([t-e,t+e]),0,0);T=nz(q[1]-q[0]);return T,nz(np.cross(T,A_(0,1,0)))*(1 if np.cross(T,A_(0,1,0))@(belt_p(np.array([t]),0)[0]-A_(0,560,8))>0 else -1)
def waku(t,w,h,off,C=BRASS,th_=.95,pin=True,W=W1(hips=1)):      # 四角い 金具
    T,N=bn(t);U=nz(np.cross(N,T));U=U if U[1]>0 else -U;c=belt_p(np.array([t]),0,off)[0];q=np.linspace(0,2*np.pi,28,endpoint=False);sg=lambda v:np.sign(v)*np.abs(v)**.38;L=c+T*(sg(np.cos(q))*w)[:,None]+U*(sg(np.sin(q))*h)[:,None];himo(K,'metal',L,N,th_,th_*.9,C,W,8,True,name='kanagu')
    if pin:himo(K,'metal',np.stack([c-T*w*1.02,c+N*.7,c+T*w*.95+N*.4]),U,.8,.8,C,W,6,name='kanagu_bo')
    return c,T,N,U
waku(bth(364),6.2,9.6,1.6);waku(bth(379.5),.9,8.6,1.7,pin=False,th_=1.0)
for px in(336,391,424):t=bth(px);T,N=bn(t);enban(K,'body',belt_p(np.array([t]),0,.85)[0],N,1.15,.25,(48,24,26),W1(hips=1),10,'ana')
# ベルトに巻いた 細い革(323 と 403)
def maki(px,w,y0,y1,sd='f'):
    t=bth(px,sd);T,N=bn(t);U=nz(np.cross(N,T));U=U if U[1]>0 else -U;c=belt_p(np.array([t]),0,0)[0];L=[c+U*(-y0)+N*.4,c+U*(wd+.6)+N*2.3,c+U*0+N*2.5,c-U*(wd+.6)+N*2.3,c-U*y1+N*1.6];himo(K,'leather',cr(L,18),N,w,.8,(128,70,60),W1(hips=1),8,name='maki');return c,T,N,U
c1,T1,N1,U1=maki(322,3.3,-9,15);c2,T2,N2,U2=maki(404,3.1,-9,17)
# 右: 輪(312,381) → ななめの革 → ポーチ
def wa(c,N,r,C=BRASS,th_=.85,W=HIPS):x=nz(np.cross(A_(0,1,0),N));y=np.cross(N,x);a=np.linspace(0,2*np.pi,22,endpoint=False);himo(K,'metal',c+x*(np.cos(a)*r)[:,None]+y*(np.sin(a)*r)[:,None],N,th_,th_,C,W,7,True,name='wa')
p0=OS.on([(313,378)],'f',5)[0];wa(p0,nz(p0*A_(1,0,1)),6.2)
pts=OS.on([(309,383),(302,393),(296,402),(288,412),(279,418)],'f',4.5);Nn=nz((pts-A_(0,540,8))*A_(1,0,1)+A_(0,12,0));himo(K,'leather',cr(pts,26),rs(Nn,26),4.3,1.1,BROWN,HIPS,8,name='naname');c=OS.on([(288,411)],'f',6)[0];enban(K,'metal',c,Nn[3],1.8,1.1,BRASS,HIPS,12,'byo')
# ---- 14. ポーチ  (中心, 回し, 半分の大きさ: 前後=幅 / 上下 / 外への厚み)
def pouch(c,R,w,h,d,W=HIPS,name='pouch'):
    """自分の向き: x=幅 y=上 z=外"""
    f=lambda p:np.asarray(p,float)@R.T+c;add=lambda mat,P,N,C,cl=False,nm='':K.add(mat,f(P),np.asarray(N)@R.T,C,W,grid(*np.asarray(P).shape[:2],cl),name+nm)
    # 本体: 上が丸い(前から見て)。断面(y,z)を x に のばす
    a=np.linspace(0,np.pi,14);prof=np.r_[[(-h,-d),(-h,d*.86),(-h+1.5,d)],np.stack([h-d+np.sin(a)*d*1.0,np.cos(a)*d],1),[(-h,-d)]];prof=rs(prof,64);k=8
    for u in range(1):
        xs=np.array([-w,-w+.5,-w+1.6,w-1.6,w-.5,w]);ins=np.array([1.6,.55,0,0,.55,1.6]);ce=A_(0,0);P=np.stack([[(x,p[0]-np.sign(p[0])*i*min(1,abs(p[0])/h*1.2),p[1]-np.sign(p[1])*i*min(1,abs(p[1])/d)) for p in prof] for x,i in zip(xs,ins)]);N=gn(P,out=P-A_(0,0,0));add('leather',P,N,np.array(BROWN)*.96,nm='_hon')
        for sx,row in((-1,P[0]),(1,P[-1])):q=np.r_[[row.mean(0)],row];add_=K.add('leather',f(q),np.tile(A_(sx,0,0),(len(q),1))@R.T,np.array(BROWN)*.9,W,[(0,i+1,i+2) for i in range(len(row)-1)],name+'_yoko')
    # ふた: 背中の上 → 前へ かぶさる。下のはしは 丸い
    nx=22;x=np.linspace(-1,1,nx)*(w+1.0);yb_=-h*.02-(-h*.30)*0;pr=np.r_[[(h-d-2,-d-1.1)],np.stack([h-d+np.sin(a)*(d+1.3),-np.cos(a)*(d+1.3)],1)[1:-1],[(h-d,d+1.4)]];bot=lambda q:-h*.10+ (h*.16)*np.abs(q/(w+1))**4
    L=[rs(np.r_[pr,[(y,d+1.9) for y in np.linspace(h-d-2,bot(q),5)]],26) for q in x];P=np.stack([[(q,p[i][0],p[i][1]) for q,p in zip(x,L)] for i in range(26)]);N=gn(P,out=P);sheet(K,'leather',f(P),np.array(BROWN)*1.04,W,N@R.T,1.5,BROWN2,name=name+'_futa');e=P[-2]+A_(0,0,1.0);himo(K,'linem',f(rs(P[-3]+A_(0,0,.95),30)),A_(0,0,1)@R.T,.35,.2,(84,42,38),W,4,name=name+'_nui')
    # 留め具
    b=bot(0);himo(K,'leather',f([(0,b+12,d+3.0),(0,b+4,d+3.4),(0,b-6,d+3.2),(0,b-13,d+1.7)]),A_(0,0,1)@R.T,4.6,.9,BROWN2,W,8,name=name+'_hi');q=np.linspace(0,2*np.pi,26,endpoint=False);sg=lambda v:np.sign(v)*np.abs(v)**.4;himo(K,'metal',f(np.stack([sg(np.cos(q))*6.6,b-4+sg(np.sin(q))*5,0*q+d+4.0],1)),A_(0,0,1)@R.T,.8,.8,BRASS,W,7,True,name=name+'_kana');tama(K,'metal',f([0,b+7,d+4.2]),(1.9,1.9,1.3),BRASS,W,R,(7,12),name=name+'_byo')
    for sx in(-1,1):
        n_=A_(sx,0,0);himo(K,'leather',f([(sx*(w+.2),h*.42,0),(sx*(w+1.5),h*.36,0),(sx*(w+1.5),-h*.02,0),(sx*(w+.3),-h*.08,0)]),n_@R.T,5.0,.9,BROWN2,W,8,name=name+'_yokohi');tama(K,'metal',f([sx*(w+2.6),h*.30,0]),(1.3,2,2),BRASS,W,R,(7,12),name=name+'_yokobyo');himo(K,'linem',f([(sx*(w+.3),-h*.34,z_) for z_ in np.linspace(-d+1.5,d-1.5,8)]),n_@R.T,.4,.25,(84,42,38),W,4,name=name+'_yokonui')
    # 下の ぬい目
    for y_ in(-h*.52,):himo(K,'linem',f([(x_,y_-1.5*np.cos(x_/w*1.3),d+.15) for x_ in np.linspace(-w+2,w-2,14)]),A_(0,0,1)@R.T,.35,.2,(84,42,38),W,4,name=name+'_nui2')
RP=Rz(-30)@Ry(-90)          # 右(−X)の外を 向く: z→−X
pouch(A_(-98,514,14),Rz(-29)@Ry(-90)@Rx(0),29,37,15,name='pouchR');pouch(A_(96,515,16),Rz(27)@Ry(90),26,38,15,name='pouchL')
# 左の後ろの 筒
def tsutsu(c,R,r,h):
    f=lambda p:np.asarray(p,float)@R.T+c;a=np.linspace(0,2*np.pi,30,endpoint=False);pr=[(0,h+4),(r*.55,h+3.4),(r*.9,h+1.6),(r*1.0,h-.5),(r,h-1),(r,-h+2),(r*.9,-h),(0,-h)];P=np.stack([[(np.cos(t)*q,y,np.sin(t)*q) for t in a] for q,y in pr]);N=gn(P,True,P);K.add('leather',f(P),N@R.T,BROWN,HIPS,grid(len(pr),30,True),'tsutsu')
    himo(K,'metal',f(np.stack([np.cos(a)*(r+.5),0*a+h-1.5,np.sin(a)*(r+.5)],1)),np.stack([np.cos(a),0*a,np.sin(a)],1)@R.T,1.5,.7,BRASS,HIPS,6,True,name='tsutsu_wa');himo(K,'leather',f(np.stack([np.cos(a)*(r+.5),0*a-h*.35,np.sin(a)*(r+.5)],1)),np.stack([np.cos(a),0*a,np.sin(a)],1)@R.T,2.6,.7,BROWN2,HIPS,6,True,name='tsutsu_obi')
tsutsu(A_(84,540,-46),Rz(22)@Rx(6),13.5,21)
# ---- 15. 金のお守りと 青いふさ
c=OS.on([(404,418)],'f',7)[0];c[2]=max(c[2],SUK.on([(404,425)],'f',6)[0][2]);No=A_(.18,0,1);enban(K,'metal',c,No,(10.6,10.0),1.6,(206,182,132),HIPS,28,'omamori');a=np.linspace(0,2*np.pi,30,endpoint=False);xo=nz(np.cross(A_(0,1,0),nz(No)));himo(K,'metal',c+nz(No)*1.2+xo*(np.cos(a)*9.8)[:,None]+A_(0,1,0)*(np.sin(a)*9.3)[:,None],No,1.1,1.0,(188,152,92),HIPS,7,True,name='omamori_waku')
pt=lambda L:[c+nz(No)*1.9+xo*x+A_(0,1,0)*y for x,y in L]
for L in([(-4.6,-3.5),(0,5.0),(4.6,-3.5),(-4.6,-3.5)],[(-3,-5),(0,-1.2),(3,-5)],[(0,5),(0,-1.2)]):himo(K,'metal',pl(pt(L),24),No,.55,.45,(150,116,70),HIPS,5,name='omamori_moyo')
kf=Wrow([(0,{'hips':1}),(900,{'hips':1})]);z=c[2];himo(K,'metal',[c+A_(.3,-10,0),c+A_(.8,-15,1),c+A_(1.2,-21,1.5)],(0,0,1),1.5,1.5,(140,92,62),HIPS,8,name='fusa_himo');tama(K,'gem',c+A_(1.4,-25,1.8),(2.7,2.7,2.7),(226,232,250),HIPS,name='fusa_tama',n=(9,14))
ZF=SUK.on([(405,480)],'f',9)[0][2]-c[2]-1.8
fu=tab([(0,2.0),(.06,3.6),(.14,3.9),(.2,3.3),(.3,4.6),(.6,6.3),(1,7.3)]);a=np.linspace(0,2*np.pi,44,endpoint=False);u=np.linspace(0,1,18);P=np.stack([np.stack([c[0]+1.4+np.cos(a)*fu(q)*(1+.07*np.sin(a*11)*ss(.2,.5,q)),c[1]-27-36*q-1.3*np.sin(a*9)*ss(.9,1,q),c[2]+1.8+max(ZF,0)*q+np.sin(a)*fu(q)*.8*(1+.07*np.sin(a*11)*ss(.2,.5,q))],1) for q in u]);ao=1-.35*ss(0,-1,np.sin(a*11))[None]*ss(.2,.5,u)[:,None];surf(K,'body',P,col((74,112,196),1+.18*u[:,None]*np.ones(44)),HIPS,P-P.mean(1,keepdims=True),True,'fusa',ao)
K.add('body',np.r_[[P[-1].mean(0)+A_(0,1,0)],P[-1]],np.tile(A_(0,-1,0),(45,1)),(50,76,150),HIPS,[(0,1+i,1+(i+1)%44) for i in range(44)],'fusa_soko')
exec(open('/home/claude/mirei/karada3.py').read())
