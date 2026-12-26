import sdf as _s
q0=B.P[0]; BODY=BVHTree.FromPolygons(q0[2],q0[3]); BV=np.array([tuple(p) for p in q0[2]]); rg=random.Random(9)
def bodyw(pts): return np.stack([B.WT[0][((BV-np.array(tuple(p)))**2).sum(1).argmin()] for p in pts])
def rivet(b,p,r=8): B.blob(b,'r_metal',p,(r,r,r),.12,None,8,6)
def horn(b,P,r,k=4):
    B.rod(b,'r_bone',cat([tuple(p) for p in P],10),[(r*(1-(i/10)**1.5)+1.0,r*(1-(i/10)**1.5)+1.0) for i in range(11)],lambda t:.16-.34*(1-t)**3+.04*sin(t*40),12,2)
    a,b_=V(P[0]),V(P[1]); d=(b_-a).normalized(); B.rod(b,'r_iron',[tuple(a-d*14),tuple(a+d*12)],[(r*1.22,r*1.22),(r*1.10,r*1.10)],.08,12,2)
def ellp(c,r,ph,th,tilt=0,sd=1):   # ph: 0=前 90=外 / th: 0=真上
    d=V((sin(th)*sin(ph),-cos(th),sin(th)*cos(ph))); p=V((d.x*r[0],d.y*r[1],d.z*r[2])); n=V((d.x/r[0],d.y/r[1],d.z/r[2])); t=radians(tilt); R=lambda q:V((q.x*cos(t)-q.y*sin(t),q.x*sin(t)+q.y*cos(t),q.z)); p,n=R(p),R(n); return V((X+(c[0]+p.x)*sd,c[1]+p.y,c[2]+p.z)),V((n.x*sd,n.y,n.z))
# ==== 肩当て ====
def dome(sd,b,c,r,t0,edge,tilt,th=9,rim=.09,nu=40,nv=12,mat='r_iron',p0=0,p1=360,tone=0):
    def fn(u,v): ph=radians(p0+(p1-p0)*u); e=edge(degrees(ph)%360); return ellp(c,r,ph,radians(t0+(e-t0)*v),tilt,sd)
    B.sheet(b,mat,fn,nu,nv,th,rim,6,tone,True,cu=(p1-p0>=360),rimv=(t0>3,1))
zig=lambda a:88+(-9*max(0,1-abs(((a-55+180)%360)-180)/26))+(-9*max(0,1-abs(((a-125+180)%360)-180)/26))+(5*max(0,1-abs(((a-90+180)%360)-180)/30))
cR=(272,482,-82); rR=(148,178,140); cL=(268,476,-82); rL=(152,168,134)
dome(-1,'clavR',cR,rR,2,zig,10); dome(1,'clavL',cL,(rL[0]*.94,rL[1]*.96,rL[2]*.94),2,lambda a:62,8); dome(1,'clavL',cL,(rL[0]*1.04,rL[1]*1.0,rL[2]*1.04),50,zig,8)
def arcp(sd,b,c,lip,low,a0,a1,o0,o1,mat='r_iron',th=9):   # 首がわの立ち上がり
    def fn(u,v):
        a=radians(a0+(a1-a0)*u); ry=lip[0]+(low[0]-lip[0])*v; rz=lip[1]+(low[1]-lip[1])*v; d=V((0,-sin(a),cos(a))); p=V((X+sd*(o0+(o1-o0)*v),c[0]+d.y*ry,c[1]+d.z*rz)); return p,(d+V((-sd*.75,0,0)) if 0 else V((sd*.35,d.y,d.z)))
    B.sheet(b,mat,fn,26,5,th,.10,6,.05,True)
arcp(-1,'clavR',(462,-82),(236,152),(176,138),-22,202,126,214); arcp(1,'clavL',(452,-82),(150,136),(132,126),-8,190,150,214)
for a in (-8,28,62,118,152,186): 
    q=radians(a); rivet('clavR',(X-168,462-sin(q)*214,-82+cos(q)*156))
