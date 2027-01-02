# ---------------- 13. マント(えり巻き・フード / 右そで / 左右の 布) と 腰の 赤い布
import shapely.geometry as SG
ZC2=-8.
def W_eri(P):r=W_ue(P);k=ss(640,668,P[:,1])[:,None]*.5;q=np.zeros_like(r);q[:,BI['head']]=1;c=np.zeros_like(r);c[:,BI['chest']]=1;k2=.55;r=r*(1-k2)+c*k2;return r*(1-k)+q*k
PRF={0:[(20,283),(27,275),(34,277.5),(38.5,288),(41.5,299),(40.5,307),(35,311.5)],45:[(25,277),(33,267),(43,270),(50.5,283),(54.5,298),(53,306),(46,309)],90:[(34,277),(43,269.5),(52,272),(58,280),(62,289),(64,297),(58,302)],135:[(32,277),(42,267.5),(52,271),(60,282),(62.5,296),(60,312),(50,321)],180:[(26,279),(37,268.5),(45,270),(56,281),(62.5,294),(57,322),(43,346)],225:[(32,277),(42,267.5),(52,271),(59,282),(61,296),(58,312),(49,321)],270:[(34,277),(44,269.5),(51.5,273),(55.5,281),(59,289),(58.5,295),(52,298)],315:[(25,277),(33,267),(43,270),(50.5,283),(54,297),(52,304),(45,307)]}
def eri():
    ks=sorted(PRF);A=np.array([rs(cr(np.array(PRF[k],float),60),44) for k in ks]);n=150;th=np.linspace(0,2*np.pi,n,endpoint=False);f=[PC(np.r_[np.array(ks)-360,ks,np.array(ks)+360],np.r_[A[:,i],A[:,i],A[:,i]]) for i in range(44)];Q=np.stack([g(np.degrees(th)) for g in f]);v=np.linspace(0,1,44)[:,None];t=th[None]
    # ひだ: 前は 左上→右下へ 流れる, 後ろは V字に たれる
    fr=.5+.5*np.cos(t);d=v*3.0+.42*np.sin(t-.35)*fr+(1-fr)*.55*np.cos(t)*1.0;fo=np.sin(d*2*np.pi)*ss(.16,.34,v)*ss(1.0,.86,v);fo2=np.sin(d*4.7*np.pi+t*1.3)*ss(.2,.4,v)*ss(1,.85,v);r=Q[...,0]+1.9*fo+.7*fo2;py=Q[...,1]-.8*fo
    P=np.stack([np.sin(t)*r,940-py,ZC2+np.cos(t)*r],-1);ao=1-.46*ss(.05,-1.,fo)+.22*ss(.2,1,fo);N=sheet(K,'nuno',P,np.array(SUMI,float)*(1-.28*ss(.05,-1.,fo)+.24*ss(.3,1,fo))[...,None],W_eri,P-A_(0,655,ZC2),1.6,SUMI2,True,'eri',ao);return P,N
Pe,Ne=eri()
def men_(P,N,L,w,C=(40,34,39),off=1.25,t=.09,tp=None,W=W_eri,name='eri_kage',n=26,mat='linem'):      # 面の上の (行,列) の線
    L=cr(np.array(L,float),n);g=lambda A:np.stack([map_coordinates(A[...,e],[L[:,0],L[:,1]],order=1,mode='grid-wrap') for e in range(3)],1);nn=nz(g(N));himo(K,mat,g(P)+nn*off,nn,w,t,C,W,6 if t<.1 else 4,taper=tp if tp is not None else np.interp(np.linspace(0,1,n),[0,.3,.65,1],[.08,1,.7,.04]),name=name)
