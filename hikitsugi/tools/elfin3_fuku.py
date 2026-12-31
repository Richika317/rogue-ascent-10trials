HOOD=[52,75]
# 服: 長いマント(紺, 金のふち, すその角が とがる) + 白いスカート(2段のフリル, 前があく) + 茶色を 手本の赤い茶に
A='Arm_L';tb=n.prim(A,'body');L_0=tb['L'].copy();KON2=np.array((10.6,9.0,16.8));KIN=np.array((118,64,32.))
n.drop(A,'body',[0,2,1,3,154,16,15])
for t in n.T:      # 前の胸のリボン(緑)
    if t['mn']==A and t['mat'] in('body','metal','line'):
        for c in np.unique(t['L']):
            q=t['L']==c;C=np.median(t['a']['COLOR_0'][q][:,:3].astype(float),0);P=t['a']['POSITION'][q]
            if C[1]>C[0]*1.3 and P[:,1].min()>.96 and P[:,2].min()>.03 and C[1]>C[2]:t['a']['POSITION'][q]+=np.array((0,.006,.012),'f4');t['a']['COLOR_0'][q,:3]=(t['a']['COLOR_0'][q,:3]*np.array((1.35,1.2,1.15))).clip(0,255)
tl=n.prim(A,'line');cb=[NM.index(k) for k in('cape1','cape2','cape3')]
for c in np.unique(tl['L']):       # 古いマント・スカートの線
    q=tl['L']==c;J=tl['a']['JOINTS_0'][q];Wq=tl['a']['WEIGHTS_0'][q].astype(float);w=(Wq*np.isin(J,cb)).sum()/max(Wq.sum(),1);P=tl['a']['POSITION'][q]
    if P[:,1].min()>.985 and P[:,1].max()<1.215 and np.abs(P[:,0]).max()>.05:tl['keep'][q]=0
    if w>.3 or (P[:,1].min()<.70 and P[:,1].max()<.86 and np.abs(P[:,0]).max()>.165):tl['keep'][q]=0
ibm_=np.array(n.g.arr(n.g.j['skins'][0]['inverseBindMatrices'])[0]).reshape(-1,4,4).transpose(0,2,1);B0={k:np.linalg.inv(ibm_[i])[:3,3] for i,k in enumerate(NM)}
# 色: 茶 → 赤い茶, 緑は そのまま
for t in n.T:
    if t['mn']!=A or t['mat'] not in('body','metal'):continue
    C=t['a']['COLOR_0'];c=C[:,:3].astype(float);br=(c[:,0]>c[:,1]*1.7)&(c[:,0]<80)&(c[:,1]<34);C[br,:3]=np.clip(c[br]*np.array((1.16,1.02,1.32)),0,255)
