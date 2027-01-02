# ミレイの髪。丸い面 + 手本の線をなぞった 束(左の線・右の線) + ポニーテール
HL=(223,231,248);HM=(203,212,238);HS=(165,172,213);HD_=(128,130,184);SEN=(150,160,206)
ZK=lambda py:np.interp(py,[80,95,130,170,205],[-12,-10,-8,-6,0])
KT=tab([(81,6,-2,-22),(83,17,9,-34),(87,27,19,-43),(93,35.5,28,-51),(102,43,36.5,-58),(115,49.5,45,-64),(130,53.5,50.5,-67),(145,54.5,52,-66.5),(160,54,51,-62.5),(175,52,49,-54),(188,48.5,46,-42),(200,43,42,-27),(215,37,38,-20)])
yk=np.arange(81,214,1.2);KAMI=Maru(yk,gaussian_filter(np.array([ell_r(KT(y)[0],KT(y)[1],KT(y)[2],float(ZK(y)),TH,2.1) for y in yk]),(1,2),mode=('nearest','wrap')),ZK)
KNOT=A_(23,940-87,-43)
# ---- 頭の丸い面(結び目へ 引き上げた髪)
def hm_edge(a):      # はえぎわの高さ: 前は 前髪の下, 横は 耳の上, 後ろは えりあし
    d=np.abs(np.mod(a+np.pi,2*np.pi)-np.pi);return np.interp(d,[0,.9,1.25,1.55,1.9,2.3,2.7,3.15],[112,122,150,163,182,195,202,204.5])
a=np.linspace(0,2*np.pi,150,endpoint=False);u=np.linspace(0,1,44)[:,None];Y=81.05+(hm_edge(a)-81.05)*u**.85;off=np.where(True,-3.2,0);P=KAMI.p(np.broadcast_to(a,Y.shape),Y,-3.0);d_=np.linalg.norm(P-KNOT,axis=-1)
an=np.arctan2(P[...,0]-KNOT[0],-(P[...,2]-KNOT[2])+ (P[...,1]-KNOT[1])*.0);back=ss(.4,-.3,np.cos(a))[None]
fl_=np.sin(np.arctan2(P[...,0]-KNOT[0],(KNOT[1]-P[...,1])*.9+np.abs(P[...,2]-KNOT[2])*.5)*26);P=P+nz(P-A_(0,800,-8))*(fl_*.38*ss(6,40,d_))[...,None];C=np.array(HM)*(1-.10*ss(60,150,Y-60*0)[...,None]*ss(150,200,Y)[...,None]);C=C*(1-.05*ss(.2,-1,fl_)[...,None]);low=ss(150,205,Y)[...,None];C=C*(1-low*.34)+np.array(HS)*low*.34;C=C*(1-back[...,None]*A_(.085,.075,.035))
surf(K,'hairm',P,C,HD,P-A_(0,800,-8),True,'atama',ao=1-.25*ss(.1,-1.2,fl_)-.2*ss(185,206,Y));K.add('hairm',np.r_[[A_(-1,859.6,-12)],P[0]],np.r_[[A_(0,1,0)],nz(P[0]-A_(0,800,-8))],HM,HD,[(0,1+i,1+(i+1)%150) for i in range(150)],'tsumuji')
def men_sen(pts,off,w=.32,C=SEN,W=HD,n=24,taper=True,M=KAMI,mat='lineh'):      # (θ,py) の点 → 面の上の 細い線
    L=cr(np.array(pts,float),n);P=M.p(L[:,0],L[:,1],off);t=np.linspace(0,1,n);himo(K,mat,P,nz(P-A_(0,800,-8)),w,.16,C,W,4,taper=.25+.75*np.sin(np.pi*t)**.5 if taper else None,name='kami_sen')
# 後頭部の 流れの線: はえぎわ → 結び目
kth=np.pi-.50
for q,y0 in((1.75,170),(2.15,188),(2.65,201),(3.3,202),(4.0,192),(4.5,168)):
    e=(kth+.0,92);m=(q*.45+kth*.55+ (.10 if q<kth else -.10),y0*.42+96*.58);men_sen([(q,y0),(q*.80+kth*.20,y0*.72+96*.28),m,(q*.15+kth*.85,98)],-2.1,.34)