c_=lambda d:d/360*150
for L,w in(([(20,c_(-62)),(27,c_(-35)),(33,c_(-5)),(31,c_(30)),(24,c_(58))],1.3),([(13,c_(-40)),(20,c_(-15)),(25,c_(14)),(20,c_(44)),(14,c_(66))],1.1),([(30,c_(-50)),(36,c_(-20)),(38,c_(12)),(34,c_(40))],1.4),([(16,c_(118)),(26,c_(150)),(31,c_(180)),(26,c_(212)),(16,c_(240))],1.6),([(12,c_(128)),(18,c_(155)),(21,c_(182)),(17,c_(208)),(12,c_(228))],1.2),([(28,c_(130)),(35,c_(160)),(38,c_(182)),(34,c_(206)),(27,c_(228))],1.5),([(18,c_(80)),(28,c_(98)),(36,c_(112))],1.3),([(18,c_(-84)),(28,c_(-100)),(36,c_(-116))],1.3)):men_(Pe,Ne,L,w)
for L,w in(([(17,c_(-30)),(22,c_(-5)),(21,c_(22))],1.5),([(28,c_(-10)),(28.5,c_(14)),(25,c_(34))],1.3),([(22,c_(160)),(25,c_(180)),(22,c_(200))],1.6)):men_(Pe,Ne,L,w,(92,86,92),.95)
# 赤い ひも飾り
i,j=27,c_(41);g=lambda A:np.array([map_coordinates(A[...,e],[[i],[j]],order=1,mode='grid-wrap')[0] for e in range(3)]);c=g(Pe)+nz(g(Ne))*2.2;nn=nz(g(Ne));x=nz(np.cross(A_(0,1,0),nn));y=np.cross(nn,x);f=lambda L:np.array([c+x*a+y*b+nn*d for a,b,d in L])
for m in(1,-1):himo(K,'body',cr(f([(0,0,0),(m*3.4,4,.4),(m*4.2,8.4,.3),(m*.9,8.2,.3),(m*-1.0,3.5,.9),(m*.2,0,.6)]),22),nn,1.15,.8,(168,30,44),W_eri,6,name='kazari');himo(K,'body',cr(f([(0,0,.3),(m*2.4,-4,.4),(m*4.6,-7.8,.1)]),9),nn,1.3,.8,(168,30,44),W_eri,6,name='kazari');himo(K,'body',cr(f([(m*.5,0,.3),(m*1.2,-4.5,.5),(m*1.6,-9,.2)]),9),nn,1.0,.7,(168,30,44),W_eri,6,name='kazari')
tama(K,'body',c+nn*.6,(1.9,1.8,1.4),(168,30,44),W_eri,name='kazari_musubi',n=(7,12))
# ---- 布を 張る道具: 段ごとの 断面(x,z) → 面。 top(u), hem(u) で 上下の はし
def nuno(ROWS,top,hem,nc,nr,name,W,wave=None,C=SUMI,back=AKA,out=None,t=1.2,kin=(),kwd=.85,edges=True,nsm=(3,1)):
    ys_=np.array(sorted(ROWS),float);S_=np.array([rs(cr(np.array(ROWS[int(y)],float),160),nc) for y in ys_]);f=PC(ys_,S_,axis=0,extrapolate=True);u=np.linspace(0,1,nc);tp=np.interp(u,*zip(*top));hm=np.interp(u,*zip(*hem));v=np.linspace(0,1,nr)[:,None];PY=tp+(hm-tp)*v;U=np.broadcast_to(u,PY.shape)
    def pos(uu,py):q=np.array([f(min(max(y,ys_[0]-12),ys_[-1]+25)) for y in np.ravel(py)]);i=np.ravel(uu)*(nc-1);a=np.clip(i.astype(int),0,nc-2);k=(i-a)[:,None];r=np.arange(len(a));X=q[r,a]*(1-k)+q[r,a+1]*k;return np.stack([X[:,0],940-np.ravel(py),X[:,1]],1)
    P=pos(U,PY).reshape(nr,nc,3);ce=np.stack([0*PY,940-PY,0*PY-10],-1) if out is None else None;o=(P-ce)*A_(1,0,1) if out is None else np.broadcast_to(A_(*out),P.shape)
    N=nz(gaussian_filter(gn(P,out=o),(1,1,0)));w=np.zeros(PY.shape) if wave is None else wave(U,PY);P=P+N*w[...,None];w1=w/(np.abs(w).max()+1e-6) if wave is not None else None;ao=(1-.46*ss(.15,-.9,w1)+.20*ss(.25,.9,w1)) if wave is not None else None
    bk=np.array((88,13,24),float)+(np.array(back,float)-np.array((88,13,24),float))*ss(320,640,PY)[...,None];bm=ss(572,578,PY)*ss(.60,.63,U) if name=='mant_R' else 0*PY;bk=bk*(1-bm[...,None])+np.array(SUMI,float)*bm[...,None];cv=(1-.26*ss(.1,-.9,w1)+.26*ss(.35,1.,w1))[...,None] if wave is not None else 1.;N=sheet(K,'nuno',P,np.array(C,float)*cv,W,o,t,bk,name=name,ao=ao,ns=1.0)
    # 金の線: 輪かくを d だけ 内がわへ
    Wm=np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1).mean();pol=SG.Polygon(np.r_[np.stack([u*Wm,tp],1),np.stack([u*Wm,hm],1)[::-1]]).buffer(0)
    g=lambda A,a,b:np.stack([map_coordinates(A[...,e],[b*(nr-1),a*(nc-1)],order=1) for e in range(3)],1)
    for d,w_,sel in kin:
        q=pol.buffer(-d,join_style=2,mitre_limit=3)
        for h in([q] if q.geom_type=='Polygon' else list(q.geoms)):
            if h.area<60:continue
            L=np.array(h.exterior.coords);n=max(60,int(h.exterior.length/1.6));L=rs(L,n);a=np.clip(L[:,0]/Wm,0,1);pt,ph_=np.interp(a,u,tp),np.interp(a,u,hm);b=np.clip((L[:,1]-pt)/np.maximum(ph_-pt,1e-3),0,1);m=sel(a,L[:,1],ph_,pt);
            k=0
            while k<n:
                if not m[k]:k+=1;continue
                e=k
                while e<n and m[e]:e+=1
                if e-k>5:
                    for sd in(1,-1):
                        pp,nn=g(P,a[k:e],b[k:e]),nz(g(N,a[k:e],b[k:e]));himo(K,'metal',pp+nn*sd*(t/2+.55),nn*sd,w_,.5,KIN,W,4,taper=np.r_[.3,np.ones(8),.3],name=name+'_kin')
                k=e
    return P,N
