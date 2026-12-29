# 髪: 全部作り直し。土台(kami_dodai.npz=手本24方向の輪かく)の上に, 手本の線をなぞった束(左の線+右の線+毛先)を並べる
from scipy.ndimage import map_coordinates as mc,gaussian_filter1d as gf1
D_=np.load('kami_dodai.npz');RT,YT_,THT=D_['R'].copy(),D_['ys'],D_['th'];ft_=np.maximum(0,np.cos(THT))**1.5;RT-=np.interp(YT_,[1.46,1.487,1.51,1.532],[0,.007,.012,.016])[:,None]*ft_[None];RT-=.0045;RR=np.c_[RT,RT[:,:1]]
TOP,YC=1.5535,1.507
def rs(th,y):       # 向き(度)と高さ → 半径
    th,y=np.broadcast_arrays(np.asarray(th,float),np.asarray(y,float));yy=np.minimum(y,YC);sp_=th.shape;r=mc(RR,[np.atleast_1d(np.clip((yy-YT_[0])/(YT_[1]-YT_[0]),0,len(YT_)-1.001)),np.atleast_1d((th%360)/5)],order=1,mode='nearest').reshape(sp_);u=np.clip((y-YC)/(TOP-YC),0,.9999);return r*np.sqrt(1-u**2.15)
def on(th,y,off=0.):
    th,y=np.broadcast_arrays(np.asarray(th,float),np.asarray(y,float));r=rs(th,y);e=.004;dy=(rs(th,y+e)-rs(th,y-e))/(2*e);a=np.radians(th);nx=np.stack([np.sin(a),-np.clip(dy,-12,12),np.cos(a)],-1);nx=nz(nx);return np.stack([np.sin(a)*r,y,np.cos(a)*r],-1)+nx*np.asarray(off)[...,None],nx
def fv(p):          # 手本の正面の絵の点(px) → (向き, 高さ)
    x=(p[0]-375)*.51e-3;y=1.60-p[1]*.51e-3;lo,hi=0.,89.
    for _ in range(40):
        m=(lo+hi)/2
        if rs(m*np.sign(x) if x else 0.,y)*np.sin(np.radians(m))<abs(x):lo=m
        else:hi=m
    return (np.sign(x)*lo,y)
HC=np.array((240.,196.,152.));W_H=n.W({'head':1},1)[0]
hair_=[]
def cc(L,k):         # 折れ線 → なめらかな k 点 (長さで等間隔)
    L=np.array(L,float);s=np.r_[0,np.cumsum(np.hypot(np.diff(L[:,0])*.0021,np.diff(L[:,1])))];s/=s[-1];t=np.linspace(0,1,160);q=np.stack([PchipInterpolator(s,L[:,i])(t) for i in(0,1)],-1);P_=on(q[:,0],q[:,1],np.zeros(160))[0];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))];u=np.interp(np.linspace(0,l[-1],k),l,t);return np.stack([np.interp(u,t,q[:,i]) for i in(0,1)],-1)
def taba(Le,Ri,off=.004,thk=.0055,k=20,c=9,col=1.,flick=0.,root=.0,tipoff=0.,suji=2,dk_=0.):      # 束: Le/Ri=左右の線 [(向き,高さ)..], 最後は同じ毛先
    a,b=cc(Le,k),cc(Ri,k);t=np.linspace(0,1,k)[:,None];s=np.linspace(-1,1,c)[None,:];TH=a[:,:1]*(1-s)/2+b[:,:1]*(1+s)/2;Y=a[:,1:]*(1-s)/2+b[:,1:]*(1+s)/2
    wd=np.hypot((a[:,0]-b[:,0])*np.pi/180*.12,a[:,1]-b[:,1])[:,None];th_=np.minimum(thk,wd*.42+.0003);bul=np.sqrt(np.clip(1-s**2,0,1));rt_=ss(0,.16,t)*(1-root)+root
    gr=sum(np.exp(-((s-q)/.10)**2) for q in(np.linspace(-1,1,suji+2)[1:-1]+.07*np.sin(len(hair_)*1.7)))*ss(.12,.5,t)*(1-ss(.80,1.,t));of=(off*rt_ if off>0 else off-.006*(1-rt_))+th_*bul*rt_-.0011*gr*np.minimum(1,wd/.02)+tipoff*t**2+flick*t**4
    P,N=on(TH,Y,of);G=n.gn(P);G=np.where((G*N).sum(-1,keepdims=True)<0,-G,G);G=nz(G*.75+N*.45);sh=(1-.30*np.abs(s)**5*ss(.05,.3,t))*(1-.07*gr)*(1.03-.16*t**1.6)*(1-dk_*(1-ss(0,.17,t)));m_=col*sh[...,None];co=HC*np.concatenate([m_**.85,m_**1.12,m_**1.32],-1);co=co*(1-ss(.35,1.,t)[...,None]*np.array((.05,.15,.22)))
    n_=k*c;F=n.grid(k,c);uv=np.stack([np.broadcast_to((s*.12+rngk.uniform(.15,.85)),(k,c)),np.broadcast_to(t*.96+.02,(k,c))],-1);hair_.append((P,G,co,F,uv))
    Pi,_=on(TH,Y,of-th_*(.35+1.2*bul)*rt_-.0006);hair_.append((Pi,-G,co*np.array((.70,.56,.47)),F,uv))
