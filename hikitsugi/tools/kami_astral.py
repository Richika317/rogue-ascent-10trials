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
HC=np.array((246.,200.,163.));W_H=n.W({'head':1},1)[0]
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
    bul=1-s**2;rt_=ss(0,.12,t);th_=np.minimum(thk,w*.42+.0003);gr=sum(np.exp(-((s-q)/.09)**2) for q in(np.linspace(-1,1,suji+2)[1:-1]+.08*np.sin(len(hair_)*1.7)))*ss(.12,.5,t)*(1-ss(.80,1.,t));h=w*arch*bul+th_*np.sqrt(bul)*rt_-.0011*gr*np.minimum(1,w/.02)+flick*t**4;P=B0+o[:,None]*h[...,None];G=n.gn(P);O=np.broadcast_to(o[:,None],P.shape);G=np.where((G*O).sum(-1,keepdims=True)<0,-G,G);G=nz(G*.90+O*.28)
    sh=(1-.40*np.abs(s)**7*ss(.05,.3,t))*(1-.13*gr)*(1.03-.16*t**1.6)*(1-dk_*(1-ss(0,.17,t)));m_=col*sh[...,None];co=HC*np.concatenate([m_**.85,m_**1.12,m_**1.32],-1);co=co*(1-ss(.35,1.,t)[...,None]*np.array((.05,.15,.22)));F=n.grid(k,c);uv=np.stack([np.broadcast_to(s*.12+rngk.uniform(.15,.85),(k,c)),np.broadcast_to(t*.96+.02,(k,c))],-1);hair_.append((P,G,co,F,uv));hair_.append((P-O*(th_*(.35+1.2*np.sqrt(bul))*rt_+.0006)[...,None],-G,co*np.array((.68,.54,.45)),F,uv))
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
th=np.arange(0,361,5.);lim=np.interp(th,[0,40,62,75,90,110,135,180,225,250,270,285,298,320,360],[1.488,1.482,1.45,1.42,1.40,1.375,1.368,1.366,1.368,1.375,1.40,1.42,1.45,1.482,1.488]);v=np.linspace(0,1,26)[:,None];Y=TOP-.0002-(TOP-lim[None])*v**2.4;dk=ss(1.425,1.370,Y)*ss(95,115,th)[None]*ss(265,245,th)[None];sd_=(ss(38,55,th)*ss(110,95,th)+ss(322,305,th)*ss(250,265,th))[None]*ss(1.525,1.490,Y);P,N=on(th[None],Y,-.0028-.021*dk-.0125*sd_);hair_.append((P,N,HC*np.stack([.96-.07*dk-.06*sd_,.94-.11*dk-.09*sd_,.92-.15*dk-.10*sd_],-1),n.grid(26,73),np.stack([np.broadcast_to((th/360*6)[None],Y.shape),np.broadcast_to(v,Y.shape)],-1)))
P2,N2=on(th[None],Y,-.0055-.0125*sd_);hair_.append((P2,-N2,HC*.5*np.ones(P2.shape),n.grid(26,73),np.full(Y.shape+(2,),.5)))
CR=1.5533
exec(open('kami3.py').read())
# --- 顔の横の 長い束 (正面の絵の線) ---
F_=lambda L:[fv(p) for p in L]
zt=.0
tab3([(-.0070,1.5530,.030),(-.0085,1.5440,.0530),(-.0080,1.5320,.0755),(.0060,1.5290,.0800),(.0185,1.5180,.0855),(.0330,1.5025,.0908),(.061,1.4550,.0935),(.0730,1.400,.0755),(.0705,1.364,.0735),(.0635,1.338,.0765),(.0565,1.308,.0795),(.0420,1.272,.0795)],[(.014,1.5530,.012),(.046,1.5370,.046),(.070,1.5040,.0600),(.088,1.4550,.0610),(.0850,1.400,.0560),(.0785,1.340,.0580),(.0650,1.300,.0690),(.0420,1.272,.0795)],suji=3)
tab3([(.012,1.5525,.014),(.044,1.5365,.048),(.067,1.5035,.0640),(.085,1.4550,.0660),(.0830,1.400,.0620),(.0785,1.350,.0620),(.0660,1.294,.0640)],[(.016,1.5525,-.006),(.060,1.5350,.014),(.086,1.5020,.0220),(.099,1.4550,.0300),(.0900,1.405,.0440),(.0855,1.360,.0455),(.0815,1.325,.0490),(.0660,1.294,.0640)],thk=.0052,suji=3,col=.98)
tab3([(-.0070,1.5530,.029),(-.0095,1.5440,.0515),(-.0125,1.5320,.0745),(-.0270,1.5295,.0775),(-.0385,1.5195,.0830),(-.0500,1.5050,.0880),(-.076,1.4550,.0890),(-.0780,1.400,.0740),(-.0745,1.364,.0735),(-.0570,1.333,.0870)],[(-.014,1.5530,.012),(-.050,1.5370,.042),(-.076,1.5040,.0540),(-.094,1.4550,.0580),(-.0890,1.400,.0560),(-.0810,1.358,.0620),(-.0570,1.333,.0870)],suji=3)
tab3([(-.012,1.5525,.014),(-.048,1.5365,.044),(-.073,1.5035,.0560),(-.091,1.4550,.0600),(-.0870,1.400,.0620),(-.0840,1.365,.0630),(-.0770,1.333,.0620)],[(-.016,1.5525,-.006),(-.062,1.5350,.008),(-.090,1.5020,.0120),(-.1060,1.4550,-.0060),(-.1035,1.425,-.0030),(-.0995,1.407,.0070),(-.0965,1.386,.0195),(-.0925,1.370,.0265),(-.0870,1.350,.0400),(-.0770,1.333,.0620)],thk=.005,suji=3,col=.98)
tab3([(-.074,1.500,.040),(-.0945,1.455,.042),(-.0930,1.405,.044),(-.0885,1.375,.0480),(-.0855,1.346,.0440)],[(-.080,1.500,.014),(-.100,1.455,.018),(-.0960,1.415,.0270),(-.0915,1.380,.0345),(-.0855,1.346,.0440)],thk=.004,suji=1,col=.95)
for q_ in([(-.0860,1.476,.042),(-.0965,1.420,.050),(-.0910,1.380,.056),(-.0850,1.342,.0530)],[(-.0800,1.476,.058),(-.0905,1.420,.070),(-.0840,1.375,.0730),(-.0760,1.338,.0700)]):
    Q_=np.array(q_);tab3((Q_+[[0,0,.0050],[0,0,.0060],[0,0,.0045],[0,0,0]]).tolist(),(Q_-[[0,0,.0050],[0,0,.0060],[0,0,.0045],[0,0,0]]).tolist(),thk=.0030,suji=1,col=1.)