suso=lambda a,y,h,t:(h-y<26)&(a>.0)
def W_man(s):
    wc=Wchain([f'tl{s}{i}' for i in(1,2,3,4,5)]);sg=1 if s=='L' else -1
    def f(P):
        r=wc(P);y=P[:,1];x=P[:,0]*sg;k=ss(578,622,y);a=W_ue(P*A_(1,0,1)+A_(0,622,0)*1.);c=np.zeros_like(r);c[:,BI['chest']]=1;i=ss(46,26,x);a=a*(1-i[:,None])+c*i[:,None];t=np.zeros_like(r);t[:,BI['tm'+s]]=1;a=a*.5+t*.5;e=(ss(470,600,y)*ss(40,95,x))[:,None];r=r*(1-e)+t*e;return r*(1-k[:,None])+a*k[:,None]
    return f
# ---- 右の布(本人の右 = 絵の左)
RR={318:[(-40,-30),(-60,-27),(-90,-24),(-118,-22),(-142,-20),(-152,-12),(-148,-2)],345:[(-24,-38),(-55,-42),(-90,-38),(-120,-32),(-141,-23),(-144,-10),(-126,-2)],400:[(-34,-50),(-62,-58),(-95,-57),(-122,-49),(-138,-34),(-135,-14),(-121,0)],450:[(-40,-58),(-72,-68),(-105,-67),(-130,-56),(-143,-39),(-138,-15),(-127,1)],500:[(-47,-64),(-80,-76),(-112,-75),(-138,-63),(-152,-42),(-145,-16),(-130,1)],560:[(-56,-70),(-88,-86),(-118,-86),(-140,-73),(-149,-48),(-143,-20),(-129.5,3)],610:[(-66,-74),(-95,-93),(-125,-94),(-147,-79),(-153,-50),(-139,-22),(-117,4)],660:[(-77,-76),(-104,-96),(-133,-99),(-157,-85),(-161,-52),(-134,-26),(-90,-7)],785:[(-92,-78),(-118,-90),(-136,-90),(-144,-78),(-141,-54),(-131,-38),(-108,-24)]}
wr=lambda u,y:(3.4*np.sin(u*17+y*.010)+1.8*np.sin(u*31-y*.016+1))*ss(330,420,y)*ss(0,.06,u)*ss(1,.94,u)*(1+.5*ss(560,660,y))
PR,NR=nuno(RR,[(0,300),(.13,320),(.27,336),(.38,330),(.5,309),(.62,306),(.78,312),(.9,326),(1,346)],[(0,661),(.12,604),(.30,640),(.46,668),(.53,690),(.60,728),(.67,781),(.73,786),(.79,758),(.86,718),(.93,692),(1,660)],90,80,'mant_R',W_man('R'),wr,kin=[(1.6,1.15,lambda a,y,h,t:(a<.02)|((a>.97)&(y>376))),(6.,1.45,suso),(11.6,1.45,suso)])
# ---- 左の布(本人の左): 後ろの布 + からっぽの そで
RL={300:[(24,-36),(45,-33),(66,-28),(84,-23),(100,-21),(110,-15),(112,-7)],340:[(22,-38),(48,-45),(76,-43),(100,-35),(118,-27),(123,-15),(112,-7)],400:[(27,-48),(54,-57),(84,-57),(108,-48),(125,-35),(132,-18),(125,-4)],450:[(31,-55),(60,-66),(92,-66),(118,-55),(137,-38),(139,-18),(125,-5)],500:[(39,-62),(68,-74),(98,-75),(124,-63),(143,-44),(139,-22),(121,-8)],545:[(48,-68),(74,-82),(102,-85),(124,-73),(137,-50),(132,-28),(114,-14)],600:[(58,-74),(80,-89),(106,-93),(127,-81),(135,-56),(127,-36),(106,-22)],665:[(67,-78),(86,-92),(108,-97),(124,-86),(128,-62),(118,-42),(102,-30)]}
wl=lambda u,y:(3.2*np.sin(u*16-y*.012+2)+1.6*np.sin(u*29+y*.02))*ss(330,420,y)*ss(0,.06,u)*ss(1,.94,u)+3.0*np.sin(y*.13+u*9)*ss(.52,.68,u)*ss(465,500,y)
PL,NL=nuno(RL,[(0,300),(.2,304),(.5,305),(.8,309),(1,318)],[(0,661),(.13,603),(.28,634),(.42,672),(.50,606),(.60,592),(.8,590),(1,585)],90,76,'mant_L',W_man('L'),wl,kin=[(1.6,1.15,lambda a,y,h,t:(a<.02)|((a>.97)&(y>336))|((a>.52)&(h-y<6))),(6.,1.45,lambda a,y,h,t:(h-y<26)&(a<.5)),(11.6,1.45,lambda a,y,h,t:(h-y<30)&(a<.5))])
# 布の 影と しわ
def men2(P,N,L,w,C,off,W,s=1):      # (u, py) の線
    nr,nc=P.shape[:2];q=[]
    for a,y in cr(np.array(L,float),24):j=a*(nc-1);yy=np.interp(j,np.arange(nc),np.arange(nc));c0=int(np.clip(round(j),0,nc-1));i=np.interp(y,940-P[:,c0,1],np.arange(nr));q.append((i,j))
    q=np.array(q);g=lambda A:np.stack([map_coordinates(A[...,e],[q[:,0],q[:,1]],order=1) for e in range(3)],1);nn=nz(g(N));himo(K,'linem',g(P)+nn*off*s,nn*s,w,.08,C,W,6,taper=np.interp(np.linspace(0,1,24),[0,.35,.7,1],[.1,1,.7,.04]),name='nuno_kage')