_m0=len(n.new.get('body',[]));_m0m=len(n.new.get('metal',[]))
# ---- マント ----
yc_=[.18,.28,.34,.40,.46,.52,.58,.64,.70,.76,.82,.88,.94,1.0,1.06,1.12,1.17];WM=PchipInterpolator(yc_,[.250,.262,.275,.286,.292,.297,.302,.312,.316,.314,.303,.284,.262,.236,.205,.165,.100]);ZBm=PchipInterpolator(yc_,[-0.225,-0.235,-0.242,-0.246,-0.246,-0.244,-0.240,-0.232,-0.222,-0.208,-0.188,-0.164,-0.142,-0.122,-0.110,-0.098,-0.080]);ZE=PchipInterpolator(yc_,[-.090,-.090,-.090,-.090,-.090,-.088,-.083,-.076,-.066,-.056,-.048,-.042,-.038,-.036,-.032,-.018,-.005])
hu=np.array([0,.20,.42,.60,.745,.86,1.]);hy=np.array([.470,.455,.415,.315,.190,.350,.560]);hem=lambda u:np.interp(np.abs(u),hu,hy)-.004*np.sin(np.asarray(u)*17)
HD=[(-.90,.05,.7),(-.66,.10,1.),(-.42,.08,.8),(-.18,.10,1.),(.08,.08,.7),(.33,.11,1.),(.58,.08,.85),(.83,.07,.8)]
def msf(u,v,o=0.):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));y0=1.165-.035*np.abs(u)**2;y=y0+(hem(u)-y0)*v;yk=1.165+(.36-1.165)*v;yk=np.where(y<yk,y*.5+yk*.5,yk);h=sum(a*(np.exp(-((u-p)/w)**2)-.45*np.exp(-((u-p-1.7*w)/(.8*w))**2)) for p,w,a in HD)*ss(.03,.30,v);s=np.sin(u*np.pi/2*.98);x=WM(yk)*s-.014*(u<0)*ss(.45,1.,v)*np.abs(u);z=ZBm(yk)+(ZE(yk)-ZBm(yk))*np.abs(u)**1.7-.017*h*(.35+.65*v);return np.stack([x,y,z+o],-1),h
def mN(u,v):e=2e-3;a=msf(np.asarray(u)+e,v)[0]-msf(np.asarray(u)-e,v)[0];b=msf(u,np.asarray(v)+e)[0]-msf(u,np.asarray(v)-e)[0];q=nz(np.cross(b,a));P=msf(u,v)[0];r=P*np.array((1,0,1.))-np.array((0,0,.03));return np.where((q*r).sum(-1,keepdims=True)<0,-q,q)
CK=[(1.20,{'chest':1}),(1.10,{'chest':.5,'cape1':.5}),(.98,{'cape1':1}),(.72,{'cape2':1}),(.42,{'cape3':1}),(.1,{'cape3':1})]
u=np.unique(np.r_[np.linspace(-1,1,97),-.745,.745])[None,:];v=np.linspace(0,1,40)[:,None];P,h=msf(u,v);N=mN(u,v);W=wy(P[...,1],CK);F=n.grid(P.shape[0],P.shape[1]);sh=np.where(h>0,1+.10*h,1+.22*h).clip(.78,1.10)*(1.02-.08*v);_so=nz(P*np.array((1,0,1.))-np.array((0,0,.03)));N=nz(N*.35+_so*.65);n.add('body',P,N,KON2*sh[...,None],W,F)
sh=np.where(h<0,1-.06*h,1-.20*h).clip(.80,1.06);ch=np.broadcast_to(KON2*.92,P.shape)*sh[...,None];n.add('body',P-N*.0035,-N,ch,W,F)
def mobi(us,vs,wd,h_=.0018,col=np.array((78,38,22.)),o=.0):P=msf(us,vs)[0];m=mN(us,vs);n.rt(P+m*(o-.0017),m,wd,h_,col,wy(P[:,1],CK),sides=7)
us=np.unique(np.r_[np.linspace(-1,1,150),-.745,.745]);mobi(us,np.full(len(us),.997),.0020);vs=np.linspace(.12,1,60)
for s in(-1,1):mobi(np.full(60,s*.996),vs,.0026)
# すその角: 茶色の 見返し(内がわ, 金のぬい目)
for s in(-1,1):
    uu=np.linspace(.78,.99,10)[None,:]*s;vv=np.linspace(.72,.985,16)[:,None];P=msf(uu,vv)[0];m=mN(uu,vv);n.add('body',P-m*.0060,-m,CHA*1.02*np.ones(P.shape),wy(P[...,1],CK),n.grid(16,10));q=np.linspace(.74,.97,40);Q=msf(np.full(40,s*.79),q)[0]-mN(np.full(40,s*.79),q)*.0066;n.rt(Q,-mN(np.full(40,s*.79),q),.0022,.0012,KIN,wy(Q[:,1],CK),sides=5)