horn('clavR',[(X-228,345,-128),(X-262,250,-158),(X-240,170,-146),(X-204,108,-122)],44); horn('clavR',[(X-352,398,-60),(X-392,350,-58),(X-378,302,-54)],20) if 0 else None
horn('clavR',[(X-318,378,-36),(X-346,342,-32),(X-344,300,-30)],22); horn('clavR',[(X-372,440,-52),(X-398,414,-50),(X-392,376,-48)],19); horn('clavR',[(X-330,390,-160),(X-368,360,-180),(X-372,322,-186)],17)
horn('clavL',[(X+300,392,-48),(X+376,330,-44),(X+384,240,-40),(X+334,146,-38)],47); horn('clavL',[(X+252,336,-30),(X+280,310,-24),(X+283,268,-22)],19); horn('clavL',[(X+300,372,-150),(X+340,336,-176),(X+344,300,-180)],18)
for p,t in (((300,430,52),(306,420,92)),((345,420,20),(372,408,48)),((225,400,46),(222,382,84)),((300,420,-216),(308,408,-252)),((230,390,-206),(228,372,-246))):
    for sd,b in ((-1,'clavR'),(1,'clavL')): B.spike(b,'r_metal',(X+p[0]*sd,p[1],p[2]*.96),(X+t[0]*sd,t[1],t[2]),17,4,.05)
# 肩の毛皮: 首がわのえりと, 肩当ての下
def furput(b,o,L,w,seed,**k): B.fur3(b,o,L,w,seed,**k)
for sd,b in ((-1,'clavR'),(1,'clavL')):
    o=[]
    for j in range(3):
        for i in range(26):
            a=radians(-34+250*(i+rg.random())/26); r=I(j,[0,3],[.98,.84]); big=1.25 if sd>0 else 1; R=(222 if sd<0 else 176,146); p=V((X+sd*(132-j*9),(462 if sd<0 else 448)-sin(a)*R[0]*r,-82+cos(a)*R[1]*r)); d=V((-sd*(.55+.25*rg.random()),.55+rg.uniform(-.2,.5)+(-.3*sin(a) if j==0 else 0),.35*cos(a)+rg.uniform(-.2,.2))); o.append((p,d,V((-sd*.6,-sin(a)*.7,cos(a)*.8)),rg.uniform(.75,1.3)*(big if j<2 else 1)))
    furput(b,o,74,21,3+sd)
    o=B.ring((X+sd*290,474,-86),(X+sd*303,600,-90),134,126,sd,30,2,.95,.30,seed=5+sd); furput(b,o,56,22,7+sd)
# ==== 肩から下がる赤い布(紋つき) ====
def cloth(chain,x0,x1,y0,ye,zf,nu=16,nv=12,mat='r_red',th=4,tone=0,bl=None,fold=7,seed=1):
    """x0(v),x1(v): 左右の端 / ye(u): 下の端 / zf(u,v): 奥行き"""
    H=[B.N[b][1].y for b in chain]; g=random.Random(seed)
    def fn(u,v):
        y=y0+(ye(u)-y0)*v; vv=(y-y0)/300; x=x0(v)+(x1(v)-x0(v))*u; z=zf(u,v)+fold*sin(u*13+v*2+seed)*min(1,v*2.5); return V((x,y,z)),V((0,0,1)) if zf(.5,.5)>-40 else V((0,0,-1))
    wt=lambda T:B.cw(chain,[float(np.interp(y0+(ye(u)-y0)*v,H,range(len(H)))) for u,v in T])
    t=tone if callable(tone) else (lambda u,v:tone+.13*sin(u*13+v*2+seed+1.2)-.10*v*(1 if v>.7 else 0)); B.sheet(chain[0],mat,fn,nu,nv,th,0,0,t,False if 0 else True,wt=wt); return fn
def teeth(base,A,seed,n=7):
    g=random.Random(seed); P=[(i/n+(g.uniform(-.03,.03) if 0<i<n else 0),(A if i%2 else 0)*g.uniform(.5,1.15)) for i in range(n+1)]
    return lambda u:base(u)+float(np.interp(u,[p[0] for p in P],[p[1] for p in P]))
