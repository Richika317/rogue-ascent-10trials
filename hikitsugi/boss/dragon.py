# 炎竜: 真正面・左・後ろ・右の4面図から。px = 正面図の画素(中心 768), z = 800 - 横の図の x
from sdf import *
CX=768; X=CX; B=Boss3(150,CX,922); B.rimt=.16
BN=[('hips',None,(X,640,-200)),('belly','hips',(X,640,-60)),('chest','belly',(X,610,120)),('neck1','chest',(X,530,225)),('neck2','neck1',(X,450,248)),('neck3','neck2',(X,375,272)),('head','neck3',(X,310,315)),('jaw','head',(X,335,330)),
 ('tail1','hips',(X,635,-320)),('tail2','tail1',(X+2,682,-430)),('tail3','tail2',(X+15,750,-535)),('tail4','tail3',(X+62,822,-602)),('tail5','tail4',(X+150,872,-612)),('tail6','tail5',(X+245,874,-570)),('tail7','tail6',(X+312,820,-505))]
W_={1:[(330,185,-30),(490,238,-195),(652,382,-335),(716,562,-405)],2:[(330,185,-30),(515,360,-165),(560,630,-200),(475,885,-105)],3:[(330,185,-30),(400,340,-150),(410,520,-270),(388,692,-335)],4:[(330,185,-30),(318,330,-140),(290,470,-230),(262,632,-290)]}
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('legF'+s,'chest',q(118,560,185)),('shinF'+s,'legF'+s,q(164,698,138)),('footF'+s,'shinF'+s,q(176,846,214)),('toeF'+s,'footF'+s,q(192,888,262)),
         ('legB'+s,'hips',q(105,640,-215)),('shinB'+s,'legB'+s,q(152,775,-150)),('footB'+s,'shinB'+s,q(146,792,-305)),('toeB'+s,'footB'+s,q(176,892,-262)),
         ('wA'+s,'chest',q(62,512,85)),('wB'+s,'wA'+s,q(172,468,-98))]
    for i in range(1,5): BN+=[(f'w{i}a{s}','wB'+s,q(*W_[i][0])),(f'w{i}b{s}',f'w{i}a{s}',q(*W_[i][1])),(f'w{i}c{s}',f'w{i}b{s}',q(*W_[i][2]))]
for n,p,c in BN: B.bone(n,p,c)
C=Clay(CX)
# ---- 胴・首 ----
C.ell('chest',(0,622,205),(108,138,148),m=0,k=20); C.ell('belly',(0,650,40),(94,98,170),m=0,k=50); C.ell('hips',(0,646,-190),(100,98,142),m=0,k=50)
C.cap('neck1',(0,575,215),(0,460,244),98,74,k=40,m=0); C.cap('neck2',(0,460,244),(0,385,268),74,64,k=20,m=0); C.cap('neck3',(0,385,268),(0,312,312),64,56,k=20,m=0)
C.ell('chest',(82,555,160),(76,84,94),(0,0,14),k=30); C.cap('chest',(40,505,100),(70,520,-20),48,40,k=40); C.cap('belly',(0,555,60),(0,555,-260),42,40,k=40,m=0)
# ---- しっぽ ----
TL=[(0,640,-300),(2,682,-430),(15,750,-535),(62,822,-602),(150,872,-612),(245,874,-570),(312,820,-505),(330,745,-458),(296,688,-430)]; TR=[88,74,61,51,42,34,25,14,3]
TP=[tuple(p) for p in cat(TL,16)]; 
for i in range(16): t=i/16*8; C.cap(f'tail{min(7,int(t)+1)}',TP[i],TP[i+1],I(t,range(9),TR),I(t+.5,range(9),TR),14,m=0)
# ---- 前足 ----
C.ell('legF*',(134,600,178),(52,96,74),(8,0,-6),k=16); C.cap('legF*',(128,580,180),(164,698,140),46,42,k=12); C.ell('legF*',(176,650,150),(40,62,50),(20,0,-12),k=10)
C.cap('shinF*',(164,698,140),(176,846,214),42,30,k=12); C.ell('shinF*',(188,742,150),(34,70,42),(-22,0,-4),k=9); C.ell('shinF*',(150,742,176),(28,64,34),(-22,0,4),k=9)
C.ell('shinF*',(172,800,196),(18,52,18),(-24,0,0),k=8); C.ell('footF*',(180,874,226),(48,34,50),k=16); C.ell('footF*',(190,892,250),(62,25,46),k=16)
def paw(b,tb,L,k=1):
    for x,y,z,r in L:
        C.cap(b,(x*.6+72,866,L[1][2]-62),(x,y-6,z-24),r,r+1,k=8); C.ell(b,(x,y-14,z-24),(r+1,r-1,r+4),k=6); C.cap(tb,(x,y-6,z-24),(x+(x-190)*.06,y,z),r+1,r-2,k=6)