# ---- 束: 左右の線(正面の画素) の間に張る
def taba2(L,R,off,mori,C0=HL,C1=HM,n=26,nu=9,sd='f',W=HD,M=KAMI,mizo=2,ura=True,name='taba',kage=None,tip=1,zadd=None,ao0=None,uti=1.6):
    """off: 面からの浮き(数 or 表[(t,浮き)])  mori: まん中の盛り上がり"""
    cv=lambda Z:np.array([(np.radians(z[0]),z[1]) if len(z)>2 else (float(M.th([z[0]],[min(max(z[1],81.5),213)],sd)[0]),z[1]) for z in Z],float);ln=lambda Z:M.p(Z[:,0],Z[:,1]);L,R=cr(cv(L),80),cr(cv(R),80)
    def rl(Z):q=ln(Z);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];x=np.linspace(0,d[-1],n);return np.stack([np.interp(x,d,Z[:,e]) for e in(0,1)],1)
    L,R=rl(L),rl(R);u=np.linspace(0,1,nu);Q=L[:,None]*(1-u[:,None])+R[:,None]*u[:,None];t=np.linspace(0,1,n);th=Q[...,0];of=np.interp(t,*zip(*off)) if not np.isscalar(off) else np.full(n,float(off));wd=np.linalg.norm(ln(R)-ln(L),axis=1);b=np.minimum(mori,wd*.28)[:,None]*(np.sin(np.pi*u)[None]**.8)-uti*np.abs(2*u-1)[None]**3*np.minimum(1,wd/12)[:,None];gr=np.zeros_like(b)
    if mizo:gr=-.30*np.minimum(1,wd/14)[:,None]*(np.cos(2*np.pi*mizo*u)[None]*.5+.5)*np.sin(np.pi*u)[None]
    P=M.p(th,np.clip(Q[...,1],81.5,None) if 0 else Q[...,1]*1.,of[:,None]+b+gr)
    # 表の外(下へ はみ出た所)は そのまま 前後を のばす
    lowm=Q[...,1]>213
    if zadd is not None:P[...,2]+=zadd(Q)
    N=gn(P,out=P-A_(0,800,-8));c=ss(.0,.55,t)[:,None,None]*ss(1.0,.55,t)[:,None,None];C=np.array(C1,float)*(1-c)+np.array(C0,float)*c;C=C*(1-.07*(np.abs(2*u-1)**4)[None,:,None])*np.ones(P.shape);ao=(1-.30*(np.abs(2*u-1)**6)[None]*np.ones_like(b)) *(1-.35*ss(.18,0,t)[:,None])
    if kage is not None:k_=ss(*((.45,1.) if kage>0 else (.55,0.)),u)[None,:,None];C=C*(1-abs(kage)*k_)+np.array(HS)*abs(kage)*k_
    if ao0 is not None:ao=ao*ao0(t)[:,None]
    K.add('hairm',P,N,C,W,grid(n,nu),name,ao)
    if ura:
        B=P-N*(1.1*np.minimum(1,wd/8))[:,None,None]*(.35+.65*np.sin(np.pi*u))[None,:,None];K.add('hairm',B,-N,np.array(HS)*.94,W,grid(n,nu),name+'_ura',ao*.8)
    return P,N
def suji(P,N,us,w=.24,C=SEN,W=HD,t0=.04,t1=.9,o=.25):      # 束の上の 細い線
    n,nu=P.shape[:2];tt_=np.linspace(t0,t1,26)
    for q in us:
        i=tt_*(n-1);j=q*(nu-1)*np.ones(26);g=lambda A:np.stack([map_coordinates(A[...,e],[i,j],order=1) for e in range(3)],1);nn=nz(g(N));himo(K,'lineh',g(P)+nn*o,nn,w,.14,C,W,4,taper=.2+.8*np.sin(np.pi*np.linspace(0,1,26))**.6,name='suji')
