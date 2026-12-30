# 首と あごの下: 1枚の なめらかな面。CC0 のお手本(ago.py)で見た つくり= 首は上へ行くほど太くなり, あごの下の肉へ つながる。寸法は 手本の 270°/300° の目盛りから。kami_astral.py から exec (顔の形と UV を直したあと)
def _kubi(fc):
    n.drop(A,'skin',box=(-.045,1.10,-.045,.045,1.336,.060))
    P0=fc['a']['POSITION'][:_NF].astype(float);_t=fc['I'][(fc['I']<_NF).all(1)];T=BVHTree.FromPolygons(P0.tolist(),_t.tolist(),all_triangles=True);cen=np.array((0,1.40,0.))
    K=72;ph=np.arange(K)/K*360.;sg=np.where(ph<=180,1.,-1.);a=np.where(ph<=180,ph,360-ph);ip=lambda X,Y:PchipInterpolator(X,Y)(a)
    # 上の はし(あごの面の上): 角度 → 前後 z, 高さ y。横 x は 顔の面に 横から当てて決める
    Bz=ip([0,22,45,65,85,103,120,150,180],[.0820,.0740,.0600,.0460,.0310,.0180,.0060,-.028,-.045]);By=ip([0,22,45,65,85,103,120,150,180],[1.2935,1.2965,1.3055,1.3185,1.3345,1.3460,1.3530,1.3560,1.3560]);Bx=ip([0,22,45,65,85,103,120,150,180],[0,.014,.030,.046,.058,.064,.060,.036,0])
    for i in range(K):
        if 10<a[i]<125:
            h=T.ray_cast(Vector((.2,By[i],Bz[i])),Vector((-1,0,0)),.2)
            if h[0] is not None:Bx[i]=h[0][0]
    for i in range(K):       # 前(あご先の下)と うしろ: 下から当てて 面に ぴったり
        if a[i]<40 or a[i]>=125:
            h=T.ray_cast(Vector((Bx[i]*sg[i],1.15,Bz[i])),Vector((0,1,0)),.3)
            if h[0] is not None:By[i]=h[0][1]-.0002
    B_=np.stack([Bx*sg,By,Bz],-1);s_=np.sin(np.radians(a));c_=np.cos(np.radians(a))
    def wa(y):       # 首の輪
        w=np.interp(y,[1.225,1.255,1.283],[.0290,.0262,.0255]);f=np.interp(y,[1.225,1.255,1.283],[.038,.0440,.0480]);b=np.interp(y,[1.225,1.255,1.283],[-.016,-.0110,-.0090]);zc=.0185;return np.stack([w*s_*sg,np.full(K,y),zc+np.where(c_>0,(f-zc)*c_,(zc-b)*c_)],-1)
    N0=wa(1.283);yin=np.interp(a,[0,40,90,130,180],[1.2985,1.306,1.322,1.334,1.338]);P1=N0.copy();P1[:,1]=1.283+(yin-1.283)*.92;out=nz((B_-N0)*[1,0,1]);P2=B_-out*np.linalg.norm((B_-N0)*[1,0,1],axis=1)[:,None]*.52;P2[:,1]=np.interp(a,[0,40,90,130,180],[1.2990,1.3055,1.325,1.340,1.345])
    t=np.linspace(0,1,26)[:,None,None];q=(1-t)**3*N0+3*t*(1-t)**2*P1+3*t*t*(1-t)*P2+t**3*B_;low=np.stack([wa(y) for y in np.linspace(1.225,1.283,9)[:-1]]);Q=np.concatenate([low,q]);R=len(Q)
    def soto(Q,g):       # 顔の面より 外へ
        Q=Q.copy()
        for i in range(8,R):
            for k in range(K):
                p=Q[i,k];h=T.find_nearest(Vector(p))
                if h[0] is None:continue
                o=np.array(h[0]);m=np.array(h[1]);m=m if m@(o-cen)>0 else -m;d=(p-o)@m
                if h[3]<.014 and d<g:Q[i,k]=p+m*(g-d)
        return Q
    Q=soto(Q,.0005)
    for _ in range(3):
        g_=Q.copy();g_[9:-1]=(Q[8:-2]+Q[10:]+np.roll(Q,1,1)[9:-1]+np.roll(Q,-1,1)[9:-1]+2*Q[9:-1])/6;Q=soto(g_,.0005)
    Tk=BVHTree.FromPolygons(Q[:-3].reshape(-1,3).tolist(),[(i*K+k_,i*K+(k_+1)%K,(i+1)*K+(k_+1)%K,(i+1)*K+k_) for i in range(R-4) for k_ in range(K)]);Pf=fc['a']['POSITION'];c_n=0
    for v_ in np.nonzero((P0[:,1]<1.36)&(np.abs(P0[:,0])<.09))[0]:
        h=Tk.find_nearest(Vector(P0[v_]),.0035)
        if h[0] is not None:
            m=np.array(h[1]);m=m if m@(np.array(h[0])-cen)>0 else -m;Pf[v_]=(P0[v_]-m*.0045).astype('f4');c_n+=1
    print('奥へ しずめた点',c_n)
    for s1 in(1,-1):
        ii=[i for i in range(K) if a[i]<=54 and sg[i]==s1 and a[i]>=4];ii=sorted(ii,key=lambda i:a[i]);L_=B_[ii];L_[1:-1]=(.25*L_[:-2]+.5*L_[1:-1]+.25*L_[2:]);L_=np.stack([gf1(L_[:,j],1.3,mode='nearest') for j in range(3)],1);nl=nz(L_-cen);t_=np.linspace(0,1,len(ii));n.rt(L_+nl*(.0006+.0014*ss(4,24,np.array([a[i] for i in ii])))[:,None],nl,.00090,.0006,(168,104,90),np.tile(W_H,(len(ii),1)),mat='line',sides=5,taper=np.clip(t_*9+.25,0,1)*(1-t_)**.8+.02,caps=False)
    # かぶせ: あごの面の上へ 7mm のばす(つなぎ目のすき間から 線の色が 見えないように)。色は 顔の色
    kb=[];kt=ss(6,24,a)*(1-ss(112,124,a))
    for j,h_ in enumerate((.0022,.0045,.0070)):
        X_=B_.copy()
        for i in range(K):
            if kt[i]<=0:continue
            o_=nz((B_[i]-cen)*[1,0,1]);h=T.find_nearest(Vector(B_[i]+np.array((0,h_,0))*kt[i]+o_*h_*.8*kt[i]));m=np.array(h[1]);m=m if m@(np.array(h[0])-cen)>0 else -m;X_[i]=np.array(h[0])+m*(.0007,.0007,.0001)[j]
        for _ in range(2):X_=.5*X_+.25*np.roll(X_,1,0)+.25*np.roll(X_,-1,0)
        kb.append(np.where((kt>0)[:,None],X_,B_))
    nk=len(kb);Q=np.concatenate([Q]+[x[None] for x in kb]);R=len(Q)
    d=np.r_[np.cumsum(np.linalg.norm(np.diff(Q[::-1],axis=0),axis=2),axis=0)[::-1],np.zeros((1,K))];d=np.maximum(0,d-d[-1-nk][None]);iro=ss(.0005,.0125,d)*ss(.0700,.0480,Q[...,2])      # 0=顔の色, 1=かげの色
    v=(.845+.115*iro);uv=np.stack([np.full(v.shape,.945),v],-1);X=Q.reshape(-1,3);nn=nz(.28*nz((X-np.array([0,1.392,-.030]))*np.array([1.,.62,1.]))+np.array([0,.10,1.])*ss(-.02,.05,X[:,2])[:,None]+1e-6)
    m=len(X);ln={k:len(x) for k,x in fc['a'].items()};n0=len(fc['a']['POSITION']);w=ss(1.262,1.298,X[:,1]);J=np.zeros((m,4),fc['a']['JOINTS_0'].dtype);J[:,0]=n.nm.index('head');J[:,1]=n.nm.index('chest');W=np.zeros((m,4),fc['a']['WEIGHTS_0'].dtype);mx=255 if W.dtype==np.uint8 else 65535 if W.dtype==np.uint16 else 1.
    W[:,0]=np.round(w*mx) if mx>1 else w;W[:,1]=mx-W[:,0];nd=fc['a']['NORMAL'].dtype;N_=nn.astype(nd) if nd.kind=='f' else np.round(nn*(127 if nd==np.int8 else 32767)).astype(nd);N_=np.pad(N_,((0,0),(0,fc['a']['NORMAL'].shape[1]-3)))
    ad={'POSITION':X.astype('f4'),'JOINTS_0':J,'WEIGHTS_0':W,'NORMAL':N_,'TEXCOORD_0':np.round(uv.reshape(-1,2)*65535).astype('u2')}
    for k in list(fc['a']):fc['a'][k]=np.concatenate([fc['a'][k],ad[k].astype(fc['a'][k].dtype)])
    for g_ in fc['tg']:
        for k in g_:g_[k]=np.concatenate([g_[k],np.zeros((m,)+g_[k].shape[1:],g_[k].dtype)])
    fc['L']=np.concatenate([fc['L'],np.full(m,fc['L'].max()+1,fc['L'].dtype)]);fc['keep']=np.concatenate([fc['keep'],np.ones(m,fc['keep'].dtype)])
    F=[]
    for i in range(R-1):
        for k in range(K):
            p,q_,r,s=i*K+k,i*K+(k+1)%K,(i+1)*K+k,(i+1)*K+(k+1)%K;F+=[(p,q_,s),(p,s,r)]
    fc['I']=np.concatenate([fc['I'],(np.array(F)+n0).astype(fc['I'].dtype)]);print('首: 点',m,'面',len(F),'前の端の高さ',By[:3].round(4))
