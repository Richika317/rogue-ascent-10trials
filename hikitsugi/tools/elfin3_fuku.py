HOOD=[52,75]
# 服: 長いマント(紺, 金のふち, すその角が とがる) + 白いスカート(2段のフリル, 前があく) + 茶色を 手本の赤い茶に
A='Arm_L';tb=n.prim(A,'body');L_0=tb['L'].copy();KON2=np.array((11.,11.2,22.5));KIN=np.array((150,92,44.))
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
yc_=[.18,.28,.34,.40,.46,.52,.58,.64,.70,.76,.82,.88,.94,1.0,1.06,1.12,1.17];WM=PchipInterpolator(yc_,[.250,.262,.275,.286,.292,.297,.302,.314,.320,.316,.302,.290,.284,.274,.245,.190,.105]);ZBm=PchipInterpolator(yc_,[-.215,-.225,-.232,-.236,-.236,-.234,-.230,-.222,-.212,-.198,-.178,-.156,-.138,-.122,-.110,-.098,-.080]);ZE=PchipInterpolator(yc_,[-.150,-.158,-.160,-.162,-.156,-.135,-.105,-.097,-.095,-.080,-.066,-.058,-.052,-.046,-.036,-.020,-.005])
hu=np.array([0,.20,.42,.60,.745,.86,1.]);hy=np.array([.470,.455,.415,.315,.190,.300,.372]);hem=lambda u:np.interp(np.abs(u),hu,hy)-.004*np.sin(np.asarray(u)*17)
HD=[(-.90,.05,.7),(-.66,.10,1.),(-.42,.08,.8),(-.18,.10,1.),(.08,.08,.7),(.33,.11,1.),(.58,.08,.85),(.83,.07,.8)]
def msf(u,v,o=0.):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));y0=1.165-.035*np.abs(u)**2;y=y0+(hem(u)-y0)*v;yk=1.165+(.36-1.165)*v;yk=np.where(y<yk,y*.5+yk*.5,yk);h=sum(a*(np.exp(-((u-p)/w)**2)-.45*np.exp(-((u-p-1.7*w)/(.8*w))**2)) for p,w,a in HD)*ss(.03,.30,v);s=np.sin(u*np.pi/2*.98);x=WM(yk)*s-.014*(u<0)*ss(.45,1.,v)*np.abs(u);z=ZBm(yk)+(ZE(yk)-ZBm(yk))*np.abs(u)**1.7-.017*h*(.35+.65*v);return np.stack([x,y,z+o],-1),h
def mN(u,v):e=2e-3;a=msf(np.asarray(u)+e,v)[0]-msf(np.asarray(u)-e,v)[0];b=msf(u,np.asarray(v)+e)[0]-msf(u,np.asarray(v)-e)[0];q=nz(np.cross(b,a));P=msf(u,v)[0];r=P*np.array((1,0,1.))-np.array((0,0,.03));return np.where((q*r).sum(-1,keepdims=True)<0,-q,q)
CK=[(1.20,{'chest':1}),(1.10,{'chest':.5,'cape1':.5}),(.98,{'cape1':1}),(.72,{'cape2':1}),(.42,{'cape3':1}),(.1,{'cape3':1})]
u=np.unique(np.r_[np.linspace(-1,1,97),-.745,.745])[None,:];v=np.linspace(0,1,40)[:,None];P,h=msf(u,v);N=mN(u,v);W=wy(P[...,1],CK);F=n.grid(P.shape[0],P.shape[1]);sh=np.where(h>0,1+.38*h,1+.62*h).clip(.5,1.45)*(1.06-.12*v);n.add('body',P,N,KON2*sh[...,None],W,F)
sh=np.where(h<0,1-.30*h,1-.55*h).clip(.5,1.4);ch=np.broadcast_to(KON2*.92,P.shape)*sh[...,None];n.add('body',P-N*.0035,-N,ch,W,F)
def mobi(us,vs,wd,h_=.0022,col=KIN,o=.0):P=msf(us,vs)[0];m=mN(us,vs);n.rt(P+m*(o-.0017),m,wd,h_,col,wy(P[:,1],CK),sides=7)
us=np.unique(np.r_[np.linspace(-1,1,150),-.745,.745]);mobi(us,np.full(len(us),.997),.0024);vs=np.linspace(.12,1,60)
for s in(-1,1):mobi(np.full(60,s*.996),vs,.0036)
# すその角: 茶色の 見返し(内がわ, 金のぬい目)
for s in(-1,1):
    uu=np.linspace(.78,.99,10)[None,:]*s;vv=np.linspace(.72,.985,16)[:,None];P=msf(uu,vv)[0];m=mN(uu,vv);n.add('body',P-m*.0060,-m,CHA*1.02*np.ones(P.shape),wy(P[...,1],CK),n.grid(16,10));q=np.linspace(.74,.97,40);Q=msf(np.full(40,s*.79),q)[0]-mN(np.full(40,s*.79),q)*.0066;n.rt(Q,-mN(np.full(40,s*.79),q),.0022,.0012,KIN,wy(Q[:,1],CK),sides=5)