FT=[(132,894,290,17),(170,896,318,19),(216,897,318,19),(254,896,288,17)]; BT=[(118,894,-232,17),(158,896,-204,19),(204,897,-204,19),(242,896,-234,17)]
paw('footF*','toeF*',FT); C.cap('footF*',(214,872,196),(262,892,190),18,12,k=12)
# ---- 後ろ足 ----
C.ell('legB*',(116,672,-190),(60,110,98),(14,0,-6),k=20); C.cap('legB*',(112,650,-205),(152,772,-152),58,46,k=16); C.ell('legB*',(156,730,-146),(42,76,54),(0,0,-6),k=10)
C.cap('shinB*',(152,775,-152),(146,792,-300),46,32,k=14); C.ell('shinB*',(152,796,-215),(36,40,68),k=10); C.cap('footB*',(146,790,-305),(160,872,-282),34,34,k=14); C.ell('footB*',(172,890,-258),(60,27,52),k=16); paw('footB*','toeB*',BT)
# ---- 翼の腕 ----
C.cap('wA*',(48,520,90),(172,468,-98),54,38,k=34); C.cap('wB*',(172,468,-98),(330,188,-30),40,24,k=16); C.ell('wB*',(212,400,-86),(34,72,40),(0,0,28),k=18)
# ---- 頭 ----
C.ell('head',(0,276,322),(58,58,70),m=0,k=20); C.ell('head',(0,274,384),(48,42,60),m=0,k=20); C.cap('head',(0,290,410),(0,302,480),38,29,k=14,m=0); C.cap('head',(18,312,420),(15,318,482),18,15,k=8); C.ell('head',(16,293,488),(12,11,17),k=7); C.ell('head',(23,293,498),(4,5,7),(0,30,20),k=4,op='-')
C.cap('head',(12,262,428),(54,232,366),13,17,k=7); C.cap('head',(54,232,366),(76,212,322),17,7,k=8); C.ell('head',(38,271,400),(17,7,16),(0,24,-18),k=5,op='-'); C.cap('head',(22,316,468),(50,318,372),8,14,k=8); C.ell('head',(52,298,352),(22,28,34),k=12); C.cap('head',(50,288,392),(80,276,340),9,5,k=7)
C.cap('head',(0,250,404),(0,276,474),10,7,k=8,m=0); C.cap('head',(13,262,440),(16,276,476),6,4,k=6)
for i in range(4): C.cap('head',(12+i*2,276+i*4,470-i*18),(30+i*3,282+i*4,462-i*18),1.8,1,k=4,op='-')
C.cap('jaw',(40,336,338),(17,404,432),19,12,k=14); C.cap('jaw',(0,366,372),(0,412,438),26,15,k=16,m=0); C.ell('jaw',(0,428,434),(10,18,10),m=0,k=8); C.ell('jaw',(12,424,428),(6,15,7),(0,0,-14),k=6)
C.ell('head',(0,342,420),(30,22,62),(34,0,0),m=0,k=6,op='-'); C.cap('jaw',(0,352,392),(0,392,440),18,12,k=5,op='-',m=0)
def tone(x,y,z):   # 腹側は少し暗く, 背は明るく
    return -.05*sst(600,780,y)*(1 if abs(x-X)<150 else 0)
body(B,C,'r_scale',3.0,240000,10,tone,.13)
BD=BVHTree.FromPolygons(B.P[0][2],B.P[0][3]); BV=np.array([tuple(p) for p in B.P[0][2]]); BW=B.WT[0]; ix={n:i for i,n in enumerate(B.order)}
from scipy.spatial import cKDTree
KT=cKDTree(BV)
def bodyw(P): return BW[KT.query(np.array([tuple(p) for p in P]))[1]]
def one(b,n): return np.eye(len(B.order))[[ix[b]]*n]
def new(k0,b=None):
    for k in range(k0,len(B.P)): B.WT[k]=one(b,len(B.P[k][2])) if b else np.repeat(bodyw([sum(B.P[k][2],V((0,0,0)))/len(B.P[k][2])]),len(B.P[k][2]),0)