EM=[[(-62,72),(-34,86),(-12,112),(0,150),(0,186),(-15,138),(-30,108),(-46,96)],[(-50,12),(-33,38),(-24,62),(0,86),(0,108),(-26,84),(-44,66)],[(-13,30),(0,0),(13,30),(0,48)],[(-22,38),(-7,58),(0,62),(0,80),(-14,68)]]
def emblem(chain,x,y,k,zf,z1=1,rot=0):
    H=[B.N[b][1].y for b in chain]
    for q in EM:
        for sg in ((1,-1) if len(q)!=4 or q[0][0]!=-13 else (1,)):
            P=[V((x+px*k*sg,y+py*k)) for px,py in q]; P=P if sg>0 else P[::-1]; B.pillow(chain[0],'r_mark',[(p.x,p.y) for p in P],0,2.4,1,0,sm=1,step=9,prof='flat',bev=2,on=zf); vs=B.P[-1][2]; B.WT[len(B.P)-1]=B.cw(chain,[float(np.interp(v.y,H,range(len(H)))) for v in vs])
for sd,s_,xa,xb,yb,sc in ((-1,'R',262,178,700,.60),(1,'L',164,240,662,.56)):
    ch=['sc'+s_,'sc2'+s_]; L_,R_=sorted((X+sd*xa,X+sd*xb)); z0=88
    fn=cloth(ch,lambda v:L_+4*v,lambda v:R_-8*v,438 if sd>0 else 470,teeth(lambda u:yb-70+60*(1-abs(u-.55)*2),44,3+sd,6),lambda u,v:z0+22*sin(pi*u)+26*(1-v),12,10,seed=2+sd); emblem(ch,(L_+R_)/2,528 if sd<0 else 520,sc,lambda x,y:z0+42+18*max(0,1-abs(x-(L_+R_)/2)/40))
    cloth(ch,lambda v:L_-10,lambda v:R_+18,428,teeth(lambda u:500,60,8+sd,6),lambda u,v:z0+16+30*sin(pi*u)-6*v,12,6,tone=-.10,seed=6)
    cloth(ch,lambda v:X+sd*290-26,lambda v:X+sd*290+26,470,teeth(lambda u:680,90,18+sd,4),lambda u,v:-196-26*v,8,10,seed=5)
B.sheet('clavL','r_red',lambda u,v:(V((X+126+u*98,404+v*52+u*16,96+30*sin(pi*u)-14*v)),V((0,-.4,1))),12,5,8,0,0,lambda u,v:.14*sin(u*9+v*6),True)
# ==== たすきの革ベルト ====
def strap(P,w,mat='r_leather',th=7,n=64,close=True,off=3):
    Q=cat([(X+x,y,z) for x,y,z in P],n); H=[];Nn=[]
    for p in Q: h=BODY.find_nearest(p); nn=h[1].normalized(); nn=nn if nn.dot(V((p.x-X,0,p.z)))>=0 else -nn; H.append(h[0]); Nn.append(nn)
    for _ in range(3): H=[(H[max(0,i-1)]+H[i]*2+H[min(n,i+1)])/4 for i in range(n+1)]; Nn=[(Nn[max(0,i-1)]+Nn[i]+Nn[min(n,i+1)]).normalized() for i in range(n+1)]
    def fn(u,v): t=u*n; i=min(n-1,int(t)); f=t-i; p=H[i].lerp(H[i+1],f); nn=Nn[i].lerp(Nn[i+1],f).normalized(); d=(H[min(n,i+2)]-H[max(0,i-1)]).normalized(); s=d.cross(nn).normalized(); return p+s*(v-.5)*w+nn*off,nn
    B.sheet('chest',mat,fn,n,4,th,.16,2,lambda u,v:.03*sin(u*60),True,cu=True); B.WT[len(B.P)-1]=bodyw(B.P[-1][2]); return fn