_kubi(fc)
# 立ちえり: 黒い布 + 内がわの白 (手本 270°/315°/330° の目盛り: 白の上の線 うしろ1303 → 横1294 → 前1283)
def _eri():
    wc=n.W({'chest':1},1)[0]
    for col,o0,o1,up_,hiro in((KURO,.0180,.0095,-.0032,97),(SIRO,.0085,.0055,0.,104)):
        a=np.linspace(-hiro,hiro,57)*np.pi/180;b=np.pi-a;s,c=np.sin(b),np.cos(b);g=np.degrees(np.abs((b+np.pi)%(2*np.pi)-np.pi));top=PchipInterpolator([0,34,60,90,120,150,180],[1.2800,1.2815,1.2860,1.2945,1.2990,1.3020,1.3030])(g)
        def wa(y,o):return np.stack([(.0258+o)*s,y,.0185+np.where(c>0,(.0285+o)*c,(.0300+o)*c)],-1)
        v=np.linspace(0,1,7);P=np.stack([wa(1.250*(1-x)+(top+up_)*x,o0*(1-x)+o1*x) for x in v]);n.sheet(P,col,np.array(col)*.75,np.tile(wc,(P.shape[0]*P.shape[1],1)),P-np.array((0,1.27,.0185)),.0014)
    # 白いえりの 左右の羽 と その外の 黒い布: 手本の 0°/30°/45°/330° から 出した点(首のふち → すそ)
    T_=np.array([(.0310,1.2912,.012),(.0302,1.2902,.030),(.0215,1.2862,.0495),(.0105,1.2792,.0580),(.0022,1.2715,.0605)]);H_=np.array([(.0365,1.2760,.012),(.0440,1.2560,.034),(.0478,1.2430,.0530),(.0240,1.2400,.0630),(.0090,1.2540,.0625)])
    I_=np.array([(.0350,1.2892,.0215),(.0412,1.2640,.0290),(.0480,1.2380,.0460)]);O_=np.array([(.0640,1.2830,.0200),(.0660,1.2620,.0325),(.0640,1.2360,.0475)])
    for s1 in(1,-1):
        for a_,b_,col,m1,m2,g in((T_,H_,SIRO,41,15,.0028),(I_,O_,KURO,21,13,.0030)):
            t=np.linspace(0,1,len(a_));u=np.linspace(0,1,m1);f=lambda L:np.stack([PchipInterpolator(t,L[:,i])(u) for i in range(3)],-1);v=np.linspace(0,1,m2)[None,:,None];P=f(a_)[:,None]*(1-v)+f(b_)[:,None]*v;o=nz((P-np.array((0,1.262,.0185)))*[1,.35,1]);P=P+o*g*np.sin(np.pi*v**.8);sh=1.0-.20*ss(.25,0,v[...,0])*np.ones((m1,1))-.10*ss(.85,1,v[...,0]);P=P*[s1,1,1];o=o*[s1,1,1];n.sheet(P,col,np.array(col)*.72,np.tile(wc,(m1*m2,1)),o,.0014,sh=sh)
n.drop(A,'body',box=(-.0690,1.2150,-.0500,.0690,1.2965,.0650));_eri()      # 古い えりの かけらを 外す
