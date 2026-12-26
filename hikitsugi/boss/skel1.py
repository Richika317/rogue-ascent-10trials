# 骸骨王 第1形態。px = 正面図の画素
from plate import *
_pl=polys
def polys(m,box=None,eps=2.3,**k): return _pl(m,box,eps=eps,**k)
CX=509; B=Boss3(250,CX,1459); X=CX; n_='skel1'; ZC=450
q3=lambda o,y,z,g:(X+o*g,y,z)
BN=[('hips',None,(X,700,0)),('belly','hips',(X,630,-20)),('chest','belly',(X,520,-20)),('neck','chest',(X,345,0)),('head','neck',(X,300,14)),('jaw','head',(X,290,40)),
 ('lcF1','hips',(X,640,135)),('lcF2','lcF1',(X,800,150)),('lcF3','lcF2',(X,960,155)),('lcF4','lcF3',(X,1120,155)),
 ('lcB1','hips',(X,640,-110)),('lcB2','lcB1',(X,840,-150)),('lcB3','lcB2',(X,1040,-190)),('lcB4','lcB3',(X,1240,-220))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:q3(o,y,z,g)
    BN+=[('clav'+s,'chest',q(60,385,20)),('arm'+s,'clav'+s,q(252,430,-70)),('fore'+s,'arm'+s,q(276,622,-52)),('hand'+s,'fore'+s,q(313,768,-6)),
     *[(f'f{i}a{s}','hand'+s,q(326,836,z)) for i,z in ((1,30),(2,11),(3,-8),(4,-26))],*[(f'f{i}b{s}',f'f{i}a{s}',q(330,888,z)) for i,z in ((1,32),(2,12),(3,-8),(4,-27))],('tha'+s,'hand'+s,q(296,792,18)),('thb'+s,'tha'+s,q(270,838,34)),
     ('leg'+s,'hips',q(82,715,5)),('shin'+s,'leg'+s,q(138,985,18)),('foot'+s,'shin'+s,q(162,1345,-12)),('toe'+s,'foot'+s,q(200,1425,90)),('sk'+s,'hips',q(120,690,20)),
     ('skC1'+s,'chest',q(215,520,-95)),('skC2'+s,'skC1'+s,q(330,760,-85)),('skC3'+s,'skC2'+s,q(395,980,-75)),('skC4'+s,'skC3'+s,q(430,1200,-65)),
     ('skB1'+s,'chest',q(150,500,-170)),('skB2'+s,'skB1'+s,q(230,740,-255)),('skB3'+s,'skB2'+s,q(280,960,-360)),('skB4'+s,'skB3'+s,q(300,1180,-430)),('sc1'+s,'chest',q(108,420,75)),('sc2'+s,'sc1'+s,q(125,520,92))]
for b,p,c in BN: B.bone(b,p,c)
W1=lambda b,k0:[B.WT.__setitem__(k,rigid(B,B.P[k][0] if b is None else b,len(B.P[k][2]))) for k in range(k0,len(B.P))]
GD='r_brzS'; F0=view(n_,0); c0=cls(F0); S0=sil(n_,0); S2=sil(n_,2); L0=clothL(n_,0); L2=clothL(n_,2,False); sh=L0.shape
gold=lambda i:cls(view(n_,i))['gold']
mir=lambda P:[([(2*CX-x,y) for x,y in O][::-1],[[(2*CX-x,y) for x,y in h][::-1] for h in H]) for O,H in P]
Mb=lambda y:(y-8)/1.078+62; Mbx=lambda x:X-(x-512)/1.078      # 後ろの図 → 正面図の座標
def Zc(cx,cy,cz,rx,ry,rz):
    return lambda x,y:V((x,y,cz+rz*sqrt(max(0,1-((x-cx)/rx)**2-((y-cy)/ry)**2))))
# ==== 骨: あばら・背骨・うで ====
k0=len(B.P)
for i in range(17):
    y=338+i*19; z=I(y,[338,400,520,660],[-10,-52,-48,-22]); w=I(i,[0,6,16],[13,15,19]); B.blob('neck' if y<370 else 'chest' if y<560 else 'belly','r_boneS',(X,y,z),(w,9,15),.03,None,12,7); B.cone(B.P[-1][0],'r_boneS',[(X,y,z-10),(X,y+5,z-24),(X,y+12,z-36)],7,.05,6)
    for sd in (-1,1): B.cone(B.P[-1][0],'r_boneS',[(X+sd*8,y,z-6),(X+sd*24,y-1,z-13),(X+sd*32,y+2,z-15)],6,0,6)
for i,(y,w,d,l) in enumerate(((372,66,98,1),(398,80,104,1),(426,88,106,1),(456,90,102,1),(487,86,94,1),(516,74,78,.80),(542,56,60,.62))):
    for sd in (-1,1):
        P=[(X+sd*w*sin(radians(a))+sd*4*(1 if a<20 else 0),y+I(a,[8,60,100,150,178],[-8,20,26,2,-14]),-48+(d+48-0)*(.5+.5*cos(radians(a)))) for a in ([8,30,55,80,105,130,155,178] if l==1 else [42,60,80,105,130,155,178])]
        m=len(P); Q=cat(P,14); B.rod('chest','r_boneS',[tuple(p) for p in Q],[(7.4*(.8+.35*sin(pi*j/14)),5) for j in range(15)],lambda t:.05,8,1)
B.rod('chest','r_boneS',cat([(X,360,98),(X,420,110),(X,470,104)],6),[(12,6),(14,7),(13,7),(11,6),(12,6),(9,5),(4,4)],.03,10,1)
for sd,s in ((-1,'R'),(1,'L')):
    B.rod('clav'+s,'r_boneS',cat([(X+sd*14,364,92),(X+sd*80,358,80),(X+sd*150,376,10),(X+sd*225,400,-50)],10),[(9*(.9+.4*abs(t/5-1)),8) for t in range(11)],.02,10,1)
    o=lambda a,y,z:(X+sd*a,y,z)
    B.pillow('clav'+s,'r_boneS',[(X+sd*75,395),(X+sd*150,380),(X+sd*180,420),(X+sd*120,520),(X+sd*95,500)],-88,9,6,0,sm=2,step=12)     # 肩甲骨
    bone_rod(B,'arm'+s,o(252,440,-70),o(276,606,-52),15); 
    for a,z in ((14,0),(-14,0),(0,-10)): B.blob('arm'+s,'r_boneS',o(276+a,608,-52+z),(13,15,14),.03,None,12,8)
    bone_rod(B,'fore'+s,o(266,628,-50),o(304,756,-6),10); bone_rod(B,'fore'+s,o(286,626,-54),o(322,754,-10),8.5); B.blob('fore'+s,'r_boneS',o(278,628,-62),(12,13,14),.02,None,10,8)
    for a,y,z in ((300,770,8),(311,773,-4),(323,771,-14),(306,783,14),(318,785,-2)): B.blob('hand'+s,'r_boneS',o(a,y,z),(9,8,9),.0,None,8,6)
    for i,(z,l) in enumerate(((30,1.),(11,1.08),(-8,1.02),(-26,.86)),1):
        bone_rod(B,'hand'+s,o(306+i*3.5,784,z*.62),o(326,832,z),5.6); bone_rod(B,f'f{i}a{s}',o(326,838,z),o(330,884,z+1),5.2)
        e=888+34*l; bone_rod(B,f'f{i}b{s}',o(330,890,z+1),o(320,e,z+3),4.6); B.cone(f'f{i}b{s}','r_boneS',[o(319,e,z+3),o(310,e+16*l,z+5),o(292,e+30*l,z+6)],5.2,.04,7)
    bone_rod(B,'hand'+s,o(300,780,12),o(296,796,18),5.5); bone_rod(B,'tha'+s,o(295,796,19),o(272,834,33),5.2); B.cone('thb'+s,'r_boneS',[o(270,838,34),o(264,866,40),o(262,896,40)],5.2,.04,7)
    # 腕輪
    ax=(V(o(304,756,-6))-V(o(266,628,-50))).normalized()
    def cf(u,v,sd=sd,o=o): a=2*pi*u; c=V(o(306,742,-10)).lerp(V(o(314,772,-2)),v); r=1+.22*(2*v-1)**2; return c+V((sin(a)*25*r,-5*max(0,cos(3*a)),cos(a)*25*r)),V((sin(a),0,cos(a)))
    B.sheet('fore'+s,GD,cf,24,4,5,.2,4,.02,True,cu=True)
# 胸の中の紫の光
B.blob('chest','r_gemV',(X,470,22),(44,78,34),-.22,None,14,10); B.blob('chest','r_gemV',(X,540,24),(24,60,24),-.10,None,12,8)
W1(None,k0)
glow(B,'chest',(X,478,58),(7,62,9),(1.,.90,1.)); glow(B,'chest',(X,478,50),(30,16,8),(.72,.25,1.)); glow(B,'chest',(X,515,48),(15,44,9),(.60,.14,1.))
# ==== 頭 ====
skull(B,'head','jaw',rotm(4,0,0,1.0),(X,255,28),fang=0)
def hood(k,mat,tn,th,y1=338):
    def fn(u,v): 
        e=I(v,[0,.45,1],[58,66,64]); a=radians(e+(360-2*e)*u); y=224+(y1-224)*v; rx=I(v,[0,.5,1],[57,66,100])-k; rz=I(v,[0,.5,1],[70,74,86])-k; f=4*sin(a*9)*v; return V((X+sin(a)*(rx+f),y,I(v,[0,1],[14,-6])+cos(a)*(rz+f))),V((sin(a),-.2,cos(a)))
    B.sheet('head',mat,fn,44,10,th,.0,0,tn,True,wt=lambda T:np.stack([np.eye(len(B.order))[B.order.index('head')]*(1-sst(.45,1,v))+np.eye(len(B.order))[B.order.index('neck')]*sst(.45,1,v) for u,v in T]))
hood(0,'r_crim',lambda u,v:.10*sin(u*38)-.05,3); hood(6,'r_night',0,2)
k0=len(B.P)
for sd in (-1,1):    # フードの折り返し
    B.rod('head','r_crim',cat([(X+sd*34,226,68),(X+sd*50,258,52),(X+sd*66,300,44),(X+sd*88,338,40)],10),[(9+t*.8,6) for t in range(11)],.14,8,1)
    for j in range(5): B.cone('head','r_vio',[(X+sd*(34+j*4),256,40-j*6),(X+sd*(38+j*5),300,40-j*5),(X+sd*(40+j*8),340,42)],8,-.18+.05*(j%2),5,.4)
rg=random.Random(5)
for i in range(44):  # 後ろの暗い毛
    a=radians(95+170*i/43); p=V((X+sin(a)*60,222,12+cos(a)*70)); B.cone('head','r_night',[tuple(p),tuple(p+V((sin(a)*8,30,cos(a)*10))),tuple(p+V((sin(a)*(18+rg.random()*20),52+rg.random()*22,cos(a)*22)))],8,.1+rg.uniform(-.1,.15),5,.5)
W1('head',k0)
# ==== 王冠 ====
k0=len(B.P)
def ringp(a,y,k=0,lean=0): return V((X+sin(a)*(63+k+lean),y,16+cos(a)*(74+k+lean)))
def band(u,v): a=2*pi*u; d=degrees(a); d=min(d,360-d); y0=203; y1=234+10*max(0,1-abs(d-0)/22)+16*max(0,1-abs(d-82)/18)+9*max(0,1-abs(d-150)/18)-4; return ringp(a,y0+(y1-y0)*v,0,(1-v)*3),V((sin(a),0,cos(a)))
B.sheet('head',GD,band,72,5,6,.16,4,.02,True,cu=True)
def prong(P,a,lean,u0=0,h=8,bev=9,w=0,mat=GD):
    """冠のとげ: 角度 a の所に, 接線の向きへ広がる板を立てる"""
    def fn(x,y): aa=a+(x-u0)/70; k=(210-y)*lean; return ringp(aa,y,0,k)
    relief(B,'head',mat,[(P,[])],fn,h,bev,0,h*.8,step=7,out=lambda p:V((p.x-X,0,p.z-16)),e=.8)
half=lambda P:P+[(-x,y) for x,y in P[::-1] if x]
CEN=half([(0,62),(24,102),(10,104),(9,128),(16,142),(33,170),(16,200),(0,240)])
SM=[(-44,107),(-33,122),(-35,133),(-29,135),(-33,146),(-28,165),(-27,206),(-41,206),(-43,160),(-57,141),(-47,139),(-43,130),(-51,118)]
BG=[(-85,108),(-81,113),(-85,140),(-80,165),(-64,178),(-50,192),(-50,212),(-72,214),(-88,205),(-97,184),(-99,166),(-119,160),(-101,142),(-93,125)]
prong(CEN,0,.03,h=11); prong([(x*.7,y*.75+52) for x,y in CEN],pi,.05)
for sd in (-1,1):
    m=lambda P,k=1:[(x*-sd,y) for x,y in P][::sd]
    prong(m([(x+42,y) for x,y in SM]),sd*radians(33),.10); 
    for base,d,k in (((sd*61,14),(sd*.955,-.296),1.),((sd*46,-38),(sd*.45,-.893),1.0)):
        u=V((d[0],0,d[1])); O=V((X+base[0],0,base[1])); f=lambda x,y,O=O,u=u,k=k:O+u*((x+60)*-1*k)+V((0,210-(210-y)*k,0)); nn=V((u.z,0,-u.x)); relief(B,'head',GD,[(BG,[])],f,8,9,0,8,step=7,out=nn if nn.z>0 else -nn,e=.8)
for i in range(11):    # 間の紫の布のとがり
    a=radians(16+i*33); B.cone('head','r_vio',[tuple(ringp(a,212,-8)),tuple(ringp(a+.1,182,-6,3)),tuple(ringp(a+.03,152-12*(i%2),-4,8))],15,-.05,7,.5)
for i in range(16): a=radians(12+i*22.5); p=ringp(a,220,9); gem(B,'head','r_gemV',*p,5,7,5,(sin(a),0,cos(a)))
gem(B,'head','r_gemV',X,166,101,17,31,12); gem(B,'head','r_gemV',X,212,103,7,11,6)
W1('head',k0)
print('頭まで',len(B.P))
# ==== 毛皮のえり ====
def furp(d,s):
    """d: 角度(0=前) s: 0(首)→1(すそ)"""
    A=abs((d+180)%360-180); r=I(s,[0,.35,.7,1],[.30,.55,.92,1.03]); yb=I(A,[0,14,28,46,62,90,125,155,180],[380,396,420,380,296,266,298,358,392]); ye=I(A,[0,40,90,180],[330,322,300,300]); yc=I(A,[0,30,60,90,140,180],[330,300,250,236,224,216]); y=I(s,[0,.35,.7,1],[I(A,[0,50,90,180],[340,300,262,236]),yc,ye,yb]); a=radians(d)
    rx=I(A,[0,50,90,130,180],[285,272,250,262,285]); rz=I(A,[0,60,90,180],[118,128,150,196]); return V((X+sin(a)*rx*r,y,-46+cos(a)*rz*r))
def furw(P):
    w=np.zeros((len(P),len(B.order)))
    for i,p in enumerate(P): t=sst(110,250,abs(p.x-X)); w[i,B.order.index('chest')]=1-t; w[i,B.order.index('clav'+('R' if p.x<X else 'L'))]=t
    return w
def fbase(u,v): d=20+320*u; p=furp(d,v); a=radians(d); e=.02; q=furp(d,min(1,v+e))-furp(d,max(0,v-e)); t=furp(d+2,v)-furp(d-2,v); n=q.cross(t); n=n if n.dot(V((sin(a),-.9,cos(a))))>0 else -n; return p,n
B.sheet('chest','r_furS',fbase,60,12,3,0,0,-.18); B.WT[len(B.P)-1]=furw(B.P[-1][2])
rg=random.Random(11)
for k in range(9):
    s=.06+k*.113; o=[]; N=int(36+k*10)
    for i in range(N):
        d=20+320*(i+rg.random()*.9)/N; s2=min(1,max(0,s+rg.uniform(-.05,.05))); p=furp(d,s2); a=radians(d); A=abs((d+180)%360-180); q=(furp(d,min(1,s2+.05))-furp(d,max(0,s2-.05))).normalized(); t=(furp(d+2,s2)-furp(d-2,s2)).normalized(); n=q.cross(t); n=n if n.dot(V((sin(a),-.9,cos(a))))>0 else -n; n.normalize()
        o.append((p+n*2,q+V((0,.55 if 55<A<130 else .1,0))+n*rg.uniform(.10,.38)*(1.25 if A>70 else .8)+t*rg.uniform(-.35,.35),n,rg.uniform(.75,1.3)))
    B.fur3('chest',o,40+k*2.0,17,20+k,(.22-.02*k,-.02-.02*k),'r_furS',wt=furw([V(p) for p,*_ in o]))
# ==== 胸の飾りと, 立てえりの金のつめ ====
fb=lambda x,y:V((x,y,122-((x-X)/70)**2*26-max(0,y-430)*.16))
gb=c0['gold']&pmask(sh,[(425,318),(470,322),(509,300),(548,322),(593,318),(575,372),(556,400),(530,425),(516,480),(504,480),(490,425),(462,400),(443,372)])
relief(B,'chest',GD,polys(gb,close=3,amin=60,hole=60),fb,10,9,0,5,step=7,wt=lambda P:rigid(B,'chest',len(P))); gem(B,'chest','r_gemV',X+1,358,130,17,27,13)
for sd,s in ((-1,'R'),(1,'L')):
    P=[([(360,127),(353,148),(352,175),(358,202),(363,226),(370,250),(377,268),(392,259),(424,255),(410,272),(399,286),(399,308),(391,322),(372,302),(354,276),(356,255),(349,228),(339,200),(330,178),(343,153)],[])]; P=P if sd<0 else mir(P)
    relief(B,'clav'+s,GD,P,lambda x,y:V((x,y,-4-(y-300)*-.10)),8,9,0,8,step=7,wt=lambda P:rigid(B,'chest',len(P)))
    q=[(356,205),(379,190),(396,217),(383,214),(377,232),(395,262),(440,290),(440,330),(395,330),(368,285)]; q=q if sd<0 else [(2*CX-x,y) for x,y in q][::-1]
    relief(B,'chest','r_vio',[(q,[])],lambda x,y:V((x,y,-16+(y-300)*.10)),5,8,0,5,-.02,step=9,wt=lambda P:rigid(B,'chest',len(P)))
# ==== 肩当て: どくろと金のわく ====
gB=gold(2)
for sd,s in ((-1,'R'),(1,'L')):
    b='clav'+s; k0=len(B.P); cx=X-sd*-262 if sd>0 else X-262
    PF=polys(c0['gold']&pmask(sh,[(100,560),(110,470),(170,360),(240,322),(370,322),(375,500),(330,512),(300,505),(262,560),(250,520)]),close=4,amin=120,hole=70); PF=PF if sd<0 else mir(PF)
    relief(B,b,GD,PF,Zc(cx,430,-88,146,128,122),14,14,8,8,step=8)
    pb=[([(Mbx(x),Mb(y)) for x,y in O][::-1],[[(Mbx(x),Mb(y)) for x,y in h][::-1] for h in H]) for O,H in polys(gB&pmask(sh,[(640,290),(790,285),(845,400),(910,500),(850,560),(790,500),(735,500),(720,480),(640,470)]),close=4,amin=120,hole=70)]; pb=pb if sd<0 else mir(pb)
    zb=Zc(cx,430,-88,146,128,-126); relief(B,b,GD,pb,zb,14,14,8,8,step=8,out=(0,0,-1))
    skull(B,b,b,rotm(0,sd*78,0,1.30),(X+sd*238,404,-84),h=2.6,tris=15000)
    o=lambda a,y,z:(X+sd*a,y,z)
    B.ell_=0
    # わくをつなぐ上のアーチと下の台
    def arch(u,v): a=radians(-100+200*u); w=(v-.5)*(30-16*abs(2*u-1)); return V((X+sd*(190+w),430-cos(a)*118,-88+sin(a)*118)),V((0,-cos(a),sin(a)))
    B.sheet(b,GD,arch,30,4,9,.2,3,.02)
    B.blob(b,'r_night',o(196,424,-88),(34,92,98),.05,None,20,14)
    def tray(u,v): a=2*pi*u; r=v; return V((X+sd*(265+112*r*sin(a)),500+10*r*r,-88+100*r*cos(a))),V((0,-1,0))
    B.sheet(b,'r_pltS',tray,28,4,8,.0,0,-.05,cu=True)
    for a0,L_,dy in ((90,150,34),(140,128,18),(40,120,10),(180,110,26),(0,104,30)):
        q=radians(a0); d=V((sd*sin(q),0,cos(q))); c=V(o(265,508,-88)); B.rod(b,GD,[tuple(c+d*84),tuple(c+d*108+V((0,4,0))),tuple(c+d*(L_)+V((0,dy,0)))],[(15,9),(11,7),(1,1)],.05,6,2)
    B.cone(b,GD,[o(392,460,-100),o(384,480,-98),o(372,512,-96)][::-1],12,.05,5)
    # 外がわの紫の布のつばさ
    for z,k in ((-128,1),): P=[(300,360),(330,372),(322,400),(345,408),(330,440),(322,500),(280,500)]; P=[(X+sd*x,y) for x,y in P][::sd]; relief(B,b,'r_vio',[(P,[])],lambda x,y,z=z:V((x,y,z-20)),4,8,0,4,.12,step=10); P=[(302,352),(318,372),(321,402),(308,440),(296,410)]; P=[(X+sd*x,y) for x,y in P][::sd]; relief(B,b,GD,[(P,[])],lambda x,y,z=z:V((x,y,z-12)),5,7,0,5,step=8)
    W1(b,k0)
    # くさり・下げ飾り・胸の帯
    def cwt(P,b=b): w=np.zeros((len(P),len(B.order))); 
    def cwt(P,b=b):
        w=np.zeros((len(P),len(B.order)))
        for i,p in enumerate(P): t=sst(95,200,abs(p.x-X)); w[i,B.order.index('chest')]=1-t; w[i,B.order.index(b)]=t
        return w
    chainlink(B,'chest',[o(92,392,84),o(104,440,88),o(140,488,72),o(176,518,48),o(205,526,30)],8.5,2.6,wt=cwt); chainlink(B,'chest',[o(88,390,86),o(62,412,112),o(34,424,122),o(14,424,128)],7,2.3,wt=cwt)
    k0=len(B.P); R=[o(92+13*cos(t),384+16*sin(t),92) for t in [2*pi*i/16 for i in range(17)]]; B.rod('chest','r_chain',R,[(3.2,3.2)]*17,.05,7,1); B.blob('chest','r_boneS',o(92,384,88),(9,11,8),.1,None,10,8); W1('chest',k0)
    k0=len(B.P); gx=X+sd*199; B.pyr(b,GD,[(gx-15,560),(gx,532),(gx+15,560),(gx,628)],38,(gx,560,9)); B.pyr(b,GD,[(X+sd*180-7,540),(X+sd*180,528),(X+sd*180+7,540),(X+sd*180,558)],46,(X+sd*180,540,5)); W1(b,k0)
    M=(L0==1)|c0['gold']; M&=pmask(sh,[(392,408),(424,418),(424,580),(392,575),(384,622),(362,585),(334,618),(352,540)]); M=cv2.morphologyEx(M.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))>0; m=M if sd<0 else np.fliplr(np.pad(M,((0,0),(0,0))))[:, :]
    if sd>0: T=np.zeros_like(M); xs=np.arange(M.shape[1]); xm=2*CX-xs; ok=(xm>=0)&(xm<M.shape[1]); T[:,xs[ok]]=M[:,xm[ok]]; m=T
    fs=lambda x,y:V((x,y,86+(y-420)*.10+7*sin((x-X)*.16)*sst(430,520,y))); sw=lambda P,s=s:B.cw(['sc1'+s,'sc2'+s],[float(np.interp(p.y,[440,540],[0,1])) for p in P])
    card(B,'sc1'+s,m,np.ones(sh,np.uint8),CM,fs,sw,step=12,es=7); g=polys(c0['gold']&M,close=2,amin=30); relief(B,'sc1'+s,GD,g if sd<0 else mir(g),fs,4,4,1,1,step=6,wt=sw)