sf=strap([(-186,346,-30),(-190,400,60),(-168,470,130),(-118,535,165),(-64,589,168),(0,642,165),(62,692,150),(130,730,100),(166,735,10),(150,695,-90),(70,610,-140),(0,552,-150),(-92,490,-160),(-160,420,-140),(-186,362,-90)],52)
def buckle(u,w,h):
    p,n=sf(u,.5); d=(sf(u+.01,.5)[0]-sf(u-.01,.5)[0]).normalized(); s=d.cross(n).normalized(); p=p+n*11; P=[p+d*w+s*h,p-d*w+s*h,p-d*w-s*h,p+d*w-s*h]
    for i in range(4): a,b=P[i],P[(i+1)%4]; e=(b-a).normalized()*5; B.rod('chest','r_metal',[tuple(a-e),tuple(b+e)],[(6.5,5)]*2,.10,6,1); B.WT[len(B.P)-1]=np.repeat(bodyw([p]),len(B.P[-1][2]),0)
    B.rod('chest','r_metal',[tuple(p-d*w),tuple(p+d*w*1.05+n*3)],[(4.5,4.5),(2.5,2.5)],.16,6,1); B.WT[len(B.P)-1]=np.repeat(bodyw([p]),len(B.P[-1][2]),0)
buckle(.262,24,34); buckle(.155,15,28); buckle(.80,17,32)
# ==== 腰帯とどくろ ====
def belt(y0,y1,rx,rz,cz,mat,th,rim=.14,tone=0,p0=0,p1=360,wav=0,nu=60,bone='hips'):
    def fn(u,v): a=radians(p0+(p1-p0)*u); r=1+wav*sin(a*8)*.02; k=1+.05*v; return V((X+sin(a)*rx*r*k,y0+(y1-y0)*v,cz+cos(a)*rz*r*k)),V((sin(a),0,cos(a)))
    B.sheet(bone,mat,fn,nu,3,th,rim,3,tone,True,cu=p1-p0>=360); B.WT[len(B.P)-1]=np.eye(len(B.order))[[B.order.index(bone)]*len(B.P[-1][2])]
belt(712,812,178,154,18,'r_leather',9); belt(682,722,172,148,18,'r_iron',10,.2,.04); belt(738,762,182,157,18,'r_leather',8,.2,.12)
for a in range(-60,61,15): 
    q=radians(a); rivet('hips',(X+sin(q)*188,702,18+cos(q)*164),5)
o=B.ring((X,704,14),(X,800,14),190,160,1,34,3,.75,.7,ph=(98,262),seed=11); furput('hips',o,54,21,11)
for sd in (-1,1):   # わきの留め金
    q=radians(48*sd); c=V((X+sin(q)*196,775,18+cos(q)*172)); n=V((sin(q),0,cos(q))); s=V((0,1,0)).cross(n); P=[c+s*24+V((0,-36,0)),c-s*24+V((0,-36,0)),c-s*24+V((0,36,0)),c+s*24+V((0,36,0))]
    for i in range(4): B.rod('hips','r_metal',[tuple(P[i]),tuple(P[(i+1)%4])],[(6.5,5)]*2,.08,6,1)
def rigid_new(k0,b):
    for k in range(k0,len(B.P)): B.WT[k]=np.eye(len(B.order))[[B.order.index(b)]*len(B.P[k][2])]
k0=len(B.P)
B.pillow('hips','r_iron',[(X-88,712),(X-78,690),(X,656),(X+78,690),(X+88,712),(X+84,800),(X+56,838),(X-56,838),(X-84,800)],160,20,6,0,sm=1,step=14,prof='flat',bev=9)
K=Clay(CX); K.ell('hips',(0,738,192),(58,58,42),m=0,k=10); K.ell('hips',(0,700,196),(36,24,34),m=0,k=24); K.cap('hips',(10,770,238),(54,742,218),10,12,k=9); K.ell('hips',(0,800,206),(30,30,30),m=0,k=16); K.ell('hips',(46,794,194),(17,13,24),(0,0,-20),k=9); K.cap('hips',(44,806,200),(24,826,212),9,8,k=9)
K.ell('hips',(29,782,234),(18,13,22),(0,0,-24),k=5,op='-'); K.ell('hips',(7,808,238),(5,13,12),(0,0,14),k=4,op='-'); K.cap('hips',(0,684,232),(0,754,240),2.5,2,k=6,op='-',m=0); K.cap('hips',(20,704,228),(40,724,220),1.6,1.6,k=4,op='-')
for x,l in ((8,34),(21,42),(33,30)): K.cap('hips',(x,812,222-x*.4),(x*.96,812+l,220-x*.4),9,3.5,k=5)
v,f,c=K.mesh(3,7000); B.put('hips','r_bone',v,f,[(1.,.50+.26*float(c[i]),nz(*v[i],.05)) for i in range(len(v))])
for sd in (-1,1):
    B.blob('hips','r_mouth',(X+29*sd,783,212),(18,14,12),-.4); B.blob('hips','r_mouth',(X+7*sd,808,220),(6,13,8),-.3)
    B.rod('hips','r_bone',cat([(X+48*sd,782,186),(X+92*sd,800,186),(X+124*sd,770,186),(X+130*sd,722,190),(X+110*sd,676,196)],12),[(29*(1-(i/12)**1.8)+1,)*2 for i in range(13)],lambda t:.14-.22*(1-t)**4,12,2)
