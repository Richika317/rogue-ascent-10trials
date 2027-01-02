# ---- 9. そで(2つの ふくらみ)  X=まん中からの距離 : 上の py, 下の py, 前後の半径, 前後の中心
SO=tab([(49,238,270,11,-12),(53,230,280,17,-12),(58,223,287,24,-12),(67,218.5,291,32,-11),(82,221,294,37.5,-10),(98,222.5,295,38,-9),(112,222,291,36,-9),(122,229,283,29,-9),(129,238.5,278,21.5,-9),(135,237,281,23.5,-9),(146,232,288,31,-9),(162,226,293,36.5,-9),(180,222,299,40,-9),(198,219,304,42.5,-9),(204,219,305.5,42.5,-9),(209,223,302,39.5,-9),(212.5,230,295,34,-9),(214.5,238,286,26,-9)])
ARM=lambda s:Wrow([(40,{'chest':1}),(58,{'chest':.55,'arm'+s:.45}),(80,{'arm'+s:1}),(134,{'arm'+s:1}),(166,{'arm'+s:.5,'fore'+s:.5}),(196,{'fore'+s:1}),(262,{'fore'+s:1}),(286,{'hand'+s:1}),(400,{'hand'+s:1})],lambda P:np.abs(P[:,0]))
rg=np.random.default_rng(4)
def sode(sg,s):
    x=np.r_[np.linspace(49,122,36),np.linspace(124,135,9),np.linspace(138,204,28),np.linspace(206,214.5,8)];n=112;a=np.linspace(0,2*np.pi,n,endpoint=False);u,d,rz,zc=SO(x);cy=940-(u+d)/2;ry=(d-u)/2
    g1=np.exp(-((x-128)/15.)**2);g0=np.exp(-((x-46)/17.)**2);ph=rg.uniform(0,6.28,8);A,X=np.meshgrid(a,x);pt=lambda k,p:np.abs(np.sin(A*k/2+p))*2-1
    hd=(.115*g1[:,None]*(.6*pt(17,ph[0])+.5*pt(11,ph[1]))+.08*g0[:,None]*(.7*pt(15,ph[2])+.4*pt(9,ph[3])));big=.050*(np.sin(A*3+ph[4]+X*.05)*np.sin((X-46)/82*np.pi)*(X<128)+np.sin(A*4+ph[5]-X*.045)*ss(135,175,X)*(X>128)+.8*np.sin(A*7+ph[6]+X*.03)*ss(150,212,X)*ss(214,206,X))
    k=1+hd+big;P=np.stack([X,cy[:,None]+np.cos(A)*ry[:,None]*k,zc[:,None]+np.sin(A)*rz[:,None]*k],-1);P[...,0]+=ss(180,214,X)*(1.2*np.sin(A*5+ph[7]));P[...,0]*=sg
    o=P-np.stack([P[...,0],np.broadcast_to(cy[:,None],X.shape),np.broadcast_to(zc[:,None],X.shape)],-1);ao=1-.45*ss(0,-.11,hd);N=surf(K,'white',P,WHITE,ARM(s),nz(o)*1.0,True,'sode',ao);K.L[-1]['N']=nz(K.L[-1]['N']*A_(1,.42,1)+A_(0,.10,0))
    for i in range(15):      # よせた所から のびる しわの線
        a_=i/15*6.283+rg.uniform(-.1,.1);d_=rg.choice([-1,1]);l_=rg.uniform(10,30);x0=128+d_*rg.uniform(1,4);X_s=x0+d_*np.linspace(0,l_,14);ii=np.interp(X_s,x,np.arange(len(x)));jj=(a_+rg.uniform(-.12,.12)*np.linspace(0,1,14))/6.2832*n;g=lambda A:np.stack([map_coordinates(A[...,e],[ii,jj],order=1,mode='grid-wrap') for e in range(3)],1);nn=nz(g(N));himo(K,'linem',g(P)+nn*.25,nn,.42,.2,(176,172,200),ARM(s),4,taper=np.linspace(1,.05,14),name='sode_shiwa')
    for i in range(7):
        a_=i/7*6.283+.4;X_s=54+np.linspace(0,rg.uniform(10,22),12);ii=np.interp(X_s,x,np.arange(len(x)));jj=(a_+.08*np.linspace(0,1,12))/6.2832*n;g=lambda A:np.stack([map_coordinates(A[...,e],[ii,jj],order=1,mode='grid-wrap') for e in range(3)],1);nn=nz(g(N));himo(K,'linem',g(P)+nn*.25,nn,.42,.2,(176,172,200),ARM(s),4,taper=np.linspace(1,.05,12),name='sode_shiwa')
    for X0,p0,X1,p1,w_,rv in((110,226,104,238,3.0,0),(125,238,99,267,3.6,0),(85,238,65,264,2.6,0),(97,274,84,285,3.2,0),(131,266,150,258,3.0,0),(174,255,196,272,4.2,0),(196,272,178,262,2.4,0),(179,298,199,290,5.0,0),(154,240,163,245,2.4,0),(68,228,60,244,2.2,0),(112,228,100,246,3.0,1),(96,262,70,276,4.4,1),(176,240,190,262,5.2,1),(190,262,174,268,3.4,1),(152,270,172,284,4.2,1),(182,292,200,284,4.0,1),(140,246,154,250,2.6,1)):
        Xs=np.linspace(X0,X1,16);ps=np.linspace(p0,p1,16)+2.2*np.sin(np.linspace(0,np.pi,16));u_,d_,_,_=SO(Xs);ca=np.clip(((u_+d_)/2-ps)/((d_-u_)/2),-.97,.97);A_s=np.arccos(ca);A_s=2*np.pi-A_s if rv else A_s;ii=np.interp(Xs,x,np.arange(len(x)));jj=A_s/6.2832*n;g=lambda A:np.stack([map_coordinates(A[...,e],[ii,jj],order=1,mode='grid-wrap') for e in range(3)],1);nn=nz(g(N));himo(K,'linem',g(P)+nn*.5,nn,w_,.08,(212,211,230),ARM(s),6,taper=np.interp(np.linspace(0,1,16),[0,.3,1],[.25,1,.04]),name='sode_kage')
    # 口: 内がわへ 折り返して 奥は暗く
    r=[P[-1]]
    for q,dx in((.82,.9),(.68,.7),(.60,-.8),(.62,-14),(.55,-34),(.3,-46)):c_=A_(0,cy[-1],zc[-1]);e=P[-1].copy();e[:,1:]=c_[1:]+(e[:,1:]-c_[1:])*q;e[:,0]+=sg*dx;r.append(e)
    I=np.stack(r);sh=np.array([1,1,.97,.9,.8,.66,.55]);surf(K,'white',I,np.array(WHITE)*sh[:,None,None]*np.ones((7,n,1)),ARM(s),-(I-A_(0,cy[-1],zc[-1]))*A_(0,1,1)+A_(sg*.3,0,0),True,'sode_ura',ao=np.broadcast_to(np.array([1,1,1,.8,.5,.3,.2])[:,None],(7,n)))
    R=cr(P[-3],200,True);0 and himo(K,'linem',R+nz(R-A_(0,cy[-3],zc[-3])*1-A_(1,0,0)*R[:,:1])*.6,nz(R*A_(0,1,1)-A_(0,cy[-3],zc[-3])),.35,.2,(196,193,212),ARM(s),4,True,name='sode_nui')
