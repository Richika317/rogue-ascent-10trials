# 帽子: 手本の4方向の絵から読んだ点で 一から作る。つば(片がわが上がり 前後が下がる) + うら地(うすい紫のひだ) + 山(うしろ左へ曲がって たれる先) + 緑の帯とリボン + 花 + 金のかざり
for t in n.T:
    if t['mn']=='Hair_Back' and t['mat'] in('body','metal'):t['keep'][:]=0
    if t['mn']=='Hair_Back' and t['mat']=='line':
        for c in np.unique(t['L']):
            q=t['L']==c
            if np.median(t['a']['COLOR_0'][q][:,2])<110 or t['a']['POSITION'][q][:,2].min()<-.08:t['keep'][q]=0
HB=n.prim('Hair_Back','body');HM=n.prim('Hair_Back','metal');HE=n.W({'head':1},1)
CHA=np.array((39,13.4,14.));CHA2=np.array((30,8,10.));KON=np.array((10.,11,24));URA=np.array((158,160,190.));KING=np.array((150,90,42.));MID=np.array((36,66,34.));MID2=np.array((12,30,15.))
def ha(P,N,C,F,t=HB):P=np.asarray(P,float).reshape(-1,3);C=np.asarray(C,float);C=C.reshape(-1,3) if C.ndim>1 else C;addw(t,P,N,np.broadcast_to(C,P.shape),np.repeat(HE,len(P),0),F)
def men(P,out,col,back=None,th=.003,sh=None,t=None,cl=False):      # 1枚の布(表と裏)
    P=np.asarray(P,float);N=n.gn(P,cl);o=np.broadcast_to(np.asarray(out,float),P.shape);N=np.where((N*o).sum(-1).mean()<0,-N,N);R,K=P.shape[:2];F=n.grid(R,K,cl);sh=np.ones((R,K)) if sh is None else np.broadcast_to(sh,(R,K));ha(P+N*th/2,N,np.asarray(col)*sh[...,None],F,t or HB)
    if back is not None:ha(P-N*th/2,-N,np.asarray(back)*(sh[...,None]*.4+.6),F,t or HB)
    return N
def himo(Q,N,w,h,col,t=None,sides=8,cl=False,taper=None):      # 平たいひも
    k=len(n.new.get('_',[]));n.rt(Q,N,w,h,col,np.repeat(HE,len(Q),0),mat='_',sides=sides,cl=cl,taper=taper)
    for P,N_,C,W,F in n.new['_'][k:]:addw(t or HM,P,N_,C,W,F)
    del n.new['_']
# 形は 手本の24方向の影絵に 計算で合わせた表(awase_bousi.py → bousi_hyo.npy)
import awase_bousi as AB
_d=AB.hodoku(np.load('bousi_hyo.npy'));BC=_d['BC']/1000-OF;RBx,RBz=_d['rb']/1000;KTx,KTz=_d['kt'];_pr=lambda v:CubicSpline(np.r_[AB.az,360],np.r_[v,v[:1]]/1000,bc_type='periodic');_er,_ey=_pr(_d['er']),_pr(_d['ey']);_sg=_d['sg']/1000
def bz(a):r=np.radians(a);x=np.sin(r)*RBx;z=np.cos(r)*RBz;return np.stack([BC[0]+x,BC[1]+KTx*x+KTz*z,BC[2]+z],-1)
def fu(a):a=np.asarray(a,float)%360;r=np.radians(a);e=_er(a);return np.stack([BC[0]+np.sin(r)*e,_ey(a)-OF[1],BC[2]+np.cos(r)*e],-1)
def tuba(a,u):
    a=np.asarray(a,float);r=np.radians(a);A,B_=bz(a),fu(a);u=np.asarray(u,float);sg=_sg[0]+_sg[1]*np.sin(r)+_sg[2]*np.cos(r)+_sg[3]*np.cos(2*r);w=.0035*np.sin(r*5+.7)*np.clip(u,0,1)**1.5*(1-ss(.93,1,u));P=A+(B_-A)*u[...,None];P[...,1]+=-sg*np.sin(np.pi*np.clip(u,0,1))+w+.006*np.exp(-(u/.10)**2);return P