def tab3(Le,Ri,thk=.006,k=30,c=13,col=1.,suji=3,flick=0.,arch=.10,dk_=0.):      # 左右の線を 立体の点(x,y,z)で決める束
    def r3(L):L=np.array(L,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];s/=s[-1];t=np.linspace(0,1,160);q=np.stack([PchipInterpolator(s,L[:,i])(t) for i in range(3)],-1);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];u=np.linspace(0,l[-1],k);return np.stack([np.interp(u,l,q[:,i]) for i in range(3)],-1)
    a,b=r3(Le),r3(Ri);t=np.linspace(0,1,k)[:,None];s=np.linspace(-1,1,c)[None,:];B0=a[:,None]*(1-s[...,None])/2+b[:,None]*(1+s[...,None])/2;w=np.linalg.norm(a-b,axis=1)[:,None];T=nz(np.gradient((a+b)/2,axis=0));X=nz(b-a+1e-9);X[-1]=X[-2];o=np.cross(T,X);mid=(a+b)/2;rf=mid-np.array((0,1.43,-.01));o=np.where((o*rf).sum(1,keepdims=True)<0,-o,o);o=nz(gf1(o,2,axis=0,mode='nearest'))
    bul=1-s**2;rt_=ss(0,.12,t);th_=np.minimum(thk,w*.42+.0003);gr=sum(np.exp(-((s-q)/.09)**2) for q in(np.linspace(-1,1,suji+2)[1:-1]+.08*np.sin(len(hair_)*1.7)))*ss(.12,.5,t)*(1-ss(.80,1.,t));h=w*arch*bul+th_*np.sqrt(bul)*rt_-.0011*gr*np.minimum(1,w/.02)+flick*t**4;P=B0+o[:,None]*h[...,None];G=n.gn(P);O=np.broadcast_to(o[:,None],P.shape);G=np.where((G*O).sum(-1,keepdims=True)<0,-G,G);G=nz(G*.75+O*.45)
    sh=(1-.30*np.abs(s)**5*ss(.05,.3,t))*(1-.07*gr)*(1.03-.16*t**1.6)*(1-dk_*(1-ss(0,.17,t)));m_=col*sh[...,None];co=HC*np.concatenate([m_**.85,m_**1.12,m_**1.32],-1);co=co*(1-ss(.35,1.,t)[...,None]*np.array((.05,.15,.22)));F=n.grid(k,c);uv=np.stack([np.broadcast_to(s*.12+rngk.uniform(.15,.85),(k,c)),np.broadcast_to(t*.96+.02,(k,c))],-1);hair_.append((P,G,co,F,uv));hair_.append((P-O*(th_*(.35+1.2*np.sqrt(bul))*rt_+.0006)[...,None],-G,co*np.array((.68,.54,.45)),F,uv))
def tr(path,w,**k):   # 真ん中の線と幅(度) → 束
    p=cc(path,24);q=np.interp(np.linspace(0,1,24),np.linspace(0,1,len(w)),w);taba(np.c_[p[:,0]-q/2,p[:,1]],np.c_[p[:,0]+q/2,p[:,1]],**k)
