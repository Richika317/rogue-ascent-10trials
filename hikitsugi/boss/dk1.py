# 闇の騎士 第1形態
from dkc import *
n_='dknight'; B=Boss3(262,CX,1497); X=CX; c0,c1,c2=[cl(n_,i) for i in (0,1,2)]; tb,Xb,Yb=back(1.022,5,512,8)
AR,GD,CO='r_dkA','r_brzD','r_dkC'; GM='r_gemR'
BN=[('hips',None,(X,740,5)),('belly','hips',(X,640,2)),('chest','belly',(X,510,-5)),('neck','chest',(X,285,-20)),('head','neck',(X,238,-6)),('jaw','head',(X,215,20)),
 ('lcB1','chest',(X,420,-190)),('lcB2','lcB1',(X,700,-245)),('lcB3','lcB2',(X,980,-320)),('lcB4','lcB3',(X,1230,-370))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(60,320,-10)),('arm'+s,'clav'+s,q(208,350,-85)),('fore'+s,'arm'+s,q(222,575,-80)),('hand'+s,'fore'+s,q(262,775,-52)),
     *[(f'f{i}a{s}','hand'+s,q(272,832,z-30)) for i,z in ((1,27),(2,9),(3,-9),(4,-26))],*[(f'f{i}b{s}',f'f{i}a{s}',q(270,870,z-28)) for i,z in ((1,27),(2,9),(3,-9),(4,-26))],('tha'+s,'hand'+s,q(242,798,-8)),('thb'+s,'tha'+s,q(230,824,4)),
     ('leg'+s,'hips',q(82,765,8)),('shin'+s,'leg'+s,q(138,1068,12)),('foot'+s,'shin'+s,q(160,1320,-32)),('toe'+s,'foot'+s,q(190,1440,60)),('sk'+s,'hips',q(140,720,20)),
     ('skC1'+s,'clav'+s,q(225,430,-70)),('skC2'+s,'skC1'+s,q(330,680,-140)),('skC3'+s,'skC2'+s,q(410,930,-160)),('skC4'+s,'skC3'+s,q(450,1180,-170)),
     ('skB1'+s,'chest',q(140,430,-160)),('skB2'+s,'skB1'+s,q(210,690,-235)),('skB3'+s,'skB2'+s,q(280,940,-300)),('skB4'+s,'skB3'+s,q(340,1190,-345)),
     ('chA'+s,'hips',q(92,755,96)),('chB'+s,'chA'+s,q(92,860,100)),('chC'+s,'hips',q(212,800,30)),('chD'+s,'chC'+s,q(212,880,30))]
