
# マント: 首もとに集まり すそへ広がる布。前の角は とがって下がる
YT,YH=1.264,.315;NR,NC=48,136
Zp=PchipInterpolator([.2,.315,.6,.8,1.0,1.1,1.2,1.264],[-.292,-.285,-.243,-.196,-.148,-.133,-.120,-.082]);Wd=PchipInterpolator([.2,.315,.8,1.1,1.21,1.264],[.366,.360,.302,.238,.194,.128])
HD=[(-.88,.075,.6,.10),(-.63,.125,1.,.00),(-.36,.085,.75,.00),(-.10,.13,1.,.00),(.21,.09,.8,.00),(.49,.13,1.,.00),(.80,.085,.65,.06)]
def hida(u,v):
    r=0
    for p,w,a,v0 in HD:k=ss(v0,v0+.13,v)*(1-.35*ss(.12,.5,v));w2=w*(.50+.70*v);d=(u-p)/w2;r=r+a*k*(np.exp(-d*d)-.55*np.exp(-((d-1.7)/.8)**2)-.25*np.exp(-((d+1.9)/.9)**2))
    return r
def eri(u,v):return sum(a*np.exp(-((v-(c-.8*c*u*u))/w)**2) for c,w,a in((.050,.014,1.),(.092,.016,.8),(.150,.020,.5)))*np.exp(-(u*1.3)**4)
def vf(u,v):return 0*u*v+0*sum(q*np.exp(-((v-(a+b*np.clip(1-np.abs(u),0,1)**1.2))/w)**2) for a,b,w,q in((.000,.075,.020,1.),(.010,.150,.028,.8)))      # 首の うしろの ゆるい たるみ
def hem_(u):return YH-.012*np.cos(u*9.5+.4)*(1-np.abs(u)**6)-.062*ss(.80,.985,np.abs(u))
def msurf(u,v,off=0.):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));yt=YT-.052*np.abs(u)**2.4;y=yt+(hem_(u)-yt)*v;yy=YT+(YH-YT)*v;w=Wd(yy);x=u*w;z=Zp(yy)+.180*np.abs(u)**2.6*(.08+.92*ss(.12,.85,v))-.0125*hida(u,v)*(.40+.60*v)-.005*vf(u,v);return np.stack([x,y,z+off],-1)
def mnrm(u,v):e=2e-3;a=msurf(np.asarray(u)+e,v)-msurf(np.asarray(u)-e,v);b=msurf(u,np.asarray(v)+e)-msurf(u,np.asarray(v)-e);q=nz(np.cross(b,a));return np.where(q[...,2:3]<0,q,-q)
def mw(y):
    y=np.asarray(y).ravel();K_=[(1.31,{'chest':.8,'cape1':.2}),(1.262,{'chest':.6,'cape1':.4}),(1.1,{'cape1':1}),(.85,{'cape2':1}),(.6,{'cape3':1}),(.1,{'cape3':1})];r=np.zeros((len(y),len(n.nm)))
    for (y1,a),(y0,b) in zip(K_[:-1],K_[1:]):
        q=(y<=y1)&(y>y0);t=(y[q]-y0)/(y1-y0)
        for k_,x in a.items():r[q,n.nm.index(k_)]+=x*t
        for k_,x in b.items():r[q,n.nm.index(k_)]+=x*(1-t)
    return r/r.sum(1,keepdims=True)
def ori(u,v,m=1):      # くっきりした 折り目の影(首もとから 斜めに 広がる): (始まりの u, すその u, 強さ, 始まる v, 終わる v, 影の向き)
    r=0*u*v
    for a,b,w,v0,v1,sg in((-.30,-.60,1.,.02,1.2,1),(-.22,-.30,.8,.05,.55,1),(-.06,-.10,.55,.22,1.1,-1),(.12,.05,.7,.04,.42,-1),(.26,.33,1.,.02,1.2,-1),(.40,.64,.8,.10,1.2,-1),(-.55,-.84,.6,.18,1.2,1),(.62,.86,.5,.3,1.2,-1)):
        d=(u-(a+(b-a)*v**.7))*sg*m;r=r+w*np.where(d>0,np.exp(-d/.075),np.exp(d/.010))*ss(v0,v0+.10,v)*(1-ss(v1-.30,v1,v))*m**0
    return r
u=np.linspace(-1,1,NC+1)[None,:];v=np.linspace(0,1,NR+1)[:,None];P=msurf(u,v);N=mnrm(u,v);W=mw(P[...,1]);hh=hida(u,v)*(.62+.38*v)+0
F=n.grid(NR+1,NC+1);sh=np.where(hh>0,1+.46*hh,1+.70*hh).clip(.42,1.45)*(1.06-.14*v)*(1.08-.34*ori(u,v).clip(0,1));n.add('body',P,N,np.array((14.5,10.8,11.6))*sh[...,None],W,F);sh=np.where(hh<0,1-.34*hh,1-.60*hh).clip(.40,1.4)*(1.05-.30*ori(u,v,-1).clip(0,1))*(1.05-.25*(1-v)**2);n.add('body',P-N*.004,-N,(np.array((60,2.,7.))*(1.05-.28*np.exp(-(u/.45)**2))[...,None]*ss(.02,.07,v)[...,None]+np.array((9.,6,7))*(1-ss(.02,.07,v))[...,None])*sh[...,None],W,F)
def mobi(L,wd,h=.0016,col=KIN,k=1,off=.0022):
    L=np.array(L,float);t=np.linspace(0,1,k*(len(L)-1)+1);t0=np.linspace(0,1,len(L));a=np.interp(t,t0,L[:,0]);b=np.interp(t,t0,L[:,1]);Q=msurf(a,b);m=mnrm(a,b);n.rt(Q+m*off,m,wd,h,col,mw(Q[:,1]),sides=6)
us=np.linspace(-.99,.99,130);mobi([(q,.992) for q in us],.0048,.0024,off=.0);vs=np.linspace(.10,.99,60)
for g in(-1,1):
    mobi([(g*.985,q) for q in vs],.0050,.0026,off=0.);mobi([(g*.93,q) for q in np.linspace(.12,.985,56)],.0014,col=KIN2)
    X=lambda t:g*(.93-t*1.0)
    for a,b,wd in(((0,.835),(.10,.885),.0026),((.10,.885),(.30,.800),.0026),((.30,.800),(.42,.885),.0026),((.42,.885),(.56,.862),.0026),((.56,.862),(.66,.985),.0026),((0,.930),(.20,.842),.0020),((.08,.985),(.36,.843),.0020),((.27,.985),(.47,.877),.0020),((.46,.985),(.58,.885),.0020),((0,.835),(.29,.985),.0020),((.20,.842),(.48,.985),.0020),((.42,.885),(.56,.985),.0020),((0,.93),(.10,.985),.0020)):mobi([(X(a[0]),a[1]),(X(b[0]),b[1])],wd,.0015,KIN,9)