def ito(Q,r,col=1.,k=26):     # 1本の流れ毛 (立体の点)
    c=CubicSpline(np.linspace(0,1,len(Q)),np.array(Q,float));u=np.linspace(0,1,k);P=c(u);T=nz(c(u,1));a=nz(np.cross(T,(.2,.1,1.)));b_=np.cross(T,a);rr=r*np.clip(u*8+.25,0,1)*(1-u)**.6+.0003;an=np.arange(7)/7*2*np.pi;X=P[:,None]+a[:,None]*(np.cos(an)*rr[:,None])[...,None]+b_[:,None]*(np.sin(an)*rr[:,None]*.75)[...,None];hair_.append((X,X-P[:,None],np.broadcast_to(HC*col*np.array((1,.96,.92)),X.shape),n.grid(k,7,True),np.full(X.shape[:2]+(2,),.5)))
def tsuya(P0,P1,w,k=9):      # 白い つや: 髪の面の上の 細い しずく形
    P0,P1=np.array(P0,float),np.array(P1,float);t=np.linspace(0,1,k)[:,None];Q=P0*(1-t)+P1*t;o=nz(Q-np.array((0,1.43,-.01)));Q=Q+o*.0012;n.rt(Q,o,w,.0004,(240,212,176),np.tile(W_H,(k,1)),mat='line',sides=5,taper=(np.sin(np.linspace(.12,np.pi-.05,k))**.8),caps=False)
rngk=np.random.default_rng(5)
for t in n.T:
    if t['mat']=='hair':t['keep'][:]=0
n.drop('Boot_L_Bow','line')
# --- 頭の皮(下地) ---
th=np.arange(0,361,5.);lim=np.interp(th,[0,40,62,75,90,110,135,180,225,250,270,285,298,320,360],[1.488,1.482,1.45,1.42,1.40,1.375,1.368,1.366,1.368,1.375,1.40,1.42,1.45,1.482,1.488]);v=np.linspace(0,1,26)[:,None];Y=TOP-.0002-(TOP-lim[None])*v**2.4;dk=ss(1.425,1.370,Y)*ss(95,115,th)[None]*ss(265,245,th)[None];P,N=on(th[None],Y,-.0028-.021*dk);hair_.append((P,N,HC*np.stack([.96-.07*dk,.94-.11*dk,.92-.15*dk],-1),n.grid(26,73),np.stack([np.broadcast_to((th/360*6)[None],Y.shape),np.broadcast_to(v,Y.shape)],-1)))
P2,N2=on(th[None],Y,-.0055);hair_.append((P2,-N2,HC*.5*np.ones(P2.shape),n.grid(26,73),np.full(Y.shape+(2,),.5)))
# --- 下の段: すその束 ---
for lay in(0,1):
    a=100.+lay*4
    while a<262:
        q=rngk.uniform(-1,1,5);w_=17+8*rngk.uniform();b=np.interp(a,[96,110,130,180,230,250,264],[1.284,1.272,1.264,1.258,1.264,1.270,1.280])+.013*abs(q[0])+(.010 if lay else 0);cu=7*q[1]+(5 if a>180 else -5);tr([(a,1.435),(a+cu*.1,1.39),(a+cu*.3,1.345),(a+cu*.7,1.305),(a+cu*1.5,b)],[w_*1.1,w_*1.2,w_*1.2,w_*.95,0],off=-.0075+.0045*lay,thk=.0085,k=22,c=11,col=.88+.07*lay,flick=.004*q[2],tipoff=-.016,suji=3);a+=w_*(.80 if not lay else 1.25)
for i,a in enumerate(np.arange(104,262,9.5)):      # もっと内がわ(すき間から 服が見えないように)
    tr([(a,1.43),(a,1.38),(a,1.32),(a+3,1.262)],[14,15,14,0],off=-.018,thk=.005,k=11,c=5,col=.72,tipoff=-.008,suji=1)
# --- 上の段: 後ろの大きな束 (頂点から) ---
CR=1.5533
def bv(p):
    x=-(p[0]-405)*.51e-3;y=1.60-p[1]*.51e-3;lo,hi=0.,89.
    for _ in range(40):
        m=(lo+hi)/2
        if rs(180-m*np.sign(x) if x else 180.,y)*np.sin(np.radians(m))<abs(x):lo=m
        else:hi=m
    return (180-np.sign(x)*lo,y)