from sankaku import san
_yv=lambda v:1.303-(v-200)*.001746
_pa,_pb,_pc=np.array((-.166,_yv(700),-.125)),np.array((-.300,_yv(750),-.085)),np.array((-.275,_yv(700),-.105))      # 0°と 270°の絵で読んだ 角の場所
_g=np.linspace(0,1,26)[None,:,None];_w=np.linspace(0,1,12)[:,None,None];_bt=_pb*(1-_g)**2+2*_g*(1-_g)*((_pa+_pb)/2+np.array((.0,-.026,.010)))+_pa*_g**2;_tp=_pc*(1-_g)+(_pa+np.array((-.030,.050,-.006)))*_g+np.array((0,1,0))*(.006*np.sin(_g*7));P=_tp*(1-_w)+_bt*_w;P=P+np.array((0,0,1.))*(.010*np.sin(np.pi*_w)+.008*np.sin(_g*6+1)*_w);N=n.gn(P);N=np.where((N*np.array((-.2,.1,1.))).sum(-1).mean()<0,-N,N);_W=wy(P[...,1],CK);_F=n.grid(12,26);_c=CHA*1.02*(1-.38*ss(.42,.50,.5+.5*np.sin(_g*5.2+_w*1.5)))*np.ones(P.shape);n.add('body',P+N*.0012,N,_c,_W,_F);n.add('body',P-N*.0012,-N,KON2*.95*np.ones(P.shape),_W,_F)
n.rt(P[-1],N[-1],.0030,.0022,KIN,_W.reshape(12,26,-1)[-1],sides=7)
for _k in range(9):_i=np.linspace(.06+_k*.10,.10+_k*.10,3);_q=np.stack([np.interp(_i,np.linspace(0,1,26),P[9][:,e_]) for e_ in range(3)],1)+np.array((0,0,.003));n.rt(_q,np.array([[0,0,1.]]*3),.0011,.0009,np.array((168,112,80.)),wy(_q[:,1],CK),mat='body',sides=5)
_m1=len(n.new.get('body',[]));_m1m=len(n.new.get('metal',[]))
# ---- 白いスカート: 前が あいて, 後ろへ長い。2段 ----
SIR=np.array((238,237,241.));KGS=np.array((150,157,190.));SK=lambda y:n.wts(np.c_[y],None) if 0 else None
_vy=lambda v:1.303-(np.asarray(v,float)-200)*.001746
_HF=[np.array(a,float) for a in([-180,-155,-130,-110,-92,-78,-64,-50,-35,-20, 36,48,62,78,95,115,140,180],[-180,-150,-130,-116,-103,-90,-78,-66,-54,-44, 44,54,64,78,91,101,112,130,155,180])]
_HV=[np.array(a,float) for a in([640,630,626,650,688,684,664,618,572,522, 634,656,640,618,612,618,628,640],[655,690,722,742,722,704,700,696,650,600, 676,696,736,772,796,756,744,734,696,655])]
_HP=[PchipInterpolator(a,_vy(b)) for a,b in zip(_HF,_HV)]
def suso(f,k):return _HP[k](np.clip(((np.asarray(f,float)+180)%360)-180,-180,180))+.007*np.sin(np.radians(f)*(11 if k==0 else 9)+k)
def vh(f):a=np.abs(f);X=[0,25,55,88,120,180];return np.where(np.asarray(f)>0,PchipInterpolator(X,[.757,.757,.774,.772,.775,.782])(a),PchipInterpolator(X,[.777,.777,.806,.836,.802,.782])(a))      # ベストの すその高さ
def suk(f,v,k,nm=1.):       # 面: f=向き(度), v=0..1 上→すそ, k=0 上の段 / 1 下の段
    f,v=np.broadcast_arrays(np.asarray(f,float),np.asarray(v,float));y0=(vh(np.clip(f,-180,180))+.022) if k==0 else np.minimum(.700,suso(f,0)+.075);hm=np.minimum(suso(f,k),y0-.004);y=y0+(hm-y0)*v;q=np.clip((.87-y)/.55,0,1.15);r=np.radians(f);X=[0,.13,.36,.60,.80,1.15];L=f>0
    rx=np.where(L,np.interp(q,X,[.140,.188,.236,.262,.276,.286]),np.interp(q,X,[.140,.198,.268,.318,.306,.290]))-(.012 if k else 0);rz=np.where(np.cos(r)>0,np.interp(q,X,[.118,.138,.158,.172,.170,.165]),np.interp(q,X,[.112,.122,.132,.142,.146,.150]))-(.012 if k else 0)
    t_=np.clip((y0+.02-y)/.26,0,1)**1.25;ph=r*(11. if k==0 else 12.)+1.1*np.sin(r*2+.6)+k*2.1;w=np.sin(ph)+.35*np.sin(ph*.5+1.1);am=nm*.019*t_;r2=r+nm*.075*t_*np.cos(ph);s,c=np.sin(r2),np.cos(r2);x=s*(rx+am*w);z=np.interp(q,X,[.022,.016,.004,-.004,-.010,-.018])+c*(rz+am*w);y=y+nm*.006*w*v**2.5*t_;return np.stack([x,y,z],-1),w