NA,NU=288,26;aa=np.arange(NA)*360/NA;uu=np.r_[np.linspace(0,.72,13),.755,.78,.795,.81,.825,.84,.87,.90,.93,.955,.975,.99,1.];A_g,U_g=np.meshgrid(aa,uu);P=tuba(A_g,U_g)
sh=1.0-.30*np.exp(-(U_g/.10)**2)-.10*np.cos(np.radians(A_g)*3+1)*U_g*.6+.05*np.sin(np.radians(A_g)*5+2.2)*U_g;Nt=men(P,(0,1,0),CHA,None,0,sh,cl=True)
Pu=P-Nt*.0045;kon=ss(.80,.83,U_g+.022*np.abs(np.sin(np.radians(A_g)*9)));pl=np.sin(np.radians(A_g)*18)      # うら: ふちは紺, 内がわは うすい紫の ひだ(ふちは 波の形)
cu=URA*(1-.10*(pl>.62)[...,None]-.20*np.exp(-((pl-.62)/.10)**2)[...,None])*(1-.22*np.exp(-(U_g/.10)**2))[...,None];cu=cu*(1-kon[...,None])+KON*kon[...,None];ha(Pu-Nt*(.0025*pl*(1-kon)*ss(.05,.3,U_g))[...,None],-Nt,cu,n.grid(NU,NA,True))
Q=tuba(aa,np.ones(NA))-Nt[-1]*.0022;T=nz(np.roll(Q,-1,0)-np.roll(Q,1,0));himo(Q,Nt[-1],.0046,.0040,KING,cl=True,sides=8)
for k in range(46):      # ぬい目
    a=np.linspace(k*360/46,k*360/46+4.6,4);himo(tuba(a,np.full(4,.905))+np.array((0,.0022,0)),(0,1,0),.0010,.0008,np.array((150,96,70.)),t=HB,sides=5)
