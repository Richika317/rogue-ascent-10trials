# 骸骨王 第2形態(大剣)。px = 正面図の画素
from plate import *
_pl=polys
def polys(m,box=None,eps=2.3,**k): return _pl(m,box,eps=eps,**k)
CX=512; B=Boss3(262,CX,1517); X=CX; n_='skel2'
q3=lambda o,y,z,g:(X+o*g,y,z)
BN=[('hips',None,(X,690,0)),('belly','hips',(X,590,-15)),('chest','belly',(X,460,-15)),('neck','chest',(X,275,0)),('head','neck',(X,235,14)),('jaw','head',(X,215,40)),
 ('lcF1','hips',(X,660,135)),('lcF2','lcF1',(X,830,150)),('lcF3','lcF2',(X,1000,158)),('lcF4','lcF3',(X,1170,160)),
 ('lcB1','hips',(X,640,-105)),('lcB2','lcB1',(X,850,-165)),('lcB3','lcB2',(X,1060,-220)),('lcB4','lcB3',(X,1260,-250)),
 ('hairB1','head',(X,190,-60)),('hairB2','hairB1',(X,300,-130)),('hairB3','hairB2',(X,410,-190)),('hairB4','hairB3',(X,520,-240))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:q3(o,y,z,g)
    BN+=[('clav'+s,'chest',q(60,320,20)),('arm'+s,'clav'+s,q(238,335,-60)),('fore'+s,'arm'+s,q(250,566,-58)),('hand'+s,'fore'+s,q(326,846,-12)),
     *[(f'f{i}a{s}','hand'+s,q(338,890,z)) for i,z in ((1,26),(2,8),(3,-10),(4,-27))],*[(f'f{i}b{s}',f'f{i}a{s}',q(334,928,z)) for i,z in ((1,28),(2,9),(3,-10),(4,-28))],('tha'+s,'hand'+s,q(304,860,14)),('thb'+s,'tha'+s,q(284,902,30)),
     ('leg'+s,'hips',q(88,715,5)),('shin'+s,'leg'+s,q(160,985,22)),('foot'+s,'shin'+s,q(212,1300,-6)),('toe'+s,'foot'+s,q(262,1430,80)),('sk'+s,'hips',q(120,690,20)),
     ('skC1'+s,'chest',q(215,440,-95)),('skC2'+s,'skC1'+s,q(330,680,-85)),('skC3'+s,'skC2'+s,q(420,920,-75)),('skC4'+s,'skC3'+s,q(450,1140,-65)),
     ('skB1'+s,'chest',q(170,430,-150)),('skB2'+s,'skB1'+s,q(250,680,-250)),('skB3'+s,'skB2'+s,q(320,900,-340)),('skB4'+s,'skB3'+s,q(350,1120,-400)),
     ('skD1'+s,'hips',q(130,700,0)),('skD2'+s,'skD1'+s,q(190,900,0)),('skD3'+s,'skD2'+s,q(250,1100,-10)),('skD4'+s,'skD3'+s,q(290,1280,-20)),
     ('hairF1'+s,'head',q(52,170,40)),('hairF2'+s,'hairF1'+s,q(72,280,70)),('hairF3'+s,'hairF2'+s,q(90,390,100))]
BN.append(('weapon','handR',(X-318,902,2)))
for b,p,c in BN: B.bone(b,p,c)
ix={n:i for i,n in enumerate(B.order)}; EY=np.eye(len(B.order))
def W1(b,k0):
    for k in range(k0,len(B.P)): B.WT[k]=rigid(B,B.P[k][0] if b is None else b,len(B.P[k][2]))
GD='r_brzS'; GM='r_gemR'; F0=view(n_,0); c0=cls(F0); S0=sil(n_,0); S2=sil(n_,2); L0=clothL(n_,0); L2=clothL(n_,2); sh=L0.shape; gB=cls(view(n_,2))['gold']
CM={1:('r_char',.16),2:('r_crim',.08),3:('r_char',-.10),4:('r_char',.20),5:('r_crim',-.22),6:('r_char',.04)}
mir=lambda P:[([(2*CX-x,y) for x,y in O][::-1],[[(2*CX-x,y) for x,y in h][::-1] for h in H]) for O,H in P]
Mb=lambda y:(y-47)/.94+2; Mbx=lambda x:X-(x-514)/.94
def Zc(cx,cy,cz,rx,ry,rz): return lambda x,y:V((x,y,cz+rz*sqrt(max(0,1-((x-cx)/rx)**2-((y-cy)/ry)**2))))
def mirm(m):
    T=np.zeros_like(m); xs=np.arange(m.shape[1]); xm=2*CX-xs; ok=(xm>=0)&(xm<m.shape[1]); T[:,xs[ok]]=m[:,xm[ok]]; return T
# ==== 骨 ====
k0=len(B.P)
for i in range(17):
    y=262+i*20; z=I(y,[262,330,450,600],[-8,-52,-46,-18]); w=I(i,[0,6,16],[13,16,20]); b='neck' if y<300 else 'chest' if y<500 else 'belly'; B.blob(b,'r_boneS',(X,y,z),(w,9.5,16),.03,None,12,7); B.cone(b,'r_boneS',[(X,y,z-10),(X,y+5,z-26),(X,y+13,z-38)],7,.05,6)
    for sd in (-1,1): B.cone(b,'r_boneS',[(X+sd*8,y,z-6),(X+sd*24,y-1,z-13),(X+sd*33,y+2,z-15)],6,0,6)
for i,(y,w,d,l) in enumerate(((326,76,94,1),(350,92,102,1),(377,102,106,1),(405,106,104,1),(434,103,98,1),(462,90,80,.80),(488,68,60,.62))):
    for sd in (-1,1):
        P=[(X+sd*w*sin(radians(a))+sd*4*(1 if a<20 else 0),y+I(a,[8,60,100,150,178],[-10,24,30,2,-14]),-48+(d+48)*(.5+.5*cos(radians(a)))) for a in ([8,30,55,80,105,130,155,178] if l==1 else [42,60,80,105,130,155,178])]
        Q=cat(P,14); B.rod('chest','r_boneS',[tuple(p) for p in Q],[(8.6*(.8+.35*sin(pi*j/14)),5.5) for j in range(15)],lambda t:.05,8,1)
B.rod('chest','r_boneS',cat([(X,318,100),(X,370,112),(X,440,106)],6),[(13,6),(16,7),(15,7),(12,6),(13,6),(9,5),(3,3)],.05,10,1)
for sd,s in ((-1,'R'),(1,'L')):
    o=lambda a,y,z:(X+sd*a,y,z)
    B.cone('chest','r_boneS',[o(86,452,70),o(72,480,84),o(56,512,92)],17,.05,8,.7,.5)      # 下のあばらのとがり
    B.rod('clav'+s,'r_boneS',cat([o(14,312,92),o(80,302,80),o(150,312,10),o(215,330,-50)],10),[(9*(.9+.4*abs(t/5-1)),8) for t in range(11)],.02,10,1)
    bone_rod(B,'arm'+s,o(238,350,-60),o(250,548,-58),16)
    for a,z in ((15,0),(-15,0),(0,-10)): B.blob('arm'+s,'r_boneS',o(250+a,552,-58+z),(14,16,15),.03,None,12,8)
    for a,y,z in ((316,852,2),(327,855,-8),(338,853,-18),(320,866,8),(332,868,-6)): B.blob('hand'+s,'r_boneS',o(a,y,z),(9,8,9),.0,None,8,6)
    for i,(z,l) in enumerate(((26,1.),(8,1.08),(-10,1.02),(-27,.86)),1):
        bone_rod(B,'hand'+s,o(320+i*3.5,866,z*.62),o(338,888,z),5.8); bone_rod(B,f'f{i}a{s}',o(338,893,z),o(334,924,z+1),5.4)
        e=930+22*l; bone_rod(B,f'f{i}b{s}',o(334,930,z+1),o(322,e,z+3),4.8); B.cone(f'f{i}b{s}','r_boneS',[o(321,e,z+3),o(312,e+13*l,z+5),o(296,e+24*l,z+6)],5.4,.04,7)
    bone_rod(B,'tha'+s,o(303,864,15),o(286,898,29),5.4); B.cone('thb'+s,'r_boneS',[o(284,902,30),o(279,928,36),o(280,956,36)],5.4,.04,7)
B.blob('chest',GM,(X,410,20),(56,70,34),-.26,None,14,10); W1(None,k0)
glow(B,'chest',(X,452,78),(9,11,9),(1.,.8,.7)); glow(B,'chest',(X,452,66),(24,24,10),(1.,.10,.12)); glow(B,'chest',(X,485,30),(7,30,8),(1.,.16,.16))
# ==== 頭・王冠・髪 ====
skull(B,'head','jaw',rotm(-4,0,0,1.0),(X,184,30),ec=((.42,.01,.02),(1.,.22,.16)),fang=1)
k0=len(B.P)
def ringp(a,y,k=0,lean=0): return V((X+sin(a)*(62+k+lean),y,18+cos(a)*(74+k+lean)))
def band(u,v): a=2*pi*u; d=(degrees(a)+20)%40-20; y0=128+3*abs(d)/20; y1=150+16*max(0,1-abs(d)/16)+(14*max(0,1-abs((degrees(a)+180)%360-180)/16)); return ringp(a,y0+(y1-y0)*v,0,(1-v)*7),V((sin(a),0,cos(a)))
B.sheet('head',GD,band,90,5,6,.18,4,.02,True,cu=True)
half=lambda P:P+[(-x,y) for x,y in P[::-1] if x]
def prong(P,a,lean,h=8,bev=8):
    def fn(x,y): aa=a+x/72; return ringp(aa,y,0,(140-y)*lean)
    relief(B,'head',GD,[(P,[])],fn,h,bev,0,h*.8,step=6,out=lambda p:V((p.x-X,0,p.z-18)),e=.8)
prong(half([(0,0),(12,48),(8,53),(12,72),(27,90),(13,108),(16,132),(24,140)]),0,.24,11,10)
for a in (40,80,120,160,200,240,280,320): prong(half([(0,50),(10,96),(13,102),(7,108),(9,126),(17,138)]),radians(a),.46)
for i in range(9): a=radians(20+40*i); prong(half([(0,112),(4,122),(9,130)]),a,.2,5,5); p=ringp(radians(40*i),146,8); gem(B,'head',GM,*p,5,8,5,(sin(radians(40*i)),0,cos(radians(40*i))))
gem(B,'head',GM,X,88,18+74+13+15,10,19,10,(0,-.24,1)); gem(B,'head',GM,X,142,101,8,14,7)
B.blob('head','r_night',(X,150,14),(60,42,72),.02,None,20,12); W1('head',k0)
rg=random.Random(3)
def strand(P,r,t,ch,Y,fl=.32,head=(150,205),up=(0,0,1)):
    Q=cat(P,11); B.tube('head',Q,[(r*w+.3,(r*w+.3)*fl) for w in (.7,.9,1,1.08,1.1,1.02,.92,.78,.60,.40,.2,.01)],lambda u:(1.,.5+t+.08*u,.5+.3*noise.noise(V((u*9,r,0)))),8,2,'r_hairS',up); vs=B.P[-1][2]; L=[]
    for p in vs:
        w=B.cw(ch,[float(np.interp(p.y,Y,range(len(Y))))])[0]; g=1-sst(*head,p.y); L.append(w*(1-g)+EY[ix['head']]*g)
    B.WT[len(B.P)-1]=np.array(L)
CB=['hairB1','hairB2','hairB3','hairB4']; YB=[200,300,410,520]
for k in range(78):
    d=I(rg.random(),[0,1],[68,292]); a=radians(d); s_=sin(a); lay=rg.random(); p0=ringp(a,150+4*lay,-4+6*lay); sp=(lay*.6+.4)
    tx=X+s_*I(rg.random(),[0,1],[60,185])+rg.uniform(-46,46); ty=rg.uniform(470,640)-60*abs(s_)**2-(90 if lay<.3 else 0); tz=-150-270*sp*rg.uniform(.6,1.1)+50*abs(s_)
    p1=V((X+s_*(78+16*lay),232,18+cos(a)*88-18)); p2=V((X+s_*(104+30*lay)+rg.uniform(-10,10),330,-62-70*sp+40*abs(s_))); p3=p2.lerp(V((tx,ty,tz)),.55)+V((rg.uniform(-12,12),12,-10))
    strand([p0,p1,p2,p3,V((tx,ty,tz))],rg.uniform(15,25),rg.uniform(-.12,.16),CB,YB,up=(s_,.25,cos(a)-.4))
for sd,s in ((-1,'R'),(1,'L')):
    ch=['hairF1'+s,'hairF2'+s,'hairF3'+s]; YF=[180,285,400]; o=lambda a,y,z:V((X+sd*a,y,z))
    for P,r in (([o(50,152,56),o(66,200,62),o(96,262,58),o(82,320,96),o(104,392,112),o(148,440,104),o(158,512,96)],10),([o(48,152,60),o(60,196,66),o(76,250,72),o(72,330,108),o(96,400,118),o(108,470,112),o(90,532,108)],9),([o(54,152,46),o(76,192,46),o(122,214,40),o(132,262,46),o(112,318,76)],9),([o(54,152,40),o(80,186,36),o(116,196,28),o(150,186,20)],8),([o(54,152,30),o(84,190,26),o(128,222,14),o(160,216,0)],8),([o(46,152,62),o(56,190,70),o(66,236,74),o(62,300,96),o(84,360,116)],8),([o(56,152,30),o(74,206,30),o(98,268,20),o(106,340,40),o(92,420,60)],9),([o(44,150,66),o(50,180,74),o(56,214,74),o(60,262,70)],7),([o(52,152,50),o(70,206,56),o(110,250,60),o(150,330,84),o(170,400,90),o(148,452,90)],7)): strand(P,r*1.35,rg.uniform(-.06,.14),ch,YF,up=(sd*.55,0,.8))
print('頭まで',len(B.P))
# ==== 胸の飾り ====
fb=lambda x,y:V((x,y,122-((x-X)/70)**2*22-max(0,y-340)*.12-max(0,265-y)*.5))
W_=lambda b:(lambda P:rigid(B,b,len(P)))
relief(B,'chest',GD,polys(c0['gold']&pmask(sh,[(410,255),(470,235),(512,250),(560,235),(612,255),(612,350),(560,345),(520,380),(504,380),(462,345),(412,350)]),close=1,amin=60,hole=22),fb,10,7,0,5,step=7,wt=W_('chest'))
relief(B,'chest',GD,[([(512,258),(532,292),(556,316),(530,340),(512,378),(494,340),(468,316),(492,292)],[])],fb,10,9,3,5,step=7,wt=W_('chest')); gem(B,'chest',GM,X,314,134,18,28,13)
for sd in (-1,1): chainlink(B,'chest',[(X+sd*36,322,126),(X+sd*66,336,112),(X+sd*96,326,96)],7,2.3)
def cl(u,v): a=radians(40+280*u); r=54+10*v; return V((X+sin(a)*r,262+36*v,2+cos(a)*(r+4))),V((sin(a),0,cos(a)))
B.sheet('neck','r_char',cl,34,3,4,.2,3,.0)
# ==== 肩当て ====
for sd,s in ((-1,'R'),(1,'L')):
    b='clav'+s; cx=X+sd*248; aw=lambda P,s=s:np.stack([EY[ix['clav'+s]]*(1-sst(390,450,p.y))+EY[ix['arm'+s]]*sst(390,450,p.y) for p in P]); k0=len(B.P)
    Kp=pmask(sh,[(140,185),(330,185),(372,240),(398,300),(402,372),(350,390),(345,470),(250,520),(160,505),(140,330)]) if sd<0 else pmask(sh,[(884,185),(690,185),(640,240),(602,290),(600,350),(640,400),(705,410),(760,400),(870,470),(884,410)])
    M=S0&Kp&~(L0==4) if 0 else S0&Kp; hm=(cv2.cvtColor(F0,cv2.COLOR_RGB2HSV)[...,2]>176)&~c0['gold']&~c0['red']; M&=~cv2.morphologyEx(hm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)).astype(bool)
    fz=Zc(cx,340,-66,140,155,104); zb=Zc(cx,340,-66,140,155,-104)
    relief(B,b,'r_pltC',fill(M,close=5,open_=3,amin=900,eps=2.3),fz,6,10,0,6,0,step=12,wt=aw)
    relief(B,b,GD,polys(c0['gold']&Kp,close=3,amin=70,hole=70),fz,14,12,5,6,step=8,wt=aw)
    Kb=pmask(sh,[(130,190),(345,190),(405,240),(405,470),(330,480),(290,520),(170,540),(130,430)]); Kb=np.fliplr(np.roll(Kb,-1,1)) if sd<0 else Kb; Kb&=S2&~((L2==4)&pmask(sh,[(395,200),(640,200),(640,520),(330,520)])) if sd>0 else S2
    fbk=lambda P:[([(Mbx(x),Mb(y)) for x,y in O][::-1],[[(Mbx(x),Mb(y)) for x,y in h][::-1] for h in H]) for O,H in P]
    relief(B,b,'r_pltC',fbk(fill(Kb,close=5,open_=3,amin=900,eps=2.3)),zb,6,10,0,6,0,step=12,out=(0,0,-1),wt=aw); relief(B,b,GD,fbk(polys(gB&Kb,close=3,amin=70,hole=70)),zb,14,12,5,6,step=8,out=(0,0,-1),wt=aw)
    B.blob(b,'r_pltC',(cx-sd*6,336,-66),(98,92,82),-.05,None,22,14); W1(b,len(B.P)-1)
    k1=len(B.P); o=lambda a,y,z:(X+sd*a,y,z)
    for a0,y0,z0,a1,y1,z1,r in ((330,300,-70,392,246,-160,30),(338,360,-70,400,372,-120,24),(300,270,-120,330,206,-200,22),(320,330,-130,352,330,-210,20),(316,300,-10,356,290,46,18)): B.spike(b,GD,o(a0,y0,z0),o(a1,y1,z1),r,4,.04)
    for t in (0,1):     # 横の段々の板
        def sl(u,v,t=t,sd=sd): d=20+140*u; a=radians(d); y=392+t*46+(52)*v+26*v*(1-abs(2*u-1)); r=1+.16*v-.10*t; return V((X+sd*(236+sin(a)*92*r),y,-68+cos(a)*74*r)),V((sd*sin(a),0,cos(a)))
        B.sheet('arm'+s,'r_pltC',sl,20,5,6,.0,0,.02); B.WT[len(B.P)-1]=aw(B.P[-1][2])
        def sg(u,v,t=t,sd=sd): p,n=sl(u,.86+.16*v); return p+n*3,n
        B.sheet('arm'+s,GD,sg,20,2,7,.0,0,.03); B.WT[len(B.P)-1]=aw(B.P[-1][2])
    W1(b,k1) if 0 else [B.WT.__setitem__(k,rigid(B,b,len(B.P[k][2]))) for k in range(k1,k1+5)]
    # ==== うでの鎧 ====
    fw='fore'+s; C=Clay(CX); g_=lambda a,y,z:(sd*a,y,z); C.cap(fw,g_(252,582,-54),g_(322,832,-14),44,30,m=0,k=10); C.ell(fw,g_(262,625,-50),(50,60,50),m=0,k=16); v,f,c=C.mesh(3.6,5000); B.put(fw,'r_pltC',v,f,[(1.,.5+.14*float(c[i]),nz(*v[i],.05)) for i in range(len(v))],True,rigid(B,fw,len(v)))
    ca=lambda y:I(y,[500,580,840,870],[250,256,324,330]); cr=lambda y:I(y,[500,560,640,840,870],[62,60,56,40,42]); cz=lambda y:I(y,[500,580,840,870],[-58,-54,-14,-10])
    ff=lambda x,y,k=1:V((x,y,cz(y)+k*cr(y)*sqrt(max(0,1-min(1,((x-X-sd*ca(y))/(cr(y)*1.45))**2)))))
    KV=pmask(sh,[(130,495),(262,495),(290,640),(262,800),(225,860),(130,870)]) if sd<0 else pmask(sh,[(880,495),(770,530),(740,640),(770,800),(800,870),(890,870)])
    relief(B,fw,GD,polys(c0['gold']&KV,close=3,amin=60,hole=70),ff,12,10,3,5,step=7,wt=W_(fw))
    KW=pmask(sh,[(185,615),(345,600),(335,650),(280,790),(180,790)]); KW=np.fliplr(np.roll(KW,-3,1)) if sd<0 else KW
    relief(B,fw,GD,fbk(polys(gB&KW,close=3,amin=70,hole=70)),lambda x,y:ff(x,y,-1),11,10,3,5,step=8,out=(0,0,-1),wt=W_(fw))
    k1=len(B.P)
    for a0,y0,z0,a1,y1,z1,r in ((292,590,-60,352,512,-80,26),(300,640,-52,362,600,-60,18),(312,700,-40,366,668,-46,16),(324,760,-26,374,736,-30,15),(262,560,-104,276,496,-140,22)): B.spike(fw,GD,o(a0,y0,z0),o(a1,y1,z1),r,4,.04)
    W1(fw,k1)
    def cuff(u,v,sd=sd): a=2*pi*u; return V((X+sd*(316+9*v+sin(a)*(38+5*(2*v-1)**2)),800+38*v-6*max(0,cos(2*a)),-20+8*v+cos(a)*(38+5*(2*v-1)**2))),V((sd*sin(a),0,cos(a)))
    B.sheet(fw,GD,cuff,26,4,6,.2,4,.02,True,cu=True); B.WT[len(B.P)-1]=rigid(B,fw,len(B.P[-1][2]))
