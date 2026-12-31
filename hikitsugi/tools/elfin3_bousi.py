# 帽子: 手本の4方向の絵から読んだ点で 一から作る。つば(片がわが上がり 前後が下がる) + うら地(うすい紫のひだ) + 山(うしろ左へ曲がって たれる先) + 緑の帯とリボン + 花 + 金のかざり
for t in n.T:
    if t['mn']=='Hair_Back' and t['mat'] in('body','metal'):t['keep'][:]=0
    if t['mn']=='Hair_Back' and t['mat']=='line':
        for c in np.unique(t['L']):
            q=t['L']==c
            if np.median(t['a']['COLOR_0'][q][:,2])<110 or t['a']['POSITION'][q][:,2].min()<-.08:t['keep'][q]=0
HB=n.prim('Hair_Back','body');HM=n.prim('Hair_Back','metal');HE=n.W({'head':1},1)
CHA=np.array((42,15.2,16.4));CHA2=np.array((30,8,10.));KON=np.array((10.,11,24));URA=np.array((146,152,186.));KING=np.array((150,90,42.));MID=np.array((25,43,24.));MID2=np.array((12,30,15.))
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
NA,NU=432,51;aa=np.arange(NA)*360/NA;uu=np.r_[np.linspace(0,.72,24),np.linspace(.745,.835,19),.86,.88,.90,.93,.955,.975,.99,1.];A_g,U_g=np.meshgrid(aa,uu);P=tuba(A_g,U_g)
from elfin3_kage import *
Nt=n.gn(P,True);Nt=Nt*np.sign(Nt[...,1].mean());kg=kage_nuri(Me,P,Nt,TUBA,siki=.02);sh=1.04*(1-.50*ss(.10,.20,kg)*np.clip(kg*1.05,.45,1))-.16*np.exp(-(U_g/.05)**2);Nt=men(P,(0,1,0),CHA,None,0,sh,cl=True)
Pu=P-Nt*.0045;kon=ss(.806,.815,U_g+.050*(1-np.abs(np.sin(np.radians(A_g)*8+.35*np.sin(np.radians(A_g)*3))))**1.3+.012*np.sin(np.radians(A_g)*5));pl=np.sin(np.radians(A_g)*16+.35*np.sin(np.radians(A_g)*3)*2+np.pi/2)      # うら: ふちは紺, 内がわは うすい紫の ひだ(ふちは 波の形)
cu=URA*(1-.10*ss(.30,.36,pl)[...,None]-.13*np.exp(-((pl-.33)/.07)**2)[...,None])*(1-.22*np.exp(-(U_g/.10)**2))[...,None];cu=cu*(1-kon[...,None])+KON*kon[...,None];ha(Pu-Nt*(.0025*pl*(1-kon)*ss(.05,.3,U_g))[...,None],-Nt,cu,n.grid(NU,NA,True))
Q=tuba(aa,np.ones(NA))-Nt[-1]*.0022;T=nz(np.roll(Q,-1,0)-np.roll(Q,1,0));himo(Q,Nt[-1],.0046,.0040,KING,cl=True,sides=8)
for k in range(46):      # ぬい目
    a=np.linspace(k*360/46,k*360/46+4.6,4);himo(tuba(a,np.full(4,.905))+np.array((0,.0022,0)),(0,1,0),.0010,.0008,np.array((150,96,70.)),t=HB,sides=5)