UPB=[([(398,92),(345,170),(280,270),(240,390),(205,480),(150,545)],[17,17,16.5,14,9,0],.0010,.012),([(400,92),(368,180),(335,290),(300,400),(262,490),(188,572)],[16,16,16,15,10,0],.0034,.012),([(404,92),(400,180),(398,290),(402,400),(432,490),(505,566)],[16,16,16,15,10.5,0],.0046,.013),([(402,92),(388,190),(372,300),(352,410),(338,500),(300,592)],[14,15,15,14,10,0],.0016,.008),
 ([(410,92),(440,180),(470,290),(492,400),(528,490),(596,560)],[16,16,16,15,10,0],.0026,.012),([(415,92),(490,175),(548,280),(580,390),(618,470),(690,530)],[17,17,16,14,9,0],.0044,.014),([(418,92),(530,170),(605,280),(640,390),(672,460),(762,512)],[18,17,16,13,8,0],.0014,.020),([(394,92),(290,165),(205,280),(150,400),(125,490),(88,540)],[18,17,16,13,8,0],.0030,.010),
 ([(406,92),(425,250),(440,380),(448,480),(440,585)],[10,12,12,9,0],.0008,.006),([(412,92),(500,260),(545,400),(560,500),(575,600)],[10,12,12,9,0],.0006,.008),([(400,92),(300,260),(262,400),(250,500),(232,596)],[10,12,12,9,0],.0006,.008)]
for L,w_,o_,fl in UPB:tr([bv(p) for p in L],w_,off=o_,thk=.0072,k=32,c=13,flick=fl,suji=3,col=float(rngk.uniform(.96,1.02)))
for i,a in enumerate(np.arange(112,262,21.)):      # その間から のぞく 細い毛先
    q=rngk.uniform(-1,1,3);tr([(a,1.45),(a+2*q[0],1.38),(a+5*q[0],1.335),(a+13*q[1],1.308+.008*q[2])],[5,7.5,5,0],off=.0035,thk=.004,k=15,c=7,col=.93,flick=.007,suji=1)