_m1=len(n.new.get('body',[]));_m1m=len(n.new.get('metal',[]))
# ---- 白いスカート: 前が あいて, 後ろへ長い。2段 ----
SIR=np.array((238,237,241.));KGS=np.array((150,157,190.));SK=lambda y:n.wts(np.c_[y],None) if 0 else None
def suso(f,k):       # すその高さ: f=向き(度, 0=前, +左), k=段
    a=np.abs(f);l=f>0;X=[42,60,85,110,140,180]
    if k==0:return np.where(l,PchipInterpolator(X,[.485,.52,.56,.60,.56,.55])(np.clip(a,42,180)),PchipInterpolator(X,[.53,.50,.455,.55,.56,.55])(np.clip(a,42,180)))+.012*np.sin(np.radians(f)*11)
    return np.where(l,PchipInterpolator(X,[.475,.40,.335,.345,.45,.505])(np.clip(a,42,180)),PchipInterpolator(X,[.51,.475,.445,.44,.475,.505])(np.clip(a,42,180)))+.012*np.sin(np.radians(f)*9+1)
def vh(f):a=np.abs(f);X=[0,25,55,88,120,180];return np.where(np.asarray(f)>0,PchipInterpolator(X,[.757,.757,.774,.772,.775,.782])(a),PchipInterpolator(X,[.777,.777,.806,.836,.802,.782])(a))      # ベストの すその高さ
def suk(f,v,k,nm=1.):
    f,v=np.broadcast_arrays(np.asarray(f,float),np.asarray(v,float));y0=vh(f)+.022 if k==0 else .700;hm=suso(f,k);y=y0+(hm-y0)*v;q=np.clip((.87-y)/.55,0,1.1);r=np.radians(f);wv=nm*(np.sin(r*12.5+.6*np.sin(r*3))-k*.25);t_=np.clip((.80-y)/.30,0,1);am=(.002+.030*t_**1.2)*(1. if k==0 else 1.0);ft=ss(44,75,np.abs(f));fr=np.cos(r)>0
    X=[0,.13,.36,.66,1.1];rx=np.interp(q,X,[.140,.195,.255,.288,.300])-(.017 if k else 0)+am*wv*.85;rz=np.where(fr,np.interp(q,X,[.118,.136,.150,.154,.150]),np.interp(q,X,[.112,.122,.132,.140,.145]))-(.014 if k else 0)+am*wv*.6;x=np.sin(r)*rx;z=np.interp(q,X,[.022,.016,.004,-.006,-.020])+np.cos(r)*rz;y=y+.012*wv*v**2*ft;return np.stack([x,y,z],-1),wv