# 山: まん中の線に そって 輪を重ねる。先は 体の左うしろへ 曲がって たれる
CL=np.r_[[BC],_d['C']/1000-OF];RD=np.r_[1.,min(.97,_d['R'][0]/100),_d['R'][1:]/100]*RBx
s_=np.linspace(0,1,len(CL));tt=np.linspace(0,1,72);C0=CubicSpline(s_,CL)(tt);R0=PchipInterpolator(s_,RD)(tt);T=nz(np.gradient(C0,axis=0));up0=nz(np.array((-KTx,1.,-KTz)));w0=(1-ss(.02,.22,tt))[:,None];n0=nz(np.array((-KTx,1.,-KTz)));T=nz(T*(1-w0)+n0*w0);X=nz(np.cross(T,np.array((-.45,0,.45))[None]*0+np.array((0,0,1.))));e1=[];x=nz(np.cross((0,0,1.),T[0]))
for i in range(72):x=nz(x-T[i]*np.dot(x,T[i]));e1.append(x)
e1=np.array(e1);e2=np.cross(e1,T);KA=48;a=np.arange(KA)/KA*2*np.pi;tg=tt[:,None]
siwa=lambda a,t:.075*np.sin(a*3+t*9)*ss(.04,.25,t)-.13*np.exp(-((np.sin((a-1.1-t*2.2)/2))/.10)**2)*ss(.06,.2,t)*(1-ss(.45,.6,t))-.11*np.exp(-((np.sin((a-3.3+t*2.6)/2))/.09)**2)*ss(.10,.24,t)*(1-ss(.40,.55,t))-.10*np.exp(-((np.sin((a-5.0-t*1.5)/2))/.11)**2)*ss(.02,.12,t)*(1-ss(.30,.5,t))+.040*np.sin(t*30+1.6*np.sin(a*2+.5))*ss(.30,.45,t)*(1-ss(.75,.92,t))+.05*np.cos(a*2+t*14)*ss(.1,.4,t)+.03*np.sin(a*5-t*20)*ss(.02,.2,t)
sw=siwa(a[None],tg);rz_=(RBz/RBx*(1-np.minimum(1,tg*3))+np.minimum(1,tg*3));rr=R0[:,None]*(1+sw);P=C0[:,None]+e1[:,None]*(np.cos(a)*rr)[...,None]+e2[:,None]*(np.sin(a)*rr*rz_)[...,None]
sh=(1.02+5.0*np.minimum(sw,0)+1.2*np.maximum(sw,0))*(1-.30*np.exp(-(tg/.045)**2));N=n.gn(P,True);o=P-C0[:,None];N=np.where((N*o).sum(-1).mean()<0,-N,N);ha(P,N,CHA*np.clip(sh,.55,1.25)[...,None],n.grid(72,KA,True));ha(P-N*.004,-N,CHA*.35,n.grid(72,KA,True))
# 緑の帯
b0=bz(aa);tn=nz(np.array((-KTx,1.,-KTz)));h=np.linspace(-.004,.044,6)[:,None,None];ot=nz(b0-BC);wv=.0022*np.sin(np.radians(aa)*4)[None,:,None]*h/.04;P=b0[None]+tn*h+ot[None]*(.0085-.040*np.clip(h,0,1)+.0035*np.sin(np.pi*(h+.004)/.048))+tn*wv;men(P,ot[None]*np.ones((6,1,1)),MID,None,0,1.05-.30*np.abs(np.linspace(-1,1,6))[:,None]**3-.12*np.sin(np.radians(aa)*7)[None]*.6,cl=True)
# リボン(花の うしろ, 左前)
def ribon(c,rg,up,nr,wd,ht,tail,col=MID):
    c=np.array(c,float);rg,up,nr=nz(rg),nz(up),nz(nr)
    for sg in(-1,1):
        U=np.linspace(0,1,15)[None,:];V=np.linspace(-1,1,11)[:,None];h=ht*(.16+.84*ss(0,.85,U))*(1-.30*ss(.70,1,U)**2);X=wd*U*(1-.10*V**4);Y=h*V*.5+.10*ht*np.sin(U*np.pi);Z=.30*ht*np.sqrt(np.clip(1-V**2,0,1))*np.sin(np.pi*np.clip(U,0,1)**.8)**.8;pin=np.exp(-((V-.25-.35*U)/.16)**2)+.8*np.exp(-((V+.45-.1*U)/.14)**2)
        for bk in(1,-.35):men(c+sg*X[...,None]*rg+Y[...,None]*up+(Z*bk)[...,None]*nr,nr*np.sign(bk),col,None,0,np.clip(1.08-.42*pin*(1-U)**.5,.4,1.15)*(1 if bk>0 else .55))
        for L,w,sp in tail[0 if sg<0 else 1]:
            v=np.linspace(0,1,14)[:,None];u=np.linspace(-1,1,7)[None,:];y=-(L+L*.16*u*sg)*v;x=sg*sp*L*v**1.05+u*w*(.45+.75*v**.8);z=-.012*np.sin(np.pi*v)+.005*np.cos(u*2+v*4);men(c+x[...,None]*rg+y[...,None]*up+(z*np.ones_like(x))[...,None]*nr,nr,col,col*.5,.0022,np.clip(1-.25*np.exp(-((u*sg-.1)/.25)**2)+.05*np.sin(v*9),.5,1.1))
def tk(a,h,o):     # 帯の上の点
    b=bz(np.array(a,float));return b+tn*h+nz(b-BC)*o