sode(1,'L');sode(-1,'R')
# ---- 10. 手(粘土のように 盛る → 1つの面)
from skimage.measure import marching_cubes
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cone(p,a,b,ra,rb):a,b=np.array(a,float),np.array(b,float);d=b-a;L=d@d;t=np.clip(((p-a)@d)/L,0,1);return np.linalg.norm(p-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
# 手の数字: 手本(low/mid/high の1コマ目)=手首275 → 指先360、指のまた322、親指の先336。太さの比は 原作の絵(人さし指 長さ55:幅11=5:1, 先は とがる) と
# 女性の実測(手の長さ168.7mm 幅76.2mm 人さし指の第1関節の幅13.8mm = 幅の18%, 親指は 指の1.27倍。PMC5702813)
YUBI={1:[(314.5,683.3,8.4),(333,683.0,10.0),(344.5,681.2,10.6),(354.5,678.8,10.9)],2:[(316,684.3,.6),(336,684.2,.9),(349,682.2,1.0),(360.5,679.4,1.0)],3:[(314.5,683.6,-7.0),(333.5,683.2,-8.1),(346,681.2,-8.6),(357,678.5,-8.8)],4:[(311.5,681.9,-13.8),(326.5,681.4,-16.0),(336,679.7,-17.0),(345,677.5,-17.7)]}
YR={1:(3.55,3.15,2.72,1.45),2:(3.6,3.2,2.78,1.45),3:(3.5,3.08,2.68,1.4),4:(3.05,2.68,2.32,1.25)}
OYA=[(288.5,678.8,4.0),(302.5,676.2,15.5),(317,675.4,21.2),(330.5,675.8,24.4)]
def te_make(h=.62):
    lo,hi=A_(150,660,-32),A_(366,702,34);n=((hi-lo)/h).astype(int);g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).astype('f4');Z=lambda p,k,c:np.concatenate([p[...,:1],(p[...,1:2]-c[0])*k[0]+c[0],(p[...,2:]-c[1])*k[1]+c[1]],-1)
    # 前腕 → 手首(手首は 平たい: 幅18 厚み15)
    q=Z(g,(1.05,.97),(682.5,-9));f=cone(q,(140,683,-10),(205,682.5,-9),15.0,14.4);f=smin(f,cone(q,(200,682.5,-9),(232,682.5,-9),14.5,12.6),4);f=smin(f,cone(q,(232,682.5,-9),(270,682.3,-7),12.6,8.6),6);z=Z(g,(1.20,.98),(682.2,-6));f=smin(f,cone(z,(268,682.2,-7),(286,682.4,-5),8.8,9.4),4)
    def box(p,c,b,r):d=np.abs(p-np.array(c,float))-np.array(b,float)+r;return np.linalg.norm(np.maximum(d,0),axis=-1)+np.minimum(d.max(-1),0)-r
    # 手のひら: 手首がわ 細く, 指がわ 広い(幅31) 厚みは 手首がわ 11 → 指がわ 8
    k=np.clip((g[...,0]-280)/32,0,1)**.8;p=g.copy();p[...,2]=(g[...,2]+3.2)*(1.75-.75*k)-3.2+.8*k;p[...,1]=(g[...,1]-682.6)*(1-.12*k+.34*k*k)+682.6;f=smin(f,box(p,(298.5,682.6,-2.4),(19.5,5.4,15.2),5.2),6)
    f=smin(f,cone(Z(g,(1.15,1),(678.5,4)),(291,679.6,3.5),(301,678.2,10.5),5.2,4.9),5);f=smin(f,cone(Z(g,(1.25,1),(679,-12)),(292,680,-10.5),(304,680,-12.8),4.2,4.2),5)          # 親指のつけ根・小指がわの ふくらみ
    t=1e3
    for i,(ra,rb) in enumerate(((5.6,4.3),(4.3,3.75),(3.75,1.9))):t=smin(t,cone(g,OYA[i],OYA[i+1],ra,rb),1.2) if i else cone(g,OYA[0],OYA[1],ra,rb)
    t=smin(t,np.linalg.norm((g-np.array((322,675.2,22.6)))*np.array((.62,1.15,1.0)),axis=-1)-3.5,1.5)          # 親指の はらの ふくらみ
    f=smin(f,t,4.0)
    for i in YUBI:
        P=YUBI[i];r=YR[i];q=None
        for j in range(3):c=cone(g,P[j],P[j+1],r[j],r[j+1]);q=c if q is None else smin(q,c,.8)
        m=(np.array(P[2])*.55+np.array(P[3])*.45)-A_(0,.5,0);q=smin(q,np.linalg.norm((g-m)*np.array((.52,1.05,1.0)),axis=-1)-r[2]*.93,1.2)      # 指先の はら
        k_=np.array(P[0])+A_(-.5,1.1,0);f=smin(f,np.linalg.norm((g-k_)*np.array((.6,1,1.)),axis=-1)-3.0,2.5);f=smin(f,q,1.9)          # げんこつの 山
    return ami(gaussian_filter(f,.45),lo,h,7600)
V,FC,NN=te_make();V=np.asarray(V,float)
fo_=np.cross(V[FC[:,1]]-V[FC[:,0]],V[FC[:,2]]-V[FC[:,0]]);print('手 三角',len(FC),'うら返り',int(((fo_*NN[FC].sum(1)).sum(1)<0).sum()))
def te_w(s):
    def f(P):
        x=np.abs(P[:,0]);Q=P.copy();Q[:,0]=x;r=ARM(s)(P);pal=ss(277,292,x);r*=(1-pal)[:,None];r[:,BI['palm'+s]]+=pal
        ds=[];tt=[]
        for i in YUBI:
            p=np.array(YUBI[i],float);d=np.linalg.norm(Q[:,1:]-np.stack([np.interp(x,p[:,0],p[:,e]) for e in(1,2)],1),axis=1);ds.append(d)
        ds=np.array(ds);k=ds.argmin(0)
        for i in YUBI:
            p=np.array(YUBI[i],float);w=(k==i-1);a=ss(p[0,0]-5,p[0,0]+5,x)*w;b=ss(p[1,0]-4,p[1,0]+4,x)*w;c=ss(p[2,0]-3,p[2,0]+3,x)*w;r*=(1-a)[:,None];r[:,BI[f'fg{s}{i}1']]+=a*(1-b);r[:,BI[f'fg{s}{i}2']]+=a*b*(1-c);r[:,BI[f'fg{s}{i}3']]+=a*b*c
        a0,e1=A_(*OYA[0]),A_(*OYA[3]);e=e1-a0;u=((Q-a0)@e)/(e@e);OL=np.array(OYA,float);c_=np.stack([np.interp(x,OL[:,0],OL[:,k_]) for k_ in(1,2)],1);dd=np.linalg.norm(Q[:,1:]-c_,axis=1);th=ss(8.5,5.6,dd)*ss(.02,.30,u)*ss(7,12,Q[:,2]+ss(.1,.5,u)*2);b=ss(.60,.76,u)*th;r*=(1-th)[:,None];r[:,BI[f'fg{s}01']]+=th*(1-b);r[:,BI[f'fg{s}02']]+=b;return r
    return f