# 耳の上・こめかみの 内がわの髪(かげの色): 肌の すき間を 見せない
for sg in(-1,1):
    d_=.0105 if sg>0 else .0045;tab3([(sg*.080,1.475,.050),(sg*.0850,1.430,.050),(sg*.0840,1.398,.050),(sg*.0800,1.372,.050)],[(sg*.082,1.475,-.004+d_),(sg*.0850,1.434,-.002+d_),(sg*.0830,1.406,-.002+d_),(sg*.0785,1.391,.0150+d_),(sg*.0765,1.372,.050)],thk=.0015,suji=4,col=.84,arch=.02)
# --- 前髪 ---
fA=lambda X,Y:(375+(300+X/10-358.5)*3.529,434.1+(30+Y/10-164.5)*3.529)
fB=lambda X,Y:fA(X-100,Y+1000)
def ab(a,b):return [fA(*p) for p in a]+[fB(*p) for p in b]
MAE=[(ab([(470,528),(395,545),(290,630),(195,760),(140,900),(125,1060)],[(262,196),(300,286)]),ab([(486,548),(430,640),(392,740),(370,850),(356,960),(334,1040)],[(398,110),(362,180),(300,286)]),.0036,2,.32),
 (ab([(488,545),(432,640),(388,745),(352,880),(316,1000)],[(396,110),(388,190),(406,268)]),ab([(492,545),(440,640),(396,745),(364,880),(336,1000)],[(416,110),(408,190),(406,268)]),.0044,1,.32),
 (ab([(490,540),(430,640),(386,745),(364,855),(362,960)],[(472,80),(502,165),(542,255),(592,338)]),ab([(500,540),(452,645),(426,755),(424,865),(436,970)],[(546,80),(574,165),(606,255),(592,338)]),.0052,1,.32),
 (ab([(496,540),(446,645),(418,755),(416,865),(430,970)],[(540,80),(570,165),(608,255),(650,350)]),ab([(512,540),(498,645),(496,760),(508,880),(530,990)],[(650,100),(672,190),(684,270),(650,350)]),.0066,2,.32),
 (ab([(506,540),(486,645),(478,760),(488,880),(510,990)],[(630,100),(656,190),(680,270),(706,344)]),ab([(526,540),(556,650),(582,770),(600,890),(612,1000)],[(716,100),(730,190),(728,270),(706,344)]),.0060,1,.32),
 (ab([(516,540),(540,650),(562,770),(580,890),(594,1000)],[(696,100),(706,190),(716,265),(738,330)]),ab([(540,536),(610,640),(655,755),(676,880),(682,1000)],[(780,90),(768,170),(754,260),(738,330)]),.0050,1,.32),
 (ab([(528,536),(588,630),(644,745),(668,860),(690,960)],[(812,35),(876,105),(956,172),(1056,250)]),ab([(560,526),(715,572),(815,665),(908,790),(972,920),(1000,1040)],[(1100,110),(1088,180),(1056,250)]),.0040,3,.28)]
def fz(p,o):       # 前髪の面: まん中は横顔の線, はしは横の髪の線に つながる
    x=(p[0]-375)*.51e-3;y=1.60-p[1]*.51e-3;zc=float(np.interp(y,[1.375,1.40,1.42,1.45,1.48,1.505,1.525,1.54,1.5535],[.1080,.1120,.1150,.1172,.1145,.1045,.0895,.0690,.030]));ze=float(np.interp(y,[1.375,1.40,1.455,1.505,1.538,1.553],[.0850,.0870,.0935,.0850,.060,.028]));w=float(np.interp(y,[1.375,1.45,1.505,1.538,1.553],[.070,.066,.045,.022,.006]));return (x,y,zc-(zc-ze)*min(1.25,abs(x)/w)**2.2+o-.0105*float(ss(1.485,1.525,y))-.012*float(ss(1.525,1.540,y)))