OKU=[(0,-1.5),(.25,.6),(1,1.0)]
# 奥の 濃い紫(分け目の すき間に 見える)
p_,n_=taba2([(350,87),(336,91),(327,103),(322,124)],[(360,87),(375,90),(390,103),(399,126)],-.9,.5,HD_,HD_,14,13,mizo=0,ura=False,name='oku_murasaki',uti=0)
# まん中の前髪: 5束
MAE=[([(352,93),(340,97.5),(329,109),(321,124),(318.5,139),(323,154.5)],[(353,91),(346,100),(339,112),(334,127),(331,142),(323,154.5)],.6,[.5]),
 ([(358,93),(372,97),(388,109),(398,125),(400,140),(393.5,151.5)],[(356,91),(366,101),(374,114),(379,128),(385,141),(393.5,151.5)],.6,[.45]),
 ([(350,94),(345,101),(338,114),(335,130),(337,143),(341.5,153.5)],[(354,91),(351,102),(347,115),(345.5,130),(345,143),(341.5,153.5)],1.2,[]),
 ([(360,94),(366,101),(373.5,115),(376,130),(375,142),(369,152)],[(355,91),(358,102),(362,116),(364,130),(365.5,142),(369,152)],1.3,[.5]),
 ([(350.5,85.5),(350,93),(348.5,103),(346,117),(345.5,133),(349,146),(357.5,157.5)],[(358,85.5),(360,93),(364,103),(368.5,117),(370,132),(367,145.5),(357.5,157.5)],2.2,[.30,.62])]
for L,R,o,sj in MAE:P,N=taba2(L,R,[(0,-2.2 if o<2 else .4),(.18,o-.6),(.8,o),(1,o-.9)],2.1,HL,HM,28,11,mizo=1);suji(P,N,sj[:1])
ZH=lambda Q:-14*ss(118,152,Q[...,1])*ss(np.radians(82),np.radians(42),np.abs((Q[...,0]+np.pi)%(2*np.pi)-np.pi))      # ほほに そわせる(面は 顔から 15 うきすぎる)
for L,R in(([(366,92),(377,104),(384,119),(386.5,134),(381,148)],[(367,91),(384,106),(392,121),(395,137),(381,148)]),([(354,92),(343,104),(336,119),(333.5,134),(337.5,148)],[(353,91),(336,106),(327,121),(324,137),(337.5,148)])):taba2(L,R,[(0,-1.5),(.2,-.6),(1,-2)],1.2,HL,HM,20,9,mizo=0,zadd=lambda Q:-7*ss(112,148,Q[...,1]),name='umeru')
# 横の 大きな束(分け目から 顔の横へ)。 右(絵の左)
Pr,Nr=taba2([(351,86),(338,88.5),(-58,97,'t'),(-79,112,'t'),(-91,132,'t'),(-92,152,'t'),(-74,173,'t'),(338,183.5)],[(354,88),(343,90.5),(333.5,100),(329,112),(326,126),(321,142),(322,158),(326,173),(336,183.5)],[(0,-1.2),(.15,1.2),(.5,2.4),(1,1.4)],3.0,HL,HM,34,15,mizo=2,kage=-.75,zadd=ZH);suji(Pr,Nr,[.3,.66])
Pr2,Nr2=taba2([(321,142),(319.5,157),(325,168),(339,175.5)],[(321,142),(325,156),(331,167),(339,175.5)],[(0,.6),(1,1.8)],1.0,HL,HM,16,7,zadd=ZH)
# 左(絵の右)
Pl_,Nl=taba2([(356,88),(370,89.5),(384,99.5),(390,112),(394,126),(397,140),(397.5,157),(393,172),(381.5,183.5)],[(356,86),(372,87.5),(58,96,'t'),(79,111,'t'),(91,131,'t'),(92,151,'t'),(75,173,'t'),(381.5,183.5)],[(0,-1.2),(.15,1.3),(.5,2.5),(1,1.4)],3.0,HL,HM,34,15,mizo=2,kage=-.6,zadd=ZH);suji(Pl_,Nl,[.34,.7])
taba2([(398,142),(394,157),(389,168),(380.5,176.5)],[(398,142),(400,158),(395,170),(380.5,176.5)],[(0,.8),(1,2.0)],1.0,HL,HM,16,7,zadd=ZH)
# 外がわの 束と はね
def soto_(sg):
    m=(lambda L:[(360-sg*(360-x)*-1*-1 if 0 else (x if sg<0 else 720-x),y) for x,y in L])
    return m