print('腕まで',len(B.P))
# ==== 脚 ====
C=Clay(CX); C.ell('hips',(0,690,0),(108,64,76),m=0,k=20); C.cap('belly',(0,600,-14),(0,660,-8),62,88,k=20,m=0)
C.cap('leg*',(88,725,5),(158,975,22),72,50,k=20); C.ell('leg*',(158,985,32),(48,46,46),k=14); C.cap('shin*',(162,995,20),(208,1290,-4),47,37,k=14); C.ell('shin*',(178,1120,-18),(44,100,42),k=16)
C.cap('foot*',(210,1290,-6),(222,1400,-10),42,48,k=14); C.cap('foot*',(214,1462,-46),(224,1468,20),26,34,k=12); C.cap('toe*',(236,1430,30),(300,1492,170),46,4,k=12); C.cap('toe*',(224,1476,30),(288,1494,130),32,9,k=10); C.ell('foot*',(228,1410,24),(44,40,48),k=16)
C.ell('foot*',(240,1548,40),(190,50,260),k=3,op='-'); body(B,C,'r_pltC',3.4,42000,8,None,.14)
lz=lambda y:I(y,[880,985,1130,1290,1400,1500],[24,22,12,-4,46,150]); lr=lambda y:I(y,[880,950,1000,1060,1200,1290,1400,1500],[50,62,60,52,50,56,54,40])
def fleg(sd):
    lx=(lambda y:I(y,[880,985,1290,1500],[140,160,212,300])) 
    def f(x,y): o=(x-X)*sd-lx(y); r=lr(y); return V((x,y,lz(y)+r*sqrt(max(0,1-min(1,(o/(r*1.3))**2)))))
    return f,lx