for l,r_,o_,sj,dk1 in MAE:tab3([fz(p,o_-.003) for p in l],[fz(p,o_-.003) for p in r_],thk=.0042,k=34,c=13,suji=sj,arch=.04,dk_=dk1)
def kage_(L,w,o=.0062,col=(150,96,64)):      # 髪の重なりの かげの線
    lw=lambda p:.0105*float(ss(1.485,1.525,1.60-p[1]*.51e-3))+.012*float(ss(1.525,1.540,1.60-p[1]*.51e-3));Q=np.array([fz(p,o+lw(p)*.5) for p in L]);t=np.linspace(0,1,len(Q));u=np.linspace(0,1,22);Q=np.stack([PchipInterpolator(t,Q[:,i])(u) for i in range(3)],-1);o_=nz(Q-np.array((0,1.43,-.01)));n.rt(Q,o_,w,.0006,col,np.tile(W_H,(22,1)),mat='line',sides=5,taper=np.clip(u*14+.1,0,1)*(1-u)**.75,caps=False)
HB=(np.array([1.480,1.500,1.520,1.535,1.545,1.5535,1.560]),np.array([1.,.975,.930,.875,.790,.62,.60]))      # 高さ→横幅の倍率 (手本の正面の輪かくから)
hair_[:]=[(np.stack([np.asarray(h[0],float)[...,0]*np.interp(np.asarray(h[0])[...,1],*HB),np.asarray(h[0])[...,1],np.asarray(h[0])[...,2]],-1),)+tuple(h[1:]) for h in hair_]
def kusabi(L,w,g=.0012,col=(150,100,68)):      # 分け目の かげ: 髪の面に 前から当てて はりつける。まん中が太い くさび形
    V_=[];F_=[];o_=0
    for h in hair_:q=np.asarray(h[0]).reshape(-1,3);V_.append(q);F_.append(np.asarray(h[3])+o_);o_+=len(q)
    T_=BVHTree.FromPolygons(np.concatenate(V_).tolist(),np.concatenate(F_).tolist(),all_triangles=True);Q=np.array([fz(fA(*p),0.) for p in L]);t=np.linspace(0,1,len(Q));u=np.linspace(0,1,30);Q=np.stack([PchipInterpolator(t,Q[:,i])(u) for i in range(3)],-1);D=np.tile((0.,0,1.),(30,1))
    for i,q in enumerate(Q):
        r=T_.ray_cast(Vector((q[0],q[1],.2)),Vector((0,0,-1)),.3)
        ok_=r[0] is not None and (i==0 or r[0][2]>Q[i-1][2]-.006)
        if not ok_:
            if i<6:return
            Q,D=Q[:i],D[:i];break
        Q[i]=np.array(r[0])+np.array((0,.0004,g));D[i]=nz(np.array(r[1])*np.sign(r[1][2]+1e-9))
    m_=len(Q);u=np.linspace(0,1,m_);Q=gf1(Q,1.2,axis=0,mode='nearest');n.rt(Q,D,w,.0006,col,np.tile(W_H,(m_,1)),mat='line',sides=5,taper=np.clip(np.sin(np.pi*u**.62),.02,1),caps=False)
kusabi([(494,536),(432,508),(366,556),(312,632),(262,716)],.0026);kusabi([(536,532),(602,518),(696,574),(768,660),(828,748)],.0026)
for L_,w_ in(([(462,700),(430,800),(432,930),(468,1060)],.0008),([(596,1090),(660,1180),(712,1290)],.0008),([(596,1010),(606,1120),(604,1230)],.0007),([(842,960),(896,1050),(950,1130)],.0008),([(786,990),(862,1090),(930,1168)],.0007),([(718,720),(792,840),(842,960)],.0006),([(246,690),(158,880),(118,1070),(130,1230)],.0008),([(140,690),(66,850),(30,1030)],.0007),([(842,570),(960,740),(1030,900),(1062,1070)],.0008),([(984,1130),(990,1280),(972,1420)],.0007),([(100,1220),(150,1390),(230,1540)],.0008)):kusabi(L_,w_,.0008,(190,140,104))      # 束の中の 細い筋(手本の線)
# --- 三つ編み(左上) ---
def kabe():
    V_=[];F_=[];o_=0
    for h in hair_:q=np.asarray(h[0]).reshape(-1,3);V_.append(q);F_.append(np.asarray(h[3])+o_);o_+=len(q)
    return BVHTree.FromPolygons(np.concatenate(V_).tolist(),np.concatenate(F_).tolist(),all_triangles=True)