def hit(p,d): h=BD.ray_cast(V(p),V(d).normalized()); return h
rg=random.Random(12)
# ==== 腹の板 ====
BL=[(352,360),(388,338),(430,333),(480,330),(520,345),(560,362),(600,373),(650,370),(700,340),(738,280),(756,210),(764,130),(764,40),(764,-50),(762,-140),(752,-220),(742,-300)]
Q=cat([(X,y,z) for y,z in BL],30)
for i in range(30):
    p,q=Q[i],Q[i+1]; t=i/30; d=(q-p).normalized(); n=V((0,d.z,-d.y)); n=n if n.dot(p-V((X,600,min(200,max(-250,p.z)))))>0 else -n; w=I(t,[0,.12,.3,.42,.55,.8,1],[30,42,58,74,78,74,58]); L=(q-p).length*1.55
    def fn(u,v,p=p,d=d,n=n,w=w,L=L):
        s=u*2-1; a=V((X+s*w,0,0)); b=p+d*(L*(v-.25)+(1-abs(s))**1.3*13); c=V((X+s*w,b.y,b.z)); h=BD.ray_cast(c+n*90,-n,170); o=h[0] if h[0] is not None else c-n*8*s*s; return o+n*(2+5*v-3.5*abs(s)**3),(n+V((s*.7,0,0)))
    B.sheet('chest','r_belly',fn,14,3,3,0,0,lambda u,v:.10-.20*(1-v)**2-.05*abs(u*2-1),True); B.WT[len(B.P)-1]=bodyw(B.P[-1][2])
for i in range(2,44):   # しっぽの裏
    t=i/46*7.2; j=t/8*16; k=int(j); u=j-k; P=[V((X+a[0],a[1],a[2])) for a in TP]; p=P[k].lerp(P[min(16,k+1)],u); d=(P[min(16,k+1)]-P[k]).normalized(); r=I(t,range(9),TR); dn=V((0,1,0)); dn=dn-d*dn.dot(d); dn=dn.normalized(); s_=d.cross(dn).normalized()
    if r<9: continue
    def fn(u,v,p=p,d=d,dn=dn,s_=s_,r=r): a=(u*2-1)*.95; e=dn*cos(a)+s_*sin(a); return p+d*(r*.62*(v-.2)+(1-abs(u*2-1))*r*.12)+e*(r+1.5+3*v),e
    B.sheet('tail1','r_belly',fn,10,2,2.5,0,0,lambda u,v:.06-.18*(1-v)**2,True); B.WT[len(B.P)-1]=bodyw(B.P[-1][2])
# ==== 背のとげ ====
def fin(p,d,n,L,w,mat='r_scale',tone=.1):
    p,d,n=V(p),V(d).normalized(),V(n).normalized(); s=d.cross(n).normalized(); vs=[p-d*w-n*8,p+s*w*.42-n*8,p+d*w*.6-n*8,p-s*w*.42-n*8,p+n*L+d*L*.7]; B.put('chest',mat,vs,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],[(1.,.42+tone,.5)]*4+[(1.,.66+tone,.5)],False,np.repeat(bodyw([p]),5,0))
for z in range(90,-300,-34): h=hit((X,300,z),(0,1,0)); fin(h[0],(0,.1,-1.5),(0,-.45,0),24,20)
for i in range(1,42):
    t=i/42*7.4; j=t*2; k=int(j); P=[V((X+a[0],a[1],a[2])) for a in TP]; p=P[k].lerp(P[min(16,k+1)],j-k); d=(P[min(16,k+1)]-P[k]).normalized(); up=V((0,-1,0)); up=(up-d*up.dot(d)).normalized(); r=I(t,range(9),TR); fin(p+up*r,d*1.6,up*.5+d*.5,8+r*.26,8+r*.24)
# ==== 毛束 ====
def tuft(P,w,mat,tone,b=None,fl=.20):
    q=cat([tuple(p) for p in P],7); B.rod(b or 'neck2',mat,[tuple(p) for p in q],[(w*k+.3,(w*k+.3)*fl) for k in (.5,.9,1.05,1,.82,.58,.3,.02)],lambda t:tone+.28*t-.10,7,1); B.WT[len(B.P)-1]=one(b,len(B.P[-1][2])) if b else np.repeat(bodyw([P[0]]),len(B.P[-1][2]),0)