# 山: まん中の線に そって 輪を重ねる。先は 体の左うしろへ 曲がって たれる
CL=np.r_[[BC],_d['C']/1000-OF];RD=np.r_[1.,min(.97,_d['R'][0]/100),_d['R'][1:]/100]*RBx
from sankaku import san      # 後ろ(180°)と 横(90°)の絵で読んだ 中心と 太さ(画素) → 立体
_yama=[((342,104),(396,96),73,66),((333,78),(406,78),62,56),((307,62),(438,64),40,43),((262,68),(471,71),27,27),((233,62),(492,61),22.5,21),((213,77),(515,78),11.5,11),((197,107),(534,107),3.0,3.0)]      # (後ろの絵, 横の絵, 上下の太さ, 横はば=135°の絵)
CL=np.r_[[BC],[san({180:b_,90:c_})[0] for b_,c_,_,_ in _yama]];RD=np.r_[RBx*1.0,[r_*MM for _,_,r_,_ in _yama]];s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(CL,axis=0),axis=1))];s_/=s_[-1]
KT=150;KA=150;tt=np.linspace(0,1,KT);C0=CubicSpline(s_,CL)(tt);R0=PchipInterpolator(s_,RD)(tt);RL=PchipInterpolator(s_,np.r_[RBx*.88,[r_*MM for *_,r_ in _yama]])(tt)
T=nz(np.gradient(C0,axis=0));n0=nz(np.array((-KTx,1.,-KTz)));w0=(1-ss(.02,.26,tt))[:,None];T=nz(T*(1-w0)+n0*w0);L_=np.array((-.7071,0,-.7071));e1=nz(L_-T*(T@L_)[:,None]);e2=np.cross(e1,T);e2=e2*np.where((e2@np.array((.7071,0,-.7071)))[:1].sum()<0,-1,1);a=np.arange(KA)/KA*2*np.pi;tg=tt[:,None]
siwa=lambda a,t:.075*np.sin(a*3+t*9)*ss(.04,.25,t)+.040*np.sin(t*30+1.6*np.sin(a*2+.5))*ss(.45,.60,t)*(1-ss(.80,.92,t))+.05*np.cos(a*2+t*14)*ss(.1,.4,t)+.03*np.sin(a*5-t*20)*ss(.02,.2,t)
sw=siwa(a[None],tg)*.35;O_=e1[:,None]*(np.cos(a)*RL[:,None]*(1+sw))[...,None]+e2[:,None]*(np.sin(a)*R0[:,None]*(1+sw))[...,None];_h=O_[0];_az=np.degrees(np.arctan2(_h[:,0],_h[:,2]));O0=bz(_az)-BC;wb=ss(0,.20,tt)[:,None,None];P=C0[:,None]+O0[None]*(1-wb)+O_*wb
N=n.gn(P,True);o=P-C0[:,None];N=np.where((N*o).sum(-1).mean()<0,-N,N);kg=kage_nuri(Me,P,N,YAMA);P=P-N*(gf2(kg,(2.2,2.2),mode='nearest')*.0055)[...,None];N=n.gn(P,True);N=np.where((N*o).sum(-1).mean()<0,-N,N);_YP=P.reshape(-1,3).copy();_YN=N.reshape(-1,3).copy();sh=1.06*(1-.56*ss(.12,.20,kg)*np.clip(kg*1.05,.45,1));sh=sh*(1-.18*np.exp(-(tg/.03)**2));ha(P,N,CHA*sh[...,None],n.grid(KT,KA,True));ha((P-N*.004)[::5,::5],-N[::5,::5],CHA*.35,n.grid(KT//5,KA//5,True))
# 緑の帯
b0=bz(aa);tn=nz(np.array((-KTx,1.,-KTz)));h=np.linspace(-.004,.044,6)[:,None,None];ot=nz(b0-BC);wv=.0022*np.sin(np.radians(aa)*4)[None,:,None]*h/.04;P=b0[None]+tn*h+ot[None]*(.0085-.040*np.clip(h,0,1)+.0035*np.sin(np.pi*(h+.004)/.048))+tn*wv;from scipy.spatial import cKDTree
_t=cKDTree(_YP);dq=ss(.0,.022,h)       # 帯を 山の布に ぴったり そわせる
for _ in range(6):
    _d,_i=_t.query(P);g_=((P-_YP[_i])*_YN[_i]).sum(-1);P=P-ot[None]*(np.clip(g_-.0045,-.004,.02)*.8*dq[...,0])[...,None]
P=np.stack([gf1(P[i],4,axis=0,mode='wrap') for i in range(6)])
men(P,ot[None]*np.ones((6,1,1)),MID,None,0,1.05-.30*np.abs(np.linspace(-1,1,6))[:,None]**3-.12*np.sin(np.radians(aa)*7)[None]*.6,cl=True)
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
a0=31.;c=tk(a0,.018,.030);nr=nz(tk(a0,.016,.05)-tk(a0,.016,0.)+np.array((0,.012,0)));up=nz(tn-nr*np.dot(tn,nr));rg=nz(np.cross(up,nr));MD2=np.array((29,50,28.))
nf=nz(np.array((.72,.28,.64)));uf=nz(np.array((0,1.,0))-nf*nf[1]);rf=nz(np.cross(uf,nf));KN=np.array((.1452,1.4579,.0204))+nf*.004      # 花の うしろの 結び目(sankaku.py: 手本の3〜5コマから 計算した場所)
from scipy.interpolate import LinearNDInterpolator as LN0_
_G=np.meshgrid(np.arange(0,360,3.),np.linspace(0,1.,24));_Q=tuba(*_G).reshape(-1,3);_LN=LN0_(_Q[:,[0,2]],_Q[:,1])
def waloop(K,dr,hh,L,wd,wdir):       # リボンの輪: 帯が 結び目から出て 丸く もどる
    th=np.linspace(0,2*np.pi,41);s_=(1-np.cos(th))/2;ofs=np.sin(th)*hh*(.35+.65*np.sin(th/2)**1.2);P0=K+dr*(L*s_)[:,None]+uo*ofs[:,None];g=np.linspace(-1,1,7);wk=wd*(.24+.76*np.sin(th/2)**1.1);P=P0[:,None]+wdir*(g*wk[:,None]/2)[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.0045),P[...,1]);N=n.gn(P);cen=K+dr*L*.52;o=P-cen;N=np.where((N*o).sum(-1,keepdims=True)<0,-N,N);sh=np.clip(1.10-.35*np.exp(-(s_/.16)**2)[:,None]-.10*np.abs(g)**4+.08*np.sin(th)[:,None],.5,1.2);F=n.grid(41,7);ha(P,N,MD2*sh[...,None],F);ha(P-N*.0016,-N,MD2*.42*np.ones(P.shape),F)
uo=nz(nf*.95+uf*.15);WS=np.array((.2244,1.4485,-.0579))-KN;waloop(KN+uf*.004,nz(WS),.020,np.linalg.norm(WS),.056,nz(uf*.97-nf*.25))
for tip_,w0_,ang,fk in(((.1025,1.4178,.1072),.036,-.30,.0),((.2024,1.3754,.0345),.040,.45,.0)):      # たれ(先の場所も 計算した点)
    dv=np.array(tip_)-KN;L=np.linalg.norm(dv);dv=dv/L;ot_=nz(np.array((dv[0]*.2+.6,.45,dv[2]*.2+.6)));sv=nz(np.cross(ot_,dv));no=nz(np.cross(dv,sv));no=no if np.dot(no,ot_)>0 else -no;v=np.linspace(0,1,14)[:,None];g=np.linspace(-1,1,9)[None,:];P=KN+dv*(v*L*(1+ang*g*v*.35-.10*v))[...,None]+sv*(g*w0_*(.30+.70*v**.75)*.55)[...,None]+no*(.008*np.sin(np.pi*v)+.004*np.sin(g*2.4+1)*v)[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.0045),P[...,1]);men(P,no,MD2,MD2*.45,.0018,np.clip(1.04-.34*np.exp(-(v/.20)**2)-.20*np.exp(-((g-.10)/.20)**2)*(1-v*.5)+.06*g,.5,1.12))