# --- 右がわ(耳が見える) ---
tr([(288,CR),(279,1.505),(270,1.45),(260,1.40),(255,1.355),(260,1.302)],[22,20,18,15,11,0],off=.003,thk=.006,k=24,c=10,flick=.006)
tr([(302,CR),(297,1.51),(290,1.465),(279,1.425),(264,1.385),(258,1.345)],[17,16,13,9,7,0],off=.0045,tipoff=-.006,thk=.005,k=22,c=9,flick=.004)
tr([(263,1.41),(262,1.37),(262,1.33),(268,1.290)],[9,10,7,0],off=-.012,thk=.004,k=13,c=7,col=.92,suji=1)
# --- 左がわ(リボンの下から 後ろへ) ---
tr([(72,CR),(82,1.51),(92,1.46),(101,1.41),(105,1.36),(98,1.310)],[24,22,19,16,11,0],off=.0018,tipoff=-.016,thk=.006,k=24,c=10,flick=.004)
tr([(99,1.42),(98,1.38),(97,1.335),(84,1.284)],[8,10,8,0],off=-.020,thk=.0045,k=15,c=7,col=.92,flick=.004,suji=1)
tr([(106,1.42),(108,1.37),(104,1.33),(92,1.292)],[8,9,6,0],off=-.012,thk=.004,k=15,c=7,col=.97,flick=.010,suji=1)
# --- 顔の横の 長い束 (正面の絵の線) ---
F_=lambda L:[fv(p) for p in L]
zt=.0
tab3([(-.003,1.5530,.030),(-.006,1.5440,.0530),(-.006,1.5365,.0690),(.008,1.5270,.0800),(.037,1.5050,.0900),(.060,1.4550,.0920),(.0665,1.400,.0835),(.0640,1.340,.0800),(.0340,1.272,.0820)],[(.014,1.5530,.012),(.046,1.5370,.046),(.070,1.5040,.0600),(.088,1.4550,.0640),(.0840,1.400,.0610),(.0740,1.340,.0680),(.0340,1.272,.0820)],suji=3)
tab3([(.012,1.5525,.014),(.044,1.5365,.048),(.067,1.5035,.0620),(.085,1.4550,.0660),(.0815,1.400,.0630),(.0760,1.350,.0620),(.0690,1.303,.0640)],[(.016,1.5525,-.006),(.060,1.5350,.014),(.086,1.5020,.0220),(.101,1.4550,.0300),(.0960,1.405,.0340),(.0880,1.350,.0450),(.0690,1.303,.0640)],thk=.005,suji=3,col=.97)
tab3([(-.003,1.5530,.029),(-.007,1.5440,.0515),(-.008,1.5365,.0670),(-.021,1.5270,.0775),(-.046,1.5050,.0880),(-.075,1.4550,.0880),(-.0735,1.400,.0835),(-.0690,1.360,.0805),(-.0530,1.313,.0800)],[(-.014,1.5530,.012),(-.050,1.5370,.042),(-.076,1.5040,.0540),(-.094,1.4550,.0580),(-.0890,1.400,.0600),(-.0800,1.355,.0660),(-.0530,1.313,.0800)],suji=3)
tab3([(-.012,1.5525,.014),(-.048,1.5365,.044),(-.073,1.5035,.0560),(-.091,1.4550,.0600),(-.0870,1.400,.0610),(-.0840,1.365,.0620),(-.0800,1.332,.0560)],[(-.016,1.5525,-.006),(-.062,1.5350,.008),(-.090,1.5020,.0120),(-.107,1.4550,.0180),(-.1030,1.405,.0260),(-.0950,1.365,.0400),(-.0800,1.332,.0560)],thk=.005,suji=3,col=.97)
# --- 前髪 ---
T=[(362,112),(366,112)]
MAE=[([(352,112),(338,142),(284,182),(243,262),(230,330),(236,372)],[(356,112),(346,146),(303,200),(270,276),(254,330),(236,372)],.0050),([(355,112),(345,146),(304,204),(272,280),(258,335),(272,378)],[(359,112),(350,148),(322,222),(299,292),(290,342),(272,378)],.0030),([(357,112),(349,148),(318,222),(296,296),(296,345),(308,388)],[(361,112),(354,150),(340,230),(326,304),(322,350),(308,388)],.0052),
 ([(359,112),(353,150),(334,238),(312,318),(313,372),(338,424)],[(365,112),(362,150),(376,240),(376,320),(368,384),(338,424)],.0064),([(363,112),(360,150),(376,236),(378,320),(376,374),(392,414)],[(367,112),(367,150),(400,232),(407,318),(404,372),(392,414)],.0044),([(366,112),(364,148),(394,226),(406,288),(404,322),(416,358)],[(370,112),(371,144),(420,218),(432,276),(428,318),(416,358)],.0026),
 ([(369,112),(371,142),(410,206),(436,272),(462,330),(503,384)],[(374,112),(378,134),(444,182),(484,260),(500,328),(503,384)],.0056)]
def fz(p,o):       # 前髪の面: まん中は横顔の線, はしは横の髪の線に つながる
    x=(p[0]-375)*.51e-3;y=1.60-p[1]*.51e-3;zc=float(np.interp(y,[1.375,1.40,1.42,1.45,1.48,1.505,1.525,1.54,1.5535],[.1185,.1240,.1285,.1300,.1240,.1130,.0980,.0740,.030]));ze=float(np.interp(y,[1.375,1.40,1.455,1.505,1.538,1.553],[.0850,.0870,.0935,.0850,.060,.028]));w=float(np.interp(y,[1.375,1.45,1.505,1.538,1.553],[.070,.066,.045,.022,.006]));return (x,y,zc-(zc-ze)*min(1.25,abs(x)/w)**2.2+o-.0105*float(ss(1.485,1.525,y))-.012*float(ss(1.525,1.540,y)))
for l,r_,o_ in MAE:tab3([fz(p,o_-.003) for p in l],[fz(p,o_-.003) for p in r_],thk=.0050,k=26,c=11,suji=2,arch=.05,dk_=.42)
for x,y,l,w_ in((.002,1.490,.018,.0010),(.0065,1.494,.030,.0017),(.0115,1.488,.016,.0010),(.017,1.495,.034,.0021),(.0225,1.489,.020,.0012),(.0275,1.492,.024,.0014)):
    a=fz((375+x/.51e-3,(1.60-y)/.51e-3),.0055);b=fz((375+(x*1.22+.001)/.51e-3,(1.60-y+l*.8)/.51e-3),.0055);tsuya(a,b,w_)