rigid_new(k0,'hips')
# ==== 前と後ろの布, 腰の毛皮と板 ====
F_=['lcF1','lcF2','lcF3']; K_=['lcB1','lcB2','lcB3']
cloth(F_,lambda v:X-104+10*v,lambda v:X+110-14*v,800,teeth(lambda u:1100-60*abs(u-.5),90,31,9),lambda u,v:152+14*sin(pi*u)+4*v,18,12,tone=-.22,seed=4)
cloth(F_,lambda v:X-92-10*sin(v*3)+26*v,lambda v:X+100+6*sin(v*3)-24*v,808,teeth(lambda u:1110+90*max(0,1-abs(u-.47)*2)**1.5,74,33,9),lambda u,v:176+20*sin(pi*u)-2*v,22,16,seed=3,fold=5)
emblem(F_,X+6,862,1.2,lambda x,y:203-14*(abs(x-X-4)/70)**2+5*sin((x-X+92)/192*13+3+(y-808)/400*2)*.4)
cloth(K_,lambda v:X-122+14*v,lambda v:X+122-14*v,752,teeth(lambda u:1060+150*max(0,1-abs(u-.5)*2)**1.4,70,41,9),lambda u,v:-122-24*sin(pi*u)-30*sin(v*2.4),22,16,seed=7,fold=6)
for sd,s_ in ((-1,'R'),(1,'L')):
    ch=['sk'+s_]
    def side(a0,a1,y0,ye,rx,rz,fl,mat,seed,th=5,tone=0,nu=12,nv=8,A=50,nt=5,rim=0):
        E=teeth(lambda u:ye,A,seed,nt) if A else (lambda u:ye)
        def fn(u,v): a=radians(a0+(a1-a0)*u); k=1+fl*v; f=5*sin(u*12+seed)*v if not rim else 0; return V((X+sd*sin(a)*(rx*k+f),y0+(E(u)-y0)*v,18+cos(a)*(rz*k+f))),V((sd*sin(a),0,cos(a)))
        B.sheet('sk'+s_,mat,fn,nu,nv,th,rim,3,tone if rim else (lambda u,v:tone+.12*sin(u*12+seed+1)),True)
    side(24,74,770,915,196,164,.26,'r_red',51,A=60,tone=-.02) if sd<0 else side(30,78,775,890,190,158,.24,'r_leather',52,A=20,rim=.08)
    side(98,162,755,1010,196,150,.46,'r_red',55+sd,A=90,nt=6,nv=10); side(112,150,755,1060,176,142,.55,'r_red',58+sd,A=110,nt=4,tone=-.12)
    for a0,a1,y1,k in ((36,60,905,0),(56,80,915,4),(76,100,900,0),(28,50,850,8),(48,74,856,12),(72,96,850,8)): side(a0,a1,778,y1,212+k,172+k,.24,'r_iron',1,7,-.02,4,4,0,1,.14)
    o=[]
    for j in range(8):
        for i in range(11):
            a=radians(16+108*(i+rg.random())/11); y=806+j*20+rg.uniform(-8,8); y+=30*sin(a); k=1.0+.22*(y-790)/160; low=1.15 if j>5 else .9; n=V((sd*sin(a),0,cos(a))); o.append((V((X+sd*sin(a)*216*k,y,22+cos(a)*160*k)),V((sd*sin(a)*.22+rg.uniform(-.2,.2),1,cos(a)*.18+rg.uniform(-.2,.2))),n,low*rg.uniform(.8,1.25)))
    furput('sk'+s_,o,84,27,21+sd)
    o=[(V((X+sd*(118+rg.uniform(-14,22)),764+j*23,-134-j*5)),V((sd*.12+rg.uniform(-.2,.2),1,-.1)),V((0,0,-1)),rg.uniform(.8,1.2)) for j in range(9) for _ in range(3)]; furput('sk'+s_,o,58,22,31+sd)