def legw(s): return lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[960,1000,1275,1310,1405,1450],[0,1,1,2,2,3])) for p in P])
for sd,s in ((-1,'R'),(1,'L')):
    fl,lx=fleg(sd); lw=legw(s); K=pmask(sh,[(300,905),(338,868),(385,880),(412,930),(402,1010),(392,1120),(360,1300),(364,1400),(350,1470),(310,1500),(215,1518),(172,1490),(240,1290),(280,1150),(272,1060),(302,1010)]) if sd<0 else pmask(sh,[(720,905),(690,868),(640,880),(608,930),(620,1010),(628,1120),(662,1300),(655,1400),(680,1470),(715,1500),(830,1518),(858,1490),(790,1290),(745,1150),(752,1060),(722,1010)])
    relief(B,'shin'+s,GD,polys(c0['gold']&K,close=3,amin=60,hole=70),fl,10,8,6,5,step=7,wt=lw)
    dk=[([(290,1050),(330,1070),(385,1052),(392,1088),(330,1142),(280,1098)],[]),([(262,1290),(300,1262),(345,1300),(335,1345),(300,1330),(265,1345)],[]),([(245,1372),(300,1345),(355,1375),(345,1420),(295,1395),(240,1412)],[])]
    relief(B,'shin'+s,'r_pltC',dk if sd<0 else mir(dk),fl,6,8,2,4,.03,step=10,wt=lw); k1=len(B.P); gx=352 if sd<0 else 672; p=fl(gx,975); gem(B,'shin'+s,GM,gx,976,p.z+16,24,44,17); W1('shin'+s,k1)
    for y0,y1,r0,r1,pk,m,bn in ((1050,1092,56,52,16,GD,'shin'),(1262,1300,54,58,16,GD,'shin'),(1322,1362,54,60,14,'r_pltC','foot'),(1356,1376,60,62,12,GD,'foot'),(1452,1474,52,54,0,GD,'foot')):
        def fn(u,v,sd=sd): d=112+136*u; a=radians(d); y=y0+(y1-y0)*v+pk*max(0,1-abs(abs((d+180)%360-180)-180)/40)*(1-2*v); r=r0+(r1-r0)*v; return V((X+sd*(lx(min(1330,(y0+y1)/2))+sin(a)*r),y,lz(min(1300,(y0+y1)/2))+cos(a)*r)),V((sd*sin(a),0,cos(a)))
        B.sheet(bn+s,m,fn,24,3,6,0,3,.02,True); B.WT[len(B.P)-1]=rigid(B,bn+s,len(B.P[-1][2]))
    for a0,y0,z0,a1,y1,z1 in ((230,1400,-40,262 if 0 else 280,1360,-86),(200,1400,-40,176,1372,-80)): B.spike('foot'+s,GD,(X+sd*a0,y0,z0),(X+sd*a1,y1,z1),18,4,.03); B.WT[len(B.P)-1]=rigid(B,'foot'+s,len(B.P[-1][2]))
