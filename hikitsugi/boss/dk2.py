# 闇の騎士 第2形態(大剣)
from dkc import *
n_='dknight2'; B=Boss3(238,CX,1448); X=CX; c0,c1,c2=[cl(n_,i) for i in (0,1,2)]; tb,Xb,Yb=back(1.086,45,512,110)
AR,GD,CO='r_dkD','r_brzV','r_dkC'; GM='r_gemV'; KS_=1.104; Zs=lambda x:(455-x)/KS_; Ys=lambda y:(y-28)/KS_+110
m1z=lambda P:[([(Zs(x),Ys(y)) for x,y in O],[[(Zs(x),Ys(y)) for x,y in h] for h in H_]) for O,H_ in P]
BN=[('hips',None,(X,690,5)),('belly','hips',(X,590,2)),('chest','belly',(X,490,-5)),('neck','chest',(X,325,-20)),('head','neck',(X,292,-6)),('jaw','head',(X,275,20)),
 ('lcF1','hips',(X,640,112)),('lcF2','lcF1',(X,810,124)),('lcF3','lcF2',(X,980,130)),('lcF4','lcF3',(X,1140,132)),
 ('lcB1','chest',(X,470,-180)),('lcB2','lcB1',(X,710,-290)),('lcB3','lcB2',(X,940,-370)),('lcB4','lcB3',(X,1170,-410))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(60,355,-10)),('arm'+s,'clav'+s,q(205,375,-75)),('fore'+s,'arm'+s,q(222,600,-68)),('hand'+s,'fore'+s,q(268,800,-36)),
     *[(f'f{i}a{s}','hand'+s,q(276,852,z-16)) for i,z in ((1,27),(2,9),(3,-9),(4,-26))],*[(f'f{i}b{s}',f'f{i}a{s}',q(274,888,z-14)) for i,z in ((1,27),(2,9),(3,-9),(4,-26))],('tha'+s,'hand'+s,q(246,818,6)),('thb'+s,'tha'+s,q(234,844,18)),
     ('leg'+s,'hips',q(82,715,8)),('shin'+s,'leg'+s,q(146,1000,14)),('foot'+s,'shin'+s,q(160,1258,-28)),('toe'+s,'foot'+s,q(190,1390,60)),('sk'+s,'hips',q(150,670,20)),
     ('skC1'+s,'clav'+s,q(225,460,-70)),('skC2'+s,'skC1'+s,q(330,700,-130)),('skC3'+s,'skC2'+s,q(410,930,-150)),('skC4'+s,'skC3'+s,q(460,1160,-160)),
     ('skB1'+s,'chest',q(140,460,-150)),('skB2'+s,'skB1'+s,q(210,700,-250)),('skB3'+s,'skB2'+s,q(290,930,-320)),('skB4'+s,'skB3'+s,q(340,1160,-360)),
     ('chA'+s,'hips',q(118,740,70)),('chB'+s,'chA'+s,q(72,860,92))]