BN.append(('weapon','handR',(X-268,842,-28)))
for b,p,c in BN: B.bone(b,p,c)
B.rimt=.12; ix={n:i for i,n in enumerate(B.order)}; EY=np.eye(len(B.order)); w1=lambda b:W_(B,b)
# ==== 体(ひとつながり) ====
C=Clay(X)
C.ell('chest',(0,385,2),(110,118,82),m=0,k=20); C.ell('chest',(56,350,30),(58,52,40),k=26); C.ell('belly',(0,560,6),(90,120,74),m=0,k=24); C.ell('hips',(0,715,8),(118,78,84),m=0,k=22)
C.cap('neck',(0,300,-30),(0,225,-14),44,40,m=0,k=14); C.cap('clav*',(60,318,-20),(190,345,-80),52,56,k=22)
C.cap('leg*',(88,785,6),(134,1035,14),76,58,k=20); C.ell('shin*',(138,1066,30),(58,58,54),k=12); C.cap('shin*',(142,1100,-6),(160,1310,-34),54,42,k=16); C.ell('shin*',(150,1140,-44),(48,92,52),k=18)
C.cap('foot*',(160,1325,-36),(164,1448,-46),50,54,k=14); C.cap('foot*',(168,1462,-60),(178,1466,30),40,40,k=14); C.cap('toe*',(186,1440,40),(218,1482,150),50,10,k=14)
C.cap('arm*',(208,355,-85),(224,560,-80),54,45,k=16); C.ell('arm*',(224,575,-84),(46,42,48),k=10); C.cap('fore*',(230,600,-80),(260,765,-54),50,37,k=14); C.ell('fore*',(236,645,-84),(48,64,50),k=14)
C.ell('hand*',(267,806,-32),(25,42,40),k=10)
C.ell('foot*',(180,1540,30),(200,43,280),k=3,op='-'); clay(B,C,AR,3.3,60000); BD=len(B.P)-1
# ==== 胴の前(板・背骨の金具) ====
rx=lambda y:I(y,[270,330,470,590,640,700,800,900],[108,122,112,104,190,255,262,262]); rz=lambda y:I(y,[270,330,420,560,640,740,850],[78,96,92,88,104,108,104]); cz=lambda y:I(y,[270,420,560,740],[-14,-2,4,6])
fT=cyl(lambda y:X,rx,cz,rz,2.4)
tw=lambda P:B.cw(['chest','belly','hips'],[float(np.interp(p.y,[470,570,600,690],[0,1,1,2])) for p in P])
T=reg([(400,300),(470,262),(512,250),(554,262),(624,300),(640,390),(600,480),(606,560),(615,610),(560,650),(464,650),(409,610),(418,560),(424,480),(384,390)])
armor(B,'chest',c0,T,fT,tw,GD,AR,h=(9,13),bev=(9,8),amin=(45,45),red=GM,th=50,step=(8,7))
gem(B,'chest',GM,X,312,102,17,31,14); fix(B,'chest',len(B.P)-1)
# えり
for sd in (-1,1):
    P=[(X+sd*18,262),(X+sd*44,216),(X+sd*62,238),(X+sd*70,300),(X+sd*36,322),(X+sd*10,302)]; relief(B,'neck',AR,[(P if sd<0 else P[::-1],[])],lambda x,y:V((x,y,62-abs(x-X)*.55)),6,8,0,5,.05,step=9,wt=w1('chest')); relief(B,'neck',GD,[(([(X+sd*44,214),(X+sd*62,236),(X+sd*70,300),(X+sd*63,302),(X+sd*55,242),(X+sd*42,224)])[::sd*-1],[])],lambda x,y:V((x,y,64-abs(x-X)*.55)),7,5,2,3,step=6,wt=w1('chest'))
# 後ろの背中の板
for i in range(9):
    y=440+i*34; B.sheet('belly' if y>560 else 'chest',AR,lambda u,v,y=y:(V((X+sin((u-.5)*2.4)*112,y+30*v+14*(1-abs(2*u-1)),-2-cos((u-.5)*2.4)*(84+6*v))),V((sin((u-.5)*2.4),0,-cos((u-.5)*2.4)))),14,3,5,.16,3,.0); B.WT[len(B.P)-1]=tw(B.P[-1][2])
# ==== 腰: 大きな金具と横の板 ====
sw=lambda P:np.stack([(lambda t,s:EY[ix['hips']]*(1-t)+t*(.5*EY[ix['sk'+s]]+.5*EY[ix['leg'+s]]))(sst(740,900,p.y)*sst(20,90,abs(p.x-X)),'R' if p.x<X else 'L') for p in P])
H1=both([(268,770),(330,690),(372,580),(420,600),(512,600),(512,830),(480,760),(440,710),(400,742),(380,790),(330,740)])
side=both([(290,560),(420,560),(430,640),(360,700),(280,790),(255,790)])
fH=lambda x,y:fT(x,y)+V((0,0,-10))
relief(B,'hips',AR,polys(c0['lit']&side&c0['sil'],close=5,amin=300,hole=99999),fH,8,10,0,8,.04,step=10,wt=sw); 
armor(B,'hips',c0,H1,lambda x,y:fT(x,y)+V((0,0,8)),sw,GD,None,h=(6,17),bev=(8,11),amin=(80,120),red=None)
gem(B,'hips',GM,X-46,664,120,9,16,7); gem(B,'hips',GM,X+46,664,120,9,16,7); fix(B,'hips',len(B.P)-2)
# 腰の横と後ろの板(段々)
for sd,s in ((-1,'R'),(1,'L')):
    for a0,a1,y0,y1,k in ((42,100,650,770,0),(88,150,650,770,5),(50,104,740,850,10),(94,156,740,850,14)):
        def pl(u,v,sd=sd,a0=a0,a1=a1,y0=y0,y1=y1,k=k): a=radians(a0+(a1-a0)*u); y=y0+(y1-y0)*v+46*v*(1-abs(2*u-1)); r=1+.16*v; return V((X+sd*sin(a)*(134+k)*r,y,6+cos(a)*(96+k)*r)),V((sd*sin(a),0,cos(a)))
        B.sheet('hips',AR,pl,14,7,5,.10,4,.03,True); B.WT[len(B.P)-1]=sw(B.P[-1][2])