def haru(T_,path,w,thk,off=.0004,k=16,c=9,col=1.):      # 髪の面に ぴったり はりつく 葉の形の束: path=(向き,高さ), w=幅(度)
    p=cc(path,k);t=np.linspace(0,1,k)[:,None];wd=np.interp(t[:,0],np.linspace(0,1,len(w)),w)[:,None]/2;x=np.linspace(-1,1,c)[None,:];TH=np.radians(p[:,:1]+wd*x);Y=p[:,1:]*np.ones_like(x);P=np.zeros((k,c,3));N=P.copy()
    for a in np.ndindex(k,c):
        d=np.array((np.sin(TH[a]),0,np.cos(TH[a])));r=T_.ray_cast(Vector(d*.22+[0,Y[a],-.01]),Vector(-d),.25);P[a]=np.array(r[0]) if r[0] is not None else d*.1+[0,Y[a],0];N[a]=d
    P=np.stack([gf1(gf1(P[...,q],1.2,axis=0,mode='nearest'),1.2,axis=1,mode='nearest') for q in range(3)],-1);h=off+thk*np.sqrt(np.clip(1-x**2,0,1))*np.clip(np.sin(np.pi*np.clip(t*.92+.06,0,1)),0,1)**.5;P=P+N*h[...,None];G=n.gn(P);G=np.where((G*N).sum(-1,keepdims=True)<0,-G,G);G=nz(G*.7+N*.3);m=(1-.34*np.abs(x)**5)*np.ones_like(t)*(1-.16*t);co=HC*col*np.stack([m**.85,m**1.12,m**1.32],-1);hair_.append((P,G,co,n.grid(k,c),np.stack([np.broadcast_to(.5+x*.05,Y.shape),np.broadcast_to(t,Y.shape)],-1)))
KB=kabe();d45=np.array((.7071,0,.7071));r45=np.array((.7071,0,-.7071))
def amisen(L,w,col=(176,124,90),dx=24):      # L=45度の絵の (横mm, 高さmm)
    L=np.array(L,float);u=np.linspace(0,1,24);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];t/=t[-1];q=np.stack([PchipInterpolator(t,L[:,i])(u) for i in(0,1)],-1);Q=[];D=[]
    for x,y in q:
        r=KB.ray_cast(Vector(r45*(x+dx)*1e-3+d45*.25+np.array((0,y*1e-3,0))),Vector(-d45),.4)
        if r[0] is None:continue
        N_=np.array(r[1]);N_=N_*np.sign(N_@d45+1e-9);Q.append(np.array(r[0])+N_*.0009);D.append(N_)
    if len(Q)<6:return
    Q,D=gf1(np.array(Q),1.2,axis=0,mode='nearest'),nz(gf1(np.array(D),2,axis=0,mode='nearest'));m=len(Q);n.rt(Q,D,w,.0006,col,np.tile(W_H,(m,1)),mat='line',sides=5,taper=np.clip(np.sin(np.pi*np.linspace(0,1,m)**.7),.03,1),caps=False)
for L_,w_ in(([(-60,1538),(-46,1529),(-34,1514),(-24,1494),(-14,1470),(-5,1440)],.0011),([(-44,1541),(-24,1536),(-10,1526),(-3,1512),(-1,1503)],.0009),([(-45,1528),(-33,1525),(-20,1518),(-6,1505)],.0012),([(-32,1511),(-18,1509),(-2,1503)],.0012),([(-26,1498),(-14,1495),(1,1487)],.0011),([(-20,1484),(-9,1481),(4,1473)],.0011),([(-15,1470),(-5,1467),(6,1460)],.0010)):amisen(L_,w_)
# --- 流れ毛 ---
ito([(-.090,1.512,-.004),(-.124,1.468,-.026),(-.1520,1.426,-.036),(-.1590,1.397,-.030),(-.147,1.373,-.014)],.0032);ito([(-.112,1.400,-.030),(-.126,1.352,-.036),(-.148,1.336,-.040),(-.176,1.340,-.040)],.0042,.95)
# --- アホ毛 ---
ito([(-.004,1.540,.028),(-.011,1.560,.040),(-.040,1.5710,.047),(-.071,1.567,.051),(-.098,1.553,.053),(-.119,1.530,.051),(-.129,1.502,.047)],.0040,k=40)
# ---- 顔と耳など 頭の部品を 手本の高さへ ----
YM=np.array([(1.20,.010),(1.27,.011),(1.31,.0160),(1.40,.0165),(1.47,.014),(1.55,.006)])
for t in n.T:
    if t['mat']=='hair':continue
    a=t['a'];P=a['POSITION'].astype(float);w=(a['WEIGHTS_0']*(a['JOINTS_0']==n.nm.index('head'))).sum(1)/np.maximum(a['WEIGHTS_0'].sum(1),1)
    if w.max()<.05:continue
    y=P[:,1];dy=np.interp(y,YM[:,0],YM[:,1]);nk=(np.hypot(P[:,0],P[:,2])<.062)&(y<1.33)&(t['mn']=='Arm_L');dy=np.where(nk,np.interp(y,[1.25,1.32],[0,.0165]),dy);a['POSITION'][:,1]+=(dy*w).astype('f4')