for P_,N_,s in((PR,NR,'R'),(PL,NL,'L')):
    W=W_man(s)
    for L,w in(([(.10,350),(.13,430),(.16,520)],2.4),([(.24,360),(.27,450),(.25,560)],3.0),([(.40,345),(.42,430),(.45,540)],3.2),([(.56,330),(.58,420),(.60,520)],3.0),([(.33,520),(.36,580),(.34,632)],3.0),([(.50,520),(.53,570),(.50,620)],2.8),([(.70,360),(.72,460),(.70,560)],2.8),([(.84,370),(.85,460),(.84,560)],2.4)):men2(P_,N_,L,w,(45,39,44),.95,W)
    for L,w in(([(.17,380),(.19,460),(.20,560)],1.8),([(.34,400),(.35,480),(.38,560)],2.0),([(.64,420),(.65,500),(.66,560)],1.8)):men2(P_,N_,L,w,(84,79,85),.95,W)
    for L,w in(([(.15,400),(.18,500),(.16,600)],4.5),([(.45,380),(.47,480),(.44,600)],5.0),([(.72,380),(.75,470),(.72,580)],4.0)):men2(P_,N_,L,w,(108,16,28),.95,W,-1)
# ---- 左の肩の 小さな ケープ
n=34;xs=np.linspace(20,112,n);tpy=np.interp(xs,[20,42,60,78,94,112],[302,296.5,295,296.5,301,309]);lo=np.interp(xs,[20,34,46,60,76,94,108,112],[312,319,322,322,321,318,315,314]);zl=np.interp(xs,[20,40,60,112],[32,24,15,8]);rows=[]
for v in np.linspace(0,1,14):
    a=v*np.pi*.92;rows.append(np.stack([xs,940-np.where(v<.5,(tpy+10)+(tpy-(tpy+10))*ss(0,.5,v),tpy+(lo-tpy)*((v-.5)/.5)**1.25),-27+(zl+30)*(1-np.cos(a))/2+3.0*np.sin(a)],1))