# ==== たれる鎖と飾り ====
for sd,s in ((-1,'R'),(1,'L')):
    o=lambda a,y,z:(X+sd*a,y,z)
    k0=len(B.P); chainlink(B,'chA'+s,[o(80,742,108),o(82,800,114),o(88,872,112)],6.5,2.2,GD); fix(B,'chA'+s,k0)
    def spear(b,x,y,z,h,w): k0=len(B.P); [B.pyr(b,GD,[(x-w,y+h*.28),(x-w*.35,y+h*.2),(x,y),(x+w*.35,y+h*.2),(x+w,y+h*.28),(x+w*.5,y+h*.42),(x,y+h),(x-w*.5,y+h*.42)],z,(x,y+h*.3,8))]; fix(B,b,k0)
    spear('chB'+s,X+sd*92,868,112,104,14); 
    k0=len(B.P); chainlink(B,'chC'+s,[o(208,820,34),o(210,846,36),o(210,868,36)],6.5,2.2,GD); fix(B,'chC'+s,k0); spear('chD'+s,X+sd*210,862,38,88,12); spear('sk'+s,X+sd*180,884,70,66,10)
    Q=[o(128,752,104),o(150,800,96),o(190,816,60),o(214,818,34)]; B.rod('sk'+s,GD,cat(Q,12),[(5.5*(.6+.6*sin(pi*i/12)),4) for i in range(13)],.05,8,1); fix(B,'sk'+s,len(B.P)-1)
    Q=[o(122,748,106),o(116,800,112),o(98,838,114),o(74,850,114)]; B.rod('chA'+s,GD,cat(Q,12),[(5.5*(1-i/13)+.4,4) for i in range(13)],.05,8,1); fix(B,'hips',len(B.P)-1)
# ==== 脚 ====
lxf=lambda y:I(y,[800,1060,1320,1500],[112,138,160,190]); lr=lambda y:I(y,[800,900,1000,1066,1130,1230,1320,1400,1500],[80,76,68,70,60,52,54,60,64]); lz=lambda y:I(y,[800,1000,1066,1130,1310,1400,1500],[8,14,26,2,-28,-6,60]); 
def leg(sd): return lambda x,y:V((x,y,lz(y)+lr(y)*max(0,1-min(1,abs(((x-X)*sd-lxf(y))/(lr(y)*1.42)))**2.2)**.5))
def legb(sd): return lambda x,y:V((x,y,I(y,[800,1000,1130,1310,1500],[0,-6,-40,-44,-70])-I(y,[800,1000,1130,1310,1500],[72,58,60,50,46])*max(0,1-min(1,abs(((x-X)*sd-lxf(y))/(lr(y)*1.4)))**2.2)**.5))
def legw(s): return lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[1000,1055,1290,1340,1440,1470],[0,1,1,2,2,2.7])) for p in P])
KL=len(B.P); ftz=lambda y:I(y,[1300,1340,1400,1450,1495],[34,44,66,110,150])
for sd,s in ((-1,'R'),(1,'L')):
    TH=[(330,800),(470,800),(470,1010),(330,1010),(318,900)]; KN=[(318,980),(470,980),(470,1160),(440,1180),(330,1160)]; SH=[(330,1130),(460,1130),(450,1300),(330,1300)]; FT=[(290,1270),(425,1270),(430,1475),(395,1475),(390,1500),(255,1500),(262,1450),(300,1390)]
    g=lambda P:reg(P if sd<0 else mirP(P)); fl=leg(sd); lw=legw(s)
    armor(B,'leg'+s,c0,g(TH),fl,lw,None,AR,h=(7,9),bev=(9,8),amin=(70,60),th=54)
    armor(B,'shin'+s,c0,g(SH),fl,lw,GD,AR,h=(7,9),bev=(9,8),amin=(70,60),th=50)
    ff=lambda x,y,sd=sd:V((x,y,ftz(y)-I(y,[1300,1400,1495],[34,56,96])*(1-max(0,1-min(1,abs(((x-X)*sd-I(y,[1300,1400,1495],[160,170,205]))/I(y,[1300,1400,1495],[84,88,84])))**2)**.5)))
    armor(B,'foot'+s,c0,g(FT),ff,lw,GD,AR,h=(8,13),bev=(9,8),amin=(70,60),th=50)
    armor(B,'shin'+s,c0,g(KN),lambda x,y,fl=fl:fl(x,y)+V((0,0,10)),lw,GD,AR,h=(8,16),bev=(9,10),amin=(70,60),th=50)
    gx=376 if sd<0 else 648; p=fl(gx,1085); k1=len(B.P); gem(B,'shin'+s,GM,gx,1085,p.z+22,16,27,13); fix(B,'shin'+s,k1)
    LB=[(262,1010),(440,1010),(420,1260),(415,1505),(290,1505),(285,1400),(300,1330),(290,1180)]; lbR=reg(LB if sd>0 else mirP(LB,512)); lbR&=(c2['V']<400)
    armor(B,'shin'+s,c2,lbR&(np.arange(1536)[:,None]>1080),legb(sd),lw,GD,AR,out=(0,0,-1),tf=tb,h=(7,10),bev=(9,8),amin=(80,70),th=50)
    k1=len(B.P); o=lambda a,y,z:(X+sd*a,y,z)      # 足首・ひざのとげ
    for bn,a0,y0,z0,a1,y1,z1,r in (('foot',206,1330,-50,238,1286,-78,15),('foot',212,1390,-50,240,1352,-82,14),('foot',118,1330,-50,92,1292,-74,14),('foot',116,1390,-50,96,1360,-80,13),('foot',160,1420,-92,160,1384,-126,15),('shin',196,1070,-20,232,1030,-60,17),('shin',84,1070,-20,56,1036,-56,15),('foot',170,1300,24,170,1262,52,16)): B.spike(bn+s,GD if 'shin' in bn else AR,o(a0,y0,z0),o(a1,y1,z1),r,4,.08)
    fix(B,None,k1)