# ==== 腰 ====
zH=lambda x,y:V((x,y,I(y,[520,600,700,850,950],[2,4,8,14,16])+I(y,[520,600,700,850,950],[92,104,110,112,112])*sqrt(max(0,1-min(1,((x-X)/I(y,[520,600,700,850,950],[130,190,216,240,262]))**2)))))
def skw(P): return np.stack([(lambda t,s:EY[ix['hips']]*(1-t)+t*(.45*EY[ix['sk'+s]]+.55*EY[ix['leg'+s]]))(sst(690,850,p.y)*sst(20,80,abs(p.x-X)),'R' if p.x<X else 'L') for p in P])
tabw=lambda P:B.cw(['lcF1','lcF2','lcF3','lcF4'],[float(np.interp(p.y,[680,830,1000,1170],[0,1,2,3])) for p in P])
fT=lambda x,y:V((x,y,I(y,[540,640,800,1100,1345],[126,136,152,166,162])-((x-X)/68)**2*7+4*sin((x-X)*.10)*sst(760,1000,y)))
hipM=pmask(sh,[(430,535),(594,535),(655,560),(700,660),(712,720),(736,870),(700,860),(660,790),(610,740),(590,700),(434,700),(414,740),(364,790),(324,860),(284,880),(305,720),(318,660),(368,560)])
card(B,'hips',hipM,np.where(np.isin(L0,(2,5)),3,L0),CM,zH,skw,step=14,es=8)
TM=pmask(sh,[(440,630),(585,630),(600,760),(612,830),(590,862),(580,1000),(602,1190),(572,1220),(512,1345),(466,1232),(420,1225),(440,1100),(452,900),(430,920),(400,860),(428,700)])
card(B,'lcF1',TM,np.where(np.isin(L0,(2,5)),L0,2),CM,fT,tabw,step=13,es=9)
TD=cv2.dilate(TM.astype(np.uint8),np.ones((7,7)))>0
relief(B,'lcF1',GD,polys(c0['gold']&TD&(np.arange(sh[0])[:,None]>690),close=2,amin=50,hole=40),fT,7,6,2,3,step=7,wt=tabw)
WK=pmask(sh,[(300,505),(724,505),(724,740),(650,740),(590,690),(512,700),(434,690),(374,740),(300,740)]); WK2=pmask(sh,[(280,690),(420,690),(400,880),(270,890)],[(744,690),(604,690),(624,880),(754,890)])
relief(B,'hips',GD,polys(c0['gold']&WK,close=2,amin=80,hole=30),lambda x,y:(lambda a,b:a if a.z>b.z else b)(zH(x,y),fT(x,y)) if abs(x-X)<75 else zH(x,y),13,10,6,7,step=7,wt=skw); relief(B,'hips',GD,polys(c0['gold']&WK2&~TD,close=3,amin=60,hole=70),zH,9,7,6,5,step=7,wt=skw)
gem(B,'hips',GM,X,592,150,22,36,16)
hw=lambda P:skw(P)*.0+rigid(B,'hips',len(P))
for sd in (-1,1): chainlink(B,'hips',[(X+sd*66,612,134),(X+sd*84,650,132),(X+sd*110,690,120),(X+sd*150,706,98)],8,2.5,wt=hw)
chainlink(B,'hips',[(X-62,640,142),(X-36,674,152),(X,690,158),(X+36,674,152),(X+62,640,142)],8,2.5,wt=hw)
for sd,s in ((-1,'R'),(1,'L')):
    for a0,a1,y0,y1,k,pk in ((58,112,585,690,0,40),(96,152,585,690,2,40),(50,108,668,790,14,60),(94,154,668,790,16,60)):
        def pl(u,v,sd=sd): a=radians(a0+(a1-a0)*u); y=y0+(y1-y0)*v+pk*v*(1-abs(2*u-1)); r=1+.16*v; return V((X+sd*sin(a)*(170+k)*r,y,2+cos(a)*(104+k)*r)),V((sd*sin(a),0,cos(a)))
        B.sheet('hips','r_pltC',pl,16,8,5,.10,4,.03,True); B.WT[len(B.P)-1]=skw(B.P[-1][2])
        for w_ in (0,1):
            def pg(u,v,w_=w_): p,n=pl((u if w_ else u),.90+.12*v); return p+n*4,n
        B.sheet('hips',GD,pg,16,2,6,0,0,.03,True); B.WT[len(B.P)-1]=skw(B.P[-1][2])