for k in(1,0):
    eL,eR=(lambda v:60-24*v**.8,lambda v:360-20-6*(1-v)) if k==0 else (lambda v:52-8*v,lambda v:360-44+0*v);v=np.linspace(0,1,34)[:,None];g=np.linspace(0,1,301)[None,:];f=eL(v)*(1-g)+eR(v)*g;f=np.where(f>180,f-360,f);P,wv=suk(f,v,k);N=n.gn(P);o=P*np.array((1,0,1.));N=np.where((N*o).sum(-1).mean()<0,-N,N);K_=P.shape[1];W=n.wts(P.reshape(-1,3),('hips','leg'));W[:,[NM.index(b) for b in('legL','legR','shinL','shinR')]]*=.25*ss(.74,.42,P.reshape(-1,3)[:,1])[:,None];W[:,NM.index('hips')]+=1.;W/=W.sum(1,keepdims=True)
    F=n.grid(34,K_);y_k=P[...,1];wd=.12*np.sin(v*6+g*40);vl=ss(-.10,.08,-wv-.62+wd*.5-.5*(1-ss(.15,.6,v)));top=(ss(suso(f,0)-.050,suso(f,0)-.030,y_k+.010*np.sin(g*52)+.006*np.sin(g*90)) if k else .55*ss(.15,.11,v+.02*np.sin(g*52)));d=np.clip(np.maximum(vl*.52,top*(.72 if k else .5))+(.10 if k else 0),0,1)
    col=SIR*(1-d[...,None])+KGS*d[...,None];n.add('body',P+N*.0015,N,col,W,F);d2=np.clip(.62+.30*ss(-.1,.1,wv),0,1);n.add('body',P-N*.0015,-N,(SIR*(1-d2[...,None])+KGS*d2[...,None])*np.array((.88,.90,.95)),W,F)
    e=P[-1];n.rt(e,N[-1],.0022,.0022,SIR*.96,W.reshape(34,K_,-1)[-1],mat='body',sides=6)

# ---- そで: 手本から測った太さで 筒を作り直す(手首で ゴム → フリル) ----
n.drop(A,'body',[4,6,151,182])
for c in np.unique(tl['L']):
    q=tl['L']==c;P=tl['a']['POSITION'][q];J=tl['a']['JOINTS_0'][q];Wq=tl['a']['WEIGHTS_0'][q].astype(float)
    if (Wq*np.isin(J,[NM.index(k+sd) for sd in 'LR' for k in('arm','fore','hand')])).sum()/max(Wq.sum(),1)>.6:tl['keep'][q]=0