fc=n.prim('face','face');P=fc['a']['POSITION'];y=P[:,1]-.0165;x=P[:,0]           # 鼻: 少し下げて やわらかく
# 絵の位置: ところどころ ずれた点がある → 正面の点は みな 高さだけの式に そろえる
_U=fc['a']['TEXCOORD_0'];_v=_U[:,1]/65535.;_y=P[:,1].astype(float);_f=(P[:,2]>.0)&(np.abs(P[:,0])<.074)&(_y>1.302)&(_y<1.449)
_b=np.arange(1.300,1.4521,.004);_m=np.array([np.median(_v[_f&(np.abs(_y-q)<.0035)]-(-7.2849*(_y[_f&(np.abs(_y-q)<.0035)]-q))) if (_f&(np.abs(_y-q)<.0035)).any() else np.nan for q in _b]);_ok=~np.isnan(_m);_vv=np.interp(_y,_b[_ok],_m[_ok]);_d=np.abs(_vv-_v)[_f];print('絵の位置のずれ: 直した点',int((_d>.002).sum()),'最大mm',round(float(_d.max()/7.2849*1000),2));_U[_f,1]=np.round(_vv[_f]*65535).astype('u2')
nose=np.exp(-(x/.011)**2)*np.exp(-((y-1.341)/.011)**2);P[:,1]-=(nose*.0055).astype('f4');P[:,2]-=(nose*.0038).astype('f4')
br=np.exp(-(x/.016)**2)*np.exp(-((y-1.364)/.013)**2);P[:,2]-=(br*.0065).astype('f4')
P[:,0]*=np.interp(P[:,1],[1.302,1.312,1.330,1.350,1.368],[1.13,1.13,1.075,1.03,1.]).astype('f4')
U_=fc['a']['TEXCOORD_0'];uf=U_[:,0]/65535.;x0_=P[:,0]/np.interp(P[:,1],[1.302,1.312,1.330,1.350,1.368],[1.13,1.13,1.075,1.03,1.]);mk=((np.abs(uf-(.5+6*x0_))<.035)&(P[:,2]>-.002))|((P[:,2]>.0)&(np.abs(P[:,0])<.074)&(P[:,1]>1.302)&(P[:,1]<1.449))      # 顔の横で 絵が のびないように: 表面の長さに 近づける
# 細かい顔の面の上に 元のモデルの あらい面(大きい三角)が 残っていて 口・まゆ・まつ毛を切っていた → 重なっている物を 奥へ 引っこめる
def _hikkome(fc,P,mk):
    _I=fc['I'];_T=P[_I].astype(float);_e=np.stack([np.linalg.norm(_T[:,i]-_T[:,(i+1)%3],axis=1) for i in range(3)],1).max(1);_s=len(_e)
    while _s>0 and _e[max(0,_s-6):_s].max()>.018:_s-=1
    _n0=len(P);_js=[]
    for j in range(_s,len(_I)):
        c=_T[j].mean(0)
        if c[2]<.02:continue
        q=np.r_[_T[:_s]];A,B,C_=q[:,0],q[:,1],q[:,2];d=(B[:,1]-C_[:,1])*(A[:,0]-C_[:,0])+(C_[:,0]-B[:,0])*(A[:,1]-C_[:,1]);d=np.where(abs(d)<1e-15,np.nan,d);u=((B[:,1]-C_[:,1])*(c[0]-C_[:,0])+(C_[:,0]-B[:,0])*(c[1]-C_[:,1]))/d;v=((C_[:,1]-A[:,1])*(c[0]-C_[:,0])+(A[:,0]-C_[:,0])*(c[1]-C_[:,1]))/d;w=1-u-v;h=(u>=0)&(v>=0)&(w>=0);z=(u*A[:,2]+v*B[:,2]+w*C_[:,2])[h]
        if len(z) and np.abs(z-c[2]).min()<.012:_js.append(j)
    _ids=np.unique(_I[_js]);_mp={int(o):_n0+i for i,o in enumerate(_ids)}
    for kk in list(fc['a']):fc['a'][kk]=np.concatenate([fc['a'][kk],fc['a'][kk][_ids]])
    for g_ in fc['tg']:
        for kk in g_:g_[kk]=np.concatenate([g_[kk],g_[kk][_ids]])
    fc['L']=np.concatenate([fc['L'],fc['L'][_ids]]);fc['keep']=np.concatenate([fc['keep'],fc['keep'][_ids]]);_I2=_I.copy()
    for j in _js:_I2[j]=[_mp[int(o)] for o in _I[j]]
    fc['I']=_I2;P=fc['a']['POSITION'];_c=np.array([0,1.41,0]);P[_n0:]=(_c+(P[_n0:]-_c)*np.array([.90,.93,.90])).astype('f4');U_=fc['a']['TEXCOORD_0'];U_[_n0:]=np.array([1000,int(.65*65535)],'u2');uf=U_[:,0]/65535.;mk=np.concatenate([mk,np.zeros(len(_ids),bool)]);print('あらい面: 始まり',_s,'引っこめた',len(_js))
    return P,U_,uf,mk