a0=31.;c=tk(a0,.018,.030);nr=nz(tk(a0,.016,.05)-tk(a0,.016,0.)+np.array((0,.012,0)));up=nz(tn-nr*np.dot(tn,nr));rg=nz(np.cross(up,nr));MD2=np.array((40,68,34.))
nf=nz(np.array((.40,.20,.90)));uf=nz(np.array((0,1.,0))-nf*nf[1]);rf=nz(np.cross(uf,nf));KN=c+nr*.012-up*.010+rg*.020      # 花の うしろの 結び目
def waloop(K,dr,hh,L,wd,wdir):       # リボンの輪: 帯が 結び目から出て 丸く もどる
    th=np.linspace(0,2*np.pi,41);s_=(1-np.cos(th))/2;ofs=np.sin(th)*hh*(.35+.65*np.sin(th/2)**1.2);P0=K+dr*(L*s_)[:,None]+uo*ofs[:,None];g=np.linspace(-1,1,7);wk=wd*(.30+.70*np.sin(th/2)**.8);P=P0[:,None]+wdir*(g*wk[:,None]/2)[...,None];N=n.gn(P);cen=K+dr*L*.52;o=P-cen;N=np.where((N*o).sum(-1,keepdims=True)<0,-N,N);sh=np.clip(1.10-.35*np.exp(-(s_/.16)**2)[:,None]-.10*np.abs(g)**4+.08*np.sin(th)[:,None],.5,1.2);F=n.grid(41,7);ha(P,N,MD2*sh[...,None],F);ha(P-N*.0016,-N,MD2*.42*np.ones(P.shape),F)
uo=nz(uf*.92+nf*.10);waloop(KN,nz(rf*.93+uf*.22+nf*.10),.026,.078,.036,nz(nf*.80-uf*.42-rf*.18));waloop(KN,nz(-rf*.90+uf*.10),.022,.060,.032,nz(nf*.80-uf*.40+rf*.18))
for dx_,L,w0_,ang in((-.42,.060,.026,.35),(.52,.088,.028,-.35)):      # たれ
    dv=nz(-uf+rf*dx_);sv=nz(np.cross(nr,dv));v=np.linspace(0,1,12)[:,None];g=np.linspace(-1,1,7)[None,:];P=KN+dv*(v*L*(1+ang*g*v*.55))[...,None]+sv*(g*w0_*(.35+.65*v**.7)*.62)[...,None]+nr*(.006-.010*v+.006*np.sin(np.pi*v)+.003*np.cos(g*2.)*v)[...,None];men(P,nr,MD2,MD2*.45,.0018,np.clip(1.02-.30*np.exp(-(v/.18)**2)-.16*np.exp(-((g-.15)/.22)**2)*(1-v*.4),.5,1.1))
MID_=MID
# 花(白いゆり): 花びら6まい + 黄色いしべ + 葉
fc=c+nr*.026+up*.008-rg*.008;rg0,up0,nr0=rg,up,nr;rg,up,nr=rf,uf,nf
for i in range(6):
    th=np.radians(i*60+12);L=.066 if i%2 else .072;v=np.linspace(0,1,14)[:,None];u=np.linspace(-1,1,9)[None,:];w=L*.30*np.sin(np.pi*np.clip(v,0,1)**.72)**.85*(1-.12*v);d=rg*np.cos(th)+up*np.sin(th);s=-rg*np.sin(th)+up*np.cos(th);hgt=.010*np.sin(np.pi*v*.9)-.016*v**2.4+(.004 if i%2 else 0)-.0035*(1-u*u)*np.sin(np.pi*v);P=fc+(d*(v*L)[...,None])+s*(u*w)[...,None]+nr*(hgt*np.ones_like(u))[...,None];men(P,nr,np.array((226,220,206.)),np.array((190,186,176.)),.0012,np.clip(1.0-.22*np.exp(-(u/.10)**2)*(1-v*.6)-.30*np.exp(-(v/.16)**2),.5,1.05))