SW=np.array((240,239,243.));SK2=np.array((158,162,196.))
for sd in 'LR':
    sg=1 if sd=='L' else -1;a,e,w=B0['arm'+sd],B0['fore'+sd],B0['hand'+sd];tot=np.linalg.norm(e-a)+np.linalg.norm(w-e);te=np.linalg.norm(e-a)/tot;cs=CubicSpline([-.12,0,te,1.,1.14],np.array([a+(a-e)*.12/te*.8,a,e,w,w+(w-e)*.14/(1-te)]));t=np.r_[np.linspace(-.04,.80,24),np.linspace(.82,.95,14),np.linspace(.957,1.085,14)];th=np.linspace(0,2*np.pi,65);C=cs(t);T=nz(cs(t,1));x=nz(np.cross(T[0],(0,0,1.)));E1=[]
    for k in range(len(t)):x=nz(x-T[k]*np.dot(x,T[k]));E1.append(x)
    E1=np.array(E1);E2=np.cross(T,E1);r=PchipInterpolator([-.04,.1,.3,.5,.68,.80,.87,.915,.942,.957,.985,1.03,1.075],[.030,.040,.046,.052,.058,.061,.057,.044,.0345,.0340,.045,.056,.061])(t)[:,None];gt=np.exp(-((t-.945)/.045)**2)[:,None];fr_=ss(.965,1.06,t)[:,None];ph=.7*sg
    wv=.0030*np.sin(th*15+ph)*gt*(1-fr_)+.0060*np.sin(th*7+ph+.8*np.sin(th*2))*fr_+.0036*np.sin(th*3+t[:,None]*15+ph)*ss(.15,.45,t)[:,None]*(1-ss(.84,.93,t))[:,None]+.0022*np.sin(th*5-t[:,None]*24)*ss(.45,.7,t)[:,None]*(1-ss(.84,.93,t))[:,None];R=r+wv
    P=C[:,None]+E1[:,None]*(np.cos(th)*R)[...,None]+E2[:,None]*(np.sin(th)*R)[...,None]+T[:,None]*(.006*np.sin(th*7+ph+1.5)*fr_)[...,None];o=P-C[:,None];N=n.gn(P);N=np.where((N*o).sum(-1,keepdims=True)<0,-N,N);N[:,-1]=N[:,0]=nz(N[:,0]+N[:,-1])
    d=.55*ss(.2,.9,-wv/.0035)*(gt+.0)*(1-fr_)+.50*ss(.1,.9,-wv/.0085)*fr_+.20*ss(.15,1.,-wv/.0050)*ss(.2,.5,t)[:,None]*(1-gt)+.30*np.exp(-((t-.95)/.012)**2)[:,None];rd_=nz(P-C[:,None]);dn=(rd_*np.array((-.829*sg,-.559,0))).sum(-1);d=np.clip(d*.8,0,.7);d=np.maximum(d,.52*ss(-.05,.05,dn-.38-.16*np.sin(t[:,None]*13+1)-.05*np.sin(t[:,None]*37)));d=d[...,None];col=SW*(1-d)+SK2*d
    W=np.zeros((len(t)*65,len(NM)));f=ss(te-.10,te+.10,np.repeat(t,65));h=ss(.95,1.05,np.repeat(t,65))*.55;W[:,NM.index('arm'+sd)]=1-f;W[:,NM.index('fore'+sd)]=f*(1-h);W[:,NM.index('hand'+sd)]=f*h;F=n.grid(len(t),65);n.add('body',P,N,col,W,F);k0=36;n.add('body',P[k0:]-N[k0:]*.0022,-N[k0:],(SW*.80+SK2*.12)*np.ones(P[k0:].shape),W[k0*65:],n.grid(len(t)-k0,65))
# ---- 肩のケープ(茶, 金のふち, 前が あく) ----
n.bvh()
n.drop(A,'body',HOOD)
KG=np.array([[(.034,1.190,.068),(.052,1.135,.090),(.068,1.085,.107),(.096,1.034,.110)],[(.042,1.196,.062),(.078,1.150,.080),(.108,1.105,.092),(.128,1.058,.102)],[(.052,1.202,.058),(.100,1.165,.072),(.140,1.128,.072),(.170,1.082,.080)],[(.060,1.206,.036),(.112,1.184,.045),(.165,1.157,.050),(.215,1.112,.066)],[(.064,1.208,.010),(.118,1.192,.010),(.178,1.170,.014),(.246,1.140,.030)],[(.062,1.208,-.018),(.116,1.184,-.032),(.175,1.147,-.034),(.244,1.092,-.022)],[(.054,1.206,-.042),(.104,1.162,-.070),(.155,1.100,-.084),(.208,1.030,-.086)],[(.038,1.204,-.058),(.075,1.147,-.094),(.110,1.065,-.118),(.140,.975,-.138)],[(0,1.202,-.066),(0,1.142,-.102),(0,1.050,-.128),(0,.955,-.152)]])      # 腕を横に上げた形(手本と同じ)で 左半分: 列=前のふち→後ろ, 点=首→すそ
KG=np.r_[KG,KG[:-1][::-1]*np.array((-1,1,1))];_kt=np.r_[0,np.cumsum(np.linalg.norm(np.diff(KG[:,2],axis=0),axis=1))];_kt/=_kt[-1];_v=[0,.34,.67,1.]
f_=np.linspace(0,1,97);v=np.linspace(0,1,22)[:,None];P=CubicSpline(_v,PchipInterpolator(_kt,KG)(f_).transpose(1,0,2))(v[:,0])
P[...,1]+=(.004*np.sin(f_*44)*v**1.4)*(np.abs(f_-.5)>.02);UDE=np.radians(56.)
def nuku(P,w):       # 腕を上げた形 → 下ろした形(もとの骨の形)へ もどす
    P=np.asarray(P,float).copy();s_=np.where(P[...,0]>0,1.,-1.);c=np.where(s_[...,None]>0,B0['armL'],B0['armR']);ca,sa=np.cos(UDE),np.sin(UDE)*s_;a=1-w+w*ca;b=w*sa;q=P-c;d=a*a+b*b;x=(a*q[...,0]+b*q[...,1])/d;y=(-b*q[...,0]+a*q[...,1])/d;P[...,0]=c[...,0]+x;P[...,1]=c[...,1]+y;return P