# ---- 自由な束(軸の線 + 外の向き)
def fusa(Q,w,o,C0=HL,C1=HM,atsu=.34,n=26,W=HD,name='fusa',h=((0,.45),(.12,.8),(.35,1),(.62,.92),(.82,.62),(.94,.28),(1,0)),sj=(),smooth=True,tone=None,ao=None,uc=None,nb=0):
    Q=cr(np.array(Q,float),n) if smooth else np.array(Q,float);n=len(Q);T=nz(np.gradient(Q,axis=0));o=np.asarray(o(Q) if callable(o) else o,float);o=np.broadcast_to(o,Q.shape) if o.ndim==1 else rs(o,n);o=nz(o-(o*T).sum(1,keepdims=True)*T);s=np.cross(T,o);t=np.linspace(0,1,n);r=w*np.interp(t,*zip(*h));a=np.array([(-1,-.12),(-.72,.52),(-.36,.88),(0,1.),(.36,.88),(.72,.52),(1,-.12),(.5,-.30),(0,-.36),(-.5,-.30)]);P=Q[:,None]+s[:,None]*(a[:,0]*r[:,None])[...,None]+o[:,None]*(a[:,1]*atsu*np.minimum(r,w)[:,None])[...,None];na=a[:,0]*atsu**2*2.,a[:,1];N=nz(s[:,None]*(a[:,0]*.9)[None,:,None]+o[:,None]*(a[:,1])[None,:,None]);N=N if not nb else nz(N*(1-nb)+o[:,None]*np.where(a[:,1]<0,-1,1)[None,:,None]*nb);c=(ss(0,.3,t)*ss(1.05,.5,t))[:,None,None];C=(np.array(C1,float)*(1-c)+np.array(C0,float)*c);ur=np.where(a[:,1]<0,1,0)[None,:,None];C=C*(1-ur)+(np.array(HS)*.97 if uc is None else np.array(uc,float))*ur;bl=(ss(170,400,940-P[...,1])*.9*ss(25,60,P[...,0]))[...,None];C=C*(1-bl)+C*A_(.945,.975,.99)*bl
    if tone is not None:C=C*tone(t)[:,None,None]
    A=(1-.10*np.abs(a[:,0])**6)[None]*np.ones((n,1))*(1 if ao is None else ao);K.add('hairm',P,N,C*np.ones(P.shape),W,grid(n,10,True),name,A)
    for q in sj:
        i=q*3+3;j0=int(np.floor(i));f=i-j0;L=(P[:,j0]*(1-f)+P[:,min(6,j0+1)]*f);M_=nz(N[:,j0]*(1-f)+N[:,min(6,j0+1)]*f);e=slice(1,int(n*.9));himo(K,'lineh',(L+M_*.22)[e],M_[e],.30,.14,SEN,W,4,taper=.2+.8*np.sin(np.pi*np.linspace(0,1,len(L[e])))**.6,name='suji')
    return P