for i in range(6):
    th=np.radians(i*60+40);d=rg*np.cos(th)+up*np.sin(th);t=np.linspace(0,1,6)[:,None];Q=fc+d*(.018*t)+nr*(.004+.020*t-.004*t*t);himo(Q,d,.0008,.0008,np.array((200,170,90.)),t=HB,sides=5);himo(np.array([Q[-1]-d*.002,Q[-1]+d*.002]),nr,.0018,.0016,np.array((190,110,20.)),t=HB,sides=5)
for th,L in((188,.066),(160,.056),(214,.054)):
    r=np.radians(th);d=rg*np.cos(r)+up*np.sin(r);s=np.cross(nr,d);v=np.linspace(0,1,10)[:,None];u=np.linspace(-1,1,5)[None,:];P=fc-nr*.008+d*(v*L)[...,None]+s*(u*L*.24*np.sin(np.pi*v**.8))[...,None]+nr*(.010*np.sin(np.pi*v)-.004*np.abs(u))[...,None];men(P,nr,np.array((66,100,36.)),np.array((34,58,22.)),.0012,1.05-.25*np.exp(-(u/.15)**2)*np.ones_like(v))
# 先の かざり: 輪と ひし形
tip=C0[-1];a=np.arange(16)/16*2*np.pi;rc=tip+np.array((0,-.010,0));hd=nz(np.array((.7,0,.7)));himo(rc+np.outer(np.cos(a),(0,.0125,0))+np.outer(np.sin(a),hd*.0105),nz(np.cross(hd,(0,1.,0))),.0022,.0022,KING*.95,cl=True,sides=7)
kc=rc+np.array((0,-.036,0))
for i in range(4):
    p0,p1=[kc+np.array((np.cos(b_)*.0125,.006,np.sin(b_)*.0125)) for b_ in(i*np.pi/2,(i+1)*np.pi/2)]
    for tipy,kk in((.022,1.15),(-.030,.78)):f=np.array([kc+np.array((0,tipy,0)),p0,p1]);m=nz(np.cross(f[1]-f[0],f[2]-f[0]));m=m if np.dot(m,f.mean(0)-kc)>0 else -m;ha(f,np.tile(m,(3,1)),KING*kk*(1.15 if i%2 else .85),[(0,1,2)],HM)

# 帽子の 中(暗い): 下から のぞいても 山の内がわを 見せない
r_=np.linspace(0,1.0,6)[:,None,None];ha(BC+(b0[None]-BC)*r_*1.04-tn*.006,np.tile((0,-1.,0),(6*NA,1)),URA*.74,n.grid(6,NA,True))
# 髪が つばを つきぬけないように: つばの面の高さの地図を作り, それより上に出た髪の点を すぐ下へ
from scipy.interpolate import LinearNDInterpolator as LN_,NearestNDInterpolator as NN_
A2,U2=np.meshgrid(np.arange(0,360,2.),np.linspace(0,1.,24));G_=tuba(A2,U2).reshape(-1,3);lo=LN_(G_[:,[0,2]],G_[:,1]);ne_=NN_(G_[:,[0,2]],G_[:,1])
P=T_['a']['POSITION'];xz=P[:,[0,2]].astype(float);sd=NN_(G_[:,[0,2]],np.arange(len(G_)));dd=np.linalg.norm(G_[sd(xz).astype(int)][:,[0,2]]-xz,axis=1);yb=lo(xz);nr_=np.isnan(yb);yb=np.where(nr_,ne_(xz),yb)-.012;q=(P[:,1]>yb)&((~nr_)|(dd<.016));d=P-BC;ins=np.hypot(d[:,0],d[:,2])<.125;q&=~ins;P[q,1]=yb[q];print('つばの下へ下げた髪の点',int(q.sum()))
# 山の中の髪は 帯の高さより 上へ出さない(山のしわの すき間から見えるため)
P=T_['a']['POSITION'];d=P-BC;h=d@tn;q=(h>.004)&(np.linalg.norm(d,axis=1)<.21);P[q]-=(np.outer(h-.004,tn)[q]).astype('f4');print('山の中へ入れた髪の点',int(q.sum()))