for th,y,l,w_ in((163,1.512,.022,.0012),(167.5,1.514,.036,.0020),(172,1.511,.026,.0013),(176.5,1.515,.042,.0023),(181,1.512,.028,.0014),(185,1.513,.034,.0018),(189,1.510,.020,.0011)):
    a=on(th,y,np.array(.0095))[0];b=on(th+(th-176)*.10,y-l,np.array(.0095))[0];tsuya(a,b,w_)
def kage_(L,w,o=.0062,col=(150,96,64)):      # 髪の重なりの かげの線
    lw=lambda p:.0105*float(ss(1.485,1.525,1.60-p[1]*.51e-3))+.012*float(ss(1.525,1.540,1.60-p[1]*.51e-3));Q=np.array([fz(p,o+lw(p)*1.0+.0035) for p in L]);t=np.linspace(0,1,len(Q));u=np.linspace(0,1,22);Q=np.stack([PchipInterpolator(t,Q[:,i])(u) for i in range(3)],-1);o_=nz(Q-np.array((0,1.43,-.01)));n.rt(Q,o_,w,.0006,col,np.tile(W_H,(22,1)),mat='line',sides=5,taper=np.clip(u*14+.1,0,1)*(1-u)**.75,caps=False)
kage_([(368,121),(352,127),(326,147),(296,181),(268,226)],.0031);kage_([(368,121),(384,128),(410,149),(438,186),(464,236)],.0031);kage_([(368,121),(361,140),(352,166)],.0016);kage_([(368,121),(376,141),(384,166)],.0016)
# --- 三つ編み(左上) ---
for i in range(5):
    u=i/4;th0=50+24*u;y0=1.533-.047*u
    for sg in(-1,1):tr([(th0+sg*5.5-3,y0+.0135),(th0+sg*5.2,y0+.0010),(th0-sg*.6+4,y0-.0115)],[4.6,8.5,0],off=.0078+.0006*(i%2),thk=.0034,k=9,c=7,col=.98,suji=1,root=.6)
# --- 流れ毛 ---
ito([(-.092,1.512,.004),(-.122,1.462,.004),(-.151,1.420,.0),(-.158,1.394,-.004),(-.147,1.372,-.006)],.0032);ito([(-.112,1.400,-.030),(-.126,1.352,-.036),(-.148,1.336,-.040),(-.176,1.340,-.040)],.0042,.95);ito([(-.108,1.45,-.045),(-.128,1.40,-.055),(-.134,1.36,-.060),(-.150,1.328,-.064)],.0036,.95);ito([(.098,1.39,.030),(.112,1.35,.034),(.100,1.318,.052),(.076,1.296,.070)],.0034,.97)
# --- アホ毛 ---
ito([(-.004,1.540,.022),(-.010,1.562,.030),(-.036,1.5735,.036),(-.066,1.570,.040),(-.092,1.556,.042),(-.112,1.534,.040),(-.123,1.504,.036)],.0040,k=40)
# ---- 顔と耳など 頭の部品を 手本の高さへ ----
YM=np.array([(1.20,.010),(1.27,.011),(1.31,.0160),(1.40,.0165),(1.47,.014),(1.55,.006)])
for t in n.T:
    if t['mat']=='hair':continue
    a=t['a'];P=a['POSITION'].astype(float);w=(a['WEIGHTS_0']*(a['JOINTS_0']==n.nm.index('head'))).sum(1)/np.maximum(a['WEIGHTS_0'].sum(1),1)
    if w.max()<.05:continue
    y=P[:,1];dy=np.interp(y,YM[:,0],YM[:,1]);nk=(np.hypot(P[:,0],P[:,2])<.062)&(y<1.33)&(t['mn']=='Arm_L');dy=np.where(nk,np.interp(y,[1.25,1.32],[0,.0165]),dy);a['POSITION'][:,1]+=(dy*w).astype('f4')
