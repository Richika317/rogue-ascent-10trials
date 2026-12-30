# 耳: 外のふち(耳輪)・内のひだ(対耳輪)・くぼみ(耳甲介)・前の小さな山(耳珠)・耳たぶ。kami_astral.py から exec
def mimi(sg):
    n.drop(A,'skin',box=(.060 if sg>0 else -.105,1.345,-.020,.105 if sg>0 else -.060,1.425,.020))
    OUT=np.array([(3,25.5),(-4,27),(-11.5,24),(-16,16),(-17.5,6),(-16.5,-4),(-13,-13),(-8.5,-20),(-3.5,-24.5),(1.5,-25),(5,-21),(6.5,-14),(7.2,-6),(8,3),(8.5,12),(7.5,20)],float)*1e-3
    s=np.arange(len(OUT)+1);cs=CubicSpline(s,np.r_[OUT,OUT[:1]],bc_type='periodic');K=64;R=26;an=np.linspace(0,len(OUT),K,endpoint=False);E_=cs(an);cen=np.array((-3.2e-3,1.5e-3));r=np.linspace(0,1,R)[:,None,None];q=cen+(E_[None]-cen)*r;u,v=q[...,0]*1e3,q[...,1]*1e3;rr=r[...,0]*np.ones((1,K));g=lambda x,m,w:np.exp(-((x-m)/w)**2)
    bk=ss(6.5,-1.,u);lob=ss(-13,-19,v)                         # bk=前のつけ根では ふちを作らない, lob=耳たぶ
    H=2.9*g(rr,.90,.085)*np.clip(bk+ss(17,22,v),0,1)*(1-lob)      # 耳輪
    H-=1.5*g(rr,.74,.075)*bk*(1-lob)                             # 耳輪の内のみぞ
    yk=-6.6+.020*(v-2)**2-.10*np.maximum(0,v-8);H+=2.5*g(u,yk,2.5)*ss(-13,-7,v)*(1-ss(12,19,v))*(1-.5*g(rr,.95,.1))         # 対耳輪
    H-=4.6*np.exp(-(((u-1.2)/4.6)**2+((v+3.2)/7.6)**2)**1.4)      # 耳甲介(くぼみ)
    H-=1.8*np.exp(-(((u-.5)/4.2)**2+((v-13)/4.8)**2))            # 三角の くぼみ
    H+=2.0*np.exp(-(((u-6.2)/2.0)**2+((v+4.6)/3.6)**2));H+=1.2*np.exp(-(((u+5.)/3.2)**2+((v+12.2)/2.6)**2));H+=1.4*lob*(1-rr**4)      # 耳珠・対耳珠・耳たぶの ふくらみ
    c=np.array((sg*.0838,1.3800,.0135+(.0105 if sg>0 else .0045)));U=nz(np.array((-sg*.40,0,.917)));V=np.array((sg*.07,.99,-.13));V=nz(V-(V@U)*U);Nn=np.cross(U,V)*(1 if np.cross(U,V)[0]*sg>0 else -1)
    P=c+q[...,:1]*U+q[...,1:]*V+(H*1e-3)[...,None]*Nn;G=n.gn(P,True);G=np.where((G*Nn).sum(-1,keepdims=True)<0,-G,G);G[0]=nz(G[1].mean(0));G=nz(G*.85+Nn*.25)
    dp=np.clip(.92*np.exp(-(((u-1.2)/5.0)**2+((v+3.0)/8.2)**2)**1.3)+.62*g(rr,.75,.07)*bk*(1-lob)+.45*np.exp(-(((u-.5)/4.4)**2+((v-13)/5.0)**2)),0,1);co=np.array((243,168,154.))*(1-dp[...,None]*np.array((.20,.48,.48)))
    W_=np.tile(W_H,(R*K,1));n.add('skin',P,G,co,W_,n.grid(R,K,True))
    m=7;t=np.linspace(0,1,m)[:,None];Pr=P[-1];bx=nz(E_-cen);Bk=np.stack([Pr+(-(bx[:,:1]*U+bx[:,1:]*V)*(x**2*.0062)-Nn*(.0062*np.sin(x*np.pi/2))) for x in t[:,0]]);Gb=np.stack([nz((bx[:,:1]*U+bx[:,1:]*V)*np.cos(x*np.pi/2)-Nn*(np.sin(x*np.pi/2)+.05)) for x in t[:,0]]);n.add('skin',Bk,Gb,(243,168,154.),np.tile(W_H,(m*K,1)),n.grid(m,K,True));n.add('skin',np.r_[Bk[-1],Bk[-1].mean(0)[None]],np.tile(-Nn,(K+1,1)),(225,140,126.),np.tile(W_H,(K+1,1)),[(i,(i+1)%K,K) for i in range(K)])
    # 中の線: 耳輪の内がわ と 対耳輪のふち
    iu=lambda a,b:(lambda d:(np.array(d[1:-1])))(0) if 0 else None
    def sj(L,w):
        L=np.array(L,float)*1e-3;l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];x=np.linspace(0,l[-1],20);z=np.stack([PchipInterpolator(l,L[:,i])(x) for i in(0,1)],-1);T_=cKDTree(q[1:].reshape(-1,2));d,ix=T_.query(z,k=4);h=(H[1:].reshape(-1)[ix]/(d+1e-5)).sum(1)/(1/(d+1e-5)).sum(1);Q=c+z[:,:1]*U+z[:,1:]*V+(h*1e-3+.00045)[:,None]*Nn;n.rt(Q,np.tile(Nn,(20,1)),w,.0003,(150,72,60),np.tile(W_H,(20,1)),mat='line',sides=5,taper=1.25*np.clip(np.sin(np.pi*np.linspace(.04,.97,20)),.05,1)**.7,caps=False)
    sj([(4.5,17.5),(-2,20),(-8.5,17),(-11.6,9),(-11.6,0),(-9.2,-8)],.00042);sj([(1.5,10),(-3.2,7.5),(-4.6,1),(-3.4,-6),(.2,-10)],.00042)
    return c+U*.0005+V*(-.0245)+Nn*.0008
MT={sg:mimi(sg) for sg in(-1,1)}
