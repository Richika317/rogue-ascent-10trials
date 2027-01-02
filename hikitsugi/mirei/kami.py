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
fl_=np.sin(np.arctan2(P[...,0]-KNOT[0],(KNOT[1]-P[...,1])*.9+np.abs(P[...,2]-KNOT[2])*.5)*26);P=P+nz(P-A_(0,800,-8))*(fl_*.38*ss(6,40,d_))[...,None];C=np.array(HM)*(1-.10*ss(60,150,Y-60*0)[...,None]*ss(150,200,Y)[...,None]);C=C*(1-.05*ss(.2,-1,fl_)[...,None]);low=ss(150,205,Y)[...,None];C=C*(1-low*.55)+np.array(HS)*low*.55
surf(K,'hairm',P,C,HD,P-A_(0,800,-8),True,'atama',ao=1-.25*ss(.1,-1.2,fl_)-.2*ss(185,206,Y));K.add('hairm',np.r_[[A_(-1,859.6,-12)],P[0]],np.r_[[A_(0,1,0)],nz(P[0]-A_(0,800,-8))],HM,HD,[(0,1+i,1+(i+1)%150) for i in range(150)],'tsumuji')
def men_sen(pts,off,w=.32,C=SEN,W=HD,n=24,taper=True,M=KAMI,mat='lineh'):      # (θ,py) の点 → 面の上の 細い線
    L=cr(np.array(pts,float),n);P=M.p(L[:,0],L[:,1],off);t=np.linspace(0,1,n);himo(K,mat,P,nz(P-A_(0,800,-8)),w,.16,C,W,4,taper=.25+.75*np.sin(np.pi*t)**.5 if taper else None,name='kami_sen')
# 後頭部の 流れの線: はえぎわ → 結び目
kth=np.pi-.50
for q,y0 in((1.75,172),(1.95,180),(2.2,190),(2.5,198),(2.8,202),(3.14,203),(3.5,201),(3.85,196),(4.15,188),(4.4,176),(4.55,160),(4.65,142),(1.62,150)):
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
# 横の 大きな束(分け目から 顔の横へ)。 右(絵の左)
Pr,Nr=taba2([(351,86),(338,88.5),(-58,97,'t'),(-79,112,'t'),(-91,132,'t'),(-92,152,'t'),(-74,173,'t'),(338,183.5)],[(354,88),(343,90.5),(333.5,100),(329,112),(326,126),(321,142),(322,158),(326,173),(336,183.5)],[(0,-1.2),(.15,1.2),(.5,2.4),(1,1.4)],3.0,HL,HM,34,15,mizo=2,kage=-.75);suji(Pr,Nr,[.3,.66])
Pr2,Nr2=taba2([(321,142),(319.5,157),(325,168),(339,175.5)],[(321,142),(325,156),(331,167),(339,175.5)],[(0,.6),(1,1.8)],1.0,HL,HM,16,7)
# 左(絵の右)
Pl_,Nl=taba2([(356,88),(370,89.5),(384,99.5),(390,112),(394,126),(397,140),(397.5,157),(393,172),(381.5,183.5)],[(356,86),(372,87.5),(58,96,'t'),(79,111,'t'),(91,131,'t'),(92,151,'t'),(75,173,'t'),(381.5,183.5)],[(0,-1.2),(.15,1.3),(.5,2.5),(1,1.4)],3.0,HL,HM,34,15,mizo=2,kage=-.6);suji(Pl_,Nl,[.34,.7])
taba2([(398,142),(394,157),(389,168),(380.5,176.5)],[(398,142),(400,158),(395,170),(380.5,176.5)],[(0,.8),(1,2.0)],1.0,HL,HM,16,7)
# 外がわの 束と はね
def soto_(sg):
    m=(lambda L:[(360-sg*(360-x)*-1*-1 if 0 else (x if sg<0 else 720-x),y) for x,y in L])
    return m