# ==== 手甲 ====
for sd,s_ in ((-1,'R'),(1,'L')):
    A0,B0=V((X+sd*322,700,-98)),V((X+sd*379,938,-50)); ax=(B0-A0).normalized(); fw=(V((0,0,1))-ax*ax.z).normalized(); lt=(V((sd,0,0))-ax*ax.x*sd).normalized(); b='fore'+s_
    def tubep(t0,t1,rx,rz,p0,p1,mat,th,rim,rh=4,tone=0,nu=24,nv=6,cu=False,fl=0,ox=0,bone=b,A0=A0,B0=B0,ax=ax,fw=fw,lt=lt,**k):
        def fn(u,v): a=radians(p0+(p1-p0)*u); t=t0+(t1-t0)*v; q=1+fl*(2*v-1)**2; e=fw*cos(a)*rz*q+lt*(sin(a)*rx*q); return A0.lerp(B0,t)+e+lt*ox,(fw*cos(a)*rx+lt*sin(a)*rz)
        B.sheet(bone,mat,fn,nu,nv,th,rim,rh,tone,True,cu=cu,**k); return fn
    tubep(.10,.94,68,74,0,360,'r_leather',6,.06,2,-.02,32,5,True); [tubep(t,t+.10,72,78,0,360,'r_leather',6,.2,2,.10,32,2,True) for t in (.26,.72)]
    pf=tubep(.02,1.06,79,88,8,172,'r_iron',10,.10,6,0,26,8,fl=.10)
    pc=tubep(.0,1.08,89,98,38,58,'r_iron',8,.18,5,.06,4,8,fl=.10)
    for u in (.12,.30,.55,.80,.95):
        for v in (.18,.5,.84): 
            p,n=pf(u,v); (rivet(b,tuple(p+n.normalized()*12),6) if u in(.12,) else B.spike(b,'r_metal',tuple(p+n.normalized()*6),tuple(p+n.normalized()*34),13,4,.06))
    o=B.ring(tuple(A0+V((sd*-4,-22,0))),tuple(B0),70,80,sd,26,3,.45,.85,seed=40+sd); furput(b,o,70,23,41+sd)
    o=B.ring(tuple(A0.lerp(B0,.98)),tuple(B0+ax*60),66,74,sd,13,1,.9,.35,ph=(30,170),seed=44+sd); furput(b,o,44,20,45+sd)
    # 手の爪
    for i,(z,l,r) in enumerate(((42,1.,20),(8,1.06,21),(-26,1.,20),(-56,.88,18)),1): B.blob(f'f{i}b{s_}','r_nail',(X+sd*346,1030+88*l+10,z+8),(13,9,12),0,None,8,6)
    B.blob('thb'+s_,'r_nail',(X+sd*289,1058,68),(10,16,8),0,None,8,6)
    # ==== すね当て・足 ====
    L='shin'+s_; o_=lambda x,y,z:V((X+sd*x,y,z))
    def rg_(A,B1,r0,r1,mat,th,rim,p0=0,p1=360,bone=L,rh=5,tone=0,nu=34,nv=4,tilt=0,pk=0):
        A,B1=o_(*A),o_(*B1)
        def fn(u,v): a=radians(p0+(p1-p0)*u); c=A.lerp(B1,v); rx=r0[0]+(r1[0]-r0[0])*v; rz=r0[1]+(r1[1]-r0[1])*v; y=tilt*cos(a)-pk*max(0,1-abs(((degrees(a)+180)%360)-180)/38); return c+V((sd*sin(a)*rx,y,cos(a)*rz)),V((sd*sin(a)*rz,-.0,cos(a)*rx))
        B.sheet(bone,mat,fn,nu,nv,th,rim,rh,tone,True,cu=p1-p0>=360)
    rg_((184,1212,-4),(191,1345,-20),(80,88),(74,84),'r_iron',10,.0,nv=6); rg_((184,1218,-4),(185,1262,-8),(86,95),(80,92),'r_iron',9,.18,tone=.04); rg_((190,1300,-18),(191,1352,-18),(80,90),(88,98),'r_iron',9,.18,pk=16,tone=.02)
    rg_((193,1338,-14),(198,1388,-6),(84,96),(98,108),'r_iron',9,.18,pk=18,bone='foot'+s_,tone=.02); rg_((200,1374,0),(212,1424,18),(90,102),(108,118),'r_iron',9,.18,pk=18,tilt=0,bone='foot'+s_,tone=.04)
    rg_((193,1398,-30),(195,1492,-44),(66,72),(68,76),'r_iron',9,.10,88,272,bone='foot'+s_); rg_((193,1440,-36),(195,1462,-40),(72,78),(74,80),'r_iron',8,.2,88,272,bone='foot'+s_,tone=.05)
    for a in (90,-90): q=radians(a); B.blob('foot'+s_,'r_metal',tuple(o_(204+sin(q)*108,1402,-8)),(13,18,18),.05,None,10,8)
    for a,y in ((60,1290),(60,1240),(120,1245),(120,1300)): q=radians(a); p=o_(188+sin(q)*84,y,-12+cos(q)*95); B.spike(L,'r_metal',tuple(p),tuple(p+V((sd*sin(q)*26,-4,cos(q)*26))),13,4,.05)
    o=B.ring((X+sd*178,1168,8),(X+sd*184,1290,0),84,90,sd,28,3,.7,.62,seed=60+sd); furput(L,o,74,24,61+sd)
    rg_((168,1098,24),(170,1132,22),(78,82),(76,80),'r_leather',7,.2,92,268,bone=L,rh=2); rg_((168,1060,34),(176,1165,20),(92,90),(88,88),'r_iron',9,.14,62,112,bone=L,tone=.02)
    for x,y,z,r,q in TO: B.blob('toe'+s_,'r_nail',(X+sd*(x+2),y-7,z+13+r*.45),(r*.62,r*.52,r*.62),0,None,10,8)