for sg,s in((1,'L'),(-1,'R')):
    Q=V*A_(sg,1,1);tip=np.zeros(len(V))      # 指先・関節・手のひらの もりあがりは うすい桃色
    for i in YUBI:p=np.array(YUBI[i],float);d=np.linalg.norm(V[:,1:]-np.stack([np.interp(V[:,0],p[:,0],p[:,e]) for e in(1,2)],1),axis=1)<4.2;tip=np.maximum(tip,d*ss(p[2,0]-1,p[3,0],V[:,0])*.95);tip=np.maximum(tip,d*np.exp(-((V[:,0]-p[1,0])/2.6)**2)*.35*(V[:,1]>p[1,1]))
    o3=np.linalg.norm(V-A_(*OYA[3]),axis=1);tip=np.maximum(tip,ss(13,2,o3)*.9);pl_=ss(681,677,V[:,1])*np.exp(-((V[:,0]-292)/9)**2-((V[:,2]-6)/8)**2)*.45;tip=np.maximum(tip,pl_);c=np.array(SKIN)+np.array([-1,-20,-18])*tip[:,None];K.add('skin',Q,NN*A_(sg,1,1),c,te_w(s),FC,'te',keep=1)
    # つめ: 指の上の面に のる 細長い形
    for i in YUBI:
        p2,p3=[A_(*YUBI[i][k_])*A_(sg,1,1) for k_ in(2,3)];d=nz(p3-p2);up=nz(np.cross(np.cross(d,A_(0,1,0)),d));up=up if up[1]>0 else -up;z_=np.cross(d,up);R_=np.stack([d,up,z_],1);c_=p2+(p3-p2)*.70+up*(YR[i][2]*.64+YR[i][3]*.20);tama(K,'skin',c_,(3.3,.62,1.55*YR[i][2]/2.7),(255,208,202),W1(**{f'fg{s}{i}3':1}),R_@Rz(-4*1),(7,14),2.5,'tsume')
    p2,p3=[A_(*OYA[k_])*A_(sg,1,1) for k_ in(2,3)];d=nz(p3-p2);up=nz(A_(0,1,.15)-d*(A_(0,1,.15)@d));R_=np.stack([d,up,np.cross(d,up)],1);tama(K,'skin',p2+(p3-p2)*.66+up*2.35,(3.7,.7,2.25),(255,208,202),W1(**{f'fg{s}02':1}),R_,(7,14),2.5,'tsume')
    # 手首の 白いフリルと 革のひも(まん中275, 手がわ290, ひじがわ264)
    YC=682.3
    for x0,x1,big,ph_ in((290.5,278.2,6.2,.3),(263.5,271.8,4.6,1.4)):
        n=168;a=np.linspace(0,2*np.pi,n,endpoint=False);u=np.linspace(0,1,10)[:,None];wv=np.sin(a*9+ph_)*.62+np.sin(a*5+2*ph_)*.38;r=(9.6+.6*np.sin(np.pi*u)+(u**1.25)*big)+wv*(big*.42)*u**1.2;X=x1+(x0-x1)*u+np.cos(a*9+ph_+.9)*1.3*u*np.sign(x0-x1);P=np.stack([X*sg,YC+np.cos(a)*r*.94,-6.5+np.sin(a)*r*1.04],-1);ao=1-.6*ss(.1,-.9,wv)[None]*(1-.4*u)-.25*(1-u)**2;sheet(K,'white',P,WHITE,ARM(s),(P-A_(0,YC,-6.5))*A_(0,1,1)+A_(np.sign(x1-x0)*sg*2.,0,0),.6,(212,209,226),True,name='tekubi',edge=True,ao=ao)
    a=np.linspace(0,2*np.pi,48,endpoint=False);ci=lambda x,r_:np.stack([np.full(48,x*sg),YC+np.cos(a)*r_*.94,-6.5+np.sin(a)*r_*1.04],1);nr_=np.stack([0*a,np.cos(a),np.sin(a)],1);himo(K,'white',ci(275,9.9),nr_,4.6,.7,(226,222,236),ARM(s),8,True,name='tekubi_obi');himo(K,'leather',ci(275,10.6),nr_,2.15,.75,(104,58,48),ARM(s),8,True,name='tekubi_kawa');tama(K,'metal',A_(275*sg,YC+6.8,-6.5+8.6),(1.9,1.7,1.7),BRASS,ARM(s),Rx(50),(7,10),3,'tekubi_kanagu')
# ---- 11. スカート(青): はぎれ + 奥の布。はしは low の画素, もようは mid の絵の画素を なぞった
HIPS=W1(hips=1);KIN=(190,164,114)
def legw(P):      # すそは 少しだけ 足に ついていく
    r=np.zeros((len(P),len(NB)));y=940-P[:,1];k=ss(420,500,y)*.22;l=ss(-40,40,P[:,0]);r[:,BI['hips']]=1-k;r[:,BI['legL']]=k*l;r[:,BI['legR']]=k*(1-l);return r
pz=lambda L,sd='f':f2(SUK,L,sd)
MU=lambda L:np.array([(360+(x-360)*.81,418+(y-606)*.745) for x,y in np.array(L,float)])      # mid の画素 → u
def uzu(x,y,r,a0,mawari,n=12,sg=1):t=np.linspace(0,1,n);a=np.radians(a0)+sg*t*mawari*2*np.pi;q=r*(1-.78*t);return np.stack([x+np.cos(a)*q,y+np.sin(a)*q],1)
def wa_(x,y,rx,ry,a0=0,a1=360,n=16):a=np.radians(np.linspace(a0,a1,n));return np.stack([x+np.cos(a)*rx,y+np.sin(a)*ry],1)
LIFT=[lambda th,py:0*th];MF=[1.45]
def moyo(S_,off=2.3,side='f',mp=MU,C=KIN,W=None,M=None,flip=0):      # S_=[(点の列, 太さ, 形)] 形: 0 両はし細い 1 つけ根太い 2 同じ太さ
    M=M or SUK
    for L,w,k in S_:
        L=mp(L) if mp else np.array(L,float);L=cr(L,26)
        if flip:L[:,0]=720-L[:,0]
        th=M.th(L[:,0],L[:,1],side);P=M.p(th,L[:,1],off+LIFT[0](th,L[:,1]));N=nz((P-np.stack([0*th,P[:,1],M.zc(L[:,1])*np.ones(26)],1))*A_(1,0,1)+A_(0,6,0));t=np.linspace(0,1,26);tp=[.15+.85*np.sin(np.pi*np.clip(t,.03,.97))**.7,np.interp(t,[0,.25,1],[.8,1,.08]),np.ones(26)][k];himo(K,'metal',P,N,w*MF[0],.22,C,W or legw,4,taper=tp,name='moyo')
def kusabi(P,L):      # (px,py の線, はじめの太さ) → 0..1 : 先の細い やわらかい影
    X=360+P[...,0];Y=940-P[...,1];o=np.zeros(X.shape)
    for S_,w in L:
        S_=cr(np.array(S_,float),30);t=np.linspace(0,1,30);D=np.sqrt((X[...,None]-S_[:,0])**2+(Y[...,None]-S_[:,1])**2);W_=w*(1-t)**.8+.05;o=np.maximum(o,ss(1.15,.55,(D/W_).min(-1)))
    return o