_NF=len(P);P,U_,uf,mk=_hikkome(fc,P,mk)
# 横顔の線: 手本の285°から読んだ 鼻すじ・鼻先・口・あごの前後(m)に 合わせる
def _yokogao(P):
    y=P[:,1].astype(float);x=P[:,0].astype(float);q=np.where((np.abs(x[:_NF])<.0009)&(P[:_NF,2]>.078)&(y[:_NF]>1.2985)&(y[:_NF]<1.44))[0];yr=np.round(y[q]*2500);u=np.unique(yr);b=np.array([y[q][yr==t].mean() for t in u]);z=np.array([P[q,2][yr==t].max() for t in u]);r=np.interp(b,b,np.array([np.median(z[max(0,i-3):i+4]) for i in range(len(z))]));ok=np.abs(z-r)<.006;b,z=b[ok],z[ok];z0=PchipInterpolator(b,z)(np.clip(y,b[0],b[-1]))
    ln=lambda t:.1140-.50*(1.3485-t)     # 鼻先からあごまで ほぼ まっすぐ
    Y=[1.2985,1.3015,1.306,1.316,1.324,1.3275,1.331,1.340,1.3455,1.3485,1.3515,1.356,1.361,1.367,1.375,1.385,1.400,1.44];Z=[ln(1.2985)-.0022,ln(1.3015)-.0006,ln(1.306),ln(1.316),ln(1.324)+.0002,ln(1.3275)-.0002,ln(1.331)+.0002,ln(1.340),ln(1.3455),ln(1.3485)-.0003,.1118,.1062,.1016,.0990,.0986,.0994,float(np.interp(1.400,b,z)),float(np.interp(1.439,b,z))];zt=PchipInterpolator(Y,Z)(np.clip(y,Y[0],1.44))
    w=np.interp(y,[1.30,1.312,1.332,1.342,1.348,1.356,1.366,1.385],[.024,.026,.022,.0125,.0100,.0105,.015,.026]);d=(zt-z0)*np.exp(-(x/w)**2)*(1-ss(1.392,1.412,y))*ss(.045,.072,P[:,2]);P[:,2]+=d.astype('f4');print('横顔: 動かした最大mm',round(float(np.abs(d).max()*1000),1))
_yokogao(P)
exec(open('ago_rin.py').read())
# ほおに かかる 細い毛: 束にそって下へ流れ 先だけ前へ曲がる。顔の面に そわせる(面から 1.5mm)
_bv=BVHTree.FromPolygons(P[:_NF].astype(float).tolist(),fc['I'][(fc['I']<_NF).all(1)].tolist(),all_triangles=True)
def _hada(deg,y,o=.0015):
    d=np.array((np.sin(np.radians(deg)),0,np.cos(np.radians(deg))));h=_bv.ray_cast(Vector((0,y,.02)+d*.25),Vector(-d),.25);r=np.hypot(h[0][0],h[0][2]-.02)+o;return np.array((0,y,.02))+d*r
for Qa,wm in(([(60,1.408),(59,1.388),(56,1.369),(49,1.353),(39,1.3415),(33,1.3375)],1.),([(62,1.402),(61,1.378),(58,1.357),(52,1.340),(44,1.3285),(39,1.3245)],.85),
             ([(-61,1.404),(-60,1.386),(-57,1.368),(-50,1.353),(-41,1.3425),(-35,1.3385)],1.),([(-64,1.400),(-63,1.376),(-60,1.356),(-53,1.341),(-45,1.3315),(-40,1.3280)],.85)):
    c_=CubicSpline(np.linspace(0,1,len(Qa)),np.array(Qa,float));Q=np.array([_hada(*c_(t)) for t in np.linspace(0,1,9)]);o_=nz((Q-np.array((0,0,.02)))*np.array((1,0,1)));T_q=nz(np.gradient(Q,axis=0));V_q=nz(np.cross(T_q,o_));w_q=wm*np.array((.0004,.0014,.0020,.0022,.0021,.0018,.0014,.0008,.0001))[:,None];tab3((Q-V_q*w_q).tolist(),(Q+V_q*w_q).tolist(),thk=.0014,suji=1,col=.93,arch=.05)
# 顔の明るさ: 面の向きを まるい形の向きに(鼻や ほおに ぎざぎざの影を出さない)
fc['a']['NORMAL'][:]=nz(.28*nz((P.astype(float)-np.array([0,1.392,-.030]))*np.array([1.,.62,1.]))+np.array([0,.10,1.])*ss(-.02,.05,P[:,2])[:,None]).astype(fc['a']['NORMAL'].dtype) if fc['a']['NORMAL'].dtype.kind=='f' else np.round(nz(.28*nz((P.astype(float)-np.array([0,1.392,-.030]))*np.array([1.,.62,1.]))+np.array([0,.10,1.])*ss(-.02,.05,P[:,2])[:,None])*(127 if fc['a']['NORMAL'].dtype==np.int8 else 32767)).astype(fc['a']['NORMAL'].dtype)
ax_=np.abs(P[:,0]);dep=np.maximum(0,np.interp(np.minimum(ax_,.05),[0,.05],[.098,.081])-P[:,2]);ex=.42*np.maximum(0,np.hypot(np.maximum(0,ax_-.050),dep*(ax_>.050))-np.maximum(0,ax_-.050));un=.5+np.sign(P[:,0])*6*(ax_+ex);U_[mk,0]=np.round(np.clip(un[mk],.012,.988)*65535).astype('u2');print('絵の のびを直した点',int(mk.sum()))
for g_ in fc['tg']:g_['POSITION'][:]=0
exec(open('kubi.py').read())
def _marumi(P):      # うしろの すそ: 手本のように 首のほうへ 丸く入る
    P=np.array(P,float);y=P[...,1];z=P[...,2];k=1-.24*ss(1.352,1.272,y)*ss(.030,-.015,z);P[...,0]*=1-(1-k)*.45;P[...,2]=(z+.015)*k-.015;return P