m1z=lambda P:[([(455-x,y) for x,y in O],[[(455-x,y) for x,y in h] for h in H_]) for O,H_ in P]
for sd,s in ((-1,'R'),(1,'L')):      # 横から見た脚と胴
    lw=legw(s); fs=lambda z,y,sd=sd:V((X+sd*(lxf(y)+lr(y)*.98*max(.0,1-min(1,abs((z-lz(min(y,1330))+I(y,[1000,1130,1330],[0,24,6]))/(lr(y)*1.45)))**2.2)**.5),y,z))
    armor(B,'leg'+s,c1,reg([(360,900),(540,900),(545,1010),(360,1000)]),fs,lw,None,AR,out=(sd,0,0),tf=m1z,h=(6,9),bev=(9,8),th=50); armor(B,'shin'+s,c1,reg([(355,960),(556,1000),(570,1300),(420,1300),(400,1200),(360,1100)]),fs,lw,GD,AR,out=(sd,0,0),tf=m1z,h=(7,13),bev=(9,9),th=50)
    ffs=lambda z,y,sd=sd:V((X+sd*(I(y,[1300,1400,1490],[212,216,226])+I(z,[-110,0,130],[-22,4,-14])),y,z)); armor(B,'foot'+s,c1,reg([(420,1290),(545,1290),(548,1490),(320,1490),(330,1440)]),ffs,lw,GD,AR,out=(sd,0,0),tf=m1z,h=(8,13),bev=(9,9),th=50)
    ft=lambda z,y,sd=sd:V((X+sd*(rx(min(y,585))*.94)*max(0,1-min(1,abs((z-2)/104))**2.4)**.5,y,z)); armor(B,'chest',c1,reg([(392,300),(500,300),(505,600),(392,600)]),ft,tw,GD,AR,out=(sd,0,0),tf=m1z,h=(7,11),bev=(9,9),th=50)
    fh_=lambda z,y,sd=sd:V((X+sd*(I(y,[600,700,850],[128,152,164]))*max(0,1-min(1,abs((z-6)/118))**2.6)**.4,y,z)); armor(B,'hips',c1,reg([(388,590),(540,590),(540,800),(388,800)]),fh_,sw,GD,AR,out=(sd,0,0),tf=m1z,h=(8,14),bev=(9,10),th=50)