P=np.stack(rows);P+=(1.1*np.sin(xs*.22+np.linspace(0,3,14)[:,None])*np.sin(np.linspace(0,np.pi,14))[:,None])[...,None]*A_(0,.7,.7);N=sheet(K,'nuno',P,SUMI,W_ue,P-np.stack([P[...,0],0*P[...,0]+622,0*P[...,0]-6],-1),1.3,AKA,name='keepu',ns=.8);H=P[-1]+N[-1]*.8;himo(K,'metal',H+A_(0,1.2,0),N[-1],1.3,.5,KIN,W_ue,6,name='keepu_kin')
# ---- 右の そで(うでの まわり) と 前の たれ
def W_sode(P):
    r=np.zeros((len(P),len(NB)));f=ss(-112,-152,P[:,0]);k=ss(0,1,(604-P[:,1])/33)*.9;r[:,BI['armR']]=(1-f)*(1-k);r[:,BI['sdR']]=(1-f)*k;r[:,BI['sdF']]=f*(1-k);r[:,BI['sdG']]=f*k;return r
def sode_():
    xs=np.linspace(-188,-96,36);a=np.linspace(0,2*np.pi,72,endpoint=False);tp=np.interp(xs,[-188,-150,-120,-96],[304.5,303.5,304,307]);bt=np.interp(xs,[-188,-170,-140,-115,-96],[369,368,361,353,347]);rz=np.interp(xs,[-188,-150,-96],[21,19.5,17.5]);zz=-6.
    f=1.5*np.sin(a[None]*5+xs[:,None]*.05)*ss(.3,-1,np.cos(a))[None];py=((tp+bt)/2)[:,None]-np.cos(a)*((bt-tp)/2)[:,None];w=np.sin(a)*(1-.35*ss(.2,1,-np.cos(a)));P=np.stack([xs[:,None]+5.*ss(-.4,1,-np.cos(a))*ss(-150,-188,xs)[:,None],940-py,zz+w*rz[:,None]+f],-1);o=P-np.stack([P[...,0],0*P[...,0]+606,0*P[...,0]-6],-1)
    N=sheet(K,'nuno',P,SUMI,W_sode,o,1.3,AKA2,True,'sode',ns=.8)
    for d in(6,11.5):
        i=d/(92/35);q=P[int(i)]*(1-i%1)+P[int(i)+1]*(i%1);nn=N[int(i)];himo(K,'metal',q+nn*.95,nn,1.25,.35,KIN,W_sode,5,True,name='sode_kin')
    return P,N