# ---- 自由な束(軸の線 + 外の向き)
def fusa(Q,w,o,C0=HL,C1=HM,atsu=.34,n=26,W=HD,name='fusa',h=((0,.45),(.12,.8),(.35,1),(.62,.92),(.82,.62),(.94,.28),(1,0)),sj=(),smooth=True,tone=None,ao=None):
    Q=cr(np.array(Q,float),n) if smooth else np.array(Q,float);n=len(Q);T=nz(np.gradient(Q,axis=0));o=np.asarray(o(Q) if callable(o) else o,float);o=np.broadcast_to(o,Q.shape) if o.ndim==1 else rs(o,n);o=nz(o-(o*T).sum(1,keepdims=True)*T);s=np.cross(T,o);t=np.linspace(0,1,n);r=w*np.interp(t,*zip(*h));a=np.array([(-1,-.12),(-.72,.52),(-.36,.88),(0,1.),(.36,.88),(.72,.52),(1,-.12),(.5,-.30),(0,-.36),(-.5,-.30)]);P=Q[:,None]+s[:,None]*(a[:,0]*r[:,None])[...,None]+o[:,None]*(a[:,1]*atsu*np.minimum(r,w)[:,None])[...,None];na=a[:,0]*atsu**2*2.,a[:,1];N=nz(s[:,None]*(a[:,0]*.9)[None,:,None]+o[:,None]*(a[:,1])[None,:,None]);c=(ss(0,.3,t)*ss(1.05,.5,t))[:,None,None];C=(np.array(C1,float)*(1-c)+np.array(C0,float)*c);ur=np.where(a[:,1]<0,1,0)[None,:,None];C=C*(1-ur)+(np.array(HS)*.97)*ur
    if tone is not None:C=C*tone(t)[:,None,None]
    A=(1-.10*np.abs(a[:,0])**6)[None]*np.ones((n,1))*(1 if ao is None else ao);K.add('hairm',P,N,C*np.ones(P.shape),W,grid(n,10,True),name,A)
    for q in sj:
        i=q*3+3;j0=int(np.floor(i));f=i-j0;L=(P[:,j0]*(1-f)+P[:,min(6,j0+1)]*f);M_=nz(N[:,j0]*(1-f)+N[:,min(6,j0+1)]*f);e=slice(1,int(n*.9));himo(K,'lineh',(L+M_*.22)[e],M_[e],.30,.14,SEN,W,4,taper=.2+.8*np.sin(np.pi*np.linspace(0,1,len(L[e])))**.6,name='suji')
    return P
X_=lambda px,py,z:(px-360,940-py,z)
# 外へ はねる束
fusa([X_(332,92,2),X_(314,106,-8),X_(304,126,-16),X_(298,145,-22),X_(290,157,-27),X_(276.5,161,-32)],10.5,lambda Q:np.stack([np.full(len(Q),-1.),np.full(len(Q),.25),np.full(len(Q),.45)],1),HM,HS,n=34,sj=(0.1,),atsu=.3)
fusa([X_(392,96,0),X_(406,112,-10),X_(413,132,-19),X_(419,148,-26),X_(429,157.5,-31),X_(443,161,-35)],10.5,lambda Q:np.stack([np.full(len(Q),1.),np.full(len(Q),.25),np.full(len(Q),.45)],1),HM,HS,n=34,sj=(0.1,),atsu=.3)
fusa([X_(408,120,-8),X_(416,140,-13),X_(420,160,-15),X_(418,176,-14),X_(413,188,-12)],5.5,(1,0,.5),HM,HS,n=24);fusa([X_(311,122,-8),X_(304,142,-13),X_(300,160,-15),X_(303,175,-13),X_(310,184,-10)],5.5,(-1,0,.5),HM,HS,n=24)
# 細い 輪の毛
fusa([X_(326,98,0),X_(306,112,-8),X_(291,130,-12),X_(284.5,146,-13),X_(284,158,-12)],2.2,(-1,.3,.3),HM,HS,n=22);fusa([X_(304,160,-8),X_(297,168,-8),X_(299,177,-7),X_(307,181.5,-6)],1.5,(-1,0,.4),HM,HS,n=16)
# 胸の前へ たれる 長い横髪
KL=Wchain(['kbL1','kbL2'],[BP['kbL1'],BP['kbL2']]);KR=Wchain(['kbR1','kbR2'],[BP['kbR1'],BP['kbR2']])
for m,W in((-1,KR),(1,KL)):
    if m<0:
        fusa([X_(313,150,20),X_(315,172,24),X_(319,194,27),X_(326,214,30),X_(330,230,35),X_(325,239,39),X_(316,241,40)],9.0,(-.35,0,1),HL,HM,n=34,W=W,sj=(-.35,.3));fusa([X_(310,160,14),X_(313,184,19),X_(319,206,24),X_(324,224,30),X_(322,234,35)],6.0,(-.6,0,1),HM,HS,n=28,W=W,sj=(0,));fusa([X_(319,165,18),X_(325,190,22),X_(331,210,27),X_(333,226,33),X_(329,235,38)],4.5,(0,0,1),HL,HM,n=26,W=W)
    else:
        fusa([X_(401,155,18),X_(394,176,24),X_(391,198,28),X_(393,218,32),X_(401,234,38),X_(412,242,42),X_(419,240,43)],8.6,(.3,0,1),HL,HM,n=36,W=W,sj=(-.3,.35));fusa([X_(406,160,12),X_(400,184,19),X_(398,206,24),X_(403,224,32),X_(411,235,38),X_(417,233,40)],6.0,(.6,0,1),HM,HS,n=28,W=W,sj=(0,));fusa([X_(395,168,16),X_(388,192,23),X_(387,214,29),X_(393,232,37),X_(403,243,42)],4.4,(0,0,1),HL,HM,n=26,W=W)