himo(np.array([KN-uf*.013+nf*.004,KN+nf*.008,KN+uf*.013+nf*.004]),nf,.012,.005,MD2*.95,t=HB,sides=8)
MID_=MID
# 花(白いゆり): 花びら6まい + 黄色いしべ + 葉
fc=np.array((.1319,1.4888,.0361))+nf*.020;rg0,up0,nr0=rg,up,nr;rg,up,nr=rf,uf,nf
for i in range(6):
    th=np.radians(i*60+3);L=.064 if i%2 else .068;v=np.linspace(0,1,14)[:,None];u=np.linspace(-1,1,9)[None,:];w=L*.30*np.sin(np.pi*np.clip(v,0,1)**.72)**.85*(1-.12*v);d=rg*np.cos(th)+up*np.sin(th);s=-rg*np.sin(th)+up*np.cos(th);hgt=.010*np.sin(np.pi*v*.9)-.016*v**2.4+(.004 if i%2 else 0)-.0035*(1-u*u)*np.sin(np.pi*v);P=fc+(d*(v*L)[...,None])+s*(u*w)[...,None]+nr*(hgt*np.ones_like(u))[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.006),P[...,1]);men(P,nr,np.array((226,220,206.)),np.array((190,186,176.)),.0012,np.clip(1.0-.22*np.exp(-(u/.10)**2)*(1-v*.6)-.30*np.exp(-(v/.16)**2),.5,1.05))
for i in range(6):
    th=np.radians(i*60+40);d=rg*np.cos(th)+up*np.sin(th);t=np.linspace(0,1,6)[:,None];Q=fc+d*(.013*t)+nr*(.004+.018*t-.004*t*t);himo(Q,d,.0008,.0008,np.array((214,196,120.)),t=HB,sides=5);himo(np.array([Q[-1]-d*.002,Q[-1]+d*.002]),nr,.0018,.0016,np.array((196,150,64.)),t=HB,sides=5)
for th,L in((172,.098),(150,.074),(200,.088)):
    r=np.radians(th);d=rg*np.cos(r)+up*np.sin(r);s=np.cross(nr,d);v=np.linspace(0,1,10)[:,None];u=np.linspace(-1,1,5)[None,:];P=fc-nr*.006+d*(v*L)[...,None]+s*(u*L*.24*np.sin(np.pi*v**.8))[...,None]+nr*(.010*np.sin(np.pi*v)-.004*np.abs(u))[...,None];_yb=_LN(P[...,0],P[...,2]);P[...,1]=np.where(np.isfinite(_yb),np.maximum(P[...,1],_yb+.004),P[...,1]);men(P,nr,np.array((74,104,38.)),np.array((40,62,24.)),.0012,1.05-.25*np.exp(-(u/.15)**2)*np.ones_like(v))