for k in(1,0):
    f=np.r_[np.linspace(42+3*k,180,64)[:-1],np.linspace(180,318-3*k,64)][None,:];f=np.where(f>180,f-360,f);v=np.linspace(0,1,24)[:,None];P,wv=suk(f,v,k);N=n.gn(P);o=P*np.array((1,0,1.));N=np.where((N*o).sum(-1).mean()<0,-N,N);K_=P.shape[1];W=n.wts(P.reshape(-1,3),('hips','leg'));W[:,[NM.index(b) for b in('legL','legR','shinL','shinR')]]*=.25*ss(.74,.42,P.reshape(-1,3)[:,1])[:,None];W[:,NM.index('hips')]+=1.;W/=W.sum(1,keepdims=True)
    F=n.grid(24,K_);d=np.clip(.5-.5*wv,0,1)*ss(.0,.5,v)*(.62-.10*k)+.25*ss(.88,.74,P[...,1])*ss(.66,.74,P[...,1])+(.18 if k else 0);d=np.clip(d,0,1);d=np.where(d>.34,.55+.45*d,d*.45);col=SIR*(1-d[...,None])+KGS*d[...,None];n.add('body',P+N*.0015,N,col,W,F);d2=np.clip(.35+.5*(.5+.5*wv),0,1);n.add('body',P-N*.0015,-N,(SIR*(1-d2[...,None])+KGS*d2[...,None])*np.array((.86,.88,.93)),W,F)
    e=P[-1];n.rt(e,N[-1],.0022,.0022,SIR*.96,W.reshape(24,K_,-1)[-1],mat='body',sides=6)

# ---- そで: 手本の ふくらんだ そで(ひじから先が 太い)と うす紫の影 ----
for c in np.unique(tb['L']):
    q=tb['L']==c;C=tb['a']['COLOR_0'][q][:,:3].astype(float).mean(0);P=tb['a']['POSITION'][q].astype(float)
    if C.min()<150 or P[:,1].min()<.70 or np.abs(P[:,0]).min()<.05:continue
    s='L' if P[:,0].mean()>0 else 'R'
    if np.abs(P[:,0]).max()<.17:continue
    a=B0[('arm'+s)];e=B0['fore'+s];w=B0['hand'+s];ax=nz(w-a);h=(P-a)@ax;L=np.linalg.norm(w-a);t=np.clip(h/L,0,1.1);cen=a+np.outer(h,ax);r=P-cen;k=1+.30*np.exp(-((t-.62)/.24)**2)+.16*np.exp(-((t-.25)/.18)**2)+.34*ss(.93,1.02,t)-.10*np.exp(-((t-.90)/.035)**2);tb['a']['POSITION'][q]=(cen+r*k[:,None]).astype('f4')
    th=np.arctan2(r[:,2],r[:,0]*(1 if s=='L' else -1));g=.5+.5*np.sin(th*5+t*9+np.sin(t*17));d=(.30*g**3*ss(.35,.8,t)+.22*ss(.80,.93,t)*(1-ss(.96,1.02,t))+.25*np.clip(-r[:,1]/.05,0,1)*0+.20*(np.cos(th)<-.3)).clip(0,.7);cc=np.array((226,226,235.))*(1-d[:,None])+np.array((112,120,168.))*d[:,None];tb['a']['COLOR_0'][q,:3]=cc.clip(0,255)