fc=n.prim('face','face');P=fc['a']['POSITION'];y=P[:,1]-.0165;x=P[:,0]           # 鼻: 少し下げて やわらかく
nose=np.exp(-(x/.011)**2)*np.exp(-((y-1.341)/.011)**2);P[:,1]-=(nose*.0055).astype('f4');P[:,2]-=(nose*.0038).astype('f4')
br=np.exp(-(x/.016)**2)*np.exp(-((y-1.364)/.013)**2);P[:,2]-=(br*.0065).astype('f4')
for g_ in fc['tg']:g_['POSITION'][:]=0
for P,N,C,F,uv in hair_:
    k=int(np.prod(P.shape[:2]));n.add('hair',P,N,np.asarray(C).reshape(-1,3),np.tile(W_H,(k,1)),F);n.new['hair'][-1]=n.new['hair'][-1]+(np.asarray(uv,float).reshape(-1,2)%1.,)
# ---- イヤリング: 赤い しずく ----
for sg in(-1,1):
    for m_ in('Arm_L','Boot_L_Bow'):
        for k_ in('body','metal','line'):n.drop(m_,k_,box=(.070 if sg>0 else -.125,1.27,-.03,.125 if sg>0 else -.070,1.375,.05))
    e_=np.array((sg*.0925,1.3380,.0130));a_=np.linspace(0,1,12);r_=.0041*np.sin(np.pi*a_**1.7)**.9+.0002;t_=np.arange(12)/12*2*np.pi;P=np.stack([e_[0]+np.cos(t_)[None]*r_[:,None],(e_[1]+.0085-.0165*a_)[:,None]*np.ones((1,12)),e_[2]+np.sin(t_)[None]*r_[:,None]],-1);n.sheet(P,(150,4,12),None,np.tile(W_H,(144,1)),P-e_,0.,cl=True);n.rt(e_+np.array([(0,.0075+.0025*i,0) for i in range(6)]),(sg,0,0),.0007,.0007,KIN,np.tile(W_H,(6,1)),sides=5)
# ---- リボン ----
n.drop('Boot_L_Bow','body',box=(.085,1.20,-.21,.26,1.56,.03))
W1=W_H;c=np.array((.146,1.459,.010));nr=nz((.76,.04,.65));up=np.array((0,1.,0));rg=np.cross(up,nr);BK=np.array((13,10.5,12.5))
musubi(c-nr*.010,rg,up,nr,.066,.056,AKA,W1,None,loops=((1.,-.98,0.),),sides=(-1,),knot=False)
musubi(c-nr*.014-up*.010,rg,up,nr,.070,.050,AKA*.9,W1,None,loops=((1.,-.72,0.),),sides=(1,),knot=False)
musubi(c-nr*.008+rg*.006-up*.004,rg,up,nr,.070,.062,BK*1.4,W1,None,loops=((1.,-.80,0.),),sides=(1,),knot=False)
musubi(c,rg,up,nr,.054,.082,BK*1.55,W1,None,loops=((1.,.02,0.),),kn=.60)
s_=np.linspace(0,1,34);pt=CubicSpline(np.linspace(0,1,6),np.array([(.014,-.055,-.014),(.024,-.095,-.012),(.034,-.128,-.004),(.056,-.160,.004),(.070,-.196,.002),(.080,-.236,.008)]))(s_);Q=c+pt[:,:1]*rg+pt[:,1:2]*up+pt[:,2:]*nr;tw=.70*np.sin(s_*9.5);T=nz(np.gradient(Q,axis=0));B_=nz(np.cross(T,nr));wd=np.interp(s_,[0,.12,.35,.7,1],[.012,.021,.021,.015,.014]);U=np.linspace(-1,1,11);V_=B_*np.cos(tw)[:,None]+np.cross(T,B_)*np.sin(tw)[:,None];X=Q[:,None]+V_[:,None]*(U[None,:]*wd[:,None])[...,None]+nr*(.004*np.sin(U*3+s_[:,None]*11))[...,None];X[-1]+=T[-1]*(.016*(U*.5+.5))[:,None];n.sheet(X,AKA,AKA*.55,np.tile(W1,(34*11,1)),nr,.0024,sh=np.broadcast_to((1.02+.22*np.cos(tw*1.3)-.25)[:,None],(34,11)))