sode_()
ST=lambda px:-(52+max(0,(360-px)-52)*1.345) if px<308 else px-360
A_ue=[(238,313),(252,306),(266,303.5),(282,313),(300,326),(314,331),(325,333.5)];B_=[(238,313),(248,330),(262,350),(276,361),(290,367.5),(308,357),(325,336.5)]
ua,ub=rs(cr(np.array(A_ue,float),80),40),rs(cr(np.array(B_,float),80),40);v=np.linspace(0,1,16)[:,None,None];Q=ua[None]*(1-v)+ub[None]*v;X=np.array([[ST(p) for p in r] for r in Q[...,0]]);u=np.linspace(0,1,40);z=14.5+5*np.sin(np.pi*v[...,0])+np.interp(u,[0,.15,.5,.85,1],[0,2,1.5,3,13])+1.2*np.sin(u*19+v[...,0]*5)*np.sin(np.pi*v[...,0]);z=z-9*(v[...,0]**2)*np.sin(np.pi*u)
P=np.stack([X,940-Q[...,1],z],-1);N=sheet(K,'nuno',P,SUMI,W_ue,(0,.2,1),1.3,AKA,name='tare',ns=1.);H=P[-1]+A_(0,1.3,0)*0+N[-1]*.9;himo(K,'metal',H,N[-1],1.5,.5,KIN,W_ue,6,name='tare_kin')
for L,w in(([(3,8),(8,16),(11,22)],2.6),([(3,16),(9,24),(13,27)],2.2),([(4,30),(8,29),(12,26)],2.0),([(5,4),(9,10),(13,16)],2.0)):men_(P,N,L,w,(45,39,44),.9,W=W_ue,name='tare_kage')
# ---- 腰の 結び目と 赤い布・黒い布
OB=Wchain(['ob1','ob2','ob3','ob4'])
def OW(P):r=OB(P);k=ss(455,478,P[:,1])[:,None];q=np.zeros_like(r);q[:,BI['hips']]=1;return r*(1-k)+q*k
def hida(T,H,nr,name,C,back,mg=12,bul=6.,kin=(5.5,11.),front=None,out=(.25,0,1)):      # T,H: 上の点 と すその点(折り目ごと) [(px,py,z)]
    T,H=np.array(T,float),np.array(H,float);k=len(H);n=(k-1)*mg+1;f=lambda A:np.stack([np.interp(np.linspace(0,k-1,n),np.arange(k),A[:,e]) for e in range(3)],1);a,b=f(T),f(H);a[:,0]-=360;b[:,0]-=360;a[:,1]=940-a[:,1];b[:,1]=940-b[:,1];b=gaussian_filter(b,(2.6,0),mode='nearest');t=np.linspace(0,1,nr)[:,None,None];P=a[None]*(1-t**.92)+b[None]*t**.92;P[...,2]+=bul*np.sin(np.pi*t[...,0]**.8);P[...,0]+=bul*.35*np.sin(np.pi*t[...,0])
    N=sheet(K,'nuno',P,C,OW,out,1.1,back,name=name);S=np.linalg.norm(P[-1]-P[-2],axis=1)*(nr-1)
    for d in kin:
        i=np.clip((nr-1)*(1-d*1.15/np.maximum(np.linalg.norm(b-a,axis=1),1)),0,nr-1);i0=np.minimum(i.astype(int),nr-2);w=(i-i0)[:,None];c=np.arange(n);q=P[i0,c]*(1-w)+P[i0+1,c]*w
        for sd in(1,-1):himo(K,'metal',q+N[i0,c]*sd*.8,N[i0,c]*sd,1.35,.3,KIN,OW,4,name=name+'_kin')
    if front is not None:
        for sd in(1,-1):himo(K,'metal',P[2:,front]+N[2:,front]*sd*.8,N[2:,front]*sd,1.1,.35,KIN,OW,4,name=name+'_kin')
    return P,N
hida([(405,466,42),(408,467,44),(408,467,42),(411,467,43),(410,467,40),(412,467,41),(411,467,39)],[(405,556,45),(447,580,54),(417,631,44),(471,663,52),(427,711,40),(469,756,46),(447,802,38)],44,'obi_aka',(158,32,44),(100,16,28))
Pk,Nk=hida([(411,463,42),(415,461,32),(418,459,16),(417,459,2),(415,459,-10)],[(498,641,40),(520,662,22),(500,702,6),(482,754,-6),(468,700,-16)],44,'obi_kuro',SUMI,SUMI,bul=9,front=2,out=(1,0,.5))
himo(K,'metal',Pk[3:-6,8]+Nk[3:-6,8]*.8,Nk[3:-6,8],.55,.3,KIN,OW,4,name='obi_sen')
c=A_(43,940-461,47);tama(K,'body',c,(3.6,4.2,3.2),HIMO,HIPS,name='musubi_aka')
for m,L in((-1,[(0,0,0),(-5,5,2),(-10,-1,2.6),(-9.5,-9,2),(-4,-8,2.4),(-1,-3,1.4)]),(1,[(0,0,0),(5,7.5,1),(11,4,0),(11,-4,0),(6,-6,1.4),(1,-2,1.4)])):
    Q=cr(c+np.array(L,float),30,False);ce=Q.mean(0);r=np.linspace(0,1,7)[:,None,None];P=ce+(Q[None]-ce)*r;P[...,2]+=2.6*np.sin(np.pi*r[...,0]*.5)[...]*0+2.2*(1-r[...,0]**2);surf(K,'body',P,HIMO,HIPS,np.broadcast_to(A_(0,0,1),P.shape)+1e-3*P,name='chou_aka');himo(K,'body',Q,A_(0,0,1),1.2,1.6,(200,44,58),HIPS,6,name='chou_fuchi')
# 左の腰に 上から かかる 黒い布(ベルトの上)
Q=[(398,442),(404,446),(408,456)];obi(SHO,[(398,441),(409,443),(414,452),(412,462)],4.6,4.2,SUMI,HIPS,n=24,mat='nuno',fuchi=False,name='koshi_nuno')