# えりあしの 小さな はね
for px,py,z,dx in((347,202,-24,-5.5),(373,202,-24,5.5)):fusa([X_(px,py-6,z),X_(px+dx*.3,py+3,z-3),X_(px+dx*.9,py+7,z-6),X_(px+dx*1.35,py+4,z-8)],1.1,(0,0,-1),HM,HS,n=14)
# あほ毛
AH=W1(ahoge=1);fusa([X_(347,89,13),X_(340.5,82,17),X_(336.5,73,18),X_(339.5,64.5,16),X_(349,60.5,14),X_(358,63.5,13),X_(362.5,71.5,13)],4.9,lambda Q:np.stack([(Q[:,0]+12)*-.2,(Q[:,1]-870)*-.1,np.full(len(Q),1.)],1)+A_(-.25,.35,0),HL,HM,n=34,W=AH,h=((0,.35),(.2,.75),(.42,1),(.62,.9),(.8,.55),(.93,.22),(1,0)),atsu=.28,sj=(.1,))
# ---- ポニーテール
JK=[X_(383,90,-43),X_(388,80,-51),X_(404,77,-62),X_(418,94,-72),X_(427,128,-78),X_(432,180,-84),X_(438,240,-88),X_(448,300,-90),X_(470,352,-88),X_(500,398,-84),X_(524,436,-80),X_(537,470,-77),X_(530,498,-75)]
JQ=cr(np.array(JK,float),240);JT=nz(np.gradient(JQ,axis=0));jt=np.linspace(0,1,240)
JW=tab([(0,3.5,4),(.05,9,10),(.11,15,17),(.2,18,21),(.33,20,24),(.5,23,25),(.64,28,24),(.78,31,20),(.9,26,15),(1,18,10)])      # 横と奥の 半分の幅
Jx=nz(np.cross(JT,A_(.15,0,1)));Jx=np.where(Jx[:,:1]<0,-Jx,Jx)
for i in range(1,240):
    if Jx[i]@Jx[i-1]<0:Jx[i]*=-1
Jx=nz(gaussian_filter(Jx,(10,0),mode='nearest'));Jz=nz(np.cross(Jx,JT));Jz=np.where(Jz[:,2:]<0,-Jz,Jz);KTW=Wchain([f'kt{i}' for i in range(1,7)])
def jp(t,a,k,dx=0,dz=0):
    t=np.asarray(t,float);g=lambda A:np.stack([np.interp(t,jt,A[:,e]) for e in range(3)],1);rx,rz=JW(t);return g(JQ)+g(Jx)*((np.sin(a)*rx*k+dx))[:,None]+g(Jz)*((np.cos(a)*rz*k+dz))[:,None]