# ---- 肩のケープ(茶, 金のふち, 前が あく) ----
n.bvh()
n.drop(A,'body',HOOD)
KG=np.array([[(.034,1.190,.080),(.052,1.135,.098),(.068,1.085,.112),(.096,1.034,.110)],[(.042,1.196,.074),(.078,1.150,.088),(.108,1.105,.096),(.128,1.058,.102)],[(.052,1.202,.058),(.100,1.165,.072),(.140,1.128,.072),(.170,1.082,.080)],[(.060,1.206,.036),(.112,1.184,.045),(.165,1.157,.050),(.215,1.112,.066)],[(.064,1.208,.010),(.118,1.192,.010),(.178,1.170,.014),(.246,1.140,.030)],[(.062,1.208,-.018),(.116,1.184,-.032),(.175,1.147,-.034),(.244,1.092,-.022)],[(.054,1.206,-.042),(.104,1.162,-.070),(.155,1.100,-.084),(.208,1.030,-.086)],[(.038,1.204,-.058),(.075,1.147,-.094),(.110,1.065,-.118),(.140,.975,-.138)],[(0,1.202,-.066),(0,1.142,-.102),(0,1.050,-.128),(0,.955,-.152)]])      # 腕を横に上げた形(手本と同じ)で 左半分: 列=前のふち→後ろ, 点=首→すそ
KG=np.r_[KG,KG[:-1][::-1]*np.array((-1,1,1))];_kt=np.r_[0,np.cumsum(np.linalg.norm(np.diff(KG[:,2],axis=0),axis=1))];_kt/=_kt[-1];_v=[0,.34,.67,1.]
f_=np.linspace(0,1,97);v=np.linspace(0,1,22)[:,None];P=CubicSpline(_v,PchipInterpolator(_kt,KG)(f_).transpose(1,0,2))(v[:,0])
P[...,1]+=(.004*np.sin(f_*44)*v**1.4)*(np.abs(f_-.5)>.02);UDE=np.radians(56.)
def nuku(P,w):       # 腕を上げた形 → 下ろした形(もとの骨の形)へ もどす
    P=np.asarray(P,float).copy();s_=np.where(P[...,0]>0,1.,-1.);c=np.where(s_[...,None]>0,B0['armL'],B0['armR']);ca,sa=np.cos(UDE),np.sin(UDE)*s_;a=1-w+w*ca;b=w*sa;q=P-c;d=a*a+b*b;x=(a*q[...,0]+b*q[...,1])/d;y=(-b*q[...,0]+a*q[...,1])/d;P[...,0]=c[...,0]+x;P[...,1]=c[...,1]+y;return P
wa=ss(.075,.20,np.abs(P[...,0]))*ss(.955,1.06,P[...,1]+.0*P[...,0]);N=n.gn(P);N=np.where((N*(P-np.array((0,1.0,0)))).sum(-1,keepdims=True).mean()<0,-N,N);NT_=N;P=nuku(P,wa);N=n.gn(P);N=np.where((N*NT_).sum(-1,keepdims=True)<0,-N,N)
W=np.zeros((22,97,len(NM)));W[...,NM.index('armL')]=np.where(P[...,0]>0,wa,0);W[...,NM.index('armR')]=np.where(P[...,0]>0,0,wa);cp_=ss(1.06,.98,P[...,1])*(1-wa)*(np.abs(P[...,0])<.16)*(P[...,2]<0)*.8;W[...,NM.index('cape1')]=cp_;W[...,NM.index('chest')]=1-wa-cp_
sh=1.03-.14*np.clip(-np.sin(f_*44),0,1)[None]*v-.24*np.exp(-(v/.09)**2);F=n.grid(22,97);n.add('body',P,N,CHA*1.03*sh[...,None],W.reshape(-1,len(NM)),F);n.add('body',P-N*.003,-N,KON2*np.ones(P.shape),W.reshape(-1,len(NM)),F)
# マントの上のほうを ケープの内がわへ(腕を下ろした形で)。横は 少し腕に ついて行く
_kt3=BVHTree.FromPolygons(P.reshape(-1,3).tolist(),F.tolist(),all_triangles=True);AX=np.array((0,-.030));_ya=np.arange(.86,1.20,.008)[::-1];_an=np.arange(0,360,5.);_LM=np.full((len(_ya),72),9.)
for j_,a_ in enumerate(np.radians(_an)):
    last=None
    for i_,y_ in enumerate(_ya):
        h_=_kt3.ray_cast(Vector((AX[0],y_,AX[1])),Vector((np.sin(a_),0,np.cos(a_))))
        if h_[3] is not None:last=(y_,h_[3]-.024);_LM[i_,j_]=last[1]
        elif last:_LM[i_,j_]=last[1]+(last[0]-y_)*1.15