# ==== すその布(脚のまわり) ====
fx2=flex(B,[(-50,[f'skD{i}R' for i in (1,2,3,4)]),(50,[f'skD{i}L' for i in (1,2,3,4)]),(180,['lcB1','lcB2','lcB3','lcB4']),(-130,[f'skD{i}R' for i in (1,2,3,4)]),(130,[f'skD{i}L' for i in (1,2,3,4)])],-20,(690,840,'hips'))
RW=lambda y:I(y,[640,800,1000,1200,1460],[190,235,290,330,372])
def zS(x,y): r=min(1,abs(x-X)/RW(y)); return V((x,y,I(y,[640,900,1450],[0,-20,-44])+I(y,[640,850,1000,1450],[84,76,44,34])*(1-r**2.2)+8*sin((x-X)*.07+y*.004)))
robe=pmask(sh,[(434,640),(330,650),(290,800),(236,960),(205,1120),(150,1270),(155,1470),(250,1470),(330,1330),(420,1400),(520,1450),(640,1400),(700,1330),(800,1470),(925,1470),(935,1370),(860,1200),(805,1040),(770,880),(720,740),(694,650),(590,640)])
boot=pmask(sh,[(270,1262),(352,1262),(372,1380),(360,1475),(320,1490),(170,1520),(170,1440),(236,1370)],[(754,1250),(690,1250),(655,1380),(664,1475),(700,1490),(860,1520),(860,1440),(800,1370)])
leg=pmask(sh,[(300,880),(415,880),(405,1050),(360,1290),(255,1290),(290,1050)],[(722,880),(610,880),(622,1050),(664,1290),(775,1290),(745,1050)]); Lr=np.where(leg,3,L0)
card(B,'hips',robe&S0&~boot,Lr,CM,zS,fx2,step=16,es=9,back=('r_crim',-.26))
relief(B,'hips',GD,polys(c0['gold']&robe&~leg&~cv2.dilate(boot.astype(np.uint8),np.ones((9,9))).astype(bool)&~TD&~hipM,close=2,amin=70,hole=60),zS,6,5,2,3,step=8,wt=fx2)
# ==== マント ====
fx=flex(B,[(-78,[f'skC{i}R' for i in (1,2,3,4)]),(-140,[f'skB{i}R' for i in (1,2,3,4)]),(140,[f'skB{i}L' for i in (1,2,3,4)]),(78,[f'skC{i}L' for i in (1,2,3,4)])],-60,(440,560,'chest'))
RZ=lambda y:I(y,[400,520,700,900,1100,1300,1460],[110,160,240,340,430,460,470]); CZ=lambda y:I(y,[400,560,900,1400],[-86,-98,-88,-62])
hB=pmask(sh,[(185,600),(345,590),(350,700),(330,960),(170,960),(170,800)],[(843,600),(683,590),(678,700),(698,960),(858,960),(858,800)])
_a=rowmax(S0&pmask(sh,[(0,0),(512,0),(512,1536),(0,1536)]),lambda x:x-X if x<X else 0,None); _b=rowmax(S2&~hB,lambda x:(x-514)/.94,None)
RXa=lambda y:max(200,float(_a[int(min(1535,max(0,y)))])*.985); RXb=lambda y:max(200,float(_b[int(min(1535,max(0,(y-2)*.94+47)))])*.985)
outR=pmask(sh,[(400,420),(395,520),(350,640),(300,760),(250,900),(215,1060),(160,1240),(150,1300),(0,1420),(0,560),(180,500),(300,440)]); armR=pmask(sh,[(140,500),(292,500),(292,800),(245,970),(150,970),(135,860)])
mR=outR&(S0|armR); lR=np.where(armR,np.where(np.isin(L0,(2,)),2,5),np.where(np.isin(L0,(4,1)),5,L0)); mA=mR|mirm(mR); lA=np.where(np.arange(sh[1])[None]>CX,mirm(lR),lR)
def fA(x,y): o=x-X; r=min(1,abs(o)/RXa(y)); return V((x,y,CZ(y)+24*sqrt(max(0,1-r*r))-16+10*sin(o*.058+y*.006)*sst(520,760,y)))
card(B,'chest',mA,lA,CM,fA,fx,step=16,es=9,back=('r_char',-.05))
orn=pmask(sh,[(870,745),(940,850),(1023,955),(1023,1140),(935,1235),(958,1110),(952,980),(905,850)]); fO=lambda x,y:fA(x,y)+V((0,0,16)); LO=np.full(sh,6,np.uint8); card(B,'chest',orn,LO,CM,fO,fx,step=13,es=8); relief(B,'chest',GD,polys(c0['gold']&cv2.dilate(orn.astype(np.uint8),np.ones((7,7))).astype(bool),close=1,amin=40,hole=30),fO,5,4,2,2,step=7,wt=fx)
def fB(xb,yb):
    y=Mb(yb); x=Mbx(xb); o=x-X; r=min(1,abs(o)/RXb(y)); c=max(0,1-r**2.3)**.8; a=asin(r)*(1 if o>0 else -1); f=11*sin(a*13+y*.004)*sst(480,720,y); return V((x+sin(a)*f*.5,y-60*c*sst(850,1400,y),CZ(y)-(RZ(y)+f)*c))