# 芯(濃い色): すき間から 見える
n=70;a=np.linspace(0,2*np.pi,28,endpoint=False);P=np.stack([jp(np.linspace(0,.90,n),q,.66*np.interp(np.linspace(0,1,n),[0,.06,.85,1],[1.5,1.1,.9,.02])) for q in a],1);surf(K,'hairm',P,HS,KTW,P-P.mean(1,keepdims=True),True,'pony_shin',ao=.8*np.ones(P.shape[:2]))
rg=np.random.default_rng(11);NT=22
for i in range(NT):
    a0=i/NT*2*np.pi+rg.uniform(-.07,.07);lay=i%3;te=[1.,.90,.80][lay]+rg.uniform(-.06,.0);t=np.linspace(0.0,te,46);s=t/te;tw=.35*np.sin(i*1.7)*s;ph=rg.uniform(0,6.28);k=(.95+.10*(lay==1)-.04*(lay==2)+rg.uniform(-.05,.05))*(1-.0*s);wv=rg.uniform(2,5.5)*s*ss(.25,.9,s);A=a0+tw;Q=jp(t,A,k,dx=wv*np.sin(s*7+ph)+np.sin(a0)*9*ss(.72,1,s),dz=wv*.5*np.cos(s*6+ph));c=jp(t,A,0);o=Q-c;
    # 毛先は 曲がって 巻く(向きを 少しずつ 回して つなぎ直す)
    d=np.diff(Q,axis=0);ln=np.linalg.norm(d,axis=1);d=nz(d);v_=nz(A_(1,0,0)*rg.uniform(.5,1)+A_(0,0,1)*rg.uniform(-.5,.5)+A_(0,.1,0));inn=rg.random()>.84;v_=-v_ if inn else v_;ang=(rg.uniform(.3,.8) if inn else rg.uniform(.15,.75))*ss(.62,1,s[1:])**1.5+.30*np.sin(s[1:]*9+ph)*ss(.15,.5,s[1:]);u_=nz(v_-(d@v_)[:,None]*d);d2=d*np.cos(ang)[:,None]+u_*np.sin(ang)[:,None];Q=np.r_[Q[:1],Q[:1]+np.cumsum(d2*(ln*(1-.25*ss(.7,1,s[1:])))[:,None],0)]
    Wi=11.2*rg.uniform(.6,1.45);front=np.cos(a0);lt=HL if front<-.1 or np.sin(a0)>.3 else HM
    fusa(Q,Wi,o+1e-3,lt,HM if lt is HL else HS,atsu=.42,W=KTW,smooth=False,h=((0,.42),(.06,.8),(.3,1.12),(.6,1.05),(.8,.78),(.93,.36),(1,0)),sj=((.1,) if i%2 else ()),name='pony')
# 大きく 巻く 毛先(正面の絵を なぞった)
MK=[([(452,255,-84),(468,300,-88),(492,345,-86),(520,385,-80),(545,420,-76),(560,450,-74),(556,474,-72),(540,482,-70)],8.5),([(446,290,-94),(458,340,-94),(482,388,-88),(500,425,-82),(506,458,-78),(498,488,-76),(504,508,-74),(522,510,-73),(538,494,-72)],9.5),([(438,300,-84),(452,352,-84),(474,398,-80),(494,432,-76),(516,452,-72),(534,470,-70),(530,490,-70),(514,492,-70)],8),([(462,310,-92),(490,352,-90),(514,392,-84),(528,430,-80),(522,466,-78),(505,478,-76)],8),([(470,330,-82),(505,362,-78),(535,388,-74),(553,412,-72),(551,430,-72)],5.5),([(434,270,-92),(440,330,-94),(456,380,-90),(470,415,-84),(470,445,-80),(482,470,-78),(500,472,-77)],7.5)]
for L,w in MK:fusa([X_(*p) for p in L],w,lambda Q:np.stack([np.full(len(Q),.25),np.full(len(Q),.0),np.full(len(Q),1. if w<8.2 else -1.)],1),HL,HM,atsu=.36,n=52,W=KTW,h=((0,0),(.12,.55),(.35,1),(.62,1),(.8,.75),(.92,.42),(1,0)),sj=(-.3,.3),name='maki')
# 横に うく 細い毛
for L,w in(([(428,110,-66),(446,140,-66),(458,175,-68),(470,210,-72),(490,225,-76),(494,245,-78)],2.6),([(430,98,-62),(452,128,-62),(468,165,-64),(476,205,-68),(483,222,-70)],1.9),([(470,272,-82),(486,292,-82),(489,312,-82),(482,330,-82)],2.6),([(462,300,-80),(480,322,-78),(500,338,-76),(520,356,-74),(534,384,-73)],3.0),([(424,92,-74),(440,92,-80),(450,95,-84)],1.6)):fusa([X_(*p) for p in L],w,(.3,0,1),HL,HM,n=26,W=KTW,h=((0,0),(.15,.8),(.5,1),(.8,.6),(1,0)),name='hoso')
# ---- リボン(こん色) と 金のもよう
RB=(38,56,92);RB2=(30,42,72)
a=np.linspace(0,2*np.pi,30,endpoint=False);ax=nz(np.array(JK[1],float)-np.array(JK[0],float));x_=nz(np.cross(ax,A_(0,0,1)));y_=np.cross(ax,x_)
for h_,r_,w_ in((3,12.5,4.6),):Q=np.array(JK[0],float)+ax*h_+x_*(np.cos(a)*r_)[:,None]+y_*(np.sin(a)*r_)[:,None];himo(K,'body',Q,x_*np.cos(a)[:,None]+y_*np.sin(a)[:,None],w_,1.3,RB,HD,8,True,name='ribon_wa')
kn=np.array(X_(385,86,-57),float);tama(K,'body',kn,(5,5.5,4),RB,HD,name='ribon_musubi',n=(8,14))
def obi2(Q,w,o,C=RB,W=HD,n=36,tp=None):Q=cr(np.array(Q,float),n);himo(K,'body',Q,o,w,.9,C,W,8,taper=tp,name='ribon');return Q
# 前の絵に見える 大きな輪 (405,108)→(434,122)→(423,143), 後ろの絵の 上の輪 (338,88)→(358,62)
obi2([kn,X_(392,84,-38),X_(407,106,-26),X_(424,115,-28),X_(435,123,-34),X_(432,133,-40),X_(422,143,-44),X_(405,122,-50),kn],3.3,(.1,-.55,1.),n=60)
obi2([kn,X_(378,74,-66),X_(368,62,-70),X_(361,60,-70),X_(362,70,-68),X_(372,82,-64),kn],5.0,(.2,.3,-1),n=44);obi2([kn,X_(400,92,-64),X_(412,102,-66),X_(410,110,-66),X_(398,104,-64),kn],4.2,(.2,.3,-1),n=40)
for L,w in(([kn,X_(393,104,-62),X_(396,130,-68),X_(397,155,-70),X_(399,172,-70)],4.6),([kn,X_(404,112,-50),X_(420,140,-46),X_(431,166,-44),X_(437,186,-44),X_(432,206,-44)],5.0)):
    Q=obi2(L,w,(.25,0,-1) if w<4.8 else (.35,0,1),tp=np.interp(np.linspace(0,1,36),[0,.15,.9,1],[.7,1,1,.1]));o_=nz(A_(.25,0,-1) if w<4.8 else A_(.35,0,1))
    for dd in(1,-1):
        T_=nz(np.gradient(Q,axis=0));s_=np.cross(T_,o_);g=Q[14:33]+s_[14:33]*(dd*w*.66*np.interp(np.linspace(0,1,19),[0,.7,1],[1,1,.1]))[:,None]
        for f_s in(1,-1):himo(K,'metal',g+o_*f_s*1.0,o_*f_s,.42,.25,(176,156,104),HD,5,name='ribon_kin')