BN.append(('weapon','handR',(X-272,866,-14)))
for b,p,c in BN: B.bone(b,p,c)
B.rimt=.12; ix={n:i for i,n in enumerate(B.order)}; EY=np.eye(len(B.order)); w1=lambda b:W_(B,b)
C=Clay(X)
C.ell('chest',(0,425,2),(108,112,80),m=0,k=20); C.ell('chest',(56,400,30),(58,50,40),k=26); C.ell('belly',(0,560,6),(90,110,72),m=0,k=24); C.ell('hips',(0,670,8),(118,74,82),m=0,k=22)
C.cap('neck',(0,345,-30),(0,285,-14),44,40,m=0,k=14); C.cap('clav*',(60,355,-20),(190,375,-72),50,54,k=22)
C.cap('leg*',(88,735,6),(140,970,14),74,57,k=20); C.ell('shin*',(146,1000,32),(56,56,52),k=12); C.cap('shin*',(148,1030,-6),(158,1248,-28),52,41,k=16); C.ell('shin*',(154,1075,-36),(47,88,50),k=18)
C.cap('foot*',(160,1262,-28),(162,1392,-36),48,52,k=14); C.cap('foot*',(166,1412,-46),(176,1418,36),38,38,k=14); C.cap('toe*',(184,1394,44),(214,1434,146),48,10,k=14)
C.cap('arm*',(205,380,-75),(224,590,-68),52,44,k=16); C.ell('arm*',(224,602,-70),(45,41,47),k=10); C.cap('fore*',(232,625,-68),(266,790,-38),49,37,k=14); C.ell('fore*',(240,670,-70),(47,62,49),k=14)
C.ell('hand*',(272,828,-18),(25,42,40),k=10); C.ell('foot*',(180,1490,30),(200,42,280),k=3,op='-'); clay(B,C,AR,3.3,60000); BD=len(B.P)-1
rx=lambda y:I(y,[310,360,470,560,610,680,780,900],[106,120,110,104,180,232,262,268]); rz=lambda y:I(y,[310,360,450,560,620,720,850],[78,98,94,86,100,108,104]); cz=lambda y:I(y,[310,450,560,700],[-14,-2,4,6])
fT=cyl(lambda y:X,rx,cz,rz,2.4); tw=lambda P:B.cw(['chest','belly','hips'],[float(np.interp(p.y,[470,540,580,650],[0,1,1,2])) for p in P])
T=both([(512,305),(470,320),(430,350),(405,400),(400,470),(420,500),(440,560),(420,640),(512,640)])
armor(B,'chest',c0,T,fT,tw,GD,AR,h=(9,14),bev=(9,8),amin=(45,45),th=50,step=(8,7))
vg=polys(c0['vio']&both([(512,430),(470,430),(455,500),(440,560),(470,580),(512,540)]),close=1,amin=40,eps=1.4); glowline(B,'chest',vg,lambda x,y:fT(x,y)+V((0,0,9)),(.56,.16,.95),3,0,7,wt=tw)
k0=len(B.P); gem(B,'chest',GM,X,378,104,21,36,17); fix(B,'chest',k0); k0=len(B.P); gem(B,'hips',GM,X,588,118,19,31,17); fix(B,'hips',k0)
for sd in (-1,1):
    P=[(X+sd*18,306),(X+sd*44,262),(X+sd*62,282),(X+sd*70,340),(X+sd*36,362),(X+sd*10,342)]; chisel(B,'neck',AR,[(P if sd<0 else P[::-1],[])],lambda x,y:V((x,y,62-abs(x-X)*.55)),6,8,0,5,.05,9,wt=w1('chest')); chisel(B,'neck',GD,[([(X+sd*44,258),(X+sd*64,282),(X+sd*72,342),(X+sd*62,342),(X+sd*53,288),(X+sd*40,270)][::-sd],[])],lambda x,y:V((x,y,64-abs(x-X)*.55)),7,8,2,3,0,7,wt=w1('chest'))
# 背中の鎧(後ろの絵)
fbt=lambda x,y:V((x,y,-20-72*max(0,1-min(1,abs((x-X)/122))**2.4)**.5)); BK=reg([(400,270),(622,270),(622,410),(560,520),(512,570),(462,520),(402,410)]); C_=polys(BK,amin=100); relief(B,'chest',AR,tb([(p,[]) for p,_ in C_]),fbt,4,8,0,4,0,step=14,out=(0,0,-1),wt=tw)
armor(B,'chest',c2,BK&(np.arange(1536)[:,None]>290),fbt,tw,GD,AR,out=(0,0,-1),tf=tb,h=(9,16),bev=(9,9),amin=(45,45),th=48,step=(8,7),off=(4,6))
for i in range(8):
    y=460+i*30; B.sheet('belly' if y>530 else 'chest',AR,lambda u,v,y=y:(V((X+sin((u-.5)*2.4)*108,y+27*v+13*(1-abs(2*u-1)),-2-cos((u-.5)*2.4)*(82+6*v))),V((sin((u-.5)*2.4),0,-cos((u-.5)*2.4)))),14,3,5,.16,3,.0); B.WT[len(B.P)-1]=tw(B.P[-1][2])