snap(B,KL,BD); snap(B,KL,BD,24)
# ==== 腕 ====
for sd,s in ((-1,'R'),(1,'L')):
    aw=lambda P,s=s:B.cw(['arm'+s,'fore'+s,'hand'+s],[float(np.interp(p.y,[545,600,750,800],[0,1,1,2])) for p in P])
    ax_=lambda y:I(y,[380,560,680,780,900],[212,224,244,264,268]); ar=lambda y:I(y,[380,560,640,770,840],[56,50,54,42,32]); az=lambda y:I(y,[380,560,680,780,840],[-85,-82,-70,-50,-34])
    fa=lambda x,y,k=1,sd=sd:V((x,y,az(y)+k*ar(y)*max(0,1-min(1,abs(((x-X)*sd-ax_(y))/(ar(y)*1.45)))**2.2)**.5))
    A0=[(262,440),(395,440),(345,560),(345,640),(300,740),(292,800),(214,800),(214,640),(240,560)]; g=reg(A0 if sd<0 else mirP(A0))
    armor(B,'fore'+s,c0,g&~reg([(0,0),(290,0),(290,560),(200,640),(0,700)] if sd<0 else mirP([(0,0),(290,0),(290,560),(200,640),(0,700)])),fa,aw,GD,AR,h=(8,12),bev=(9,8),amin=(60,50),th=50)
    A2=[(255,520),(350,520),(320,640),(300,700),(262,810),(160,810),(180,640)]; g=reg(A2 if sd>0 else mirP(A2,512))
    armor(B,'fore'+s,c2,g,lambda x,y,fa=fa:fa(x,y,-1),aw,GD,AR,out=(0,0,-1),tf=tb,h=(8,12),bev=(9,8),amin=(60,50),th=48)
    H0=[(212,790),(300,790),(300,930),(212,930)]; relief(B,'hand'+s,AR,polys((c0['V']>50)&~c0['red']&c0['sil']&reg([(222,775),(292,775),(290,836),(222,836)] if sd<0 else mirP([(222,775),(292,775),(290,836),(222,836)])),close=1,amin=60),lambda x,y:V((x,y,8-((x-X)*sd-262)**2*.012)),6,8,0,4,.03,step=8,wt=w1('hand'+s))
    fingers(B,s,sd,AR,(270,832,-30),1.,8.4)
    k1=len(B.P); o=lambda a,y,z:(X+sd*a,y,z)
    for a0,y0,z0,a1,y1,z1,r in ((262,590,-84,304,556,-112,16),(284,752,-58,318,722,-74,14),(286,772,-70,322,770,-100,14),(200,600,-70,176,566,-70,13)): B.spike('fore'+s,GD,o(a0,y0,z0),o(a1,y1,z1),r,4,.04)
    fix(B,None,k1)
    for i in range(3):    # 手の甲の板
        B.sheet('hand'+s,AR,lambda u,v,i=i,sd=sd:(V((X+sd*(292+4*sin(pi*u)+2*v),780+i*17+20*v,-30+(u-.5)*(70-8*i))),V((sd,0,(u-.5)*1.6))),6,2,5,.2,2,.04); fix(B,'hand'+s,len(B.P)-1)