# ==== 大斧 ====
k0=len(B.P); ix=lambda p:(p[0]/.8257+106,p[1]/.8257+12); GP=V((*ix((262,890)),0)); HD=(V((*ix((348,350)),0))-V((*ix((236,1080)),0))).normalized(); PD=V((HD.y,-HD.x,0)); PD=PD if PD.x<0 else -PD; SC=.80; WP=B.N['weapon'][1]
ax=lambda *P:[ix(p) for p in P]; pl=lambda mat,P,t,bev,tone=0,step=18:B.pillow('weapon',mat,ax(*P),0,t,t,tone,sm=1,step=step,prof='flat',bev=bev)
pl('r_metal',[(195,48),(150,70),(110,105),(75,150),(48,205),(30,270),(19,350),(20,430),(30,500),(48,555),(78,612),(90,555),(105,515),(130,470),(150,450),(190,432),(176,405),(180,370),(205,358),(222,362),(232,395),(250,362),(290,332),(330,320),(330,120),(302,92),(300,60),(310,24),(255,40),(205,80),(222,92),(224,112),(205,124),(182,114),(174,95),(180,70)],13,16,.05)
pl('r_iron',[(168,118),(120,175),(88,240),(72,330),(74,420),(92,480),(118,452),(168,418),(158,392),(166,356),(205,342),(250,338),(300,318),(330,300),(330,130),(290,112),(262,140),(222,150),(190,142)],19,7,-.02)
for P in ([(176,142),(186,190),(210,205),(236,170),(262,160),(296,140),(282,180),(300,200),(290,250),(262,262),(244,290),(238,340),(233,394),(222,340),(210,300),(196,262),(170,280),(140,322),(124,290),(150,250),(172,230),(164,190)],[(300,158),(342,158),(328,200),(310,190)]): pl('r_red',P,21.5,3,.02)
pl('r_iron',[(284,88),(340,100),(430,150),(436,190),(412,215),(404,250),(396,262),(400,330),(290,322),(298,288),(312,268),(318,210),(300,170),(278,140)],38,12,.03); pl('r_iron',[(300,262),(396,262),(402,334),(286,322)],46,10,.05); pl('r_iron',[(290,95),(350,95),(432,150),(420,185),(360,150),(276,140)],46,10,.05)
pl('r_metal',[(340,82),(400,45),(452,8),(458,70),(468,140),(440,152),(420,120),(365,104)],20,16,.0); pl('r_metal',[(436,170),(462,166),(492,150),(498,186),(522,230),(490,226),(468,240),(454,272),(440,254),(412,248),(414,200)],18,12,.02)
for x,y in ((348,132),(415,165)):
    for z in (1,-1): B.blob('weapon','r_metal',(*ix((x,y)),z*47),(12,12,8),.1,None,8,6)