print('肩まで',len(B.P))
# ==== 脚: 黒い鎧 ====
C=Clay(CX)
C.ell('hips',(0,700,0),(98,60,72),m=0,k=20); C.cap('belly',(0,640,-14),(0,680,-8),62,84,k=20,m=0)
C.cap('leg*',(82,730,5),(138,975,18),70,48,k=20); C.ell('leg*',(136,985,30),(46,44,44),k=14); C.cap('shin*',(138,995,16),(158,1330,-10),45,36,k=14); C.ell('shin*',(146,1130,-24),(42,100,40),k=16)
C.cap('foot*',(160,1330,-10),(168,1425,-20),42,46,k=14); C.cap('foot*',(165,1428,-50),(172,1430,20),26,34,k=12); C.cap('toe*',(180,1408,30),(236,1450,168),42,3,k=12); C.cap('toe*',(168,1440,30),(222,1450,120),30,8,k=10); C.ell('foot*',(174,1400,10),(40,34,44),k=16)
C.ell('foot*',(170,1500,20),(150,48,220),k=3,op='-')
body(B,C,'r_pltS',3.4,42000,8,None,.14)
lz=lambda y:I(y,[900,985,1130,1330,1400,1465],[20,18,8,-10,40,120]); lx=lambda y:I(y,[900,985,1330,1465],[122,138,160,226]); lr=lambda y:I(y,[900,950,1000,1060,1200,1330,1400,1465],[50,60,58,50,50,54,52,40])
def fleg(sd):
    def f(x,y): o=(x-X)*sd-lx(y); r=lr(y); return V((x,y,lz(y)+r*sqrt(max(.0,1-min(1,(o/(r*1.25))**2)))))
    return f