for i in range(150):   # たてがみ: 頭の後ろ〜首の背
    t=rg.random()**.85*.88; a=radians(rg.uniform(-86,86)*(1 if t<.5 else .42)); y=230+t*265; c=V((X,I(t,[0,.25,.6,1],[262,330,430,520]),I(t,[0,.25,.6,1],[322,290,250,205]))); e=V((sin(a),-.12+(.12*t),-cos(a))).normalized(); h=BD.ray_cast(c,e,96); p=h[0]-e*8 if h[0] is not None else c+e*58; L=I(t,[0,.3,1],[104,112,64])*rg.uniform(.7,1.2); d=(e*.55+V((0,.22+.35*t-.35*(t<.12),-.75))+V((rg.uniform(-.2,.2),rg.uniform(-.2,.2),0))).normalized(); tuft([p,p+(e*.8+d*.2)*L*.35,p+(e*.45+d*.6)*L*.72,p+(e*.28+d*.95)*L],rg.uniform(20,29),'r_mane',rg.uniform(-.22,.05))
for sd in (-1,1):
    for i in range(34):   # ほおの白い毛
        t=rg.random(); r=rg.random(); p=V((X+sd*(44+14*r),282+t*62,352-r*60)); L=rg.uniform(62,112); d=V((sd*(.75+.35*rg.random()),-.10+t*.75,-.62-.35*r)); tuft([p,p+d*L*.35+V((sd*8,0,0)),p+d*L*.72,p+d*L+V((0,-L*.08,0))],rg.uniform(16,24),'r_cheek' if i%3 else 'r_mane',rg.uniform(-.02,.16) if i%3 else -.05,'head')
    for x,y,z,dx,dy,dz,L in ((40,228,350,.55,-.8,-.7,72),(60,236,336,.9,-.6,-.6,50),(60,300,386,1,.1,-.9,42),(56,322,376,1,.4,-.9,46)): p=V((X+sd*x,y,z)); d=V((sd*dx,dy,dz)); tuft([p,p+d*L*.4,p+d*L*.75+V((0,-6,0)),p+d*L+V((-sd*8,-12,0))],13,'r_mane',.0,'head')
    for x,y,z in ((188,560,140),(194,592,128)): p=V((X+sd*x,y,z)); d=V((sd*1,-.15+(y-560)*.012,-.35)); tuft([p,p+d*18,p+d*36,p+d*58],12,'r_mane',-.1,'legF'+('R' if sd<0 else 'L'))
    for y,z,L in ((640,112,52),(672,98,58),(705,92,48)): h=(X+sd*205,y,z); fin((X+sd*196,y,z+8),(sd*.3,-1,-.6),(sd*.7,-.2,-.6),L*.7,18,'r_scale',.06)
# ==== 角 ====
def tube2(b,mats,P,R,n=14,N=22,tone=0,ring=0,fl=1,flat=False):
    q=cat([tuple(p) for p in P],N); rr=[I(i/N*(len(R)-1),range(len(R)),R) for i in range(N+1)]; lo=0
    for m,t0,t1 in mats:
        a,b_=int(t0*N),int(t1*N); k0=len(B.P); B.rod(b,m,[tuple(p) for p in q[a:b_+1]],[(rr[i]*(1+.05*ring*(i%2)),rr[i]*(1+.05*ring*(i%2))) for i in range(a,b_+1)] if fl==1 else [(rr[i],rr[i]*fl) for i in range(a,b_+1)],tone,n,1,flat); new(k0,b)