rp=lambda mat,P,R,tone,n=8,sub=1:B.rod('weapon',mat,[(*ix(p),0) for p in P],[(r,r) for r in R],tone,n,sub,True)
rp('r_leather',[(346,320),(296,680),(240,1030)],[34,33,32],-.04,8,3)
for i in range(6): t=i/5; rp('r_red',[(332+t*-10,385+t*78),(331+t*-10,392+t*78),(329+t*-10,402+t*78)],[41,45,40],.05*(-1)**i,10)
for i in range(14): t=i/13; rp('r_red',[(284-t*32,696+t*190),(283-t*32,702+t*190),(281-t*32,712+t*190)],[39,43,39],.05*(-1)**i,10)
rp('r_iron',[(243,1000),(240,1030)],[42,46],.04); rp('r_iron',[(241,1020),(238,1062),(226,1108),(206,1180),(190,1243)],[48,78,86,44,2],.0,6)
for a in range(4):
    q=radians(a*90+20); c=V((*ix((232,1090)),0)); n=PD*cos(q)+V((0,0,sin(q))); B.spike('weapon','r_metal',tuple(c+n*58),tuple(c+n*132+HD*8),26,4,.03)
def axrib(P,W,s): 
    n1=len(B.P); g=random.Random(s); Q=cat([(*ix(p),z) for p,z in P],16); vs=[];cs=[]
    for i,p in enumerate(Q):
        d=(Q[min(16,i+1)]-Q[max(0,i-1)]).normalized(); u=V((-d.y,d.x,0)); w=I(i/16,[0,.2,.8,1],[W*.6,W,W*.8,W*.1])*(1 if i%3 else .65)
        for y in (-w,0,w): vs.append(p+u*y+V((0,0,6*sin(i*.7+y*.1)))); cs.append((1.,.5+.14*sin(i+y*.1),.5))
    N=len(vs); fs=[(i*3+k,i*3+k+1,i*3+k+4,i*3+k+3) for i in range(16) for k in (0,1)]; B.add('weapon','r_red',vs+[v+V((0,0,3)) for v in vs],fs+[tuple(N+q for q in f)[::-1] for f in fs],cs*2,True)
axrib([((310,455),20),((240,490),40),((185,570),44),((150,660),50),((140,780),52)],24,1); axrib([((300,460),-10),((250,520),-30),((235,600),-34),((205,690),-36)],20,2); axrib([((312,700),20),((325,745),36),((338,785),40)],12,3)
for k in range(k0,len(B.P)):
    q=B.P[k]; vs=[]
    for p in q[2]: d=V((p.x,p.y,0))-V((GP.x,GP.y,0)); vs.append(V((WP.x+p.z*SC,WP.y+d.dot(PD)*SC,WP.z+d.dot(HD)*SC)))
    B.P[k]=(q[0],q[1],vs,*q[3:])
rigid_new(k0,'weapon')