hair_[:]=[(_marumi(h[0]),)+tuple(h[1:]) for h in hair_]
for P,N,C,F,uv in hair_:
    P_=np.asarray(P);x_,y_,z_=P_[...,0],P_[...,1],P_[...,2];nm1=.0035*np.sin(x_*330)+.002*np.sin(x_*760+1)
    g_=ss(.05,.075,z_)*np.exp(-np.abs((y_-1.4600-nm1)/.0115)**3)*(np.exp(-((x_+.012)/.031)**4)+.45*np.exp(-((x_+.062)/.012)**2)+.40*np.exp(-((x_-.045)/.014)**2));th_=np.degrees(np.arctan2(x_,z_))%360;bn=np.interp(th_,[70,92,108,125,150,168,185,200,215,232,250],[0,.55,.25,.9,.75,.35,.95,.80,.45,.55,0]);g_=g_+bn*ss(.02,-.01,z_)*np.exp(-np.abs((y_-1.505-1.6*nm1)/(.0095+.004*np.sin(th_*.9)))**3)*(.62+.38*np.sin(th_*1.15)*np.sin(th_*.47+1))
    C=np.asarray(C,float);C=C+(np.array((255.,250.,236.))-C)*(.95*g_.clip(0,1))[...,None]*(C.mean(-1,keepdims=True)>150)
    r_=C/HC;r_=np.where(r_<1,np.clip(r_,.05,1)**(1.45-.45*ss(.0,.05,z_))[...,None],r_);bk=.40+.60*ss(.05,.0,z_);dm=(ss(1.435,1.305,y_)*bk)[...,None];C=HC*(1+np.array((.02,.035,.045))*ss(.0,.05,z_)[...,None])*r_*(1-dm*np.array((.085,.135,.165)))
    k=int(np.prod(P.shape[:2]));n.add('hair',P,N,np.asarray(C).reshape(-1,3),np.tile(W_H,(k,1)),F);n.new['hair'][-1]=n.new['hair'][-1]+(np.asarray(uv,float).reshape(-1,2)%1.,)
exec(open('mimi.py').read())
# ---- イヤリング: 赤い しずく ----
for sg in(-1,1):
    for m_ in('Arm_L','Boot_L_Bow'):
        for k_ in('body','metal','line'):n.drop(m_,k_,box=(.070 if sg>0 else -.125,1.27,-.03,.125 if sg>0 else -.070,1.375,.05))
    q0=MT[sg];e_=q0+np.array((sg*.0010,-.0135,0));a_=np.linspace(0,1,14);r_=.0043*np.sin(np.pi*a_**1.7)**.9+.0002;t_=np.arange(14)/14*2*np.pi;P=np.stack([e_[0]+np.cos(t_)[None]*r_[:,None],(e_[1]+.0085-.0165*a_)[:,None]*np.ones((1,14)),e_[2]+np.sin(t_)[None]*r_[:,None]],-1);n.sheet(P,(150,4,12),None,np.tile(W_H,(196,1)),P-e_,0.,cl=True);n.tama(e_+np.array((sg*.0022,.0005,.0030)),.0009,(255,190,190),W_H,'line',6)
    h_=np.linspace(0,1,12);n.rt(np.array([q0+(sg*(.0012+.0016*np.sin(np.pi*x)),.0010-.0062*x,.0004) for x in h_]),(0,0,1),.00055,.00055,KIN2,np.tile(W_H,(12,1)),sides=6);n.tama(q0+np.array((sg*.0014,.0012,.0003)),.0013,KIN2,W_H,'metal',8)