sw=lambda P:np.stack([(lambda t,s:EY[ix['hips']]*(1-t)+t*(.5*EY[ix['sk'+s]]+.5*EY[ix['leg'+s]]))(sst(690,860,p.y)*sst(20,90,abs(p.x-X)),'R' if p.x<X else 'L') for p in P])
# ==== 腰の金具とさげ板 ====
bw=reg([(512,520),(440,520),(400,540),(330,540),(300,600),(270,680),(262,800),(280,960),(330,900),(400,840),(410,760),(396,700),(440,640),(480,680),(512,710)],[(512,520),(584,520),(624,540),(700,540),(730,600),(760,700),(745,860),(700,800),(690,900),(640,840),(624,760),(628,700),(584,640),(544,680),(512,710)])
armor(B,'hips',c0,bw,lambda x,y:fT(x,y)+V((0,0,7)),sw,GD,AR,h=(8,17),bev=(9,10),amin=(80,70),hole=(99999,50),th=50)
k0=len(B.P); [gem(B,'sk'+s,GM,x,y,fT(x,y).z+20,15,30,13,(sd*.5,0,1)) for s,x,y,sd in (('R',331,722,-1),('L',684,692,1))]; fix(B,None,k0)
for sd,s in ((-1,'R'),(1,'L')):
    for a0,a1,y0,y1,k in ((42,100,600,715,0),(88,150,600,715,5),(50,104,690,850,10),(94,156,690,850,14)):
        def pl(u,v,sd=sd,a0=a0,a1=a1,y0=y0,y1=y1,k=k): a=radians(a0+(a1-a0)*u); y=y0+(y1-y0)*v+50*v*(1-abs(2*u-1)); r=1+.16*v; return V((X+sd*sin(a)*(132+k)*r,y,6+cos(a)*(94+k)*r)),V((sd*sin(a),0,cos(a)))
        B.sheet('hips',AR,pl,14,7,5,.10,4,.03,True); B.WT[len(B.P)-1]=sw(B.P[-1][2])
        def pg(u,v,pl=pl): p,n=pl(u,.9+.13*v); return p+n*4,n
        B.sheet('hips',GD,pg,16,2,6,0,0,.0,True); B.WT[len(B.P)-1]=sw(B.P[-1][2])
    k0=len(B.P); o=lambda a,y,z:(X+sd*a,y,z); chainlink(B,'chA'+s,[o(116,706,104),o(116,760,108),o(96,816,110),o(68,860,112)],6.5,2.2,GD); fix(B,'chA'+s,k0); k0=len(B.P); B.pyr('chB'+s,GD,[(X+sd*68-9,884),(X+sd*68,856),(X+sd*68+9,884),(X+sd*68,926)],110,(X+sd*68,886,8)); fix(B,'chB'+s,k0)
# ==== 前だれ ====
fF_=lambda x,y:V((x,y,I(y,[600,700,900,1290],[114,124,134,136])-((x-X)/64)**2*8+4*sin((x-X)*.10)*sst(720,950,y))); tab=lambda P:B.cw(['lcF1','lcF2','lcF3','lcF4'],[float(np.interp(p.y,[640,810,980,1140],[0,1,2,3])) for p in P])
TB=reg([(462,600),(566,600),(570,880),(576,1000),(540,1000),(538,1090),(562,1130),(552,1190),(512,1300),(470,1190),(446,1130),(462,1080)]); V0=c0['V']; Lt=np.full(V0.shape,3,np.uint8); Lt[(c0['S']>50)&(V0>62)]=6; Lt[(c0['S']>80)&(V0>100)&~c0['gold']]=1; Lt=cv2.medianBlur(Lt,11)
card(B,'lcF1',TB&c0['sil'],Lt,{3:('r_vio',-.34),6:('r_vio',-.24),1:('r_vio',-.10)},fF_,tab,step=13,es=9,back=(CO,-.05))
chisel(B,'lcF1',GD,polys(c0['gold']&cv2.dilate(TB.astype(np.uint8),np.ones((5,5))).astype(bool)&(np.arange(1536)[:,None]>690),close=2,amin=50,hole=40,eps=1.6),fF_,8,10,2,3,0,8,wt=tab)
for sd,s in ((-1,'R'),(1,'L')):    # わきの紫の布
    for P in ([(X+sd*52,640),(X+sd*96,640),(X+sd*92,690),(X+sd*76,742),(X+sd*60,700)],[(X+sd*106,740),(X+sd*132,800),(X+sd*140,880),(X+sd*136,960),(X+sd*112,880)]): chisel(B,'sk'+s,'r_vio',[(P[::-sd],[])],lambda x,y:fT(x,y)+V((0,0,-6)),4,20,0,3,-.06,14,wt=sw)