wa=ss(.075,.20,np.abs(P[...,0]))*ss(.955,1.06,P[...,1]+.0*P[...,0]);N=n.gn(P);N=np.where((N*(P-np.array((0,1.0,0)))).sum(-1,keepdims=True).mean()<0,-N,N);NT_=N;P=nuku(P,wa)
def _ore(P):       # 布が 折れて うら返った ます目
    a=P[1:,:-1]-P[:-1,:-1];b=P[:-1,1:]-P[:-1,:-1];f=np.cross(b,a);c=P[1:,1:]-P[:-1,1:];d=P[1:,1:]-P[1:,:-1];g_=np.cross(d,c);r=(P[1:,1:]+P[:-1,:-1])/2-np.array((0,1.0,-.01));ou_=nz(np.stack([r[...,0]*1.,0*r[...,0]+.02,r[...,2]*1.2],-1));q_=nz(f);w_=nz(g_);sg_=np.sign(np.median((q_*ou_).sum(-1)));return ((q_*ou_).sum(-1)*sg_<.15)|((w_*ou_).sum(-1)*sg_<.15)
from scipy.ndimage import maximum_filter as mxf
_mk=np.zeros(P.shape[:2]);_b0=_ore(P).sum()
for _ in range(160):
    o_=_ore(P)
    if not o_.any():break
    mm_=np.zeros(P.shape[:2]);mm_[:-1,:-1]=o_;mm_=mxf(mm_,(5,9));_mk=np.maximum(_mk*.98,mm_);mk_=gf2(_mk,1.5)[...,None]*.8;A_=np.pad(P,((1,1),(1,1),(0,0)),mode='edge');L_=(A_[2:,1:-1]+A_[:-2,1:-1]+A_[1:-1,2:]+A_[1:-1,:-2])/4;mk_[0]=0;mk_[:,[0,-1]]=0;mk_[-1]*=.6;P=P*(1-mk_)+L_*mk_
print('ケープの 折れた ます目',_b0,'→',_ore(P).sum())
N=n.gn(P);N=N*np.sign((N*np.stack([P[...,0],0*P[...,0],P[...,2]+.03],-1)).sum())
W=np.zeros((22,97,len(NM)));W[...,NM.index('armL')]=np.where(P[...,0]>0,wa,0);W[...,NM.index('armR')]=np.where(P[...,0]>0,0,wa);cp_=ss(1.06,.98,P[...,1])*(1-wa)*(np.abs(P[...,0])<.16)*(P[...,2]<0)*.8;W[...,NM.index('cape1')]=cp_;W[...,NM.index('chest')]=1-wa-cp_
sh=1.03-.14*np.clip(-np.sin(f_*44),0,1)[None]*v-.24*np.exp(-(v/.09)**2);F=n.grid(22,97);n.add('body',P,N,CHA*1.03*sh[...,None],W.reshape(-1,len(NM)),F);n.add('body',P-N*.003,-N,KON2*np.ones(P.shape),W.reshape(-1,len(NM)),F)
# マントの上のほうを ケープの内がわへ(腕を下ろした形で)。横は 少し腕に ついて行く
_kt3=BVHTree.FromPolygons(P.reshape(-1,3).tolist(),F.tolist(),all_triangles=True);AX=np.array((0,-.030));_ya=np.arange(.86,1.20,.008)[::-1];_an=np.arange(0,360,5.);_LM=np.full((len(_ya),72),9.)
for j_,a_ in enumerate(np.radians(_an)):
    last=None
    for i_,y_ in enumerate(_ya):
        h_=_kt3.ray_cast(Vector((AX[0],y_,AX[1])),Vector((np.sin(a_),0,np.cos(a_))))
        if h_[3] is not None:last=(y_,h_[3]-.034);_LM[i_,j_]=last[1]
        elif last:_LM[i_,j_]=last[1]+(last[0]-y_)*1.15