print('手足まで',len(B.P))
# ==== 肩当て ====
for sd,s in ((-1,'R'),(1,'L')):
    b='clav'+s; cx=X+sd*222; aw=lambda P,s=s:np.stack([EY[ix['clav'+s]]*(1-t)+EY[ix['arm'+s]]*t for t in [.75*sst(330,460,p.y) for p in P]]); k0=len(B.P)
    K=[(222,262),(300,250),(340,255),(372,300),(400,330),(388,372),(330,385),(300,400),(230,440),(160,466),(150,440),(170,400),(160,360),(196,300),(255,270)]; Kp=reg(K if sd<0 else mirP(K))
    zc_=-108; fz=ellz(cx-sd*20,335,zc_-22,205,215,146); zb=ellz(cx-sd*20,335,zc_+22,205,215,-146); zs=lambda z,y:V((X+sd*(I(y,[165,240,300,400,460],[246,256,296,332,340])-58*((z-zc_)/120)**2),y,z))
    relief(B,b,AR,[(p,[]) for p,_ in polys(c0['sil']&Kp,close=4,open_=2,amin=900,eps=2.2)],fz,5,10,0,6,0,step=12,wt=aw)
    armor(B,b,c0,Kp,fz,aw,GD,AR,h=(9,17),bev=(12,11),amin=(80,70),red=GM,th=62,off=(2,4))
    KB=[(212,250),(290,262),(345,290),(368,330),(360,380),(300,380),(230,430),(140,465),(130,440),(155,400),(150,360),(185,300),(248,280)]; Kb=reg(KB if sd>0 else mirP(KB,512)); fc=c2
    relief(B,b,AR,tb([(p,[]) for p,_ in polys(fc['sil']&Kb,close=4,open_=2,amin=900,eps=2.2)]),zb,5,10,0,6,0,step=12,out=(0,0,-1),wt=aw)
    armor(B,b,fc,Kb,zb,aw,GD,AR,out=(0,0,-1),tf=tb,h=(9,17),bev=(12,11),amin=(80,70),red=GM,th=62,off=(2,4))
    # 横から見た金具
    KS=reg([(475,330),(540,266),(604,266),(640,290),(700,315),(690,370),(712,430),(640,430),(600,490),(560,430),(480,400),(440,390)]); m1=lambda P:[([(455-x,y) for x,y in O],[[(455-x,y) for x,y in h] for h in H_]) for O,H_ in P]
    relief(B,b,AR,m1([(p,[]) for p,_ in polys(c1['sil']&KS,close=4,open_=2,amin=900,eps=2.2)]),zs,5,10,0,6,0,step=12,out=(sd,0,0),wt=aw)
    armor(B,b,c1,KS,zs,aw,GD,AR,out=(sd,0,0),tf=m1,h=(8,16),bev=(12,11),amin=(90,90),th=62,off=(2,4))
    HS=[(222,300),(250,240),(252,160),(262,160),(300,232),(345,262),(330,300)]; blade_horn(B,b,GD,c0,reg(HS if sd<0 else mirP(HS)),-112,aw,30,30,-.05)
    B.blob(b,AR,(X+sd*212,372,zc_),(98,88,98),-.10,None,22,14); B.WT[len(B.P)-1]=aw(B.P[-1][2]); k1=len(B.P); o=lambda a,y,z:(X+sd*a,y,z)
    for a0,y0,z0,a1,y1,z1,r,m in ((300,320,-130,350,296,-190,24,AR),(310,370,-140,360,412,-200,24,GD),(250,310,-215,290,290,-282,26,AR),(240,370,-215,270,412,-272,24,GD),(236,440,-108,262,500,-108,22,GD)): B.spike(b,m,o(a0,y0,z0),o(a1,y1,z1),r,4,.06)
    fix(B,b,k1)
# ==== 毛皮 ====
yf=lambda d:I(d,[20,60,100,140,180],[238,226,226,232,246])
collar(B,'r_furD',0,[
 (96,180,170,150,lambda d:yf(d)+110+I(d,[96,130,180],[-40,30,96]),104,30,-.08,.9,21),(100,180,176,146,lambda d:yf(d)+66+I(d,[96,130,180],[-20,24,74]),104,30,-.03,.75,21),
 (32,176,158,136,lambda d:yf(d)+52+I(d,[90,130,180],[0,8,40]),96,32,-.04,.72,20),(24,178,148,122,lambda d:yf(d)+16,96,34,.05,.42,20),(26,180,130,104,lambda d:yf(d)-10,88,30,.13,.18,18),(28,180,106,84,lambda d:yf(d)-22,74,26,.20,.0,17),(34,180,84,64,lambda d:yf(d)-20,50,20,.06,-.15,13)])