# ==== 脚 ====
lxf=lambda y:I(y,[750,1000,1255,1440],[112,150,160,188]); lr=lambda y:I(y,[750,850,940,1000,1060,1160,1255,1340,1440],[78,74,67,68,58,50,52,58,62]); lz=lambda y:I(y,[750,940,1000,1060,1245,1340,1440],[8,14,28,4,-22,0,60])
def leg(sd): return lambda x,y:V((x,y,lz(y)+lr(y)*max(0,1-min(1,abs(((x-X)*sd-lxf(y))/(lr(y)*1.45)))**2.2)**.5))
def legb(sd): return lambda x,y:V((x,y,I(y,[750,940,1065,1245,1440],[0,-4,-34,-36,-60])-I(y,[750,940,1065,1245,1440],[70,56,56,48,44])*max(0,1-min(1,abs(((x-X)*sd-lxf(y))/(lr(y)*1.4)))**2.2)**.5))
def legw(s): return lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[940,990,1225,1272,1385,1415],[0,1,1,2,2,2.7])) for p in P])
KL=len(B.P); ftz=lambda y:I(y,[1240,1290,1345,1400,1448],[34,46,66,106,146])
for sd,s in ((-1,'R'),(1,'L')):
    g=lambda P:reg(P if sd<0 else mirP(P)); fl=leg(sd); lw=legw(s)
    armor(B,'leg'+s,c0,g([(320,840),(445,840),(445,960),(330,960)]),fl,lw,GD,AR,h=(7,10),bev=(9,8),th=48)
    armor(B,'shin'+s,c0,g([(300,1070),(425,1070),(430,1230),(300,1230)]),fl,lw,GD,AR,h=(7,11),bev=(9,8),th=46)
    ff=lambda x,y,sd=sd:V((x,y,ftz(y)-I(y,[1240,1345,1445],[34,56,94])*(1-max(0,1-min(1,abs(((x-X)*sd-I(y,[1240,1345,1445],[160,168,204]))/I(y,[1240,1345,1445],[86,88,84])))**2)**.5)))
    armor(B,'foot'+s,c0,g([(280,1205),(415,1205),(420,1330),(395,1420),(390,1455),(245,1455),(255,1400),(300,1330)]),ff,lw,GD,AR,h=(8,13),bev=(9,8),th=48)
    armor(B,'shin'+s,c0,g([(300,905),(465,905),(455,1090),(360,1150),(300,1090)]),lambda x,y,fl=fl:fl(x,y)+V((0,0,12)),lw,GD,AR,h=(8,18),bev=(9,11),th=48,hole=(99999,40))
    k1=len(B.P); gx=362 if sd<0 else 650; p=fl(gx,1004); gem(B,'shin'+s,GM,gx,1004,p.z+28,23,38,18); fix(B,'shin'+s,k1)
    LB=[(262,1000),(442,1000),(430,1250),(396,1470),(330,1490),(306,1470),(300,1330),(280,1180)]; lbR=reg(LB if sd>0 else mirP(LB,512))
    armor(B,'shin'+s,c2,lbR,legb(sd),lw,GD,AR,out=(0,0,-1),tf=tb,h=(7,12),bev=(9,9),amin=(80,70),th=48); k1=len(B.P); gb=393 if sd>0 else 619; xx_,yy_=Xb(gb),Yb(1142); gem(B,'shin'+s,GM,xx_,yy_,legb(sd)(xx_,yy_).z-16,17,30,13,(0,0,-1))
    o=lambda a,y,z:(X+sd*a,y,z)
    for bn,a0,y0,z0,a1,y1,z1,r in (('foot',206,1270,-44,236,1230,-70,14),('foot',212,1330,-44,238,1296,-76,14),('foot',118,1270,-44,92,1236,-68,13),('foot',160,1370,-84,160,1336,-116,15),('shin',200,1010,-16,238,966,-52,18),('shin',88,1010,-16,60,966,-50,15),('foot',170,1245,28,170,1208,56,15)): B.spike(bn+s,GD,o(a0,y0,z0),o(a1,y1,z1),r,4,.0)
    fix(B,None,k1)
    fs=lambda z,y,sd=sd:V((X+sd*(lxf(y)+lr(y)*.98*max(.0,1-min(1,abs((z-lz(min(y,1265))+I(y,[940,1065,1265],[0,22,6]))/(lr(y)*1.45)))**2.2)**.5),y,z))
    armor(B,'leg'+s,c1,reg([(375,800),(530,800),(530,960),(385,960)]),fs,lw,GD,AR,out=(sd,0,0),tf=m1z,h=(6,10),bev=(9,8),th=48); armor(B,'shin'+s,c1,reg([(365,940),(500,930),(555,1160),(555,1290),(430,1290),(420,1200),(375,1110)]),fs,lw,GD,AR,out=(sd,0,0),tf=m1z,h=(7,14),bev=(9,10),th=48,hole=(99999,40))
    ffs=lambda z,y,sd=sd:V((X+sd*(I(y,[1240,1345,1440],[212,216,226])+I(z,[-110,0,130],[-22,4,-14])),y,z)); armor(B,'foot'+s,c1,reg([(400,1280),(540,1280),(538,1500),(300,1500),(320,1440)]),ffs,lw,GD,AR,out=(sd,0,0),tf=m1z,h=(8,13),bev=(9,9),th=48)
    ft=lambda z,y,sd=sd:V((X+sd*(rx(min(y,555))*.94)*max(0,1-min(1,abs((z-2)/104))**2.4)**.5,y,z)); armor(B,'chest',c1,reg([(385,300),(500,300),(505,540),(385,540)]),ft,tw,GD,AR,out=(sd,0,0),tf=m1z,h=(7,12),bev=(9,9),th=48)
    fh_=lambda z,y,sd=sd:V((X+sd*(I(y,[560,650,800,900],[128,156,176,182]))*max(0,1-min(1,abs((z-6)/118))**2.6)**.4,y,z)); armor(B,'hips',c1,reg([(385,520),(540,520),(560,900),(480,900),(385,820)]),fh_,sw,GD,AR,out=(sd,0,0),tf=m1z,h=(8,15),bev=(9,10),th=48)