cen=pmask(sh,[(395,570),(440,560),(512,600),(590,560),(632,570),(680,700),(700,820),(760,960),(878,1040),(1000,1055),(1023,1467),(800,1467),(690,1290),(512,1330),(338,1290),(224,1467),(0,1467),(28,1055),(150,1040),(268,960),(328,820),(348,700)])
half_=pmask(sh,[(0,480),(240,480),(300,440),(372,440),(385,560),(372,660),(325,770),(300,900),(200,1036),(0,1036)],[(1028,480),(788,480),(728,440),(656,440),(643,560),(656,660),(703,770),(728,900),(828,1036),(1028,1036)])
Lb=np.where((L2==4)&~pmask(sh,[(0,1100),(1023,1100),(1023,1467),(0,1467)]),3,np.where(L2==1,6,L2))
arB=pmask(sh,[(175,560),(345,560),(345,700),(335,960),(165,960)],[(853,560),(683,560),(683,700),(693,960),(863,960)]); Lb=np.where(arB&(L2==4)|arB&gB,3,Lb)
card(B,'chest',(S2|(hB&pmask(sh,[(215,560),(372,560),(330,900),(240,980),(200,900)],[(813,560),(656,560),(698,900),(788,980),(828,900)])))&half_,Lb,CM,fB,fx,out=lambda p:V((p.x-X,0,p.z+60)),step=16,es=9,back=('r_crim',-.22))
relief(B,'chest',GD,polys(gB&pmask(sh,[(880,640),(1023,640),(1023,1050),(960,1130),(880,900)]),close=2,amin=80,hole=50),fB,6,6,3,3,step=8,out=lambda p:V((p.x-X,0,p.z+60)),wt=fx)
def fC(xb,yb): y=Mb(yb); x=Mbx(xb); o=x-X; R_=I(y,[560,700,900,1200,1450],[150,200,300,470,540]); r=min(1,abs(o)/R_); return V((x,y,I(y,[560,900,1450],[0,-20,-50])-I(y,[560,640,900,1200,1450],[84,104,170,230,250])*(1-r**2.3)**.8+8*sin(o*.075)*sst(640,850,y)))
legB=pmask(sh,[(340,1010),(436,1060),(425,1290),(445,1467),(285,1467),(338,1250)],[(688,1010),(592,1060),(603,1290),(583,1467),(743,1467),(690,1250)])
card(B,'hips',cen&S2&~legB,Lb,CM,fC,fx2,out=lambda p:V((p.x-X,0,p.z+5)),step=16,es=9,back=('r_crim',-.26))
relief(B,'hips',GD,polys(gB&cen&~legB,close=2,amin=70,hole=60),fC,9,8,3,4,step=8,out=lambda p:V((p.x-X,0,p.z+5)),wt=fx2)
for sd in (-1,1):   # 肩からわきへ入る赤い布
    P=[(352,392),(415,392),(420,560),(395,660),(330,660)]; P=P if sd<0 else [(2*CX-x,y) for x,y in P][::-1]; relief(B,'chest','r_crim',[(P,[])],lambda x,y:V((x,y,-106+5*sin(x*.09))),3,8,0,3,-.26,step=14,wt=W_('chest'))
