# 雷獣 第1・第2形態(RJ=2)。px = 正面図の画素。z = 横の図から (体のまん中 540-x, 手前の足や金具 640-x)
import os; F2=os.environ.get('RJ')=='2'
from iqc import *
import iqc,dkc
EX=lambda f:exec(compile(open('/home/claude/boss/rj/'+f+'.py').read(),f,'exec'),globals())
n_='raiju2' if F2 else 'raiju1'; X=743 if F2 else 763; CX=X; iqc.CX=dkc.CX=X
FR,PU,NV,GD='r_rjF','r_rjL' if F2 else 'r_rjP','r_rjN','r_rjG'; GM_='r_rjY' if F2 else IC; GL='r_rjV' if F2 else IC
def view3(n,i):
    k=(n,i,'w')
    if k not in _V3: im=np.asarray(Image.open(f'/home/claude/refs/{n}.png').convert('RGB')); _V3[k]=im[:,i*1536:(i+1)*1536].copy()
    return _V3[k]
_V3={}; SH=(1024,1536)
def cg(i):
    a=cv2.bilateralFilter(view3(n_,i),7,35,5); h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); H,S,Vv=h[...,0]*2,h[...,1],h[...,2]; g=(H>=20)&(H<=56)&(S>70)&(Vv>70); g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0; bl=(H>=205)&(H<=240)&(S>95)&(Vv>150); nv=(H>=235)&(H<=275)&(S>75)&(Vv<150)
    return dict(gold=g,blue=bl,navy=nv,V=Vv,S=S,H=H)
R_=lambda *P:pmask(SH,*P)
S_=172 if F2 else 192; B=Boss3(S_,X,1000)
q3=lambda o,y,z,g=1:(X+o*g,y,z)
BN=[('hips',None,(X,545,-300)),('belly','hips',(X,560,-120)),('chest','belly',(X,560,60)),('neck1','chest',(X,500,130)),('neck2','neck1',(X,440,170)),('neck3','neck2',(X,385,205)),('head','neck3',(X,335,240)),('jaw','head',(X,362,268))]
TL=[(0,440,-425),(14,470,-540),(55,560,-640),(130,650,-712),(245,676,-742),(350,628,-730),(415,530,-700),(436,430,-668),(420,350,-640)] if not F2 else [(0,460,-430),(20,520,-545),(80,640,-650),(180,740,-715),(320,770,-740),(440,720,-735),(505,610,-715),(520,490,-690),(480,390,-670)]
for i in range(7): BN.append((f'tail{i+1}','hips' if i==0 else f'tail{i}',(X+TL[i][0],TL[i][1],TL[i][2])))
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:q3(o,y,z,g)
    BN+=[('legF'+s,'chest',q(165,580,140)),('shinF'+s,'legF'+s,q(212,745,96)),('footF'+s,'shinF'+s,q(228,880,176)),('toeF'+s,'footF'+s,q(238,950,240)),
         ('legB'+s,'hips',q(125,560,-320)),('shinB'+s,'legB'+s,q(196,735,-262)),('footB'+s,'shinB'+s,q(222,800,-420)),('toeB'+s,'footB'+s,q(238,950,-318))]
MA=[0,45,90,135,180,225,270,315]      # たてがみの骨: 向き8つ × 3つ
def mdir(a): q=radians(a); return V((sin(q),-cos(q),0))
for k,a in enumerate(MA):
    d=mdir(a); c=V((X,405,90)); r=(150,150,185)[0 if a in (0,) else 1 if a not in (180,) else 2]
    for j,(e,zb) in enumerate(((0,0),(105,-55),(200,-130))): p=c+d*(r+e)+V((0,.12*e*(1-abs(d.y)),zb)); BN.append((f'mn{k}{"abc"[j]}','neck2' if j==0 else f'mn{k}{"abc"[j-1]}',tuple(p)))