snap(B,KL,BD); snap(B,KL,BD,24)
# ==== 腕 ====
for sd,s in ((-1,'R'),(1,'L')):
    aw=lambda P,s=s:B.cw(['arm'+s,'fore'+s,'hand'+s],[float(np.interp(p.y,[570,628,775,825],[0,1,1,2])) for p in P])
    ax_=lambda y:I(y,[400,585,700,805,900],[208,224,248,270,274]); ar=lambda y:I(y,[400,585,665,790,860],[54,49,53,41,31]); az=lambda y:I(y,[400,585,700,805,860],[-75,-70,-58,-34,-18])
    fa=lambda x,y,k=1,sd=sd:V((x,y,az(y)+k*ar(y)*max(0,1-min(1,abs(((x-X)*sd-ax_(y))/(ar(y)*1.45)))**2.2)**.5))
    A0=[(270,560),(330,570),(320,640),(300,740),(285,830),(195,830),(195,680),(215,600)]; g=reg(A0 if sd<0 else mirP(A0)); armor(B,'fore'+s,c0,g,fa,aw,GD,AR,h=(8,13),bev=(9,8),amin=(60,50),th=48)
    A2=[(265,560),(345,560),(320,660),(300,740),(285,820),(200,820),(200,700)]; g=reg(A2 if sd>0 else mirP(A2,512)); armor(B,'fore'+s,c2,g,lambda x,y,fa=fa:fa(x,y,-1),aw,GD,AR,out=(0,0,-1),tf=tb,h=(8,13),bev=(9,8),amin=(60,50),th=46)
    fas=lambda z,y,sd=sd:V((X+sd*(ax_(y)+ar(y)*max(0,1-min(1,abs((z-az(y))/(ar(y)*1.4)))**2.2)**.5),y,z)); armor(B,'fore'+s,c1,reg([(500,560),(570,560),(570,640),(540,740),(520,790),(440,790),(470,680)]),fas,aw,GD,AR,out=(sd,0,0),tf=m1z,h=(8,12),bev=(9,8),th=46)
    fingers(B,s,sd,AR,(276,852,-16),1.,8.4); k1=len(B.P); o=lambda a,y,z:(X+sd*a,y,z)
    for a0,y0,z0,a1,y1,z1,r in ((266,615,-72,308,580,-100,16),(290,775,-42,322,744,-58,14),(292,795,-54,326,790,-84,14),(292,700,-56,322,672,-70,13)): B.spike('fore'+s,GD,o(a0,y0,z0),o(a1,y1,z1),r,4,.0)
    fix(B,None,k1)
    for i in range(3): B.sheet('hand'+s,AR,lambda u,v,i=i,sd=sd:(V((X+sd*(296+4*sin(pi*u)+2*v),802+i*17+20*v,-16+(u-.5)*(70-8*i))),V((sd,0,(u-.5)*1.6))),6,2,5,.2,2,.04); fix(B,'hand'+s,len(B.P)-1)