# ==== 大剣 ====
k0=len(B.P); sw=view('skel2sword',0); sc=cls(sw); SS=sil('skel2sword',0,22); zf=lambda z:(lambda x,y:V((x,y,z))); GP=(512,228); SC=.80; h_=cv2.cvtColor(sw,cv2.COLOR_RGB2HSV).astype(int)
yy=np.arange(sw.shape[0])[:,None]; bl=[(p,[]) for p,_ in _pl(SS&(yy>430)&(abs(np.arange(1024)[None]-512)<115),close=2,amin=2000,eps=2.0)]
Pb=lambda P,z,mat,h,bev,**k:[relief(B,'weapon',mat,P,lambda x,y,sg=sg:V((x,y,sg*z)),h,bev,0,z*.9,step=k.get('step',12),out=(0,0,sg),wt=W_('weapon'),e=k.get('e',1.)) for sg in (1,-1)]
Pb(bl,2,'r_steel',14,40); dk=[([(462,470),(562,470),(566,700),(556,860),(552,1010),(560,1130),(552,1270),(512,1455),(472,1270),(464,1130),(472,1010),(468,860),(458,700)],[])]; [relief(B,'weapon','r_blade',dk,lambda x,y,sg=sg:V((x,y,sg*15.5)),4,7,0,10,step=14,out=(0,0,sg),wt=W_('weapon')) for sg in (1,-1)]
gm=polys(sc['gold']&~((yy>300)&(yy<480)&(abs(np.arange(1024)[None]-512)<48)),close=3,amin=90,hole=80); Pb(gm,6,GD,18,13,step=9,e=.9)
gd=[(p,[]) for p,_ in _pl(SS&(yy>210)&(yy<720),close=3,amin=1000,eps=2.4)]; Pb(gd,1,'r_pltC',10,14,step=14)
rg=random.Random(21); CK=[]      # 刃の中を走る赤い光のひび
def crack(P,w): 
    L=[];R_=[]
    for i,p in enumerate(P):
        d=V(P[min(len(P)-1,i+1)])-V(P[max(0,i-1)]); n=V((-d.y,d.x)).normalized(); k=w*(1-i/(len(P)-1))**.6*rg.uniform(.7,1.3)+.5; L.append(tuple(V(p)+n*k)); R_.append(tuple(V(p)-n*k))
    CK.append((L+R_[::-1],[]))