def legw(s):
    ch=['leg'+s,'shin'+s,'foot'+s,'toe'+s]
    return lambda P:B.cw(ch,[float(np.interp(p.y,[960,1000,1315,1350,1400,1440],[0,1,1,2,2,3])) for p in P])
for sd,s in ((-1,'R'),(1,'L')):
    k0=len(B.P); fl=fleg(sd); lw=legw(s); K=pmask(sh,[(320,1010),(330,925),(430,925),(436,1030),(410,1110),(395,1190),(390,1470),(230,1470),(270,1300),(318,1190),(318,1050)])
    P=polys(c0['gold']&K,close=3,amin=45,hole=60)+[([(375,928),(393,968),(430,955),(432,985),(405,1000),(375,1030),(345,1000),(322,985),(330,962),(357,968)],[]),([(330,1195),(352,1262),(392,1292),(366,1340),(340,1290),(300,1310),(286,1295)],[]),([(278,1348),(262,1400),(240,1455),(276,1466),(290,1400)],[])]
    dk=[([(332,985),(428,985),(436,1025),(402,1040),(376,1070),(350,1040),(326,1015)],[]),([(330,1200),(388,1290),(366,1335),(340,1290),(290,1300)],[]),([(300,1310),(330,1290),(362,1345),(355,1395),(330,1365),(290,1380)],[])]
    P=P if sd<0 else mir(P); dk=dk if sd<0 else mir(dk)
    relief(B,'shin'+s,'r_pltS',dk,fl,8,8,1,4,.02,step=10,wt=lw); relief(B,'shin'+s,GD,P,fl,9,7,6,5,step=7,wt=lw)
    gx=X+sd*137; p=fl(gx,980); k1=len(B.P); gem(B,'shin'+s,'r_gemV',gx,978,p.z+13,14,28,11); 
    for (x,y),(a,c) in (((96,975),(72,930)),((180,975),(210,935)),((120,950),(108,918)),((160,950),(176,918))): b_=V((X+sd*x,y,34)); B.spike('shin'+s,'r_pale',tuple(b_),(X+sd*a,c,24),12,4,-.05)
    W1('shin'+s,k1)
    # 後ろと横の板: すね・足首の輪
    def rg_(y0,y1,r0,r1,pk,mat=GD,rim=.0,p0=60,p1=300,th=6,bone='shin'+s,sd=sd):
        def fn(u,v): d=p0+(p1-p0)*u; a=radians(d); y=y0+(y1-y0)*v+pk*max(0,1-abs(abs((d+180)%360-180)-90)/30)*(2*v-1); r=r0+(r1-r0)*v; return V((X+sd*(lx((y0+y1)/2)+sin(a)*r),y,lz(min(1335,(y0+y1)/2))+cos(a)*r)),V((sd*sin(a),0,cos(a)))
        B.sheet(bone,mat,fn,30,3,th,rim,3,.02,True); B.WT[len(B.P)-1]=rigid(B,bone,len(B.P[-1][2]))
    rg_(1000,1032,56,52,14,p0=118,p1=242); rg_(1185,1215,50,52,12,p0=118,p1=242); rg_(1290,1330,54,58,16,p0=118,p1=242); rg_(1345,1392,52,58,10,'r_pltS',p0=118,p1=242,bone='foot'+s); rg_(1385,1402,60,62,8,p0=118,p1=242,bone='foot'+s); rg_(1432,1448,50,52,0,p0=118,p1=242,bone='foot'+s)