print('手足まで',len(B.P))
# ==== 肩当て ====
for sd,s in ((-1,'R'),(1,'L')):
    b='clav'+s; aw=lambda P,s=s:np.stack([EY[ix['clav'+s]]*(1-t)+EY[ix['arm'+s]]*t for t in [.75*sst(355,475,p.y) for p in P]]); cx=X+sd*222; zc_=-92
    KL=[(238,292),(290,282),(345,290),(400,340),(405,375),(380,392),(320,400),(260,450),(200,480),(160,470),(175,340),(230,330)]; KR=[(740,282),(790,292),(792,320),(850,345),(862,400),(865,465),(820,480),(760,450),(700,400),(640,385),(630,360),(690,300)]
    Kp=reg(KL if sd<0 else KR); fz=ellz(cx-sd*20,375,zc_-22,205,235,142); zb=ellz(cx-sd*20,375,zc_+22,205,235,-142)
    relief(B,b,AR,[(p,[]) for p,_ in polys(c0['sil']&Kp&(np.arange(1536)[:,None]>290),close=4,open_=2,amin=900,eps=2.2)],fz,5,10,0,6,0,step=12,wt=aw)
    armor(B,b,c0,Kp&~reg([(500,0),(530,0),(530,1500),(500,1500)]),fz,aw,GD,AR,h=(9,20),bev=(12,13),amin=(80,70),th=56,off=(2,4)); k1=len(B.P); gx,gy=(274,355) if sd<0 else (750,350); gem(B,b,GM,gx,gy,fz(gx,gy).z+20,17,32,15,(sd*.25,0,1)); fix(B,b,k1)
    KB=[(236,242),(330,240),(405,290),(400,340),(340,390),(260,410),(200,450),(135,430),(180,290),(235,240)]; Kb=reg(KB if sd<0 else mirP(KB,512)); s2='R' if sd>0 else 'L'
    # 後ろの絵では左右が逆
    Kb=reg(mirP(KB,512) if sd<0 else KB)
    relief(B,b,AR,tb([(p,[]) for p,_ in polys(c2['sil']&Kb&(np.arange(1536)[:,None]>240),close=4,open_=2,amin=900,eps=2.2)]),zb,5,10,0,6,0,step=12,out=(0,0,-1),wt=aw)
    armor(B,b,c2,Kb,zb,aw,GD,AR,out=(0,0,-1),tf=tb,h=(9,20),bev=(12,13),amin=(80,70),th=56,off=(2,4)); k1=len(B.P); gx,gy=Xb(763 if sd<0 else 261),Yb(318); gem(B,b,GM,gx,gy,zb(gx,gy).z-20,15,28,14,(sd*.25,0,-1)); fix(B,b,k1)
    zs=lambda z,y:V((X+sd*(I(y,[180,270,320,420,480],[244,258,292,332,344])-58*((z-zc_)/120)**2),y,z)); KS=reg([(560,262),(602,262),(660,330),(700,430),(660,430),(600,400),(560,425),(520,400),(470,400),(430,330),(500,290),(545,240)])
    relief(B,b,AR,m1z([(p,[]) for p,_ in polys(c1['sil']&KS&(np.arange(1536)[:,None]>265),close=4,open_=2,amin=900,eps=2.2)]),zs,5,10,0,6,0,step=12,out=(sd,0,0),wt=aw); armor(B,b,c1,KS,zs,aw,GD,AR,out=(sd,0,0),tf=m1z,h=(8,18),bev=(12,13),amin=(90,90),th=56,off=(2,4))
    k1=len(B.P); p=zs(Zs(563),Ys(330)); gem(B,b,GM,p.x+sd*18,p.y,p.z,16,30,14,(sd,0,0)); B.blob(b,AR,(X+sd*212,402,zc_),(98,84,94),-.10,None,22,14)
    o=lambda a,y,z:(X+sd*a,y,z); HR=[(222,330),(236,250),(270,190),(310,140),(330,150),(306,215),(296,262),(320,300),(300,330)] if sd<0 else [(690,130),(720,140),(770,200),(800,270),(800,330),(720,330),(735,290),(745,240),(720,190)]; n0=len(B.P); blade_horn(B,b,GD,c0,reg(HR),zc_,None,28,30,-.03)
    for a0,y0,z0,a1,y1,z1,r in ((300,360,-120,352,340,-180,24),(310,410,-130,362,452,-190,24),(240,410,-190,268,452,-250,24)): B.spike(b,GD,o(a0,y0,z0),o(a1,y1,z1),r,4,.0)
    fix(B,b,k1)