# ---- リボン ----
n.drop('Boot_L_Bow','body',box=(.085,1.20,-.21,.26,1.56,.03))
W1=W_H;c=np.array((.1350,1.4625,.0070));nr=nz((.743,.04,.669));up=np.array((0,1.,0));rg=np.cross(up,nr);BK=np.array((13,10.5,12.5))
PX=.4400e-3
def pete(up_,out,low,puff,z0,col,fold=((.0,.25,.12,.5),),ura=.80,R=17,K=25,lip=.16):      # 手本の輪かくを なぞった 布の輪: 上の線・外の線・下の線 (結び目からの px, 下が+)
    def cv(L,m):L=np.array(L,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];t=np.linspace(0,s[-1],m);return np.stack([PchipInterpolator(s,L[:,i])(t) for i in(0,1)],-1)
    a,b,o_=cv(up_,K),cv(low,K),cv(out,R);s0=np.linspace(a[0],b[0],R);u=np.linspace(0,1,K)[None,:,None];v=np.linspace(0,1,R)[:,None,None]
    Q=(1-v)*a[None]+v*b[None]+(1-u)*s0[:,None]+u*o_[:,None]-((1-v)*(1-u)*a[0]+(1-v)*u*a[-1]+v*(1-u)*b[0]+v*u*b[-1]);u=u[...,0];v=v[...,0];f=sum(d*np.exp(-((v-.5-q0-q1*u)/w0)**2)*(1-ss(.35,.75,u)) for q0,q1,w0,d in fold)
    z=puff*np.sqrt(np.clip(1-(2*v-1)**4,0,1))*np.sqrt(np.clip(np.sin(np.pi*np.clip(u**1.25*.97+.02,0,1)),0,1));z=z*(1-.30*f);X=Q[...,0]*PX;Y=-Q[...,1]*PX;P=c+X[...,None]*rg+Y[...,None]*up+(z0+z)[...,None]*nr;Pb=c+X[...,None]*rg+Y[...,None]*up+(z0-.45*z-.0016*np.clip(z/(puff*.25+1e-6),0,1))[...,None]*nr
    sh=np.clip(1.06-.62*f-lip*ss(.86,.93,u)*np.ones_like(v)-.18*ss(.75,1.,v),.35,1.15);W=np.tile(W1,(R*K,1)).reshape(R,K,-1);n.sheet(P,col,None,W,nr,0.,sh=sh);n.sheet(Pb,np.array(col)*ura,None,W,-nr,0.)
BR=np.array((27,20.5,24.));RD=np.array((128,5,14.))
pete([(20,110),(110,112),(158,104)],[(158,104),(164,132),(152,162)],[(20,130),(100,158),(152,162)],.006,-.024,RD*.55,lip=0)
pete([(26,18),(110,34),(165,44),(186,62)],[(186,62),(188,84),(152,112),(138,148),(112,172)],[(22,40),(56,106),(112,172)],.013,-.015,BR*.92,fold=((-.05,.1,.10,.5),(.22,.0,.07,.35)))
pete([(-4,110),(20,118),(44,128)],[(44,128),(48,150),(34,174)],[(-10,130),(8,150),(34,174)],.004,-.019,BR*.35,lip=0)
pete([(-14,18),(-52,76),(-92,143)],[(-92,143),(-74,150),(-46,132),(-8,138),(34,172)],[(20,20),(30,92),(34,172)],.012,.007,RD,fold=((-.02,.05,.10,.55),(.28,.02,.06,.25)),lip=.0)
pete([(-9,-13),(-17,-48),(-31,-90),(-46,-116),(-57,-124)],[(-57,-124),(-68,-119),(-86,-84),(-100,-20),(-102,30),(-92,49)],[(-9,13),(-46,40),(-92,49)],.019,-.002,BR,fold=((-.12,-.25,.10,.55),(.18,.15,.08,.40)))
pete([(9,-13),(42,-55),(92,-80),(134,-83)],[(134,-82),(141,-74),(134,-34),(126,16),(114,62),(98,80)],[(9,13),(56,50),(98,80)],.019,-.002,BR,fold=((-.12,.10,.10,.60),(.20,-.1,.07,.35)))
n.tama(c+nr*.0045,.0082,BR*.62,W1,'body',14,(.95,1.10,.80))
# 赤い たれ: 2回 折れる。A=前のふち, B=後ろのふち。手本の 0°(x) 45° 90°(z) 135° の絵の点から
YA=np.array([(.140,1.414,-.012),(.148,1.374,-.004),(.160,1.343,.003),(.170,1.329,-.026),(.188,1.314,-.047),(.182,1.292,-.060),(.181,1.270,-.069),(.199,1.236,-.079)]);YB=np.array([(.156,1.414,-.040),(.178,1.376,-.054),(.198,1.350,-.061),(.204,1.329,-.064),(.219,1.303,-.077),(.216,1.288,-.081),(.208,1.268,-.083),(.204,1.240,-.083)])
s_=np.linspace(0,1,48);cv_=lambda L:np.stack([PchipInterpolator(np.linspace(0,1,len(L)),L[:,i])(s_) for i in range(3)],-1);QA,QB=cv_(YA),cv_(YB);U=np.linspace(0,1,13)[None,:,None];X=QA[:,None]*(1-U)+QB[:,None]*U;U=U[...,0];yo=np.interp(s_,[0,.10,.28,.40,.52,.64,.78,1],[.002,.006,.025,.020,-.002,-.015,-.008,0])[:,None]*(1-np.abs(U-.42)/np.where(U<.42,.42,.58));yo=np.stack([gf1(yo[:,i],1.5,mode='nearest') for i in range(yo.shape[1])],1);X=X+nr*(yo+.0012*np.sin(U*7+s_[:,None]*9))[...,None]
sh_=np.interp(s_,[0,.10,.24,.34,.50,.58,.72,.86,1],[.45,.66,1.08,1.12,1.00,.66,.58,.74,.86])[:,None]*(1-.50*ss(.38,.50,U)*ss(.42,.26,s_)[:,None]);n.sheet(X,AKA,AKA*.62,np.tile(W1,(48*13,1)),nr,.0024,sh=np.clip(sh_,.4,1.12))