C=Clay(X); C.ell('chest',(0,296,-70),(150,56,120),m=0,k=20); C.ell('chest',(0,350,-150),(130,76,66),m=0,k=24); C.ell('chest',(0,250,60),(74,90,120),m=0,k=16,op='-'); v,f,c=C.mesh(5,5000); B.put('chest','r_furD',v,f,[(1.,.30+.1*float(c[i]),.5) for i in range(len(v))],True,w1('chest')(v))
print('毛皮まで',len(B.P))
# ==== かぶと ====
k0=len(B.P); C=Clay(X); C.ell('head',(0,196,-8),(54,57,70),m=0,k=18); C.cap('head',(0,190,20),(0,236,46),54,14,m=0,k=16); C.cap('head',(30,205,-30),(34,250,-20),34,26,k=14); C.ell('head',(0,254,54),(36,30,40),m=0,k=8,op='-')
v,f,c=C.mesh(2.4,16000); B.put('head',AR,v,f,[(1.,.5+.16*float(c[i]),nz(*v[i],.05)) for i in range(len(v))],True,w1('head')(v)); B.blob('head','r_night',(X,238,14),(30,26,36),-.3)
fF=lambda x,y:V((x,y,I(y,[60,110,150,190,220,255],[58,62,74,82,78,62])-I(y,[60,150,220,255],[10,42,46,30])*min(1.4,abs(x-X)/62)**1.7))
F0=reg([(500,55),(524,55),(530,110),(560,120),(590,170),(592,205),(512,268),(432,205),(434,170),(464,120),(494,110)])
relief(B,'head',AR,polys(c0['V'].astype(int)*0+1>0 if 0 else (c0['V']>46)&F0&c0['sil']&~c0['gold']&~c0['red'],close=2,amin=60,hole=60),fF,6,7,0,4,.05,step=6,wt=w1('head')); chisel(B,'head',GD,polys(c0['gold']&F0,close=1,amin=40,hole=16,eps=1.5),fF,13,12,3,6,0,7,wt=w1('head'))
rd=polys(c0['red']&reg([(425,170),(600,170),(600,215),(512,262),(425,215)]),close=2,amin=30,eps=1.2); glowline(B,'head',rd,lambda x,y:fF(x,y)+V((0,0,7)),(1.,.08,.12),3,0,6,wt=w1('head'))
B.pyr('head',GD,[(504,112),(494,98),(506,92),(512,62),(518,92),(530,98),(520,112),(522,150),(502,150)],62,(512,100,11))
for sd in (-1,1):      # 角(絵の輪郭。ななめに広がる)
    HN=reg([(395,0),(490,0),(490,60),(478,130),(470,205),(440,215),(410,212),(388,150)] if sd<0 else mirP([(395,0),(490,0),(490,60),(478,130),(470,205),(440,215),(410,212),(388,150)]))&c0['sil']&(c0['V']<400)&~F0
    P=[(p,[]) for p,_ in polys(HN,close=2,amin=900,eps=1.3)]; fh=lambda x,y,sg,sd=sd:V((x,y,-6-(abs(x-X)-50)*1.0+sg*1))
    for sg in (1,-1): chisel(B,'head',AR,P,lambda x,y,sg=sg:fh(x,y,sg),13,16,0,1,.06,8,(-sd*sg*.7,0,sg),w1('head'))
eh=lambda k:(lambda x,y:V((x,y,-8+k*71*sqrt(max(0,1-((x-X)/57)**2-((y-196)/62)**2)))))
armor(B,'head',c2,reg([(436,118),(500,104),(524,104),(588,118),(584,222),(440,222)]),eh(-1),w1('head'),GD,AR,out=(0,0,-1),tf=tb,h=(5,8),bev=(7,7),th=48,step=(7,6))
for sd in (-1,1): armor(B,'head',c1,reg([(405,140),(545,150),(548,235),(470,262),(404,225)]),lambda z,y,sd=sd:V((X+sd*54*sqrt(max(.04,1-((z+8)/76)**2-((y-196)/68)**2)),y,z)),w1('head'),GD,AR,out=(sd,0,0),tf=m1z,h=(5,9),bev=(7,7),th=48,step=(7,6),red='r_gemR')
def rid(d): a=radians(d); return lambda t:(X+sin(a)*56*sin(t),196-59*cos(t),-8+cos(a)*72*sin(t))
for d in (180,): r_=rid(d); B.rod('head',AR,[r_(t) for t in np.linspace(.15,1.75,9)],[(4.5,4.5)]*9,.14,6,2)
for y in (238,): B.rod('head',AR,cat([(X+sin(radians(d))*(52 if y<180 else 56 if y<220 else 46),y+10*cos(radians(d)*2),-8+cos(radians(d))*(66 if y<180 else 72 if y<220 else 62)) for d in range(95,266,15)],20),[(4.5,4.)]*21,.10,6,1)
B.pyr('head',AR,[(500,120),(512,54),(524,120),(512,150)],-20,(512,112,12)); fix(B,'head',k0)
# ==== マント ====
yy,xx=np.mgrid[0:1536,0:1024]; S0=c0['sil']; S2=c2['sil']
def lab(c):
    L=np.full(c['V'].shape,3,np.uint8); V_=cv2.medianBlur(c['V'].astype(np.uint8),9).astype(int); L[V_>44]=6; L[V_>66]=1; r=cv2.medianBlur(((((c['H']>=322)|(c['H']<=10))&(c['S']>88)&(c['V']>38)).astype(np.uint8)),7)>0; L[r]=5; L[r&(V_>112)]=2; return cv2.medianBlur(L,11)