k0=len(B.P)      # 胸のくさり
chainlink(B,'chest',[(X-96,352,84),(X-112,410,92),(X-136,452,78),(X-164,430,60),(X-176,392,44)],7,2.4,GD); chainlink(B,'chest',[(X+96,346,84),(X+106,420,96),(X+128,490,92),(X+180,538,74),(X+236,520,40),(X+256,468,10)],7,2.4,GD)
for x,y in ((X-134,452),(X+126,446)): B.pyr('chest',GD,[(x-8,y+24),(x,y),(x+8,y+24),(x,y+68)],92,(x,y+26,8))
fix(B,'chest',k0)
yf=lambda d:I(d,[20,60,100,140,180],[288,272,270,276,284])
collar(B,'r_furK',0,[(30,180,164,136,lambda d:yf(d)+I(d,[60,100],[66,30]),66,40,-.04,.7,17),(22,178,158,130,lambda d:yf(d)+I(d,[60,100],[44,20]),70,42,.0,.40,17),(20,180,140,114,lambda d:yf(d)+18,82,40,.06,.12,16),(20,180,116,92,lambda d:yf(d)+4,72,34,.10,-.12,15),(26,180,96,76,lambda d:yf(d)+2,56,26,.06,-.3,13)])
C=Clay(X); C.ell('chest',(0,346,-62),(146,48,112),m=0,k=20); C.ell('chest',(0,300,60),(74,90,120),m=0,k=16,op='-'); v,f,c=C.mesh(5,5000); B.put('chest','r_furK',v,f,[(1.,.36+.1*float(c[i]),.5) for i in range(len(v))],True,w1('chest')(v))
# ==== かぶと ====
k0=len(B.P); C=Clay(X); C.ell('head',(0,246,-6),(50,53,64),m=0,k=18); C.cap('head',(0,256,18),(0,294,40),46,13,m=0,k=16); C.cap('head',(27,268,-26),(31,306,-18),30,24,k=14); C.ell('head',(0,312,50),(32,26,36),m=0,k=8,op='-')
v,f,c=C.mesh(2.4,16000); B.put('head',AR,v,f,[(1.,.5+.16*float(c[i]),nz(*v[i],.05)) for i in range(len(v))],True,w1('head')(v)); B.blob('head','r_night',(X,296,12),(27,22,32),-.3)
fF=lambda x,y:V((x,y,I(y,[155,200,240,275,310],[56,60,72,74,58])-I(y,[155,240,275,310],[12,40,42,28])*min(1.4,abs(x-X)/58)**1.7)); F0=reg([(500,150),(524,150),(534,205),(556,200),(596,215),(590,260),(560,296),(512,312),(464,296),(434,260),(428,215),(468,200),(490,205)])
relief(B,'head',AR,polys((c0['V']>38)&F0&c0['sil']&~c0['gold'],close=2,amin=60,hole=60),fF,5,7,0,4,.0,step=6,wt=w1('head')); chisel(B,'head',GD,polys(c0['gold']&F0,close=1,amin=30,hole=16,eps=1.4),fF,13,11,3,6,0,6,wt=w1('head'))
for sd in (-1,1): glowline(B,'head',[([(X+sd*a,y) for a,y in ((5,292),(10,276),(28,264),(46,258),(34,274),(18,284))][::-sd],[])],lambda x,y:fF(x,y)+V((0,0,9)),(.66,.20,1.),3,0,6,wt=w1('head')); glowline(B,'head',[([(X+sd*a,y) for a,y in ((14,278),(28,268),(38,264),(28,274))][::-sd],[])],lambda x,y:fF(x,y)+V((0,0,12)),(.95,.78,1.),2,0,6,wt=w1('head'))
for sd in (-1,1):
    HP=[(440,105),(500,105),(500,180),(486,210),(472,262),(445,262),(438,220)]; HN=reg(HP if sd<0 else mirP(HP))&c0['sil']&~F0; fh=lambda x,y,sg:V((x,y,14-(abs(x-X)-34)*1.0+sg)); P=[(p,[]) for p,_ in polys(HN,close=2,amin=500,eps=1.3)]
    for sg in (1,-1): chisel(B,'head',AR,P,lambda x,y,sg=sg:fh(x,y,sg),11,13,0,1,.06,7,(-sd*sg*.7,0,sg),w1('head'))
    armor(B,'head',c1,reg([(385,110),(505,90),(520,160),(515,215),(440,250),(392,200)]),lambda z,y,sd=sd:V((X+sd*50*sqrt(max(.04,1-((z+6)/72)**2-((y-246)/60)**2)),y,z)),w1('head'),GD,AR,out=(sd,0,0),tf=m1z,h=(5,11),bev=(7,8),th=44,step=(7,6)); B.cone('head',GD,[(X+sd*50,252,10),(X+sd*62,232,-30),(X+sd*66,200,-74)],12,.0,6,.8)
armor(B,'head',c2,reg([(445,130),(500,110),(524,110),(580,130),(576,200),(448,200)]),lambda x,y:V((x,y,-6-66*sqrt(max(0,1-((x-X)/53)**2-((y-246)/58)**2)))),w1('head'),GD,AR,out=(0,0,-1),tf=tb,h=(5,9),bev=(7,7),th=44,step=(7,6)); fix(B,'head',k0)
# ==== マント ====
yy,xx=np.mgrid[0:1536,0:1024]; S0=c0['sil']; S2=c2['sil']
def lab(c):
    v=cv2.medianBlur(c['V'].astype(np.uint8),9).astype(int); vi=cv2.medianBlur(((c['H']>=245)&(c['H']<=300)&(c['S']>78)&(c['V']>44)).astype(np.uint8),9)>0; L=np.full(v.shape,3,np.uint8); L[v>42]=4; L[vi]=6; L[vi&(v>88)]=1; L[vi&(v>128)]=2; return cv2.medianBlur(L,11)