# 先の かざり: 輪と ひし形
tip=C0[-1];a=np.arange(16)/16*2*np.pi;rc=tip+np.array((0,-.010,0));hd=nz(np.array((.7,0,.7)));himo(rc+np.outer(np.cos(a),(0,.0125,0))+np.outer(np.sin(a),hd*.0105),nz(np.cross(hd,(0,1.,0))),.0022,.0022,KING*.95,cl=True,sides=7)
kc=rc+np.array((0,-.036,0))
for i in range(4):
    p0,p1=[kc+np.array((np.cos(b_)*.0125,.006,np.sin(b_)*.0125)) for b_ in(i*np.pi/2,(i+1)*np.pi/2)]
    for tipy,kk in((.022,1.15),(-.030,.78)):f=np.array([kc+np.array((0,tipy,0)),p0,p1]);m=nz(np.cross(f[1]-f[0],f[2]-f[0]));m=m if np.dot(m,f.mean(0)-kc)>0 else -m;ha(f,np.tile(m,(3,1)),KING*kk*(1.15 if i%2 else .85),[(0,1,2)],HM)

# 帽子の 中(暗い): 下から のぞいても 山の内がわを 見せない
r_=np.linspace(0,1.0,6)[:,None,None];_c=(Pu[1]).mean(0);ha(_c+(Pu[1][None]-_c)*r_-tn*.0005,np.tile((0,-1.,0),(6*NA,1)),URA*(.80-.04*r_)*np.ones((6,NA,1)),n.grid(6,NA,True))
# 頭のてっぺん: 束の根元が 丸い頭の面から とげのように 出ないように(横の絵の 後ろへ下がる線まで おさえる)
P=T_['a']['POSITION'].astype(float);ymx=np.where(P[:,2]<.035,1.4600-.67*(.035-P[:,2]),1.4600);ymx=np.maximum(ymx+.012,1.36);_no=np.ones(len(P),bool);_no[US0:US1]=False;q=(P[:,1]>ymx)&_no;P[q,1]=ymx[q]-.0015;f_=men_f(P,.004);q2=_no&(P[:,1]>1.375)&(P[:,2]>-.055)&(f_>1);Q_,_=noseru(P[q2],np.full(int(q2.sum()),.003));P[q2]=Q_;T_['a']['POSITION'][:]=P.astype('f4');print('頭の面へ もどした髪の点',int(q.sum()),int(q2.sum()))
# 髪が つばを つきぬけないように: つばの面の高さの地図を作り, それより上に出た髪の点を すぐ下へ
from scipy.interpolate import LinearNDInterpolator as LN_,NearestNDInterpolator as NN_
A2,U2=np.meshgrid(np.arange(0,360,2.),np.linspace(0,1.,24));G_=tuba(A2,U2).reshape(-1,3);lo=LN_(G_[:,[0,2]],G_[:,1]);ne_=NN_(G_[:,[0,2]],G_[:,1])
P=T_['a']['POSITION'];xz=P[:,[0,2]].astype(float);sd=NN_(G_[:,[0,2]],np.arange(len(G_)));dd=np.linalg.norm(G_[sd(xz).astype(int)][:,[0,2]]-xz,axis=1);yb=lo(xz);nr_=np.isnan(yb);yb=np.where(nr_,ne_(xz),yb)-.012;q=(P[:,1]>yb)&((~nr_)|(dd<.016));d=P-BC;ins=np.hypot(d[:,0],d[:,2])<.125;q&=~ins;P[q,1]=yb[q];print('つばの下へ下げた髪の点',int(q.sum()))
# 山の中の髪は 帯の高さより 上へ出さない(山のしわの すき間から見えるため)
P=T_['a']['POSITION'];d=P-BC;h=d@tn;q=(h>.004)&(np.linalg.norm(d,axis=1)<.21);P[q]-=(np.outer(h-.004,tn)[q]).astype('f4');print('山の中へ入れた髪の点',int(q.sum()))
if os.environ.get('MIRU'):print('BC',BC.round(4),'c',c.round(4),'fc',fc.round(4),'KN',KN.round(4),'RB',RBx,RBz,'tn',tn,'bz0..90',[bz(np.array(float(a))).round(3).tolist() for a in(0,30,45,60,90)])
if os.environ.get('MIRU'):print('RD',(RD*1000).round().tolist(),'CL',(CL*1000).round().tolist())
if os.environ.get('NB'):       # 確かめ用: 帽子を消す
    for t_ in(HB,HM):t_['keep'][t_['a']['POSITION'][:,1]>1.32]=0