# ==== 腰: 帯・前だれ・腰の板 ====
zH=lambda x,y:V((x,y,I(y,[560,620,700,800,950],[4,2,8,16,20])+I(y,[560,620,700,800,950],[88,100,104,104,100])*sqrt(max(0,1-min(1,((x-X)/I(y,[580,650,760,950],[122,170,205,215]))**2)))))
skw=lambda P:np.stack([(lambda t,u,s:np.eye(len(B.order))[B.order.index('hips')]*(1-t)+t*((1-u)*np.eye(len(B.order))[B.order.index('sk'+s)]+u*np.eye(len(B.order))[B.order.index('leg'+s)]))(sst(690,840,p.y)*sst(20,80,abs(p.x-X)),.55,'R' if p.x<X else 'L') for p in P])
tabw=lambda P:B.cw(['lcF1','lcF2','lcF3','lcF4'],[float(np.interp(p.y,[660,800,960,1120],[0,1,2,3])) for p in P])
fT=lambda x,y:V((x,y,I(y,[560,620,780,1100,1280,1460],[126,132,150,160,156,140])-((x-X)/62)**2*8+4*sin((x-X)*.11)*sst(760,1000,y)))
hipM=pmask(sh,[(395,600),(623,600),(668,640),(672,730),(692,820),(650,790),(560,745),(560,700),(458,700),(458,745),(368,790),(326,820),(346,730),(350,640)])
pale=(L0==4)&pmask(sh,[(325,775),(460,775),(455,945),(420,945),(395,955),(300,985)],[(693,775),(558,775),(563,945),(598,945),(623,955),(718,985)])
card(B,'hips',hipM|pale,np.where(pale,4,np.where(L0==4,6,L0)),CM,zH,skw,step=14,es=8,off=0)
TM=pmask(sh,[(455,618),(565,618),(566,700),(572,880),(584,1060),(562,1098),(552,1100),(562,1160),(512,1272),(458,1160),(468,1100),(458,1098),(436,1060),(448,880),(454,700)])
card(B,'lcF1',TM,np.where(L0==3,1,np.where(np.isin(L0,(1,6)),L0,1)),CM,fT,tabw,step=13,es=9)
PT=polys(c0['gold']&cv2.dilate(TM.astype(np.uint8),np.ones((9,9)))>0,close=2,amin=50,hole=40); relief(B,'lcF1',GD,PT,fT,7,6,2,3,step=7,wt=tabw)
PH=polys((c0['gold']>0)&(cv2.dilate(hipM.astype(np.uint8),np.ones((15,15)))>0)&~(cv2.dilate(TM.astype(np.uint8),np.ones((5,5)))>0),close=3,amin=60,hole=60); relief(B,'hips',GD,PH,zH,13,9,9,8,step=7,wt=skw)
PW=polys(c0['gold']&pmask(sh,[(415,570),(603,570),(603,640),(560,625),(540,612),(512,690),(480,612),(460,625),(415,640)]),close=4,amin=80,hole=60); relief(B,'hips',GD,PW,lambda x,y:fT(x,y)+V((0,0,3)),12,10,2,6,step=7,wt=lambda P:rigid(B,'hips',len(P)))
gem(B,'hips','r_gemV',X+3,612,148,18,36,13); k1=len(B.P); gem(B,'lcF1','r_gemV',X+3,790,162,17,42,12); B.WT[k1]=tabw(B.P[k1][2])
for sd in (-1,1):
    P=[(338,392),(432,392),(436,560),(405,650),(322,650)]; P=P if sd<0 else [(2*CX-x,y) for x,y in P][::-1]; relief(B,'chest','r_crim',[(P,[])],lambda x,y:V((x,y,-104+5*sin(x*.09))),3,8,0,3,-.26,step=14,wt=lambda P:rigid(B,'chest',len(P)))