def goldp(b,out,zf,t=9,bev=5,tone=0,step=9): k0=len(B.P); B.pillow(b,'r_gold',out,0,t,t*.8,tone,sm=1,step=step,prof='flat',bev=bev,on=zf); new(k0,b)
for sd in (-1,1):
    H=[(48,252,346),(112,266,296),(172,244,236),(182,196,200),(134,158,190),(88,138,214),(78,108,262),(104,84,318)]; tube2('head',[('r_horn',0,.66),('r_gold',.64,1)],[(X+sd*x,y,z) for x,y,z in H],[30,32,28,23,19,15,10,1],18,44,0,2.4)
    k0=len(B.P); B.spike('head','r_horn',(X+sd*170,236,232),(X+sd*216,190,208),30,5); B.spike('head','r_horn',(X+sd*150,262,262),(X+sd*204,300,262),27,5,.05); B.spike('head','r_horn',(X+sd*110,280,300),(X+sd*140,306,300),18,6,.05); new(k0,'head')
    tube2('head',[('r_gold',0,1)],[(X+sd*x,y,z) for x,y,z in ((42,276,372),(92,296,338),(142,294,288),(178,262,248),(198,214,222))],[4,9,10,8,2],8,12,.05)
    B.blob('head','r_eyey',(X+sd*37,272,401),(9.5,5.5,10)); B.blob('head','r_mouth',(X+sd*40,272,405),(2,5.4,4),-.4)
    for i in range(8): # 歯
        z=486-i*15; x=I(i,[0,2,7],[9,20,36]); L=[15,26,13,17,12,15,10,9][i]; B.cone('head','r_bone',[(X+sd*x,316-i*.4,z),(X+sd*(x+1),318+L*.6,z+2),(X+sd*x,318+L,z-1)],6 if i==1 else 4.6)
    for i in range(7): u=i/7; x,y,z=6+u*26,398-u*52,444-u*72; L=[14,24,12,15,11,12,9][i]; B.cone('jaw','r_bone',[(X+sd*x,y+4,z),(X+sd*x,y-L*.6,z+3+L*.1),(X+sd*x,y-L,z+2)],6 if i==1 else 4.4)
tube2('head',[('r_gold',0,1)],[(X,252,398),(X,215,384),(X,150,352)],[15,11,1],8,8,.06); k0=len(B.P); B.pyr('head','r_gem',[(X-9,256),(X,240),(X+9,256),(X,270)],414,(X,255,8)); new(k0,'head')
B.blob('jaw','r_mouth',(X,366,396),(23,12,54),-.1,((1,0,0),(0,.86,-.5),(0,.5,.86))); B.blob('head','r_mouth',(X,326,410),(30,10,66),-.2)
k0=len(B.P); B.rod('jaw','r_tongue',cat([(X,352,360),(X,362,398),(X,376,424),(X,372,446)],8),[(17-i*1.2,6) for i in range(9)],.1,10,1); new(k0,'jaw')
# ==== 胸の金かざりと宝石 ====
def fz(x,y,o=6):
    v=[]
    for dx in (-14,0,14):
        h=BD.ray_cast(V((x+dx,y,700)),V((0,0,-1)),900); 
        if h[0] is not None: v.append(h[0].z)
    return max(max(v) if v else -99,min(330,262-1.25*max(0,abs(x-X)-95)))+o
for sd in (-1,1):
    P=[(0,452),(12,486),(30,500),(52,512),(80,508),(94,486),(104,458),(118,424),(143,392),(142,436),(150,462),(176,486),(206,496),(188,512),(178,540),(170,566),(154,548),(136,536),(116,540),(98,560),(84,556),(62,548),(44,566),(24,592),(0,636)]
    goldp('chest',[(X+sd*x,y) for x,y in P],lambda x,y:fz(x,y,8),11,8,.02,10)
    goldp('chest',[(X+sd*x,y) for x,y in ((150,470),(168,430),(176,392),(182,440),(200,468),(188,490),(170,492))],lambda x,y:fz(x,y,-30),10,7,.02,10)
k0=len(B.P); B.pyr('chest','r_gem',[(X-23,556),(X,520),(X+23,556),(X,592)],fz(X,556,16),(X,556,20)); new(k0,'chest')
# ==== 足の金かざり・つめ ====
def claw(b,p,d,L,r,mat='r_claw'):
    p,d=V(p),V(d).normalized(); B.rod(b,mat,cat([tuple(p-d*L*.25),tuple(p+d*L*.35+V((0,-L*.10,0))),tuple(p+d*L*.72+V((0,L*.02,0))),tuple(p+d*L*.96+V((0,L*.30,0)))],8),[(r*k+.3,r*k*.9+.3) for k in (.9,1.05,1.05,1,.88,.72,.52,.28,.02)],lambda t:.22*(1-t)-.12,9,1); B.WT[len(B.P)-1]=one(b,len(B.P[-1][2]))