X_=lambda px,py,z:(px-360,940-py,z)
# 外へ はねる束
fusa([X_(332,92,2),X_(314,106,-8),X_(304,126,-11),X_(298,145,-12),X_(290,157,-11),X_(276.5,161,-8)],10.5,lambda Q:np.stack([np.full(len(Q),-1.),np.full(len(Q),.25),np.full(len(Q),.45)],1),HM,HS,n=34,sj=(0.1,),atsu=.3)
fusa([X_(392,96,0),X_(406,112,-10),X_(413,132,-16),X_(419,148,-18),X_(429,157.5,-17),X_(443,161,-14)],10.5,lambda Q:np.stack([np.full(len(Q),1.),np.full(len(Q),.25),np.full(len(Q),.45)],1),HM,HS,n=34,sj=(0.1,),atsu=.3)
fusa([X_(408,120,-8),X_(416,140,-13),X_(420,160,-15),X_(418,176,-14),X_(413,188,-12)],5.5,(1,0,.5),HM,HS,n=24);fusa([X_(311,122,-8),X_(304,142,-13),X_(300,160,-15),X_(303,175,-13),X_(310,184,-10)],5.5,(-1,0,.5),HM,HS,n=24)
# 細い 輪の毛
fusa([X_(326,98,0),X_(306,112,-8),X_(291,130,-12),X_(284.5,146,-13),X_(284,158,-12)],2.2,(-1,.3,.3),HM,HS,n=22);fusa([X_(304,160,-8),X_(297,168,-8),X_(299,177,-7),X_(307,181.5,-6)],1.5,(-1,0,.4),HM,HS,n=16)
# 胸の前へ たれる 長い横髪
KL=Wchain(['kbL1','kbL2'],[BP['kbL1'],BP['kbL2']]);KR=Wchain(['kbR1','kbR2'],[BP['kbR1'],BP['kbR2']])
YK_=((-1,KR,(-.35,0,1),[([(322.6,160,18),(322.6,185,24),(321.8,200,27),(325.5,215,31),(327,226.6,35),(321,238.4,39),(315.5,243.5,40)],6.6,(.1,)),([(326,168,19),(327.5,192.6,23),(330.5,212,28),(333,223.6,33),(330,235.4,37),(323.5,243.5,39)],4.8,()),([(316,160,12),(316,187,19),(315.2,201.5,23),(319,217.7,28),(321.5,229.5,33),(318,238,36)],3.8,()),([(333,172,20),(336,188,23),(336.5,200,26),(333.5,210,28)],2.2,())]),
 (1,KL,(.3,0,1),[([(398,160,18),(398.6,186.7,25),(396.4,201.5,29),(399.3,216,33),(406.7,228,38),(412.2,238,42),(408,248,43)],6.6,(.1,)),([(391,165,19),(393.4,185,23),(390.5,200,27),(393.4,214.8,32),(402.3,228,38),(410.5,236.5,42),(421,240.6,43)],5.0,()),([(403,158,12),(403.5,178,18),(401.6,192.6,23),(403.8,210.3,28),(410.4,222,33),(417,232.5,37),(420.5,243,39)],3.8,()),([(386,172,20),(383.5,188,23),(383.5,200,26),(386.5,211,28)],2.2,())]))
def zsita(x,py,z):      # 耳の 前から まっすぐ たれて、胸の 服の 上に のる
    z=z-np.interp(py,[158,185,205,225,245],[14,16,17,17,16])
    if py>214:
        th=SOTO_B.th([x],[float(py)],'f');z=max(z,float(SOTO_B.p(th,np.array([float(py)]),0)[0,2])+4.5)
    return z
SOTO_B=BEST
for m,W,o_,LL in YK_:
    for L,w,sj in LL:fusa([X_(p[0],p[1],zsita(*p)) for p in L],w,o_,HL if w>5 else HM,HM if w>5 else HS,n=36,W=W,sj=sj,atsu=.36,h=((0,.55),(.15,.85),(.45,.9),(.7,1.02),(.85,.75),(.94,.38),(1,0)),uc=HM,name='mae_naga')
# えりあしの 小さな はね
for px,py,z,dx in((347,202,-24,-5.5),(373,202,-24,5.5)):fusa([X_(px,py-6,z),X_(px+dx*.3,py+3,z-3),X_(px+dx*.9,py+7,z-6),X_(px+dx*1.35,py+4,z-8)],1.1,(0,0,-1),HM,HS,n=14)
# あほ毛
AH=W1(ahoge=1);fusa([X_(347,89,13),X_(340.5,82,17),X_(336.5,73,18),X_(339.5,64.5,16),X_(349,60.5,14),X_(358,63.5,13),X_(362.5,71.5,13)],4.9,lambda Q:np.stack([(Q[:,0]+12)*-.2,(Q[:,1]-870)*-.1,np.full(len(Q),1.)],1)+A_(-.25,.35,0),HL,HM,n=34,W=AH,h=((0,.35),(.2,.75),(.42,1),(.62,.9),(.8,.55),(.93,.22),(1,0)),atsu=.28,sj=(.1,))
# ---- ポニーテール: 大きな S の字の 本体(太い束 11本を すき間なく) + 巻いた毛先 3つ + 手本をなぞった 細い毛
HMo,HSo=HM,HS;HM=(196,208,236);HS=(160,171,212)
JK=[X_(383,90,-41),X_(386,81,-45),X_(396,75,-50),X_(408,88,-55),X_(419,119,-60),X_(428,175,-64),X_(433,230,-68),X_(441,285,-71),X_(455,335,-74),X_(482,375,-76),X_(511,403,-76),X_(527,431,-75),X_(523,455,-74),X_(508,465,-73)]
ZU=lambda L:[(x,y,z+np.interp(y,[120,230,285,335,375,430],[17,18,17,13,8,3])) for x,y,z in L]
def arc(Q,n):Q=cr(np.array(Q,float),600);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];x=np.linspace(0,d[-1],n);return np.stack([np.interp(x,d,Q[:,e]) for e in range(3)],1)
JQ=arc(JK,240);JT=nz(np.gradient(JQ,axis=0));jt=np.linspace(0,1,240)
JW=tab([(0,3.5,4),(.035,8,9),(.08,12,14),(.15,13,17),(.26,16.5,21),(.40,20.5,23),(.53,23,24),(.66,25,21),(.78,22,17),(.88,16,12),(.95,9,7),(1,1.5,1.5)])      # 横と奥の 半分の幅(長さの割合)
Jx=nz(np.cross(JT,A_(.15,0,1)));Jx=np.where(Jx[:,:1]<0,-Jx,Jx)
for i in range(1,240):
    if Jx[i]@Jx[i-1]<0:Jx[i]*=-1