# ---- 髪かざり(左の束の上)
def nose(px,py,o=5.2):      # px 395〜411 → θ 42〜66度(横の絵の 前後の場所に 合わせた)
    px,py=np.atleast_1d(np.asarray(px,float)),np.atleast_1d(np.asarray(py,float));return KAMI.p(np.radians(np.interp(px,[393,413],[41,68])),py-3,o+.3)
q=nose([396,398,403,408],[118,118.5,117,118.5]);himo(K,'metal',cr(q,14),nz(q.mean(0)-A_(0,820,-8)),1.0,.8,BRASS,HD,7,taper=np.interp(np.linspace(0,1,14),[0,.5,1],[.5,1,.7]),name='pin_eda')
q=nose([404,406.5,409],[117.5,115,114]);himo(K,'metal',cr(q,8),nz(q.mean(0)-A_(0,820,-8)),.8,.7,BRASS,HD,6,name='pin_eda2')
q=nose(np.linspace(395,410,8),np.linspace(128,123.5,8),5.9);himo(K,'metal',q,nz(q.mean(0)-A_(0,820,-8)),1.5,1.2,BRASS,HD,8,name='pin_bou')
for e in(0,-1):tama(K,'metal',q[e],(2.1,2.1,1.9),(214,188,132),HD,name='pin_tama',n=(7,12))
A1,B1=np.array([(396,130.5),(411.5,125.5)]),np.array([(398.5,137),(412.5,131.5)]);u=np.linspace(0,1,9)[:,None];v=np.linspace(0,1,4)[:,None,None];q=(A1[0]*(1-u)+A1[1]*u)[None]*(1-v)+(B1[0]*(1-u)+B1[1]*u)[None]*v;P=np.array([nose(r[:,0],r[:,1],5.2) for r in q]);sheet(K,'white',P,(244,243,248),HD,P-A_(0,820,-8),1.5,name='pin_ita')