for sd,s in ((-1,'R'),(1,'L')):
    for T,f,x0 in ((FT,'F',192),(BT,'B',180)):
        for x,y,z,r in T: claw(f'toe{f}{s}',(X+sd*x,y-6,z+8),(sd*(x-x0)*.006,.10,1),62,r*.86)
    claw('footF'+s,(X+sd*262,888,190),(sd*1,.15,-.1),34,12); claw('footB'+s,(X+sd*136,880,-318),(0,.25,-1),30,12)
    def cuff(b,A,A2,rx,rz,amp,p0=0,p1=360,ph=0,sd=sd):
        A,A2=V((X+sd*A[0],*A[1:])),V((X+sd*A2[0],*A2[1:])); ax=(A2-A).normalized(); fw=(V((0,0,1))-ax*ax.z).normalized(); lt=ax.cross(fw); lt=lt if lt.x*sd>0 else -lt; H=(A2-A).length
        def fn(u,v): a=radians(p0+(p1-p0)*u); c=abs((((degrees(a)+180)%360)-180))/180; z=amp*(max(0,1-c*4.2)*-1+max(0,1-abs(c-.5)*6)*.55-max(0,1-abs(c-1)*4)*.4); e=fw*cos(a)*rz+lt*sin(a)*rx; return A+ax*(H*v+z)+e*(1+.06*v),fw*cos(a)*rx+lt*sin(a)*rz
        k0=len(B.P); B.sheet(b,'r_gold',fn,44,3,7,.24,4,.02,False,cu=p1-p0>=360); new(k0,b)
    cuff('footF'+s,(177,836,205),(182,862,224),42,43,28); cuff('footB'+s,(150,832,-300),(158,860,-288),41,42,26)
    k0=len(B.P); B.spike('footF'+s,'r_gold',(X+sd*226,838,196),(X+sd*250,806,176),15,5); new(k0,'footF'+s)
    # ひじ・かかとの刃
    for b,P in (('shinF'+s,[(206,690,96),(220,735,96),(212,790,116),(194,772,136),(196,730,122)]),):
        tube2(b,[('r_gold',0,1)],[(X+sd*x,y,z) for x,y,z in ((184,792,150),(208,750,112),(222,706,84),(228,664,66))],[8,28,20,1],4,9,.02,0,.45,True); tube2(b,[('r_gold',0,1)],[(X+sd*x,y,z) for x,y,z in ((200,740,120),(210,760,96),(214,790,74))],[20,14,1],4,6,.02,0,.45,True)
    tube2('footB'+s,[('r_gold',0,1)],[(X+sd*x,y,z) for x,y,z in ((166,842,-318),(184,806,-336),(190,762,-344))],[11,20,1],4,7,.02,0,.45,True); tube2('footB'+s,[('r_gold',0,1)],[(X+sd*x,y,z) for x,y,z in ((178,820,-320),(206,796,-326),(222,766,-326))],[14,12,1],4,6,.02,0,.45,True)
    # ==== 翼 ====
    pt=lambda p:V((X+sd*p[0],p[1],p[2])); FN={i:cat([tuple(pt(p)) for p in W_[i]],24) for i in W_}; FW={}
    def fw(i,t,s=s): return B.cw([f'w{i}a{s}',f'w{i}b{s}',f'w{i}c{s}'],[max(0,t*3-.5)])[0]
    for i in W_:
        r0={1:17,2:15,3:12,4:11}[i]; q=FN[i]; vs0=len(B.P); B.rod(f'w{i}a{s}','r_dark' if i!=1 else 'r_scale',[tuple(p) for p in q],[(r0*(1-j/24)**.6+.5,)*2 for j in range(25)],lambda t:-.05+.08*t,10,1); n=len(B.P[-1][2])//10; B.WT[len(B.P)-1]=np.stack([fw(i,min(1,(k//10)/24)) for k in range(len(B.P[-1][2]))])
        claw(f'w{i}c{s}',tuple(q[24]-(q[24]-q[22])*.4),q[24]-q[21],22 if i<3 else 16,2.2,'r_dark')
    # 膜: となりの指どうしの間。ふちは三日月にへこむ
    root=[pt((172,470,-98)),pt((150,520,-130)),pt((140,560,-160)),pt((132,585,-170))]; rootQ=cat([tuple(p) for p in root],24); wr=np.zeros(len(B.order)); wr[ix['wB'+s]]=.25; wr[ix['wA'+s]]=.45; wr[ix['chest']]=.3
    def memb(Pa,Pb,wa,wb,dep,ta,seed,ea=1,eb=1,bow=0,nu=20,nv=34):
        vs=[];cs=[];ws=[]
        for j in range(nv+1):
            v=j/nv
            for k in range(nu+1):
                u=k/nu; sc=1-dep*sin(pi*u)**.8*(v**1.2); vv=v*sc; f=lambda Q_,e_:(lambda x:Q_[int(min(23,x))].lerp(Q_[int(min(23,x))+1],x-int(min(23,x))))(vv*24*e_); a,b=f(Pa,ea),f(Pb,eb); p=a.lerp(b,u); bil=sin(pi*u)*22*v; p=p+V((sd*bow*sin(pi*u)*v*v,-bow*.2*sin(pi*u)*v*v,-bil)); vs.append(p); ws.append(wa(min(1,vv*ea))*(1-u)+wb(min(1,vv))*u); e=min(u,1-u); rib=.10*exp(-e*14); cs.append((1.,.5+ta-.20*(1-v)**2+.10*sin(u*17+seed)*.5+.10*(u-.5)-rib+(.10 if j==nv else 0),nz(p.x*.6,p.y*.25,p.z)))
        a=nu+1; n=len(vs); fs=[(j*a+k,j*a+k+1,(j+1)*a+k+1,(j+1)*a+k) for j in range(nv) for k in range(nu)]; W=np.stack(ws); B.put('wB'+s,'r_wing',vs+[p+V((0,0,-1.6)) for p in vs],fs+[tuple(n+q for q in f)[::-1] for f in fs],cs+[(1.,c[1]-.05,c[2]) for c in cs],True,np.concatenate([W,W]))
    memb(FN[1],FN[2],lambda v:fw(1,v),lambda v:fw(2,v),.0,-.02,1,.80,1,62); memb(FN[2],FN[3],lambda v:fw(2,v),lambda v:fw(3,v),.30,.10,2); memb(FN[3],FN[4],lambda v:fw(3,v),lambda v:fw(4,v),.22,.13,3)
    armQ=cat([tuple(pt(p)) for p in ((330,185,-30),(250,330,-66),(172,468,-98),(134,560,-140),(120,600,-165))],24); aw=lambda v:(lambda w:w)(np.eye(len(B.order))[ix['wB'+s]]*(1-sst(.45,.75,v))+wr*sst(.45,.75,v)); memb(FN[4],armQ,lambda v:fw(4,v),aw,.18,.13,4)
    # 翼の金かざり
    b='wB'+s; T=lambda P,R,m='r_gold',t=.02,n=6:tube2(b,[(m,0,1)],[tuple(pt(p)) for p in P],[x*1.35 for x in R],4 if m=='r_gold' else n,10,t,0,.42 if m=='r_gold' else 1,m=='r_gold')
    T([(330,190,-10),(290,215,20),(252,150,52),(172,100,90)],[16,26,20,1]); T([(300,190,14),(282,225,30),(284,285,40)],[18,16,1]); T([(330,175,0),(372,190,-20),(394,236,-6),(404,318,6)],[14,18,14,1]); T([(330,180,0),(366,168,-10),(410,160,-20)],[14,12,3]); T([(278,330,-52),(262,300,-34),(258,262,-18)],[16,14,1]); T([(272,320,-52),(306,334,-44),(346,346,-40)],[16,12,1]); T([(270,322,-52),(262,340,-30),(270,366,-10)],[16,10,1])
    T([(340,190,-40),(330,150,-34),(300,115,-10),(252,98,40)],[22,24,15,1],'r_dark',.0,8); T([(388,190,-60),(420,176,-80),(462,182,-110)],[20,14,1],'r_scale',.02,8)
    k0=len(B.P); B.pyr(b,'r_gem',[(X+sd*x,y) for x,y in ((372,196),(390,166),(400,186),(382,226))],14,(X+sd*386,192,10)); new(k0,b)
    for p,L in (((196,430,-70),26),((218,392,-62),26),((236,360,-56),24),((128,482,-20),24),((160,462,-72),24)): q=pt(p); k0=len(B.P); B.spike(b if p[0]>180 else 'wA'+s,'r_dark',tuple(q),tuple(q+V((-sd*8,-L-14,14))),15,5,.05); new(k0,b if p[0]>180 else 'wA'+s)
B.finish_ao(70)
B.save3('/home/claude/game/out/b_dragon.glb')