from scipy.ndimage import gaussian_filter as gf3
_LM=np.minimum(_LM,gf3(_LM,(1.2,1.5),mode=('nearest','wrap')))
from scipy.interpolate import RegularGridInterpolator as RG
_lm=RG((_ya[::-1],np.r_[_an,360]),np.c_[_LM,_LM[:,:1]][::-1],bounds_error=False,fill_value=None)
for key,a0_,a1_ in(('body',_m0,_m1),('metal',_m0m,_m1m)):
    for k_ in range(a0_,a1_):
        p_,N_,C_2,W_2,F_2=n.new[key][k_];p_=np.asarray(p_,float).copy();d_=p_[:,[0,2]]-AX;r_2=np.linalg.norm(d_,axis=1)+1e-9;an_=np.degrees(np.arctan2(d_[:,0],d_[:,1]))%360;q_=p_[:,1]>.862;L2=np.full(len(p_),9.);L2[q_]=_lm(np.c_[np.minimum(p_[q_,1],_ya[0]),an_[q_]]);f_2=np.minimum(1,L2/r_2);p_[:,0]=AX[0]+d_[:,0]*f_2;p_[:,2]=AX[1]+d_[:,1]*f_2;W_2=np.asarray(W_2,float).copy();wa_=.5*ss(.80,1.06,p_[:,1])*ss(.05,.13,np.abs(p_[:,0]));W_2=W_2*(1-wa_[:,None]);W_2[:,NM.index('armL')]+=np.where(p_[:,0]>0,wa_,0);W_2[:,NM.index('armR')]+=np.where(p_[:,0]>0,0,wa_);n.new[key][k_]=(p_,N_,C_2,W_2,F_2)
r_e=np.arange(97);n.rt(P[-1]-N[-1]*.0012,N[-1],.0052,.0028,KIN,W[-1],sides=7)
for c_ in(0,-1):n.rt(P[:,c_]-N[:,c_]*.0012,N[:,c_],.0046,.0026,KIN,W[:,c_],sides=7)
# えり: 首のまわりの 低い折り返し
q_=P[0];nn=nz(np.array([[p[0],0,p[2]+.0] for p in q_])+1e-6);e_=np.linspace(0,1,9)[:,None,None];hh=.020*np.sin(np.pi*e_)**.7;R_e=q_[None]*np.ones((9,1,1))+nn[None]*(.016*np.sin(np.pi*e_*.9)+.004-.022*e_)+np.array((0,1.,0))*(.030*np.sin(np.pi*e_*.62)-.004);Nc=n.gn(R_e);Nc=np.where((Nc*nn[None]).sum(-1).mean()<0,-Nc,Nc);Wc=np.repeat(n.W({'chest':1},1),9*97,0);n.add('body',R_e,Nc,CHA*(.62+.30*np.sin(np.pi*e_))*np.ones(R_e.shape),Wc,n.grid(9,97));n.add('body',R_e-Nc*.002,-Nc,CHA*.5*np.ones(R_e.shape),Wc,n.grid(9,97))
def on_(i,j):i0=int(np.clip(i,0,20));j0=int(np.clip(j,0,95));a,b=i-i0,j-j0;m=lambda X:X[i0,j0]*(1-a)*(1-b)+X[i0+1,j0]*a*(1-b)+X[i0,j0+1]*(1-a)*b+X[i0+1,j0+1]*a*b;return m(P),nz(m(N)),m(W)
def nui_(L,wd=.0010,col=np.array((160,104,72.))):q=[on_(*p) for p in L];n.rt(np.array([a+b*.0010 for a,b,_ in q]),np.array([b for _,b,_ in q]),wd,.0007,col,np.array([c for *_,c in q]),mat='body',sides=5)
for j in np.arange(2.5,93,2.6):nui_([(19.0,j),(19.0,j+.7),(19.0,j+1.35)])
for s in(0,1):
    J=lambda x:x if s==0 else 96-x
    for i in np.arange(3,18,2.0):nui_([(i,J(2.2)),(i+.6,J(2.2)),(i+1.2,J(2.2))])
    for q in([(18.2,2.6),(16.8,4.6),(16.0,3.6)],[(18.2,2.6),(17.4,5.6),(18.0,7.0)],[(17.6,3.6),(16.2,5.8),(15.6,7.2)]):nui_([(a,J(b)) for a,b in q],.0013,KIN)
# ---- 胸のリボン ----