# ==== すその布: 脚のうしろ ====
zS=lambda x,y:V((x+0,y,I(y,[640,900,1450],[-4,-30,-48])+I(y,[640,900,1450],[56,34,18])*sqrt(max(0,1-min(1,((x-X)/330)**2)))+7*sin((x-X)*.075+y*.004)))
RL=[(370,545),(345,640),(300,780),(262,900),(272,1050),(288,1170),(210,1235),(120,1405),(120,1500)]; RR=[(2*CX-x,y) for x,y in RL]
inn=pmask(sh,[(380,640),*RL[2:7],(120,1395),(130,1410),(230,1390),(300,1360),(400,1385),(470,1330),(512,1460),(555,1330),(615,1385),(720,1360),(790,1390),(890,1410),(900,1395),*RR[6:1:-1],(638,640)])
boot=pmask(sh,[(290,1330),(392,1330),(395,1480),(225,1480)],[(728,1330),(626,1330),(623,1480),(793,1480)])
fillL=np.where(cv2.dilate(boot.astype(np.uint8),np.ones((5,5)))>0,3,L0); legZone=pmask(sh,[(325,900),(436,900),(400,1330),(290,1330)],[(693,900),(582,900),(618,1330),(728,1330)]); fillL=np.where(legZone,np.where(fillL==1,6,3),fillL)
sw3=lambda P:np.stack([B.cw(['lcB1','lcB2','lcB3','lcB4'],[float(np.interp(p.y,[700,860,1040,1220],[0,1,2,3]))])[0]*.62+.38*(np.eye(len(B.order))[B.order.index('hips')]*(1-sst(760,980,p.y))+np.eye(len(B.order))[B.order.index('shin'+('R' if p.x<X else 'L') if p.y>1040 else 'leg'+('R' if p.x<X else 'L'))]*sst(760,980,p.y)) for p in P])
card(B,'hips',inn&S0&~boot,fillL,CM,zS,sw3,step=16,es=9)
# ==== マント ====
fx=flex(B,[(-78,[f'skC{i}R' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(78,[f'skC{i}L' for i in (1,2,3,4)])],-60,(500,600,'chest'))
RX=lambda y:I(y,[440,560,700,900,1100,1300,1460],[270,345,415,455,505,515,490]); RZ=lambda y:I(y,[440,560,700,900,1050,1300,1460],[130,175,225,330,420,470,480]); CZ=lambda y:I(y,[440,600,900,1400],[-86,-92,-78,-52])
arm=pmask(sh,[(180,580),(255,580),(262,700),(262,900),(240,960),(150,960),(150,760)],[(838,580),(763,580),(756,700),(756,900),(778,960),(868,960),(868,760)])
out=pmask(sh,[(100,545),*RL,(0,1500),(0,545)],[(918,545),*RR,(1023,1500),(1023,545)])
La=np.where(arm&(L0==4),6,L0)
_b=rowmax(S2&~pmask(sh,[(30,690),(150,690),(168,820),(140,960),(30,960)],[(994,690),(874,690),(856,820),(884,960),(994,960)]),lambda x:(x-512)/1.078,None); _a=rowmax(S0,lambda x:x-X,None)
RXb=lambda y:max(200,float(_b[int(min(1535,max(0,(y-62)*1.078+8)))])*.985); RXa=lambda y:max(200,float(_a[int(min(1535,max(0,y)))]))
def fA(x,y): o=x-X; r=min(1,abs(o)/RXa(y)); return V((x,y,CZ(y)+26*sqrt(max(0,1-r*r))-14+9*sin(o*.062+y*.006)*sst(560,760,y)))
card(B,'chest',out&S0&~pmask(sh,[(100,545),(918,545),(918,560),(100,560)]),La,CM,fA,fx,step=16,es=9,back=('r_vio',-.26))
def fB(xb,yb,k=0):
    y=Mb(yb); x=Mbx(xb); o=x-X; r=min(1,abs(o)/RXb(y)); c=max(0,1-r**2.3)**.8; a=asin(r)*(1 if o>0 else -1); f=11*sin(a*13+y*.004)*sst(520,760,y); return V((x+sin(a)*f*.5,y-60*c*sst(900,1450,y),CZ(y)-(RZ(y)+f-k)*c))
handB=pmask(sh,[(30,700),(150,690),(168,820),(140,950),(30,950)],[(994,700),(874,690),(856,820),(884,950),(994,950)])
MB=S2&~pmask(sh,[(0,0),(1023,0),(1023,470),(860,500),(720,470),(560,470),(560,1500),(720,1500),(720,1300),(815,1300),(815,1536),(225,1536),(225,1300),(300,1300),(300,1500),(460,1500),(460,470),(300,470),(160,500),(0,470)])&~(handB&(L2!=1)&(L2!=2))
half_=pmask(sh,[(0,455),(330,455),(345,600),(355,800),(345,900),(330,1050),(330,1330),(300,1536),(0,1536)],[(1023,455),(694,455),(679,600),(669,800),(679,900),(694,1050),(694,1330),(724,1536),(1023,1536)])
bootB=pmask(sh,[(232,1290),(378,1290),(385,1536),(215,1536)],[(792,1290),(646,1290),(639,1536),(809,1536)])
fillB=pmask(sh,[(112,700),(180,700),(175,970),(118,970),(140,820)],[(912,700),(844,700),(849,970),(906,970),(884,820)]); card(B,'chest',((S2&~handB)|fillB)&half_&~bootB,L2,CM,fB,fx,out=lambda p:V((p.x-X,0,p.z+60)),step=16,es=9)
# 後ろのすそと金の背骨
def fC(xb,yb): y=Mb(yb); x=Mbx(xb); o=x-X; r=min(1,abs(o)/250); return V((x,y,I(y,[560,640,900,1200,1450],[-74,-96,-160,-235,-262])+(1-sqrt(1-min(.98,r*r)))*150+6*sin(o*.09)*sst(640,850,y)))
cen=pmask(sh,[(400,560),(450,590),(512,570),(574,590),(624,560),(690,800),(700,1050),(690,1330),(630,1420),(560,1410),(512,1510),(464,1410),(394,1420),(334,1330),(324,1050),(334,800)])
bw=lambda P:np.stack([B.cw(['lcB1','lcB2','lcB3','lcB4'],[float(np.interp(p.y,[640,840,1040,1240],[0,1,2,3]))])[0] for p in P])
card(B,'hips',cen&S2&~bootB,L2,CM,fC,bw,out=(0,0,-1),step=15,es=9)
def bk(P): return P
relief(B,'lcB1',GD,polys(gB&pmask(sh,[(430,540),(594,540),(660,790),(600,1090),(560,1200),(552,1420),(512,1515),(472,1420),(464,1200),(424,1090),(364,790)]),close=3,amin=60,hole=60),fC,11,8,2,4,step=8,out=(0,0,-1),wt=bw)
relief(B,'chest',GD,polys(gB&pmask(sh,[(180,860),(330,860),(330,1300),(180,1300)],[(694,860),(844,860),(844,1300),(694,1300)]),close=3,amin=80,hole=60),fB,7,7,3,3,step=8,out=lambda p:V((p.x-X,0,p.z+60)),wt=fx)
relief(B,'chest',GD,polys(c0['gold']&pmask(sh,[(60,980),(170,980),(160,1240),(60,1240)],[(780,1020),(960,1020),(960,1240),(780,1240)]),close=3,amin=60,hole=60),fA,6,6,3,3,step=8,wt=fx)
# 腰の横の板
for sd,s in ((-1,'R'),(1,'L')):
    for a0,a1,y0,y1,k,pk in ((46,100,668,760,-12,34),(84,140,668,770,-10,34),(38,96,730,840,8,52),(88,146,730,850,10,52)):
        def pl(u,v,sd=sd): a=radians(a0+(a1-a0)*u); y=y0+(y1-y0)*v+pk*v*(1-abs(2*u-1)); r=1+.16*v; return V((X+sd*sin(a)*(166+k)*r,y,2+cos(a)*(100+k)*r)),V((sd*sin(a),0,cos(a)))
        B.sheet('hips','r_pltS',pl,14,8,5,.09,3,.03,True); B.WT[len(B.P)-1]=skw(B.P[-1][2])
# そで
for sd,s in ((-1,'R'),(1,'L')):
    def slv(u,v,sd=sd): a=2*pi*u; hem=I(abs(((degrees(a)+180)%360)-180),[0,60,120,180],[592,640,680,650])+16*(int(u*14)%2); y=514+(hem-514)*v; r=I(v,[0,1],[62,78]); c=I(v,[0,1],[258,276]); return V((X+sd*(c+sin(a)*r*1.05),y,-72+cos(a)*r+5*sin(a*7)*v)),V((sd*sin(a),0,cos(a)))
    B.sheet('arm'+s,'r_vio',slv,42,8,3,0,0,lambda u,v:.05+.12*sin(u*44)*v,True,cu=True); B.WT[len(B.P)-1]=np.stack([np.eye(len(B.order))[B.order.index('clav'+s)]*(1-sst(514,575,p.y))+np.eye(len(B.order))[B.order.index('arm'+s)]*sst(514,575,p.y) for p in B.P[-1][2]])
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
B.finish_ao(56)
B.save3('/home/claude/game/out/b_skel1.glb')