Jx=nz(gaussian_filter(Jx,(10,0),mode='nearest'));Jz=nz(np.cross(Jx,JT));Jz=np.where(Jz[:,2:]<0,-Jz,Jz);KTW=Wchain([f'kt{i}' for i in range(1,7)])
def jp(t,a,k,dx=0,dz=0):
    t=np.asarray(t,float);g=lambda A:np.stack([np.interp(t,jt,A[:,e]) for e in range(3)],1);rx,rz=JW(t);return g(JQ)+g(Jx)*((np.sin(a)*rx*k+dx))[:,None]+g(Jz)*((np.cos(a)*rz*k+dz))[:,None]
n=80;a=np.linspace(0,2*np.pi,30,endpoint=False);P=np.stack([jp(np.linspace(0,.985,n),q,.80*np.interp(np.linspace(0,1,n),[0,.06,.9,1],[1.25,1.05,1.,.9])) for q in a],1);surf(K,'hairm',P,col(HS,1.03),KTW,P-P.mean(1,keepdims=True),True,'pony_shin',ao=.9*np.ones(P.shape[:2]))
rg=np.random.default_rng(5);NT=11
for i in range(NT):
    a0=i/NT*2*np.pi+.16*np.sin(i*2.3);te=[1.,.975,.99,.96][i%4];t=te*np.linspace(0.0,1,92)**1.5;s=t/te;tw=.42*np.sin(s*3.0)+.10*np.sin(s*6+i);k=.60+.05*(i%2);Q=jp(t,a0+tw,k);rx,rz=JW(t);o=Q-jp(t,0,0);wb=np.sqrt((np.cos(a0+tw)*rx)**2+(np.sin(a0+tw)*rz)**2)*(.80+.22*((i*7)%5)/4);WM=wb.max();hh=[(float(x),float(y)) for x,y in zip(s,wb/WM*np.interp(s,[0,.8,.93,1],[1,1,.6,.02]))]
    lt=HL if (i%3) else HM
    fusa(Q,WM,o+1e-3,lt,HM if lt is HL else col(HM,.96),atsu=.30,nb=.6,W=KTW,smooth=False,h=hh,sj=((-.35,.3) if i%2 else (.05,)),name='pony')
MH=((0,0),(.10,.55),(.3,1),(.6,1.02),(.78,.80),(.91,.42),(1,0))
MAKI=[([(437,262,-94),(447,310,-97),(470,355,-95),(504,390,-91),(532,420,-87),(542,451,-82),(536,478,-79),(520,494,-77),(505,489,-76),(500,476,-76),(510,472,-76)],13.5,-1),
 ([(428,262,-70),(437,315,-68),(458,358,-67),(488,390,-67),(509,418,-67),(510,442,-67),(496,455,-67),(484,447,-67)],11.5,1),
 ([(452,270,-90),(468,320,-92),(497,356,-91),(525,385,-88),(541,412,-85),(540,438,-83),(524,452,-82)],9.,.3)]