L0,L2=lab(c0),lab(c2); CM={3:(CO,-.14),4:(CO,.02),6:('r_vio',-.26),1:('r_vio',-.10),2:('r_vio',.06)}
arm=both([(330,560),(345,600),(330,680),(300,760),(285,930),(195,930),(188,800),(195,680),(215,600),(270,560)]); bodyM=both([(400,300),(512,300),(512,1300),(440,1150),(470,900),(470,1090),(425,1160),(420,1330),(395,1455),(245,1455),(255,1400),(290,1330),(300,1200),(300,900),(262,960),(262,680),(300,560),(400,520),(400,470)])
pau=both([(320,130),(420,300),(410,380),(330,410),(260,460),(150,490),(150,330),(230,320),(240,240)])
base0=S0&~pau&(yy>370)&(yy<1430); hole=cv2.dilate((arm|bodyM).astype(np.uint8),np.ones((3,3)))>0; base=base0&~hole
flap=both([(405,390),(405,460),(340,535),(250,640),(180,740),(130,830),(80,930),(0,930),(0,500),(150,460),(300,400)])
inn=(base|(hole&(yy>440)&(yy<1010+60*np.abs(np.sin(xx*.045))+20*np.sin(xx*.11))&((yy>585)|(abs(xx-X)>125))&(abs(xx-X)<330)))&~(flap&~hole)&(yy>440); inn=cv2.morphologyEx(inn.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0; L0i=np.where(hole,3,L0)
CZ=lambda y:I(y,[380,560,880,1380],[-64,-92,-126,-145]); RZ=lambda y:I(y,[380,470,620,800,1000,1400],[125,140,200,280,320,322])
_a=rowmax(base0,lambda x:x-X,None,50); armB=reg([(200,520),(345,520),(335,640),(300,740),(290,900),(195,900)]); armB|=np.fliplr(armB); legB=reg([(262,980),(442,980),(430,1250),(400,1535),(225,1535),(290,1330)]); legB|=np.fliplr(legB)
tee=reg([(262,950),(442,950),(442,1080),(424,1160),(410,1070),(392,1190),(364,1080),(342,1180),(318,1060),(296,1140),(280,1040)]); tee|=np.fliplr(tee); hipB=reg([(280,560),(395,560),(395,900),(300,900)]); hipB|=np.fliplr(hipB)
_b=rowmax(S2&(yy>370)&(yy<1470),lambda x:(x-512)/1.086,None,50); RXf=lambda y:max(190,float(_a[int(min(1535,max(0,y)))])); RXb=lambda y:max(190,float(_b[int(min(1535,max(0,(y-110)*1.086+45)))]))
padB=reg([(110,60),(400,60),(405,340),(340,395),(262,415),(190,470),(120,440)]); padB|=np.fliplr(padB); Vt=reg([(402,300),(622,300),(618,400),(560,505),(512,560),(464,505),(408,400)])
bm=((S2&~armB&~legB)|(armB&(yy<905))|(hipB)|tee)&~(padB&(yy<470))&~Vt&(yy>330)&(yy<1470)&(c2['V']<205)&((yy<1440)|(abs(xx-512)>250)); L2=np.where((yy<430)&(L2!=3),4,L2); ga=armB|legB|hipB|tee|Vt; ga=ga|((yy>330)&(yy<560)&S2&(abs(xx-512)<330)); L2=folds(L2,ga,(3,4,4),vy=(1010,6,1))
front=lambda y:I(y,[380,470,600,720,830,1000],[14,14,-6,-100,-140,-150])
c1c=c1['sil']&(c1['V']<215)&(xx>592)&(yy>380)&(yy<1290+70*np.sin(xx*.075)+40*np.sin(xx*.19)); L1=lab(c1); _cz,_rz,_rb=CZ,RZ,RXb
H1,W1=1536,1024; M1=cv2.warpAffine(c1c.astype(np.uint8),np.array([[1/KS_,0,455-455/KS_],[0,1/KS_,110-28/KS_]],np.float32),(W1,H1),flags=cv2.INTER_NEAREST)>0; Lw=cv2.warpAffine(L1,np.array([[1/KS_,0,455-455/KS_],[0,1/KS_,110-28/KS_]],np.float32),(W1,H1),flags=cv2.INTER_NEAREST); Lw[Lw==0]=3
cape(B,n_,(M1,Lw,455),(inn,flap&base&~hole),L0i,bm,L2,CM,tb,Xb,Yb,CZ,RZ,RXf,RXb,front,(CO,-.04),(CO,-.02),top=(450,580))
print('マントまで',len(B.P))
if not __import__('os').environ.get('NOSW'): sword(B,'dk2sword',(504,265,195,335),.80,(300,640),(545,1500),'r_steel',GD,'vio',(504,462,38,72),GM,wid=175,side=1,core=(34,.95))
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
B.finish_ao(56); B.save3('/home/claude/game/out/b_dknight2.glb' if not __import__('os').environ.get('NOSW') else '/tmp/ns.glb')