y=600; mid=[(512,590)]
while y<1400: y+=rg.uniform(26,44); mid.append((512+rg.uniform(-13,13),y))
crack(mid,6.5)
for i in range(1,len(mid)-2):
    sd=1 if i%2 else -1; q=[mid[i]]
    for j in range(rg.choice((2,3,3))): q.append((q[-1][0]+sd*rg.uniform(9,17),q[-1][1]+rg.uniform(-26,30)))
    q=[(min(554,max(470,a)),b) for a,b in q]; crack(q,3.4)
for sg in (1,-1):
    for P,_ in CK: relief(B,'weapon','glow',[(P,[])],lambda x,y,sg=sg:V((x,y,sg*19)),2,2,0,1,step=9,out=(0,0,sg),wt=W_('weapon')); q=B.P[-1]; B.P[-1]=(q[0],q[1],q[2],q[3],[(1.,.12,.22)]*len(q[4]),q[5])
for sg in (1,-1): gem(B,'weapon',GM,512,388,sg*18,46,72,24,(0,0,sg))
B.rod('weapon','r_night',[(512,160,0),(512,230,0),(512,300,0)],[(21,19),(19,17),(21,19)],.12,12,4)
for i in range(7): B.rod('weapon',GD,cat([(512+22*cos(t),172+i*18+8*t/6.28,20*sin(t)) for t in [6.28*j/12 for j in range(13)]],12),[(2.6,2.6)]*13,.05,6,1)
B.pyr('weapon',GD,[(448,104),(512,12),(576,104),(512,152)],0,(512,100,34)); W1('weapon',k0); WP=B.N['weapon'][1]
for k in range(k0,len(B.P)): q=B.P[k]; B.P[k]=(q[0],q[1],[V((WP.x+p.z*SC,WP.y+(p.x-GP[0])*SC,WP.z+(p.y-GP[1])*SC)) for p in q[2]],*q[3:])
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
B.finish_ao(56); B.save3('/home/claude/game/out/b_skel2.glb')