for L,w,f_ in MAKI:fusa([X_(*p) for p in ZU(L)],w,lambda Q,f_=f_:np.stack([np.full(len(Q),.35),np.full(len(Q),.25),np.full(len(Q),float(f_))],1),HL,HM,atsu=.34,nb=.45,n=64,W=KTW,h=MH,sj=(-.35,.25),name='maki',uc=col(HM,.97))
GK=lambda L,k=.86:[(434+(630-X/3.476-434)*k,30+Y/3.476,z) for X,Y,z in L]      # うしろの絵の点 → u
HOSO=[([(437,134,-64),(456,152,-65),(471,178,-67),(476.5,196,-69),(475,214,-71)],1.7),([(452,186,-66),(472,199,-67),(487,212,-69),(495,225,-70),(493,237,-71)],2.5),([(458,262,-78),(478,288,-78),(490.5,313,-77),(487,336,-76)],2.3),
 ([(462,312,-78),(490,336,-76),(516,353,-75),(538,380,-74),(548,404,-73),(560,420,-72),(557,431,-72)],2.5),([(530,396,-76),(553,430,-75),(565,456,-74),(560,474,-73),(546,477,-72)],2.4),([(418,345,-74),(440,374,-72),(470,404,-70),(500,426,-69)],3.0),([(408,300,-78),(411,335,-78),(424,366,-77),(444,388,-76)],3.4),
 (GK([(635,250,-90),(540,320,-92),(485,420,-94),(500,500,-95),(570,550,-95)]),2.1),(GK([(600,370,-92),(470,460,-97),(412,550,-99),(440,620,-99),(520,632,-98)]),3.9),(GK([(530,640,-100),(480,710,-102),(430,830,-103),(450,960,-102)]),2.3),(GK([(500,905,-102),(330,980,-104),(212,1080,-102),(215,1190,-100)]),3.9),(GK([(320,1060,-98),(172,1130,-98),(125,1190,-97),(152,1242,-96)]),2.6),
 (GK([(440,1100,-102),(428,1230,-102),(468,1310,-101),(535,1330,-100)]),2.8),(GK([(700,960,-104),(600,1110,-106),(430,1205,-105),(245,1222,-102)]),7.5),(GK([(520,930,-108),(600,962,-109),(720,905,-107)]),2.3),(GK([(735,370,-76),(795,470,-74),(822,560,-72),(800,640,-72)],1.),4.6),(GK([(735,620,-106),(790,740,-108),(740,880,-108),(620,1010,-107)],1.),6.5)]
def nemoto(L):      # 根もとを 本体の 中へ つなぐ
    q=np.array([X_(*p) for p in L],float);i=int(np.argmin(np.linalg.norm((JQ-(q[0]+A_(0,16,0)))*A_(1,1,.4),axis=1)));return np.r_[[JQ[max(i-14,0)]*.75+q[0]*.25,JQ[i]*.45+q[0]*.55+A_(0,3,0)],q]