L0,L2=lab(c0),lab(c2); CM={1:(CO,.10),6:(CO,-.02),3:(CO,-.14),2:('r_crim',.06),5:('r_crim',-.20)}
arm=both([(330,430),(400,430),(350,560),(345,640),(305,740),(302,930),(210,930),(208,640),(236,560),(290,500)]); bodyM=both([(395,250),(512,250),(512,830),(440,850),(470,1000),(470,1170),(430,1310),(430,1500),(250,1500),(262,1440),(300,1390),(300,1270),(330,1200),(322,980),(310,860),(290,800),(255,790),(330,690),(372,570),(420,560),(420,470),(386,400)])
pau=both([(255,160),(410,160),(410,350),(392,372),(330,372),(290,404),(230,440),(155,470),(140,400)]); chrm=both([(286,760),(440,760),(440,975),(286,960)])
hole=cv2.dilate((arm|bodyM).astype(np.uint8),np.ones((3,3)))>0; base0=S0&~pau&(yy>330)&(yy<1470); base=base0&~hole
flap=both([(400,345),(400,372),(330,520),(262,640),(200,760),(140,900),(104,1010),(80,1180),(118,1330),(160,1450),(0,1450),(0,700),(60,640),(120,560),(150,440),(300,350)])
inn=(base|(hole&(yy>400)&(yy<960+60*np.abs(np.sin(xx*.045))+20*np.sin(xx*.11))&(abs(xx-X)<330)))&~(flap&~hole)&(yy>400); inn=cv2.morphologyEx(inn.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0; L0i=np.where(hole|chrm,5,L0)
CZ=lambda y:I(y,[350,560,900,1400],[-70,-100,-140,-150]); RZ=lambda y:I(y,[350,520,700,900,1200,1450],[130,155,165,205,265,275])
_a=rowmax(base0,lambda x:x-X,None,50); armB=reg([(170,520),(345,520),(320,640),(280,700),(255,930),(160,930)]); armB|=np.fliplr(np.roll(armB,0,1)); legB=reg([(268,1010),(425,1010),(425,1260),(440,1535),(230,1535),(290,1330),(280,1180)]); legB|=np.fliplr(legB)
tee=reg([(262,980),(432,980),(432,1130),(418,1190),(404,1110),(388,1240),(362,1120),(340,1210),(318,1100),(296,1180),(280,1080)]); tee|=np.fliplr(tee)
bm=((S2&~armB&~legB)|(armB&(yy<935))|tee)&(yy>370)&(yy<1470); _b=rowmax(S2&(yy>370)&(yy<1470),lambda x:(x-512)/1.022,None,50); RXf=lambda y:max(190,float(_a[int(min(1535,max(0,y)))])); RXb=lambda y:max(190,float(_b[int(min(1535,max(0,(y-8)*1.022+5)))]))
padB=reg([(110,120),(368,120),(368,390),(300,385),(232,430),(110,470)]); padB|=np.fliplr(padB); bm&=~(padB&(yy<470)); bm|=(abs(xx-512)<165)&(yy>300)&(yy<520); L2=folds(np.where((L2==1)&(yy<560),6,L2).astype(np.uint8),armB|tee|legB,(3,6,6))
front=lambda y:I(y,[340,440,560,680,800,1000],[18,16,-18,-128,-150,-160])
c1c=c1['sil']&(c1['V']<190)&(np.arange(1024)[None]>588)&(yy>400)&(yy<1230+70*np.sin(xx*.075)+40*np.sin(xx*.19)); L1=lab(c1)
B.cape_=cape(B,n_,(c1c,L1,455),(inn,flap&base&~hole),L0i,bm,L2,CM,tb,Xb,Yb,CZ,RZ,RXf,RXb,front,(CO,-.06),(CO,-.02),top=(420,560))
print('マントまで',len(B.P))
if not __import__('os').environ.get('NOSW'): sword(B,'dksword',(505,215,95,318),.70,(280,575),(470,1500),'r_pltS',GD,'red',(500,408,24,50),GM,wid=170,side=1,core=(34,.95))
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
B.finish_ao(56); B.save3('/home/claude/game/out/b_dknight.glb' if not __import__('os').environ.get('NOSW') else '/tmp/ns.glb')