from scipy.ndimage import gaussian_filter as gf3
_LM=np.minimum(_LM,gf3(np.minimum(_LM,.5),(3.,3.),mode=('nearest','wrap')))
from scipy.interpolate import RegularGridInterpolator as RG
_lm=RG((_ya[::-1],np.r_[_an,360]),np.c_[_LM,_LM[:,:1]][::-1],bounds_error=False,fill_value=None)
from scipy.ndimage import minimum_filter as mnf
def _oku(p_):      # 腕を下ろした形へ もどして, ケープの内がわに入る わりあい
    wm=.92*ss(.55,1.10,p_[:,1])*ss(.05,.21,np.abs(p_[:,0]));p1=nuku(p_,wm);d_=p1[:,[0,2]]-AX;r_2=np.linalg.norm(d_,axis=1)+1e-9;an_=np.degrees(np.arctan2(d_[:,0],d_[:,1]))%360;q_=p1[:,1]>.90;L2=np.full(len(p1),9.);L2[q_]=_lm(np.c_[np.minimum(p1[q_,1],_ya[0]),an_[q_]]);k2=ss(.905,.965,p1[:,1]);return wm,p1,1-(1-np.minimum(1,L2/r_2))*k2
_g0=np.asarray(n.new['body'][_m0][0],float);_gs=(40,len(_g0)//40);_wm,_p1,_ff=_oku(_g0);_ff=mnf(_ff.reshape(_gs),(3,7),mode='nearest');_ff=gf3(_ff,(1.6,3.0),mode='nearest').reshape(-1)
_kh=ss(.85,.95,_p1[:,1])[:,None];_Wn=W.reshape(-1,len(NM))[cKDTree(P.reshape(-1,3)).query(_p1,k=6)[1]].mean(1);_Wo=np.asarray(n.new['body'][_m0][3],float)*(1-_wm[:,None]);_Wo[:,NM.index('armL')]+=np.where(_p1[:,0]>0,_wm,0);_Wo[:,NM.index('armR')]+=np.where(_p1[:,0]>0,0,_wm);_Wg=(_Wo*(1-_kh)+_Wn*_kh).reshape(*_gs,-1);_Wg=gf3(_Wg,(1.0,2.0,0),mode='nearest').reshape(len(_g0),-1);_gt=cKDTree(_g0)
for key,a0_,a1_ in(('body',_m0,_m1),('metal',_m0m,_m1m)):
    for k_ in range(a0_,a1_):       # 腕を上げた形(手本)で作った布を 腕を下ろした形へもどす。上ほど 腕について行く(下へ なだらかに 0)
        p_,N_,C_2,W_2,F_2=n.new[key][k_];p_=np.asarray(p_,float).copy();wm=.92*ss(.55,1.10,p_[:,1])*ss(.05,.21,np.abs(p_[:,0]));e_=1e-3;p1=nuku(p_,wm);N_=np.asarray(N_,float);N2=nuku(p_+N_*e_,wm)-p1;N2=nz(N2);p_=p1
        dq,iq=_gt.query(np.asarray(n.new[key][k_][0],float),k=14);wq=np.exp(-(dq/(dq[:,:1]+.011))**2*2.2);wq/=wq.sum(1,keepdims=True);f_2=(_ff[iq]*wq).sum(1);d_=p_[:,[0,2]]-AX;p_[:,0]=AX[0]+d_[:,0]*f_2;p_[:,2]=AX[1]+d_[:,1]*f_2-.022*ss(.58,.74,p_[:,1])*(1-ss(.90,1.02,p_[:,1]))*(1-ss(.10,.22,np.abs(p_[:,0])));W_2=(_Wg[iq]*wq[...,None]).sum(1)
        if len(p_)==len(_g0):N3=n.gn(p_.reshape(*_gs,3)).reshape(-1,3);N2=N3*np.sign((N3*N2).sum(1).sum()+1e-9)
        n.new[key][k_]=(p_,N2,C_2,W_2,F_2)
_G=np.asarray(n.new['body'][_m0][0],float).reshape(*_gs,3);_GN=np.asarray(n.new['body'][_m0][1],float).reshape(*_gs,3);_GW=np.asarray(n.new['body'][_m0][3],float).reshape(*_gs,-1)      # 金のふち: 動かした後の 布のはしに そわせて 作り直す
for k_,(sl_,wd_) in enumerate((((-1,slice(None)),.0024),((slice(5,None),0),.0036),((slice(5,None),-1),.0036))):
    q_=_G[sl_];nq=_GN[sl_];wq_=_GW[sl_];t0=np.linspace(0,1,len(q_));t1=np.linspace(0,1,len(q_)*2);n.rt(CubicSpline(t0,q_)(t1)-nz(CubicSpline(t0,nq)(t1))*.0017,nz(CubicSpline(t0,nq)(t1)),wd_,.0022,KIN,np.stack([np.interp(t1,t0,wq_[:,c_]) for c_ in range(wq_.shape[1])],1),sides=7);n.new['metal'][_m0m+k_]=n.new['metal'].pop()
r_e=np.arange(97);n.rt(P[-1]-N[-1]*.0012,N[-1],.0052,.0028,KIN,W[-1],sides=7)
for c_ in(0,-1):n.rt(P[:,c_]-N[:,c_]*.0012,N[:,c_],.0046,.0026,KIN,W[:,c_],sides=7)
# えり: 首のまわりの 低い折り返し
q_=P[0];nn=nz(np.array([[p[0],0,p[2]+.0] for p in q_])+1e-6);e_=np.linspace(0,1,9)[:,None,None];hh=.020*np.sin(np.pi*e_)**.7;R_e=q_[None]*np.ones((9,1,1))+nn[None]*(.012*np.sin(np.pi*e_*.9)+.002-.014*e_)+np.array((0,1.,0))*(.013*np.sin(np.pi*e_*.62)-.004);Nc=n.gn(R_e);Nc=np.where((Nc*nn[None]).sum(-1).mean()<0,-Nc,Nc);Wc=np.repeat(n.W({'chest':1},1),9*97,0);n.add('body',R_e,Nc,CHA*(.62+.30*np.sin(np.pi*e_))*np.ones(R_e.shape),Wc,n.grid(9,97));n.add('body',R_e-Nc*.002,-Nc,CHA*.5*np.ones(R_e.shape),Wc,n.grid(9,97))
def on_(i,j):i0=int(np.clip(i,0,20));j0=int(np.clip(j,0,95));a,b=i-i0,j-j0;m=lambda X:X[i0,j0]*(1-a)*(1-b)+X[i0+1,j0]*a*(1-b)+X[i0,j0+1]*(1-a)*b+X[i0+1,j0+1]*a*b;return m(P),nz(m(N)),m(W)
def nui_(L,wd=.0010,col=np.array((160,104,72.))):q=[on_(*p) for p in L];n.rt(np.array([a+b*.0010 for a,b,_ in q]),np.array([b for _,b,_ in q]),wd,.0007,col,np.array([c for *_,c in q]),mat='body',sides=5)
for j in np.arange(2.5,93,2.6):nui_([(19.0,j),(19.0,j+.7),(19.0,j+1.35)])
for s in(0,1):
    J=lambda x:x if s==0 else 96-x
    for i in np.arange(3,18,2.0):nui_([(i,J(2.2)),(i+.6,J(2.2)),(i+1.2,J(2.2))])
    for q in([(18.2,2.6),(16.8,4.6),(16.0,3.6)],[(18.2,2.6),(17.4,5.6),(18.0,7.0)],[(17.6,3.6),(16.2,5.8),(15.6,7.2)]):nui_([(a,J(b)) for a,b in q],.0013,KIN)
# ---- 胸のリボン ----