for L,w in HOSO:fusa(nemoto(ZU(L)),w,(.5,.1,.9) if L[0][2]>-85 else (.4,.1,-.9),HL,HM,n=40,atsu=.38,W=KTW,h=((0,0),(.10,.12),(.2,.5),(.38,1),(.6,.95),(.82,.62),(.95,.25),(1,0)),sj=((.1,) if w>3.5 else ()),name='hoso',uc=col(HM,.97))
HM,HS=HMo,HSo
# ---- リボン(こん色) と 金のもよう
RB=(38,56,92);RB2=(30,42,72)
a=np.linspace(0,2*np.pi,30,endpoint=False);ax=nz(np.array(JK[1],float)-np.array(JK[0],float));x_=nz(np.cross(ax,A_(0,0,1)));y_=np.cross(ax,x_)
for h_,r_,w_ in((3,11,3.2),):Q=np.array(JK[0],float)+ax*h_+x_*(np.cos(a)*r_)[:,None]+y_*(np.sin(a)*r_)[:,None];himo(K,'body',Q,x_*np.cos(a)[:,None]+y_*np.sin(a)[:,None],w_,1.3,RB,HD,8,True,name='ribon_wa')
kn=np.array(X_(385,87,-56),float);tama(K,'body',kn,(3.6,4.2,3.4),RB,HD,name='ribon_musubi',n=(8,14))
def obi2(Q,w,o,C=RB,W=HD,n=48,tp=None,th_=.55):Q=cr(np.array(Q,float),n);tp=np.interp(np.linspace(0,1,n),*(tp or ([0,.22,.78,1],[.3,1,1,.3])));himo(K,'body',Q,o,w,th_,C,W,8,taper=tp,name='ribon');return Q
obi2([kn,X_(394,88,-44),X_(407,106,-33),X_(424,115,-33),X_(434,123,-38),X_(431,133,-43),X_(421,143,-47),X_(404,122,-52),kn+A_(0,-2,0)],1.5,(.1,-.55,1.),n=64)      # 前から見える 輪
obi2([kn,X_(381,77,-60),X_(373,68,-64),X_(366,64,-66),X_(363,68,-66),X_(367,76,-64),X_(376,83,-60),kn],3.1,(.2,.3,-1))      # 上の 輪
obi2([kn,X_(394,91,-70),X_(405,99,-79),X_(411,108,-84),X_(407,117,-85),X_(399,113,-80),X_(392,98,-69),kn],2.6,(.2,.1,-1))      # 下の 輪
RT=([0,.12,.5,.97,1],[.35,.5,.8,1,.9])
obi2([kn,X_(390,100,-68),X_(392,122,-76),X_(394,146,-79),X_(397,168,-80)],6.0,(.25,0,-1),tp=RT,n=30)
Q=obi2([kn,X_(403,112,-52),X_(417,140,-49),X_(427,166,-48),X_(432,186,-48),X_(430,204,-48)],3.4,(.35,0,1),tp=([0,.12,.5,.9,1],[.4,.6,.9,1,.2]),n=36);o_=nz(A_(.35,0,1))
for dd in(1,-1):
    T_=nz(np.gradient(Q,axis=0));s_=np.cross(T_,o_);g=Q[12:34]+s_[12:34]*(dd*3.4*.62*np.interp(np.linspace(0,1,22),[0,.8,1],[.9,1,.3]))[:,None]
    for f_s in(1,-1):himo(K,'metal',g+o_*f_s*.62,o_*f_s,.40,.2,(176,156,104),HD,5,name='ribon_kin')
# ---- 髪かざり(左の束の上)
def nose(px,py,o=5.2):      # px 395〜411 → θ 42〜66度(横の絵の 前後の場所に 合わせた)
    px,py=np.atleast_1d(np.asarray(px,float)),np.atleast_1d(np.asarray(py,float));M_=KAMI.p(np.radians(np.full(px.shape,49.)),py-3+0*px,o+1.2);M_[:,0]+=(px-403.5)*.96;M_[:,2]-=(px-403.5)*.62;return M_
q=nose([396,398,403,408],[118,118.5,117,118.5]);himo(K,'metal',cr(q,14),nz(q.mean(0)-A_(0,820,-8)),1.0,.8,BRASS,HD,7,taper=np.interp(np.linspace(0,1,14),[0,.5,1],[.5,1,.7]),name='pin_eda')
q=nose([404,406.5,409],[117.5,115,114]);himo(K,'metal',cr(q,8),nz(q.mean(0)-A_(0,820,-8)),.8,.7,BRASS,HD,6,name='pin_eda2')
q=nose(np.linspace(395,410,8),np.linspace(128,123.5,8),5.9);himo(K,'metal',q,nz(q.mean(0)-A_(0,820,-8)),1.5,1.2,BRASS,HD,8,name='pin_bou')
for e in(0,-1):tama(K,'metal',q[e],(2.1,2.1,1.9),(214,188,132),HD,name='pin_tama',n=(7,12))
A1,B1=np.array([(396,130.5),(411.5,125.5)]),np.array([(398.5,137),(412.5,131.5)]);u=np.linspace(0,1,9)[:,None];v=np.linspace(0,1,4)[:,None,None];q=(A1[0]*(1-u)+A1[1]*u)[None]*(1-v)+(B1[0]*(1-u)+B1[1]*u)[None]*v;P=np.array([nose(r[:,0],r[:,1],5.2) for r in q]);sheet(K,'white',P,(244,243,248),HD,P-A_(0,820,-8),1.5,name='pin_ita')
