# くつ: 一から作り直し(細い筒・厚底と かかと・編みひも・毛皮・リボン)
def musubi(c,rg,up,nr,wd,ht,col,Wt,tail=(.075,.022,.55),t=.004,loops=((1.,0.,0.),),sides=(-1,1),knot=True,kn=1.):      # ちょう結び: c=結び目, wd=片方の輪の長さ, ht=輪の先の高さ
    c=np.array(c,float);rg=nz(rg);up=nz(up);nr=nz(nr);wm=lambda k:np.tile(Wt,(k,1)).reshape(-1,Wt.shape[-1])
    for sc,rot,dz in loops:
        for sg in sides:
            U=np.linspace(0,1,15)[None,:];V=np.linspace(-1,1,13)[:,None];h=ht*sc*(.16+.84*ss(0,.85,U))*(1-.30*ss(.70,1,U)**2);X=wd*sc*U*(1-.10*V**4+.05*(1-V*V));Y=h*V*.5+(.10*ht*np.sin(U*np.pi))+.12*ht*U*V*0;Zb=.30*ht*sc*np.sqrt(np.clip(1-V**2,0,1))*np.sin(np.pi*np.clip(U,0,1)**.8)**.8
            pin=np.exp(-((V-.25-.35*U)/.16)**2)+.8*np.exp(-((V+.45-.10*U)/.14)**2);Zb=Zb-.055*ht*pin*(1-U)**.6*np.sin(np.pi*np.clip(U*1.1,0,1));ca,sa=np.cos(rot),np.sin(rot)
            for bk in(1,-.35):
                Z=Zb*bk+dz*ht;Xr=X*ca-Y*sa;Yr=X*sa+Y*ca;P=c+sg*Xr[...,None]*rg+Yr[...,None]*up+Z[...,None]*nr;P=np.broadcast_to(P,(13,15,3)).copy();n.sheet(P,col,None,wm(13*15),nr*np.sign(bk),0.,sh=np.broadcast_to(np.clip(1.08-.42*pin*(1-U)**.5-.25*(V<-.55)*1.,.42,1.15)*(1 if bk>0 else .55),(13,15)))
    if tail:
        L,w,sp=tail
        for sg in(-1,1):
            v=np.linspace(0,1,14)[:,None];u=np.linspace(-1,1,9)[None,:];wv=w*(.45+.75*v**.8);cut=L*(.16*u*sg*-1);y=-(L+cut)*v;x=sg*(sp*L*v**1.05)+u*wv;z=.006*np.sin(v*7+sg)+.006*np.cos(u*2.2+v*3)-.004;P=c+x[...,None]*rg+y[...,None]*up+np.broadcast_to(z,x.shape)[...,None]*nr;n.sheet(P,col,np.array(col)*.55,wm(14*9),nr,.0022,sh=np.broadcast_to(np.clip(1-.28*np.exp(-((u*sg-.1)/.25)**2)*(1-v*.5)+.05*np.sin(v*9),.5,1.1),(14,9)))
    if not knot:return
    b=np.linspace(-1,1,7)[:,None];a=np.linspace(-1,1,7)[None,:];k=ht*.30*kn;P=c+(a*k*.62*(1-.12*b*b))[...,None]*rg+(b*k*(1+.0*a))[...,None]*up+(ht*.36*np.sqrt(np.clip(1.15-a*a,0,None))*np.ones_like(b)*(1-.25*b*b))[...,None]*nr;n.sheet(P,col,None,wm(49),nr,0.,sh=np.clip(1.05-.25*np.abs(a)*np.ones_like(b),.5,1.2))