def panel(L0,L1,nc,name,off=1.2,c=BLUE,iro=None,hem=None,border=.30,nr=40,lift=None,wb=1.5):
    """L0,L1: 左右の はしの線(θ,py の列: 上→下)  hem(u)=すその 上げ下げ  lift(u,py)=浮き"""
    A,B=rs(L0,nr),rs(L1,nr);u=np.linspace(0,1,nc);Q=A[:,None]*(1-u[:,None])+B[:,None]*u[:,None];t=np.linspace(0,1,nr)[:,None]
    if hem is not None:Q[...,1]+=hem(u)[None]*ss(.25,1,t)
    lf=0 if lift is None else lift(u[None]*np.ones((nr,1)),Q[...,1]);P=SUK.p(Q[...,0],Q[...,1],off+lf);out=P-np.stack([0*Q[...,0],P[...,1],SUK.zc(Q[...,1])],-1);d=ss(.55,1,t)*np.ones_like(Q[...,0]);CC=np.array(col(c,1+.05*d),float)
    if iro is not None:CC=iro(P,CC)
    N=sheet(K,'body',P,CC,legw,out,1.5,BLUE2,name=name,ns=.7)
    k=lambda r,q:P[r,q]+N[r,q]*1.05;dx=np.linalg.norm(P[-1,nc//2]-P[-1,nc//2-1]);ic=max(1,int(round(4.6/dx)));dy=np.linalg.norm(P[-1,0]-P[-3,0])/2;ir=nr-1-max(1,int(round(6.2/dy)));r0=int(nr*border)
    pts=[(r,ic) for r in range(r0,ir)]+[(ir,q) for q in range(ic,nc-ic)]+[(r,nc-1-ic) for r in range(ir,r0,-1)];H=rs(np.array([k(*q) for q in pts]),190);Nq=nz(rs(np.array([N[q] for q in pts]),190));e=np.linspace(0,1,190);himo(K,'metal',H,Nq,wb,.22,KIN,legw,4,taper=np.minimum(1,np.minimum(e,1-e)*14+.15),name=name+'_kin');return P,Q,N
hm=lambda *a:(lambda u:np.interp(u,np.linspace(0,1,len(a)),a))
f_=lambda L:pz(L);b_=lambda L:pz(L,'b')
top=347
# 奥の布(暗い青): 左の 切れこみ(クリーム色が 見える所)には 作らない
g0=float(f_([(452,440)])[0][0]);g1=float(f_([(408,440)])[0][0])+2*np.pi
a=np.linspace(g0,g1,110);py=np.linspace(353,474,26);P=SUK.p(np.broadcast_to(a,(26,110)),py[:,None]*np.ones(110),-3.0);sheet(K,'body',P,(36,70,110),legw,P-A_(0,540,5),1.2,(28,52,84),name='oku_nuno')
moyo([([(296,470),(304,470.4),(313,470)],1.4,2)],-1.6,mp=None)
# 前の まん中: 左の布が 右の布の上に 重なる ひだ(mid (330,625)→(362,692))
UC=lambda py:np.interp(py,[400,432,482],[.12,.235,.465])
def lf_mae(u,py):c=UC(py);return ss(395,455,py)*(3.6*ss(c-.30,c-.02,u)*ss(c+.012,c-.004,u)+1.3*np.exp(-((u-c-.34)/.10)**2))
def iro_mae(P,C):
    X=360+P[...,0];Y=940-P[...,1];cx=np.interp(Y,[404,440,484],[326,341,360]);hi=ss(1.5,-1.5,X-cx)*ss(404,424,Y)+.5*ss(-5,5,(X-cx)-(Y-440)*.9-26)*ss(415,470,Y)*ss(60,45,X-cx);C=C*(1-hi[...,None]*.9)+A_(72,110,162)*hi[...,None]*.9
    return C
    k=kusabi(P,[([(330,390),(338,398),(348,405)],4.2),([(326,402),(335,416),(351,429)],5.0),([(388,399),(376,406),(360,415)],3.6),([(317,412),(315.5,424),(315,437)],2.8),([(384,417),(388,424),(391,431)],3.6),([(345,397),(353,400),(360,401)],2.0),([(404,428),(401,442),(394,456)],2.6)])[...,None];return C*(1-k)+A_(40,70,114)*k
P0,Q0,N0=panel(f_([(334,top),(318,400),(313,440),(311.5,484)]),f_([(388,top),(414,400),(424,442),(419,485)]),150,'mae',1.6,nr=64,iro=iro_mae,hem=lambda u:np.interp(u,[0,.15,.3,.44,.462,.478,.62,.8,1],[1,-.5,0,1.5,3,8.5,6.5,4,.5]),lift=lf_mae)
q_=np.linspace(408,489,30);ci=np.array([UC(y)+.008 for y in q_]);hi_=[]
for y,c in zip(q_,ci):j=c*149;i_=np.interp(y,Q0[:,int(j),1],np.arange(len(Q0)));hi_.append([map_coordinates(P0[...,e],[[i_],[j]],order=1)[0] for e in range(3)])
himo(K,'linem',gaussian_filter(np.array(hi_),(1.5,0),mode='nearest')+A_(0,0,2.6),(0,0,1),.55,.25,(22,40,70),legw,4,taper=np.r_[np.linspace(.1,1,8),np.ones(22)],name='hida_mae')
def lf_th(th,py):      # もようを ひだの 上に のせる
    a=np.interp(py,Q0[:,0,1],Q0[:,0,0]);b=np.interp(py,Q0[:,-1,1],Q0[:,-1,0]);u=(th-a)/(b-a);return np.where((u>0)&(u<1),lf_mae(u,py)+.5,0)
LIFT[0]=lf_th
for S_,w in [([(331,391),(338,398),(349,405)],2.5),([(325,405),(335,418),(350,429)],3.0),([(389,398),(376,406),(361,415)],2.4),([(317.6,414),(316,424),(315.4,437)],1.5),([(387,418),(389,425),(391,433)],2.2),([(344,397),(352,399.6),(359,400.6)],1.1),([(405,428),(401,442),(394,457)],1.3)]:
    Q_=cr(np.array(S_,float),24);th=SUK.th(Q_[:,0],Q_[:,1],'f');Pk=SUK.p(th,Q_[:,1],2.45+lf_th(th,Q_[:,1])-.5);himo(K,'linem',Pk,nz((Pk-np.stack([0*th,Pk[:,1],SUK.zc(Q_[:,1])],1))*A_(1,0,1)),w,.10,(40,72,116),legw,6,taper=np.interp(np.linspace(0,1,24),[0,.12,.4,1],[.35,1,.85,.03]),name='suso_kage')
moyo([([(312.6,640),(315,646),(314.4,651),(317,657)],.95,0),([(311.4,658),(315.6,662),(317.4,669),(322.5,675),(330,681.6)],2.3,1),([(311.4,668),(314.4,676),(320,682)],2.0,1),([(318,666),(322.4,669),(323.6,674),(329,678)],1.1,0),
 (wa_(327,661.5,5.4,6.4,120,395,20),1.0,0),([(332,665.4),(335.6,668.6),(335,673),(332,678)],1.1,0),(wa_(340,675.6,6.2,5.8,150,500,22),1.15,0),(uzu(340,675.8,3.4,40,1.3,14),.7,0),([(330,681.6),(336,683),(343,681.8),(349,682.6),(357,681)],1.25,0),([(346,679),(349.6,674.6),(354,675),(352.6,679.4)],1.05,0),([(338.4,650.6),(342,653),(347,653.4)],.8,0),
 ([(348.6,650),(349.6,657),(354.6,664.6),(360,670)],1.45,1),([(353,647),(355.6,655),(360,664)],1.15,0),([(357.8,643),(358.4,651),(362.4,660)],1.1,0),([(348.6,656),(353,654),(353.6,649)],.9,0),([(360,664),(357.4,672),(358,681),(363,687)],1.5,0),(wa_(363,672.5,4.4,7.4,-95,150,18),1.25,0),([(364,664),(368.4,659.6),(372,665),(374.8,659),(373,653.4)],1.25,0),([(372,665),(376.4,671),(375.6,677.6),(380,684)],1.25,0),(wa_(373.6,681.2,6.8,3.6,0,360,22),1.1,2),([(380,684),(386.4,684.4),(392,686)],1.1,0),
 (wa_(391.6,679,5.8,5.6,-20,330,22),1.1,0),(uzu(391.6,679.4,2.9,60,1.2,12),.65,0),([(396.4,674),(399.4,670.6),(401.6,674.4)],.95,0),([(397,683.6),(403,682.2),(407,679.6),(411.5,682)],1.1,0),([(404,678.6),(406.4,674.8),(409.6,676.6)],.8,0),([(411.5,682),(417,681),(422,677),(426,682)],1.1,0),([(434.4,658),(432.6,668),(427,676),(424,681.6)],2.2,1),([(434.6,666),(432,675),(427,682)],2.2,1)])
# 横(絵の左 = 本人の右)
WAV=lambda k,a,p:(lambda u,py:a*np.sin(u*k+p)*ss(420,480,py))
P,Q,N=panel(b_([(396,top),(405,411),(422,436),(453,491)]),(lambda L:np.stack([L[:,0]%(2*np.pi),L[:,1]],1))(f_([(322,top),(312,395),(305.5,430),(296,481)])),72,'migi',1.2,hem=hm(-8,-14,-9,-1,-4,-1),lift=WAV(11,1.6,.5))
LIFT[0]=lambda th,py:1.2+0*th
moyo([([(246,673.6),(254,672.4),(262,674.4),(270,674.4)],1.1,0),([(214,671.6),(221,672.6),(229,671.8),(236,674)],1.1,0),([(277,655),(272.6,660),(273.6,666),(268.5,672.6)],1.9,1),([(277,662),(273,669),(266,674)],1.5,1),(wa_(262.5,658.5,5,5.8,-165,100,18),1.05,0),([(266,671.5),(259,668),(252,671.5)],1.2,0),([(256,672),(251,666.5),(249,661.5),(252.5,664)],.95,0),([(249,672.5),(243,669),(240.5,664.6)],.9,0),(wa_(232,667,4.4,4.2,120,420,16),.95,0),([(226,671),(222.6,666),(216,665.4),(219.5,669)],.95,0)])
LIFT[0]=lambda th,py:.6+0*th
# 横(絵の右 = 本人の左)
panel(f_([(398,top),(412,395),(422,434),(456,489)]),b_([(324,top),(315,411),(298,436),(267,491)]),72,'hidari',1.2,hem=hm(0,-3,-8,-15,-10,-4),lift=WAV(10,1.6,2.2))
moyo([([(470.6,672),(473.4,679),(477,687)],1.5,1),([(475,685),(480.6,684.6),(487,681.6),(495,676.6)],1.2,1),(uzu(478.6,679,3.4,70,-1.25,16),.85,0),(uzu(486,676.4,2.8,80,-1.2,14),.75,0),([(481,684),(483,680),(482,676)],.8,0),([(489,680),(491.4,676),(490.4,672.6)],.75,0)])
LIFT[0]=lambda th,py:0*th
panel(b_([(394,top),(402,411),(416,450),(433,500)]),b_([(326,top),(318,411),(304,450),(287,500)]),72,'ushiro',2.6,hem=hm(-1,2,3,3,2,-1),lift=WAV(13,1.4,.2))
YK=lambda L:np.array(L,float)
def yoko_moyo(L,sg):      # L: 横の絵の (px,py)。z=360-px
    for P_,w,k in L:
        q=cr(YK(P_),26);z_=360-q[:,0];th=np.arctan2(1.0,(z_-SUK.zc(q[:,1]))/118.)*sg
        for _ in range(6):r_=SUK.r(th,q[:,1]);th=sg*np.arccos(np.clip((z_-SUK.zc(q[:,1]))/r_,-1,1))
        P=SUK.p(th,q[:,1],3.1);N=nz(np.stack([np.sin(th),0*th+.15,np.cos(th)],1));t=np.linspace(0,1,26);tp=[.15+.85*np.sin(np.pi*np.clip(t,.03,.97))**.7,np.interp(t,[0,.25,1],[.8,1,.08]),np.ones(26)][k];himo(K,'metal',P,N,w,.22,KIN,legw,4,taper=tp,name='moyo')
YM=[(uzu(354,457,4.2,200,1.25,18),.95,0),([(343,463),(348,459),(352,461),(360,461.5),(366,459)],1.1,0),([(343,463),(345,457),(350,453)],.9,0),([(360,453),(363,455),(365,459)],.9,0),([(372,455),(374,460),(379,461.5),(384,457)],1.1,0),([(375,453),(378,457),(383,454)],.9,0),([(334,466),(339,463),(343,465)],.9,0)]
yoko_moyo(YM,1);yoko_moyo([(np.c_[720-np.asarray(a_)[:,0]*1.0-4,np.asarray(a_)[:,1]-3],b_0,c_0) for a_,b_0,c_0 in YM],-1) if 0 else None
# 後ろ: まん中の たて模様と 左右の から草(mid の 91コマ目)
DB=lambda L:np.array([(360+(X-1392)/6.88*.90,418+(560+Y/6.88-606)*.745+2) for X,Y in L])
US=[([(1392,1010),(1345,945),(1330,880),(1352,820),(1385,775)],1.5,1),([(1392,1000),(1380,930),(1374,880),(1392,835)],1.0,0),([(1392,1012),(1350,988),(1290,984),(1240,1000)],1.5,1),([(1385,1012),(1320,1012),(1260,990),(1215,968),(1185,1000),(1130,998),(1090,965),(1050,990)],1.0,0),
 ([(1300,975),(1272,935),(1280,890),(1262,835)],1.25,0),([(1262,835),(1285,800),(1300,765),(1272,735)],1.05,0),([(1300,765),(1322,800),(1335,820)],.95,0),([(1272,735),(1268,705),(1285,675)],.6,0),([(1340,735),(1360,770),(1392,785)],1.0,0),([(1322,690),(1345,700),(1360,680)],.8,0),
 ([(1215,968),(1160,945),(1100,935),(1050,905)],.95,0),([(1160,945),(1150,905),(1168,893)],.8,0),(None,None,None)]
for fl_ in(0,1):moyo([q for q in US if q[1]],4.6,'b',DB,flip=fl_)
moyo([([(1392,785),(1410,720),(1385,670),(1330,625),(1322,580),(1345,520),(1350,455),(1328,412)],1.15,0),([(1350,455),(1362,430),(1380,408)],.8,0),([(1322,525),(1300,530),(1282,510)],.95,0),([(1362,475),(1378,500),(1365,535),(1345,548)],.6,0),([(1450,508),(1432,530),(1424,558)],1.0,0),([(1330,625),(1305,632)],.9,0),([(1400,690),(1436,690),(1448,655),(1440,600)],1.15,0),([(1370,650),(1380,600)],.7,0),([(1400,930),(1410,890),(1400,860)],1.0,0)],4.6,'b',DB)
LIFT[0]=lambda th,py:11.3*ss(2.0,3.0,np.abs((th+np.pi)%(2*np.pi)-np.pi))*ss(375,435,py)
for sg_ in(1,-1):
    k=lambda L:[(360+(x-360)*sg_,y) for x,y in L]
    moyo([(k([(384,425),(389,420),(395,417),(401,413)]),.45,0),(k(uzu(391,414.5,3.0,70,1.25,16)),.42,0),(k(uzu(398,410,2.3,70,1.25,14)),.38,0),(k([(384,424),(383,417),(385,411.5)]),.42,0),(k([(386,420),(388,412),(387,407)]),.36,0)],2.6,'b',None,M=SOTO,W=HIPS,C=(176,150,100))
LIFT[0]=lambda th,py:0*th
# 後ろの ブラウスの しわの影
for L,w in(([(326,262),(336,272),(341,288)],2.6),([(396,258),(385,270),(379,286)],3.0),([(352,240),(357,250),(356,262)],1.8),([(404,272),(397,284),(388,294)],2.4),([(318,276),(330,288),(344,296)],2.2),([(374,238),(369,249),(371,258)],1.6)):
    Q_=HADA.on(cr(np.array(L,float),16),'b',1.5);himo(K,'linem',Q_,nz((Q_-A_(0,700,0))*A_(1,0,1)),w,.08,(212,211,230),TORSO,6,taper=np.interp(np.linspace(0,1,16),[0,.3,1],[.2,1,.04]),name='senaka_kage')
# ---- 12. クリーム色の ペチコートと ひだ
n=560;a=np.linspace(0,2*np.pi,n,endpoint=False);py=np.linspace(430,484,10);P=PET.p(np.broadcast_to(a,(10,n)),py[:,None]*np.ones(n),0);surf(K,'cream',P,col(CREAM,.93*np.ones((10,n))),legw,P-A_(0,480,5),True,'pechi')
def frill(y0,y1,amp,k,flare,off,name,ph=0,c=CREAM,dip=0,sf=0.,yw=5.4,nr=24):
    """ふちの 波。 1つの波は 外の山 → うしろへ もどる(うらが見える) → 谷。 もどる所の すそは 低い"""
    u=np.linspace(0,1,nr)[:,None];q=a*k+ph+.45*np.sin(a*5+ph);M_=.72+.28*np.sin(a*3+ph*3)+.18*np.sin(a*7+1);w=(np.sin(q)+.22*np.sin(a*(k*1.62)+2*ph))*M_;sd=np.sin(a)**2
    ye=np.where(np.cos(a)>0,y1-6*sd-7*sd**3,y1+17-25*sd-17*sd**3)+dip;y0=y0-4*sd;Y=y0+(ye-y0)*u-yw*np.cos(q)[None]*M_*u**1.6;uu=ss(0,24,Y-(ye-22)[None])**.9;r=off+flare*uu*(1-.45*np.clip(np.cos(a),0,1)**2)+amp*w*uu*np.where(np.cos(a)<-.3,.55,1);P=PET.p(a[None]+sf*M_*np.sin(q)*u**1.5,np.minimum(Y,545.),r)
    kg=np.maximum(ss(.06,-.02,u-(.34+.10*np.sin(q*2+1)[None])),ss(.10,-.05,np.abs(((q-4.4+np.pi)%(2*np.pi)-np.pi)[None])-.62*(1-u/(.62+.25*np.sin(a*9)[None])).clip(0)))*(u<.95);C=np.array(c,float)*(1-kg[...,None])+np.array(c,float)*A_(.845,.78,.735)*kg[...,None]
    sheet(K,'cream',P,C,legw,P-A_(0,450,5),.9,(186,152,128),True,name=name,ao=1-.18*(1-u)**3*np.ones_like(P[...,0]))
    N=gn(P,True,P-A_(0,450,5));mi=[i for i in range(n) if w[i]<w[i-1] and w[i]<=w[(i+1)%n]]
    for i in mi:
        e=slice(4 if i%2 else 9,nr);himo(K,'linem',P[e,i]+N[e,i]*.7,N[e,i],.45,.2,(150,122,98),legw,4,taper=np.linspace(.05,1,nr-e.start),name='hida_sen')
frill(472,509,8.5,19,11,0,'frill',.4,sf=.074);frill(478,509,5,13,1,-9,'frill_oku',1.9,(190,158,134),dip=-6,yw=1)
# ---- 13. ベルト(右が高く 左へ下がる)
class Oshi:      # ベスト・すそ・スカートの いちばん外
    zc=staticmethod(ZC)
    def r(s,th,py):py=np.broadcast_to(np.asarray(py,float),np.shape(th));return np.maximum(BS.r(th,np.minimum(py,468)),SUK.r(th,py)+1.4)
    p=Maru.p;th=Maru.th;on=Maru.on
OS=Oshi()
def belty(th):      # 輪の高さ(py): 前 X-50→362, X+80→404 / 後ろ X-45→365, X+70→395
    x=np.sin(th)*BEST.r(th,np.full(np.shape(th),360.))*1.25;return np.where(np.cos(th)>0,380.5+x*.335,378.5+x*.27)
n=200;a=np.linspace(0,2*np.pi,n,endpoint=False);yb=gaussian_filter(belty(a),4,mode='wrap');wd=7.2;rows=[]
rr=np.maximum(gaussian_filter(OS.r(a,yb-5),5,mode='wrap'),gaussian_filter(OS.r(a,yb+6),5,mode='wrap')-3)+2.2
def belt_p(th,dy,off=0):t=np.mod(th,2*np.pi)/(2*np.pi)*n;r=np.interp(t,np.arange(n+1),np.r_[rr,rr[:1]])+off+.25*dy;y=np.interp(t,np.arange(n+1),np.r_[yb,yb[:1]])+dy;return np.stack([np.sin(th)*r,940-y,ZC(y)+np.cos(th)*r],-1)
P=np.stack([belt_p(a,d,o) for d,o in((-wd,-.9),(-wd+.9,.5),(-wd*.4,.8),(wd*.4,.8),(wd-.9,.5),(wd,-.9))]);surf(K,'leather',P,BROWN,W1(hips=1),(P-A_(0,560,8))*A_(1,0,1),True,'belt')
bth=lambda px,sd='f':float(OS.th([px],[float(380+(px-360)*.33)],sd)[0])
def bn(t):e=1e-3;q=belt_p(np.array([t-e,t+e]),0,0);T=nz(q[1]-q[0]);return T,nz(np.cross(T,A_(0,1,0)))*(1 if np.cross(T,A_(0,1,0))@(belt_p(np.array([t]),0)[0]-A_(0,560,8))>0 else -1)
def waku(t,w,h,off,C=BRASS,th_=.95,pin=True,W=W1(hips=1)):      # 四角い 金具
    T,N=bn(t);U=nz(np.cross(N,T));U=U if U[1]>0 else -U;c=belt_p(np.array([t]),0,off)[0];q=np.linspace(0,2*np.pi,28,endpoint=False);sg=lambda v:np.sign(v)*np.abs(v)**.38;L=c+T*(sg(np.cos(q))*w)[:,None]+U*(sg(np.sin(q))*h)[:,None];himo(K,'metal',L,N,th_,th_*.9,C,W,8,True,name='kanagu')
    if pin:T_=T if T[0]>0 else -T;himo(K,'metal',np.stack([c-T_*w*1.25,c-T_*w*.6+N*1.1,c-T_*w*.05+N*.5]),U,.95,.9,C,W,6,taper=np.array([1,1,.5]),name='kanagu_bo');himo(K,'metal',np.stack([c-T_*w+U*h*.8,c-T_*w*1.03,c-T_*w-U*h*.8])+N*.25,N,1.35,1.0,C,W,6,name='kanagu_bo2')
    return c,T,N,U
waku(bth(364),6.2,9.6,1.6);waku(bth(379.5),.9,8.6,1.7,pin=False,th_=1.0)
for px in(336,391,424):t=bth(px);T,N=bn(t);enban(K,'body',belt_p(np.array([t]),0,.85)[0],N,1.15,.25,(48,24,26),W1(hips=1),10,'ana')
# ベルトに巻いた 細い革(323 と 403)
def maki(px,w,y0,y1,sd='f'):
    t=bth(px,sd);T,N=bn(t);U=nz(np.cross(N,T));U=U if U[1]>0 else -U;c=belt_p(np.array([t]),0,0)[0];L=[c+U*(-y0)+N*.4,c+U*(wd+.6)+N*2.3,c+U*0+N*2.5,c-U*(wd+.6)+N*2.3,c-U*y1+N*1.6];himo(K,'leather',cr(L,18),N,w,.8,(128,70,60),W1(hips=1),8,name='maki');return c,T,N,U
c1,T1,N1,U1=maki(322,3.3,-9,15);c2,T2,N2,U2=maki(404,3.1,-9,17)
# 右: 輪(312,381) → ななめの革 → ポーチ
def wa(c,N,r,C=BRASS,th_=.85,W=HIPS):x=nz(np.cross(A_(0,1,0),N));y=np.cross(N,x);a=np.linspace(0,2*np.pi,22,endpoint=False);himo(K,'metal',c+x*(np.cos(a)*r)[:,None]+y*(np.sin(a)*r)[:,None],N,th_,th_,C,W,7,True,name='wa')
p0=OS.on([(313,378)],'f',5)[0];wa(p0,nz(p0*A_(1,0,1)),6.2)
pts=OS.on([(309,383),(302,393),(296,402),(288,412),(279,418)],'f',4.5);Nn=nz((pts-A_(0,540,8))*A_(1,0,1)+A_(0,12,0));himo(K,'leather',cr(pts,26),rs(Nn,26),4.3,1.1,BROWN,HIPS,8,name='naname');c=OS.on([(288,411)],'f',6)[0];enban(K,'metal',c,Nn[3],1.8,1.1,BRASS,HIPS,12,'byo')
side=lambda L,o:np.array([(-(BS.r(np.array(-np.pi/2+(z_/60.)),float(py_))*np.cos(z_/60.)*1.0+o+ (py_-366)*.30),940-py_,z_) for z_,py_ in L],float)
wr=side([(-20,368)],4);wa(wr[0],A_(-1,.1,-.2),5.6);js=side([(-22,374),(-25,384),(-26,395),(-22,405),(-14,411),(-6,412.5)],3.2);himo(K,'leather',cr(js,26),(-1,.15,-.1),4.0,1.0,BROWN,HIPS,8,name='naname2');enban(K,'metal',side([(-24,382)],4.8)[0],A_(-1,.1,-.1),2.3,1.2,(214,178,138),HIPS,12,'byo')
LIFT[0]=lambda th,py:0*th
moyo([([(369,354),(377,364),(386,375),(394,384)],.55,2),(uzu(383.5,362,3.4,60,-1.2,14),.45,0),([(381,368),(385,366),(386.5,361),(385.6,356.5)],.42,0),(uzu(390,371.5,2.9,60,-1.2,14),.42,0),([(388,377),(392.5,375.5),(395,371)],.4,0),(uzu(397,380,2.6,80,-1.2,12),.4,0),([(394,384),(400,384.6),(404,382)],.42,0)],1.3,mp=None,M=BS,W=HIPS,C=(176,150,100))
moyo([(uzu(422,392,3.2,200,1.2,14),.42,0),([(412,392),(418,396),(425,397.5),(431,395)],.45,0),([(425,397.5),(428,392.6),(426.5,388)],.38,0)],1.3,mp=None,M=BS,W=HIPS,C=(176,150,100))
# ---- 14. ポーチ  (中心, 回し, 半分の大きさ: 前後=幅 / 上下 / 外への厚み)
def pouch(c,R,w,h,d,W=HIPS,name='pouch'):
    """自分の向き: x=幅 y=上 z=外"""
    f=lambda p:np.asarray(p,float)@R.T+c;add=lambda mat,P,N,C,cl=False,nm='':K.add(mat,f(P),np.asarray(N)@R.T,C,W,grid(*np.asarray(P).shape[:2],cl),name+nm)
    # 本体: 上が丸い(前から見て)。断面(y,z)を x に のばす
    a=np.linspace(0,np.pi,14);prof=np.r_[[(-h,-d),(-h,d*.86),(-h+1.5,d)],np.stack([h-d+np.sin(a)*d*1.0,np.cos(a)*d],1),[(-h,-d)]];prof=rs(prof,64);k=8
    for u in range(1):
        xs=np.array([-w,-w+.5,-w+1.6,w-1.6,w-.5,w]);ins=np.array([1.6,.55,0,0,.55,1.6]);ce=A_(0,0);P=np.stack([[(x,p[0]-np.sign(p[0])*i*min(1,abs(p[0])/h*1.2),p[1]-np.sign(p[1])*i*min(1,abs(p[1])/d)) for p in prof] for x,i in zip(xs,ins)]);N=gn(P,out=P-A_(0,0,0));add('leather',P,N,np.array(BROWN)*.96,nm='_hon')
        for sx,row in((-1,P[0]),(1,P[-1])):q=np.r_[[row.mean(0)],row];add_=K.add('leather',f(q),np.tile(A_(sx,0,0),(len(q),1))@R.T,np.array(BROWN)*.9,W,[(0,i+1,i+2) for i in range(len(row)-1)],name+'_yoko')
    # ふた: 背中の上 → 前へ かぶさる。下のはしは 丸い
    nx=22;x=np.linspace(-1,1,nx)*(w+1.0);yb_=-h*.02-(-h*.30)*0;pr=np.r_[[(h-d-2,-d-1.1)],np.stack([h-d+np.sin(a)*(d+1.3),-np.cos(a)*(d+1.3)],1)[1:-1],[(h-d,d+1.4)]];bot=lambda q:h*.10+(h*.24)*np.clip((np.abs(q/(w+1))-.45)/.55,0,1)**2.6
    L=[rs(np.r_[pr,[(y,d+1.9) for y in np.linspace(h-d-2,bot(q),5)]],26) for q in x];P=np.stack([[(q,p[i][0],p[i][1]) for q,p in zip(x,L)] for i in range(26)]);N=gn(P,out=P);sheet(K,'leather',f(P),np.array(BROWN)*1.04,W,N@R.T,1.5,BROWN2,name=name+'_futa');e=P[-2]+A_(0,0,1.0);fu=np.array([(q,bot(q)+1.1,d+2.9) for q in x]);fu=np.r_[[(fu[0,0]+.9,h-d+1,d+2.3)],fu*A_(.955,1,1),[(fu[-1,0]-.9,h-d+1,d+2.3)]];himo(K,'leather',f(rs(fu,44)),A_(0,0,1)@R.T,.9,.75,(166,106,92),W,5,name=name+'_fuchi')
    # 留め具
    b=bot(0);GIN=(226,196,180);tama(K,'metal',f([0,b+7.5,d+4.0]),(2.7,2.7,1.6),GIN,W,R,(9,16),name=name+'_byo');himo(K,'metal',f([(-.3,b+6,d+4.4),(0,b+2.5,d+4.6),(.2,b-.5,d+4.4)]),A_(0,0,1)@R.T,1.0,.6,GIN,W,6,name=name+'_kana0')
    himo(K,'metal',f([(-8.6,b-1.2,d+4.3),(-4,b-.5,d+4.6),(4,b-.5,d+4.6),(8.6,b-1.2,d+4.3)]),A_(0,0,1)@R.T,1.15,1.0,GIN,W,7,name=name+'_kana1');kq=cr(np.array([(-7.9,b-1.4,d+4.0),(-7.8,b-7,d+3.4),(-6.4,b-12,d+2.9),(-2.5,b-13.6,d+2.8),(2.5,b-13.6,d+2.8),(6.4,b-12,d+2.9),(7.8,b-7,d+3.4),(7.9,b-1.4,d+4.0)]),34);himo(K,'metal',f(kq),A_(0,0,1)@R.T,.75,.7,GIN,W,7,name=name+'_kana')
    hb=-h*.56;bp=np.stack([np.stack([np.linspace(-w+1.2,w-1.2,14),np.full(14,y_)-1.6*np.cos(np.linspace(-1.3,1.3,14))*(y_>-h+4),np.full(14,d+.35)],1) for y_ in np.linspace(hb,-h+1.6,6)]);K.add('leather',f(bp),np.tile(A_(0,0,1)@R.T,(84,1)).reshape(6,14,3),(96,52,46),W,grid(6,14),name+'_soko_kage')
    for sx in(-1,1):
        n_=A_(sx,0,0);aa=np.linspace(.12,np.pi-.12,16);yc=h-d;K.add('leather',f(np.r_[[(sx*(w+.25),yc+1,0)],np.stack([np.full(16,sx*(w+.25)),yc+np.sin(aa)*(d-2.0),np.cos(aa)*(d-2.0)],1)]),np.tile(n_,(17,1))@R.T,(70,38,34),W,[(0,i+1,i+2) for i in range(15)],name+'_kage')
        ou=np.r_[[(sx*(w+.5),-h+2.4,d-1.6)],[(sx*(w+.5),yc,d-1.6)],np.stack([np.full(14,sx*(w+.5)),yc+np.sin(np.linspace(.1,np.pi-.1,14))*(d-1.0),np.cos(np.linspace(.1,np.pi-.1,14))*(d-1.0)],1),[(sx*(w+.5),yc,-d+1.6)],[(sx*(w+.5),-h+2.4,-d+1.6)]];himo(K,'leather',f(ou),n_@R.T,.7,.5,(160,100,84),W,5,True,name=name+'_fuchi');himo(K,'leather',f([(sx*(w+.2),h*.42,0),(sx*(w+1.5),h*.36,0),(sx*(w+1.5),-h*.02,0),(sx*(w+.3),-h*.08,0)]),n_@R.T,5.0,.9,BROWN2,W,8,name=name+'_yokohi');tama(K,'metal',f([sx*(w+2.6),h*.30,0]),(1.3,2,2),BRASS,W,R,(7,12),name=name+'_yokobyo');himo(K,'linem',f([(sx*(w+.3),-h*.34,z_) for z_ in np.linspace(-d+1.5,d-1.5,8)]),n_@R.T,.4,.25,(84,42,38),W,4,name=name+'_yokonui')
    # 下の ぬい目
    for y_ in(-h*.50,-h*.56):himo(K,'linem',f([(x_,y_-1.5*np.cos(x_/w*1.3),d+.15) for x_ in np.linspace(-w+2,w-2,14)]),A_(0,0,1)@R.T,.5,.3,(74,36,34),W,4,name=name+'_nui2')
RP=Rz(-30)@Ry(-90)          # 右(−X)の外を 向く: z→−X
pouch(A_(-98,517,14),Rx(8)@Rz(-29)@Ry(-90),24.5,37,15,name='pouchR');pouch(A_(96,518,19),Rx(8)@Rz(27)@Ry(90),24,38,15,name='pouchL')
# 左の後ろの 筒
def tsutsu(c,R,r,h):      # 上に 金の 口金(まん中に 小さな とめ具), 下の 1/4 は 暗い革, 底は 丸い
    f=lambda p:np.asarray(p,float)@R.T+c;a=np.linspace(0,2*np.pi,36,endpoint=False);ci=lambda q,y,n=36:np.stack([np.cos(a)*q,0*a+y,np.sin(a)*q],1);Na=np.stack([np.cos(a),0*a,np.sin(a)],1)@R.T
    def men(pr,C,nm,mat='leather'):P=np.stack([ci(q,y) for q,y in pr]);K.add(mat,f(P),gn(P,True,P-A_(0,0,0))@R.T,C,HIPS,grid(len(pr),36,True),nm)
    men([(r*.62,h+1.5),(r*.86,h-.5),(r*.985,h-4),(r,h-8),(r,0),(r,-h*.45)],BROWN,'tsutsu');men([(r+.35,-h*.45),(r+.35,-h*.62),(r*.99,-h*.78),(r*.86,-h*.93),(r*.55,-h*1.02),(0,-h*1.05)],(98,54,46),'tsutsu_soko');himo(K,'linem',f(ci(r+.5,-h*.45)),Na,.5,.3,(74,36,34),HIPS,4,True,name='tsutsu_nui')
    men([(0,h+4.4),(r*.45,h+4.1),(r*.74,h+2.8),(r*.93,h+.2),(r*1.045,h-3.2),(r*1.05,h-5.4),(r*.99,h-5.6)],(176,138,88),'tsutsu_kuchi','metal')
    for t in(-.9,1.5):d_=A_(np.cos(t),0,np.sin(t));himo(K,'metal',f([d_*(r*1.0)+A_(0,h-2,0),d_*(r*1.075)+A_(0,h-5,0),d_*(r*1.05)+A_(0,h-9,0)]),d_@R.T,1.7,.9,(226,196,170),HIPS,7,taper=np.array([1,1,.7]),name='tsutsu_tome')
tsutsu(A_(79,538,-31),Rx(9)@Rz(24),15.5,22)
# ---- 15. 金のお守りと 青いふさ
c=OS.on([(404,418)],'f',7)[0];c[2]=max(c[2],SUK.on([(404,425)],'f',6)[0][2]);No=A_(.18,0,1);enban(K,'metal',c,No,(10.6,10.0),1.6,(196,164,104),HIPS,28,'omamori');enban(K,'metal',c+nz(No)*1.3,No,(6.9,6.6),1.3,(226,218,196),HIPS,26,'omamori_naka');a=np.linspace(0,2*np.pi,30,endpoint=False);xo=nz(np.cross(A_(0,1,0),nz(No)));himo(K,'metal',c+nz(No)*1.2+xo*(np.cos(a)*9.8)[:,None]+A_(0,1,0)*(np.sin(a)*9.3)[:,None],No,1.1,1.0,(188,152,92),HIPS,7,True,name='omamori_waku')
pt=lambda L:[c+nz(No)*2.5+xo*x+A_(0,1,0)*y for x,y in L]
for L in([(-3.9,-3.0),(0,4.2),(3.9,-3.0),(-3.9,-3.0)],[(-3,-5),(0,-1.2),(3,-5)],[(0,5),(0,-1.2)]):himo(K,'metal',pl(pt(L),24),No,.55,.45,(160,136,100),HIPS,5,name='omamori_moyo')
kf=Wrow([(0,{'hips':1}),(900,{'hips':1})]);z=c[2];himo(K,'metal',[c+A_(.3,-10,0),c+A_(.8,-15,1),c+A_(1.2,-21,1.5)],(0,0,1),1.5,1.5,(140,92,62),HIPS,8,name='fusa_himo');tama(K,'gem',c+A_(1.4,-25,1.8),(2.7,2.7,2.7),(226,232,250),HIPS,name='fusa_tama',n=(9,14))
ZF=SUK.on([(405,480)],'f',9)[0][2]-c[2]-1.8
fu=tab([(0,1.6),(.05,2.3),(.2,3.3),(.4,4.6),(.62,5.7),(.8,6.0),(.95,5.9),(1,5.5)]);a=np.linspace(0,2*np.pi,66,endpoint=False);u=np.linspace(0,1,20);rr_=lambda q:fu(q)*(1+.045*np.sin(a*13)*ss(.1,.4,q));P=np.stack([np.stack([c[0]+1.4+np.cos(a)*rr_(q),c[1]-27-35*q-.8*np.sin(a*17)*ss(.94,1,q),c[2]+1.8+max(ZF,0)*q+np.sin(a)*rr_(q)*.8],1) for q in u]);ao=1-.25*ss(0,-1,np.sin(a*13))[None]*ss(.1,.4,u)[:,None];kc=np.exp(-((np.cos(a)+.1)/.45)**2)[None]*np.exp(-((u-.45)/.3)**2)[:,None];C=np.array((64,96,170.))*(1-ss(.72,.9,u)*.30)[:,None,None]+A_(56,58,44)*kc[...,None];surf(K,'body',P,C,HIPS,P-P.mean(1,keepdims=True),True,'fusa',ao)
K.add('body',np.r_[[P[-1].mean(0)+A_(0,1,0)],P[-1]],np.tile(A_(0,-1,0),(67,1)),(44,64,126),HIPS,[(0,1+i,1+(i+1)%66) for i in range(66)],'fusa_soko')
exec(open('/home/claude/mirei/karada3.py').read())
