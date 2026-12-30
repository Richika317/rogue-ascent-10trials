def sp_(g,m=90):      # 点を通る なめらかな輪
    s=np.arange(len(g)+1);return CubicSpline(s,np.r_[g,g[:1]],bc_type='periodic')(np.linspace(0,len(g),m,endpoint=False))
# 耳: 外のふち(耳輪)・内のひだ(対耳輪)・くぼみ(耳甲介)・前の小さな山(耳珠)・耳たぶ。kami_astral.py から exec
def mimi(sg):
    n.drop(A,'skin',box=(.060 if sg>0 else -.105,1.345,-.020,.105 if sg>0 else -.060,1.425,.020))
    # 手本を 目で そろえて(soroe.py) 5方向から読んだ 耳の点(m): うしろ・耳たぶ・上・前のつけ根 → 耳の面。りんかくは 正面から見える向き(左60°/右270°)の 絵の点を 面へ うつす
    Bk_,Lb_,Tp_,Fr_=[np.array(q) for q in (((.0945,1.380,.0135),(.0760,1.351,.0300),(.0960,1.405,.0190),(.0815,1.385,.0330)) if sg>0 else ((-.1000,1.378,-.0005),(-.0740,1.349,.0180),(-.0960,1.395,.0080),(-.0775,1.362,.0235)))]
    c=(Bk_+Lb_+Tp_+Fr_)/4;_,_,vh=np.linalg.svd(np.stack([Bk_,Lb_,Tp_,Fr_])-c);Nn=vh[2]*np.sign(vh[2][0]*sg);V=nz(np.array((0,1.,0))-Nn[1]*Nn);U=nz(np.cross(V,Nn));U=U*np.sign(U[2])
    if sg>0:va,E2=60,[(8,1354),(9.5,1351),(14,1350),(20,1351.8),(27,1356.5),(32,1363.5),(34.6,1372.5),(35,1382),(34.2,1391),(31.5,1399),(27.5,1404.5),(23,1405),(18,1401.5),(14,1395),(12,1387),(11,1377),(9.5,1367),(8,1359.5)]
    else:va,E2=270,[(23,1351.5),(17,1349.8),(10.5,1353.5),(5,1360),(1.2,1368.5),(-.5,1377.5),(-.2,1386),(3,1392.8),(7.5,1396.5),(12,1394.5),(16,1388),(19.5,1379.5),(22,1370),(23.5,1361)]
    ar=np.radians(va);vd=np.array((np.sin(ar),0,np.cos(ar)));vr=np.array((np.cos(ar),0,-np.sin(ar)));pj=lambda X,y:(lambda o:o+vd*(((c-o)@Nn)/(vd@Nn)))(vr*X*1e-3+np.array((0,y*1e-3,0)));uv_=lambda p:np.array(((p-c)@U,(p-c)@V))
    Af=np.linalg.lstsq(np.c_[np.stack([uv_(p) for p in(Bk_,Lb_,Tp_,Fr_)]),np.ones(4)],np.array([(-17.2,4),(0,-25),(-5,26.5),(7.6,2)]),rcond=None)[0]
    OUT=np.stack([uv_(pj(*p)) for p in E2])
    s=np.arange(len(OUT)+1);cs=CubicSpline(s,np.r_[OUT,OUT[:1]],bc_type='periodic');K=96;R=52;an=np.linspace(0,len(OUT),K,endpoint=False);E_=cs(an);cen=OUT.mean(0);r=np.linspace(0,1,R)[:,None,None];q=cen+(E_[None]-cen)*r;_o=np.concatenate([q,np.ones(q.shape[:2]+(1,))],-1)@Af;u,v=_o[...,0],_o[...,1];rr=r[...,0]*np.ones((1,K));g=lambda x,m,w:np.exp(-((x-m)/w)**2)
    bk=ss(6.5,-1.,u);lob=ss(-13,-19,v)                         # bk=前のつけ根では ふちを作らない, lob=耳たぶ
    H=2.9*g(rr,.90,.085)*np.clip(bk+ss(17,22,v),0,1)*(1-lob)      # 耳輪
    H-=1.5*g(rr,.74,.075)*bk*(1-lob)                             # 耳輪の内のみぞ
    yk=-6.6+.020*(v-2)**2-.10*np.maximum(0,v-8);H+=2.5*g(u,yk,2.5)*ss(-13,-7,v)*(1-ss(12,19,v))*(1-.5*g(rr,.95,.1))         # 対耳輪
    H-=4.6*np.exp(-(((u-1.2)/4.6)**2+((v+3.2)/7.6)**2)**1.4)      # 耳甲介(くぼみ)
    H-=1.8*np.exp(-(((u-.5)/4.2)**2+((v-13)/4.8)**2))            # 三角の くぼみ
    H+=2.0*np.exp(-(((u-6.2)/2.0)**2+((v+4.6)/3.6)**2));H+=1.2*np.exp(-(((u+5.)/3.2)**2+((v+12.2)/2.6)**2));H+=1.4*lob*(1-rr**4)      # 耳珠・対耳珠・耳たぶの ふくらみ
    H=H-9.*ss(2.6,8.2,u)*ss(.55,1.,rr)-3.*ss(-20,-26,v)*ss(-1,5,u)      # 前のつけ根は 顔の中へ しずめて ほおに つなぐ
    P=c+q[...,:1]*U+q[...,1:]*V+(H*1e-3)[...,None]*Nn;G=n.gn(P,True);G=np.where((G*Nn).sum(-1,keepdims=True)<0,-G,G);G[0]=nz(G[1].mean(0));G=nz(G*.85+Nn*.25)
    # 中の色: 手本の絵(左60°/右270°)で なぞった くぼみ(耳甲介・三角窩)。ふちは 濃く, 間の山は 明るく
    import cv2 as cv_
    KB=([[(12,1381.5),(18,1382),(25,1380),(30,1375),(31,1370),(28,1365.5),(22,1362.5),(12,1360),(16,1365),(17.3,1370),(15.5,1375.5)],[(15,1386),(20,1387.2),(27,1386),(30.5,1384.5),(31.3,1389),(29,1394.5),(24,1398),(19,1396)]] if sg>0 else [[(4,1380.5),(8.5,1379),(12,1379),(17.5,1372.5),(21,1364.5),(20,1360.2),(15,1361),(11,1364),(8.3,1369),(7.8,1374)],[(2.5,1384),(4,1389),(6.5,1392),(9.5,1389),(12.5,1383),(11,1381.6),(7,1382.5)]])
    pX,pY=P@vr*1e3,P[...,1]*1e3;co=np.ones(P.shape)*np.array((255,214,199.))
    for g_,cc in zip(KB,((206,108,102.),(214,138,130.))):
        g_=sp_(np.array(g_,float));D_=np.array([[cv_.pointPolygonTest(g_.astype('f4').reshape(-1,1,2),(float(a),float(b)),True) for a,b in zip(x_,y_)] for x_,y_ in zip(pX,pY)]);k_=ss(-.7,.7,D_)[...,None];e_=(np.exp(-((D_-.5)/.9)**2)*.62)[...,None];co=co*(1-k_)+np.array(cc)*k_;co=co*(1-e_)+np.array((168,92,84.))*e_
    co=co*(1-.10*ss(.80,.97,rr)[...,None])+np.array((255,238,228.))*.10*ss(.80,.97,rr)[...,None]
    W_=np.tile(W_H,(R*K,1));n.add('skin',P,G,co,W_,n.grid(R,K,True))
    m=7;t=np.linspace(0,1,m)[:,None];Pr=P[-1];bx=nz(E_-cen);Bk=np.stack([Pr+(-(bx[:,:1]*U+bx[:,1:]*V)*(x**2*.0062)-Nn*(.0062*np.sin(x*np.pi/2))) for x in t[:,0]]);Gb=np.stack([nz((bx[:,:1]*U+bx[:,1:]*V)*np.cos(x*np.pi/2)-Nn*(np.sin(x*np.pi/2)+.05)) for x in t[:,0]]);n.add('skin',Bk,Gb,(250,192,176.),np.tile(W_H,(m*K,1)),n.grid(m,K,True));n.add('skin',np.r_[Bk[-1],Bk[-1].mean(0)[None]],np.tile(-Nn,(K+1,1)),(214,130,116.),np.tile(W_H,(K+1,1)),[(i,(i+1)%K,K) for i in range(K)])
    # 中の線: 耳輪の内がわ と 対耳輪のふち
    iu=lambda a,b:(lambda d:(np.array(d[1:-1])))(0) if 0 else None
    def sj(L,w):
        L=np.array(L,float);L=np.linalg.solve(Af[:2].T,(L-Af[2]).T).T;l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];x=np.linspace(0,l[-1],20);z=np.stack([PchipInterpolator(l,L[:,i])(x) for i in(0,1)],-1);T_=cKDTree(q[1:].reshape(-1,2));d,ix=T_.query(z,k=4);h=(H[1:].reshape(-1)[ix]/(d+1e-5)).sum(1)/(1/(d+1e-5)).sum(1);Q=c+z[:,:1]*U+z[:,1:]*V+(h*1e-3+.00045)[:,None]*Nn;n.rt(Q,np.tile(Nn,(20,1)),w,.0003,(150,72,60),np.tile(W_H,(20,1)),mat='line',sides=5,taper=1.25*np.clip(np.sin(np.pi*np.linspace(.04,.97,20)),.05,1)**.7,caps=False)
    0
    return np.array((.0805,1.3490,.0280)) if sg>0 else np.array((-.0735,1.3462,.0175))
MT={sg:mimi(sg) for sg in(-1,1)}