KG=np.array((13,10,10.8));KS=np.array((20,16,17))
for sd in('R','L'):
    a,b=B['shin'+sd],B['foot'+sd];s_=n.nm.index('shin'+sd);f_=n.nm.index('foot'+sd)
    for t in n.T:      # 古いくつを外す
        if t['mat'] in('hair','face'):continue
        J=t['a']['JOINTS_0'];w=t['a']['WEIGHTS_0'].astype(float);w=(w*np.isin(J,[s_,f_])).sum(1)/(w.sum(1)+1e-9);y=t['a']['POSITION'][:,1]
        for c in np.unique(t['L'][(w>.5)&(y<.40)]):
            q=t['L']==c
            if y[q].max()<.41 and w[q].mean()>.5:t['keep'][q]=0
    ax=lambda y:np.stack([np.interp(y,[b[1],a[1]],[b[0],a[0]]),np.interp(y,[b[1],a[1]],[b[2]+.002,a[2]-.002])],-1)
    ofs=np.array((.011,-.012) if sd=='L' else (-.009,-.008));ax0=ax;ax=lambda y,ax0=ax0,ofs=ofs:ax0(y)+ss(.15,.36,np.asarray(y,float))[...,None]*ofs
    for t in n.T:      # くつの中に かくれる足の面を消す
        if t['mn']==A and t['mat'] in('skin','body'):
            P_=t['a']['POSITION'];q=(P_[:,1]<.362)&((P_[:,0]>0)==(sd=='L'))&(np.abs(P_[:,0])>.05)&(P_[:,2]>-.12)&(P_[:,2]<.12);t['I']=t['I'][~q[t['I']].all(1)]
    def wk(y):q=ss(.105,.165,np.asarray(y).ravel());r=np.zeros((len(q),len(n.nm)));r[:,s_]=q;r[:,f_]=1-q;return r
    yy=np.array([.394,.380,.365,.34,.31,.27,.235,.205,.180,.160,.145,.130,.115,.100,.088]);RX=PchipInterpolator([.08,.115,.16,.20,.27,.34,.38,.40],[.0295,.0300,.0295,.0305,.0360,.0425,.0478,.0490]);RZ=PchipInterpolator([.08,.115,.16,.20,.27,.34,.38,.40],[.034,.036,.0355,.0360,.0410,.0460,.0492,.0500]);K=40;an=np.arange(K)/K*2*np.pi
    def shaft(y,th,g=0.):
        y=np.asarray(y,float);th=np.asarray(th,float);c=ax(y);siwa=(.0016*np.sin(y*260+np.sin(th*2)*1.6)*np.exp(-((y-.150)/.028)**2)+.0009*np.sin(y*150+th*2)*np.exp(-((y-.22)/.05)**2))*(.4+.6*np.abs(np.sin(th)))
        return np.stack([c[...,0]+np.sin(th)*(RX(y)+g+siwa),y+0*th,c[...,1]+np.cos(th)*(RZ(y)+g+siwa)],-1)
    yf=np.interp(np.linspace(0,1,46),np.linspace(0,1,len(yy)),yy);Y,T=np.meshgrid(yf,an,indexing='ij');P=shaft(Y,T);sw=np.sin(Y*260+np.sin(T*2)*1.6)*np.exp(-((Y-.150)/.028)**2);n.sheet(P,KG,None,wk(Y),P-np.stack([ax(Y)[...,0],Y,ax(Y)[...,1]],-1),0.,cl=True,sh=(1+.28*sw).clip(.6,1.4))
    # 足: 前後の輪切り
    z0=b[2];zz=z0+np.array([-.044,-.040,-.030,-.015,.005,.025,.045,.065,.085,.103,.120,.134,.145,.152,.1555]);hw=PchipInterpolator(zz-z0,[.010,.0185,.0265,.0300,.0305,.0310,.0335,.0370,.0400,.0412,.0398,.0355,.0280,.0180,.006]);yb=lambda z:.0235+.044*(1-ss(.004,.082,z-z0));yt=PchipInterpolator(zz-z0,[.095,.112,.124,.132,.138,.134,.117,.100,.0885,.0810,.0755,.0690,.0600,.0500,.0400]);out_=.004*(1 if sd=='L' else -1)
    zf=np.interp(np.linspace(0,1,44),np.linspace(0,1,15),zz);M_=26;ph=np.arange(M_)/M_*2*np.pi;PF=[]
    for z in zf:
        d=z-z0;h0,h1=yb(z),float(yt(d));cy=h0+(h1-h0)*.36;c,s=np.cos(ph),np.sin(ph);x=hw(d)*np.sign(c)*np.abs(c)**.80;y=np.where(s>0,cy+(h1-cy)*np.abs(s)**1.05,cy-(cy-h0)*np.abs(s)**.55);PF.append(np.stack([ax(.115)[0]+out_*np.clip(d/.1,0,1)+x,y,np.full(M_,z)],-1))
    PF=np.array(PF);cn=PF.mean(1,keepdims=True);Zd=(PF[...,2]-z0);cap=np.exp(-((Zd-.098)/.004)**2);n.sheet(PF,KG,None,wk(PF[...,1]*0+.06),PF-cn+np.array((0,0,.0))+(PF[...,2:3]>z0+.14)*np.array((0,0,.02)),0.,cl=True,sh=1.06-.35*cap+.0*Zd)
    for e in(0,-1):n.add('body',np.r_[PF[e],PF[e].mean(0)[None]],np.tile((0,0,1. if e else -1.),(M_+1,1)),KG,wk(np.full(M_+1,.06)),[(i,(i+1)%M_,M_) for i in range(M_)])
    # つま先の ぬい目
    zq=z0+.098;i=np.argmin(np.abs(zf-zq));q=PF[i][:M_//2+1];n.rt(q+nz(q-cn[i])*.0006,nz(q-cn[i]),.0011,.0010,KS*1.5,wk(np.full(len(q),.06)),mat='line',sides=5)
    # 底
    ot=lambda z,k:np.stack([ax(.115)[0]+out_*np.clip((z-z0)/.1,0,1)+k*(hw(z-z0)+.0028),z],-1);zs=z0+np.linspace(-.0445,.1575,60);zs[-1]=z0+.1555;OL=np.r_[np.stack([ax(.115)[0]+out_*np.clip((zs-z0)/.1,0,1)+hw(np.clip(zs-z0,-.044,.1555))+.0026,zs],-1),np.stack([ax(.115)[0]+out_*np.clip((zs-z0)/.1,0,1)-hw(np.clip(zs-z0,-.044,.1555))-.0026,zs],-1)[::-1]]
    top=yb(OL[:,1])+.0045;thk=np.interp(OL[:,1]-z0,[-.05,.0,.030,.060,.16],[.010,.010,.013,.0265,.0265]);bot=np.maximum(top-thk,-.0015);k=len(OL);md=top*.5+bot*.5;S=np.stack([np.c_[OL[:,0],y_,OL[:,1]] for y_ in(top,top-.002,md,bot+.002,bot)]);cc=np.array((ax(.115)[0],0,0));oo=np.c_[OL[:,0]-ax(.115)[0],0*top,(OL[:,1]-z0-.055)*.3];n.sheet(S,KS*.8,None,wk(np.full(5*k,.06)),np.broadcast_to(oo,S.shape),0.,cl=True)
    for y_,sg in((top,1.),(bot,-1.)):
        G2=np.stack([np.c_[OL[:60,0],y_[:60],OL[:60,1]],np.c_[OL[60:,0][::-1],y_[60:][::-1],OL[60:,1][::-1]]]);n.sheet(G2,KS*.6,None,wk(np.full(120,.06)),(0,sg,0),0.)
    # かかと
    k=30;t_=np.arange(k)/k*2*np.pi;sq=lambda x,p:np.sign(x)*np.abs(x)**p;L=[]
    for y_,r1,r2,cz_ in((.063,.0285,.0290,-.0165),(.055,.0275,.0270,-.0180),(.030,.0262,.0245,-.0205),(-.0015,.0270,.0250,-.0215)):L.append(np.stack([ax(.115)[0]+sq(np.cos(t_),.72)*r1,np.full(k,y_),z0+cz_+sq(np.sin(t_),.72)*r2],-1))
    L=np.array(L);n.sheet(L,KS*.8,None,wk(np.full(4*k,.06)),L-L.mean(1,keepdims=True),0.,cl=True);n.add('body',np.r_[L[-1],L[-1].mean(0)[None]],np.tile((0,-1.,0),(k+1,1)),KS*.5,wk(np.full(k+1,.06)),[(i,(i+1)%k,k) for i in range(k)])
    # 編みひも
    def mae(x,y):      # 前の面の位置
        if y>.150:th=np.arcsin(np.clip(x/RX(y),-1,1));p=shaft(y,th,.0012);return p,nz(np.array((np.sin(th),0,np.cos(th))))
        d=np.interp(y,[.081,.0885,.100,.117,.134,.150],[.103,.085,.065,.045,.030,.026]);return np.array((ax(.115)[0]+out_*.5+x,float(yt(d))+.0012-.35*abs(x)**1.5*2,z0+d)),nz(np.array((x*8,.8,.55)))
    ys=[.335,.313,.291,.269,.247,.225,.200,.180,.160,.138,.118,.100]
    for p0,p1 in zip(ys[:-1],ys[1:]):
        for sg in(-1,1):
            q=[mae(sg*.0145*(1-2*e),p0+(p1-p0)*e) for e in np.linspace(0,1,7)];Q=np.array([x[0] for x in q]);Nq=np.array([x[1] for x in q]);n.rt(Q,Nq,.0016,.0013,(5.,3.8,4.2),wk(Q[:,1]),mat='line',sides=5)
    for sg in(-1,1):
        q=[mae(sg*.0180,y) for y in np.linspace(.345,.165,24)];n.rt(np.array([x[0] for x in q]),np.array([x[1] for x in q]),.0012,.0010,(5,4,4.3),wk([x[0][1] for x in q]),mat='line',sides=5)
    # 毛皮: 前が あいた 巻き
    th=np.linspace(np.radians(24),np.radians(336),64);dd=np.minimum(th,2*np.pi-th);yfu=.366-.050*np.exp(-((dd-.40)/.42)**2)+.004*np.cos(th*3);tp=np.clip(np.sin(np.linspace(.10,np.pi-.10,64))*1.9,0,1)**.7;r=.0145*tp*(1+.10*np.sin(th*17)+.08*np.sin(th*29+1));P0=shaft(yfu,th,.0085);on_=nz(P0-np.stack([ax(yfu)[:,0],yfu,ax(yfu)[:,1]],-1));n.rt(P0,on_,r*1.25,r,SIRO,wk(yfu),mat='body',sides=12)
    # 金の帯と 盾の かざり
    for g in(1,-1):
        th=np.linspace(.42,1.25,14)*g;P0=shaft(np.full(14,.371),th,.0022);n.rt(P0,nz(np.c_[np.sin(th),0*th,np.cos(th)]),.0038,.0016,KIN,wk(np.full(14,.37)),sides=8)
    p,m=mae(0,.366);n.hoshi(p+m*.0015,m,(0,-1,0),.036,KIN,wk([.36])[0],(1,.42,.70,.36,.70,.42),.40,.16,.03);n.hoshi(p+m*.0050+[0,-.004,0],m,(0,-1,0),.021,KIN2,wk([.36])[0],(1,.35,.75,.5,.75,.35),.26,.2,.03)
    c=shaft(.222,0.,.010);FRb=(np.array(c),np.array((1.,0,0)),np.array((0,1.,0)),nz(np.array((0,.05,1))),wk([.222])[0])
    for mr in(1,-1):
        peteF(FRb,[(7,-8),(30,-40),(57,-74)],[(57,-74),(49,-86),(35,-103)],[(5,-12),(17,-52),(35,-103)],.0040,-.006,AKA*.80,fold=((.0,.0,.10,.45),),mir=mr,lip=0.)
        peteF(FRb,[(4,12),(28,15),(52,6),(66,-8)],[(66,-8),(60,-26),(45,-49)],[(4,-7),(19,-11),(33,-28),(45,-49)],.0135,.0005,AKA*.95,fold=((-.10,-.10,.09,.60),(.16,.10,.08,.45)),mir=mr,lip=.10)
    q,x=np.meshgrid(np.linspace(-1,1,7),np.linspace(-1,1,7),indexing='ij');Pk=np.array(c)+np.stack([x*.0062*(1-.12*q*q),q*.0105+.0025,.0060*np.sqrt(np.clip(1.12-x*x,0,None))*(1-.3*q*q)+.0015],-1);n.sheet(Pk,AKA*.98,None,np.tile(wk([.222])[0],(49,1)),(0,0,1),0.,sh=np.clip(1.05-.25*np.abs(x)*np.ones_like(q),.5,1.2))

    for x_,z_,w_,h_ in((-.006,.1445,.0070,.0016),(.007,.1460,.0026,.0010)):       # つま先の つや
        a_=np.arange(12)/12*2*np.pi;d_=np.array([(np.cos(q)*w_+x_,np.sin(q)*h_*2.2+z_) for q in a_]+[(x_,z_)]);P0=np.array([[ax(.115)[0]+out_+x,float(yt(z))-.10*abs(x)**1.3+.0016,z0+z] for x,z in d_]);n.add('line',P0,np.tile((0,.8,.6),(13,1)),(215,205,210),wk(np.full(13,.06)),[(i,(i+1)%12,12) for i in range(12)])