for b,p,c in BN: B.bone(b,p,c)
IXB={b:i for i,b in enumerate(B.order)}
def mw(P):
    """たてがみの重み: 向きのとなり2つ × 根もとからの遠さ"""
    W=np.zeros((len(P),len(B.order)))
    for i,p in enumerate(P):
        d=V((p.x-X,p.y-405,0)); r=d.length; a=(degrees(atan2(d.x,-d.y)))%360; k=int(a//45)%8; u=(a-45*k)/45; u=sst(0,1,u); t=min(2.99,max(0,(r-130+max(0,60-p.z)*.35)/88)); bs=('N','a','b','c'); j=int(t); f=t-j
        for kk,uu in ((k,1-u),((k+1)%8,u)):
            for jj,ff in ((j,1-f),(min(3,j+1),f)): W[i,IXB[('neck2' if p.z>60 else 'neck1' if p.z>-20 else 'chest') if jj==0 else f'mn{kk}{bs[jj]}']]+=uu*ff
    return W
# ==== 体 ====
C=Clay(X)
C.ell('chest',(0,575,90),(150,165,175),m=0,k=30); C.ell('chest',(0,600,200),(118,140,90),m=0,k=30); C.ell('belly',(0,560,-120),(118,112,190),m=0,k=50); C.ell('hips',(0,545,-300),(128,128,140),m=0,k=50); C.cap('chest',(0,470,40),(0,470,-120),90,70,k=50,m=0)
C.cap('neck1',(0,530,120),(0,440,175),130,112,k=40,m=0); C.cap('neck2',(0,440,175),(0,390,205),112,98,k=20,m=0); C.cap('neck3',(0,390,205),(0,340,225),98,86,k=20,m=0)
TP=[tuple(p) for p in cat([(a,b,c) for a,b,c in TL],18)]; TR=[62,54,46,40,36,34,30,22,6]
for i in range(18): t=i/18*8; C.cap(f'tail{min(7,int(t)+1)}',TP[i],TP[i+1],I(t,range(9),TR),I(t+.44,range(9),TR),12,m=0)
fk=1.10 if F2 else 1.
C.ell('legF*',(168,585,130),(74*fk,125,105),(8,0,-6),k=24); C.cap('legF*',(172,600,140),(212,742,98),78*fk,60*fk,k=20); C.ell('legF*',(212,690,120),(62*fk,86,64),(14,0,-6),k=14); C.cap('shinF*',(212,745,96),(228,880,176),58*fk,46*fk,k=16); C.ell('shinF*',(216,790,120),(54*fk,78,54),(-20,0,0),k=14); C.ell('footF*',(232,905,190),(62,48,64),k=18); C.ell('footF*',(238,945,214),(94,44,72),k=20)
C.ell('legB*',(140,590,-300),(84,140,128),(12,0,-6),k=26); C.cap('legB*',(150,620,-300),(196,735,-262),88,64,k=20); C.cap('shinB*',(196,735,-262),(222,800,-418),62,42,k=18); C.ell('shinB*',(204,770,-330),(46,46,76),k=12); C.cap('footB*',(222,800,-420),(232,910,-392),42,42,k=14); C.ell('footB*',(236,945,-350),(88,42,74),k=20)
def paw(b,tb,cx,cz,k=1):
    for dx,dz in ((84,42),(29,70),(-29,70),(-80,42)):
        C.ell(tb,(cx+dx*k,956,cz+dz),(30*k,30,42),k=9); C.cap(b,(cx+dx*.6*k,928,cz-10),(cx+dx*k,940,cz+dz),26,27,k=10)
paw('footF*','toeF*',238,214); paw('footB*','toeB*',236,-350,.94); C.ell('hips',(0,1046,0),(2000,46,2000),m=0,k=3,op='-')
body(B,C,FR,3.6,64000,12,lambda x,y,z:.02-.13*sst(560,690,y)*(1 if abs(x-X)<140 else .25)-(.07 if z<-200 and abs(x-X)<200 and y>700 else 0),.12); BD=len(B.P)-1; BT=BVHTree.FromPolygons([V(p) for p in B.P[BD][2]],B.P[BD][3])
from scipy.spatial import cKDTree
BV=np.array([tuple(p) for p in B.P[BD][2]]); BW=np.asarray(B.WT[BD]); KT=cKDTree(BV); bw=lambda P:BW[KT.query(np.array([tuple(p) for p in P]))[1]]
KF=cKDTree(BV[:,:2][BV[:,2]>0]); VF=BV[BV[:,2]>0]
def onF(x,y,k=0):
    r=BT.ray_cast(V((x,y,700)),V((0,0,-1))); return V((x,y,(r[0].z if r[0] is not None and r[0].z>-60 else VF[KF.query((x,y))[1]][2]-10)+k))
def onS(sd,x,y,k=0,o=640):
    z=o-x; r=BT.ray_cast(V((X+sd*700,y,z)),V((-sd,0,0)))
    if r[0] is not None: return V((r[0].x+sd*k,y,z))
    i=KT.query((X+sd*200,y,z))[1]; return V((BV[i][0]+sd*k,y,z))
# つめ
for sd,s in ((-1,'R'),(1,'L')):
    for tb,cx,cz,kk in (('toeF',238,214,1),('toeB',236,-350,.94)):
        for dx,dz in ((84,42),(29,70),(-29,70),(-80,42)): x=X+sd*(cx+dx*kk); z=cz+dz; o=sd*dx*.10; k1=len(B.P); B.rod(tb+s,GD,[(x,940,z+26),(x+o*.6,940,z+50),(x+o,962,z+68),(x+o*1.1,988,z+70),(x+o,999,z+62)],[(13,11),(15,13),(12,11),(7,7),(.8,.8)],lambda t:.10-.22*t,8,3); B.blob(tb+s,'r_rjK',(x,968,z+22),(24*kk,16,24),-.05,None,10,8); [B.WT.__setitem__(q,rigid(B,tb+s,len(B.P[q][2]))) for q in range(k1,len(B.P))]
EX('head')
EX('mane')
EX('gold2' if F2 else 'gold1')
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
B.finish_ao(60)
B.save3('/home/claude/game/out/b_%s.glb'%n_)
