# 雷獣 v2 第1・第2形態(RJ=2)。毛のない体と顔を4方向の絵に合わせてから, 毛・たてがみ・金をのせる
# px=絵の画素。X=体のまん中。横の2枚は真横ではなく 約62度 斜め前から: 画面x = CX2 + 横*.469 - 手前*.883 / CX4 + 横*.469 + 手前*.883
import os; F2=os.environ.get('RJ')=='2'; STEP=int(os.environ.get('STEP','9'))
from iqc import *
import iqc,dkc
EX=lambda f:exec(compile(open('/home/claude/boss/rj/'+f+'.py').read(),f,'exec'),globals())
n_='raiju2' if F2 else 'raiju1'; X=743 if F2 else 765; CX=X; iqc.CX=dkc.CX=X; CX2,CX4=(615,855) if F2 else (577,898); TH=radians(62); ST,CT=sin(TH),cos(TH)
FB='r_rjB'; FR,PU,NV,GD='r_rjF','r_rjL' if F2 else 'r_rjP','r_rjN','r_rjG'; GM_='r_rjY' if F2 else 'r_gemB'; GL='r_rjV' if F2 else IC
S_=172 if F2 else 192; B=Boss3(S_,X,1000); HY=-18 if F2 else 0
Q=lambda o,y,z,g=1:(X+o*g,y,z)
W2=26 if F2 else 0      # 第2形態: 前足の幅はせまく, 胴は太い
FW,HW_=(196,250) if F2 else (222,262)
BN=[('hips',None,(X,500,-370)),('belly','hips',(X,520,-170)),('chest','belly',(X,530,60)),('neck1','chest',(X,480,150)),('neck2','neck1',(X,425,205)),('neck3','neck2',(X,378,245)),('head','neck3',(X,338+HY,285)),('jaw','head',(X,378+HY,318))]
TL=[(0,448,-505),(10,474,-600),(42,545,-690),(98,612,-778),(168,648,-856),(238,636,-910),(290,568,-930),(306,480,-920),(288,392,-896)] if not F2 else [(0,440,-500),(18,500,-604),(80,600,-690),(186,712,-742),(315,762,-765),(432,700,-760),(494,592,-745),(496,474,-726),(440,380,-704)]
for i in range(7): BN.append((f'tail{i+1}','hips' if i==0 else f'tail{i}',(X+TL[i][0],TL[i][1],TL[i][2])))
LG=dict(sho=(140,505,150),elb=(FW-22,690,48),wri=(FW-2,858,182),paw=(FW+4,945,240), hip=(118,480,-400),kne=(HW_-62,672,-296),hoc=(HW_-26,752,-492),pab=(HW_,945,-405))
for s,g in (('R',-1),('L',1)):
    q=lambda k,g=g,dz=0:Q(LG[k][0],LG[k][1],LG[k][2]+dz,g)
    BN+=[('legF'+s,'chest',q('sho')),('shinF'+s,'legF'+s,q('elb')),('footF'+s,'shinF'+s,q('wri')),('toeF'+s,'footF'+s,q('paw',dz=26)),
         ('legB'+s,'hips',q('hip')),('shinB'+s,'legB'+s,q('kne')),('footB'+s,'shinB'+s,q('hoc')),('toeB'+s,'footB'+s,q('pab',dz=30))]
MA=[0,45,90,135,180,225,270,315]      # たてがみの骨: 向き8つ × 3つ
def mdir(a): q=radians(a); return V((sin(q),-cos(q),0))
for k,a in enumerate(MA):
    d=mdir(a); up=max(0,-d.y)
    for j in range(3): p=V((X,395+HY*.5,215-j*0))+d*(118+j*52)+V((0,(j*18)*(1-abs(d.y)),-(60+j*105)*(1. if up or abs(d.y)<.3 else .45))); BN.append((f'mn{k}{"abc"[j]}','neck2' if j==0 else f'mn{k}{"abc"[j-1]}',tuple(p)))
for b,p,c in BN: B.bone(b,p,c)
IXB={b:i for i,b in enumerate(B.order)}
# ==== 体(毛なし) ====
C=Clay(X); m2=1.10 if F2 else 1.
e=lambda b,c,r,rot=(0,0,0),k=16,m=1,op='+':C.ell(b,c,r,rot,k,op,m); c_=lambda b,a,d,ra,rb,k=14,m=1,op='+':C.cap(b,a,d,ra,rb,k,op,m)
# 胴: 深い胸 → しまった腹 → 丸い腰
e('chest',(0,560,95),(128*m2,152,150),k=30,m=0); e('chest',(0,610,170),(104*m2,120,92),k=30,m=0); e('belly',(0,532,-60),(118*m2,136,150),k=50,m=0); e('belly',(0,520,-215),(106*m2,112,150),k=60,m=0); e('hips',(0,505,-385),(112*m2,112,135),k=50,m=0)
c_('chest',(0,452,70),(0,448,-120),58,50,k=40,m=0); c_('hips',(0,452,-160),(0,452,-440),46,48,k=40,m=0)                                       # 背すじ
e('chest',(62,560,232),(66,92,46),(0,14,4),k=22)                                                                                                   # 胸筋
for i in range(5): c_('belly',(100*m2,470+i*4,-10-i*42),(74*m2,625-i*7,-34-i*44),13,11,k=18)                                                       # あばら
c_('neck1',(0,520,140),(0,430,205),124,108,k=40,m=0); c_('neck2',(0,430,205),(0,380,245),108,94,k=20,m=0); c_('neck3',(0,380,245),(0,340+HY,280),94,84,k=20,m=0)
TP=[tuple(p) for p in cat([(a,b,c) for a,b,c in TL],18)]; TR=[50,42,37,34,32,30,27,20,6]
for i in range(18): t=i/18*8; C.cap(f'tail{min(7,int(t)+1)}',TP[i],TP[i+1],I(t,range(9),TR),I(t+.44,range(9),TR),12,m=0)
L_=LG; f=m2*(1.27 if not F2 else 1.24)
# 前足: 肩甲骨 → 上腕(三角筋・三頭筋) → 前腕(すじ) → 手首 → 指
e('legF*',(128,470,70),(44*f,108,86),(24,0,-14),k=26); e('legF*',(150,540,130),(66*f,96,86),(18,0,-8),k=22); c_('legF*',(158,560,130),L_['elb'],60*f,46*f,k=22); e('legF*',(174,620,62),(46*f,88,54),(-10,0,-8),k=20); e('shinF*',(FW-20,690,28),(34*f,30,30),k=14)
c_('shinF*',L_['elb'],L_['wri'],47*f,37*f,k=18); e('shinF*',(FW-6,745,104),(44*f,76,42),(-40,0,-3),k=16); e('shinF*',(FW-32,752,88),(24*f,66,36),(-40,0,-3),k=14); c_('shinF*',(FW-2,800,166),(FW-2,872,206),21*f,17*f,k=12)
e('footF*',(FW-2,872,200),(44*f,38,44),k=18); e('footF*',(FW+2,914,232),(56,40,56),(-18,0,0),k=20)
# 後ろ足: もも(前・後ろ) → ひざ → すね・アキレス腱 → かかと → 足
e('legB*',(108,490,-405),(62*f,104,104),(0,0,-10),k=28); e('legB*',(148,565,-350),(66*f,124,88),(-24,0,-12),k=24); e('legB*',(142,580,-430),(50*f,112,62),(14,0,-12),k=22); c_('legB*',(150,590,-350),L_['kne'],66*f,44*f,k=22); e('shinB*',(HW_-62,668,-282),(30*f,32,26),k=12)
c_('shinB*',L_['kne'],L_['hoc'],44*f,27*f,k=18); e('shinB*',(HW_-56,690,-384),(36*f,40,78),(-22,0,0),k=16); c_('shinB*',(HW_-52,655,-440),(HW_-26,745,-515),13,14,k=16); e('footB*',(HW_-26,752,-508),(24*f,26,24),k=12)
c_('footB*',L_['hoc'],(HW_-8,900,-430),33*f,40*f,k=16); c_('footB*',(HW_-20,770,-478),(HW_-8,890,-408),16,15,k=10); e('footB*',(HW_-2,918,-410),(50,38,54),(-14,0,0),k=18)
def paw(b,tb,cx,cz,k=1.10):
    """指4本: 付け根の山 → 曲がった指 → 丸い指先, 間はくぼむ"""
    e(b,(cx,950,cz-20),(70*k,38,52),k=16)
    for dx,dz,s in ((74,20,.92),(26,48,1.04),(-27,48,1.04),(-73,22,.92)):
        c_(b,(cx+dx*.62*k,908,cz-6+dz*.3),(cx+dx*.94*k,926,cz+dz*.9),19*s*k,23*s*k,k=9); e(tb,(cx+dx*k,950,cz+dz+14),(27*s*k,29*s,33*s),(0,dx*.25,0),k=7)
    e(tb,(cx,962,cz+6),(74*k,24,44),k=8)
paw('footF*','toeF*',*[L_['paw'][i] for i in (0,2)]); paw('footB*','toeB*',L_['pab'][0],L_['pab'][2],1.06); e('footF*',(FW-54,892,196),(15,22,16),k=9)      # 狼爪のこぶ
C.ell('hips',(0,1046,0),(2000,46,2000),m=0,k=3,op='-')
def btone(x,y,z):
    o=abs(x-X); d=.03; d-=.12*sst(585,680,y)*(1-sst(110,170,o)); d-=.10*(1 if z<-150 and y>560 and x-X and o<HW_-70 else 0)*sst(560,700,y); return d
body(B,C,FB,3.4,70000,12,btone,.17); BD=len(B.P)-1; BT=BVHTree.FromPolygons([V(p) for p in B.P[BD][2]],B.P[BD][3])
from scipy.spatial import cKDTree
BV=np.array([tuple(p) for p in B.P[BD][2]]); BW=np.asarray(B.WT[BD]); KT=cKDTree(BV); bw=lambda P:BW[KT.query(np.array([tuple(p) for p in P]))[1]]
def fix_w(k0,b):
    for q in range(k0,len(B.P)): B.WT[q]=rigid(B,b,len(B.P[q][2]))
# つめ: 根もとのさや → かぎ形
for sd,s in ((-1,'R'),(1,'L')):
    for tb,k_,kk in (('toeF','paw',1.10),('toeB','pab',1.06)):
        cx,_,cz=LG[k_]
        for dx,dz,s_ in ((74,20,.92),(26,48,1.04),(-27,48,1.04),(-73,22,.92)):
            x=X+sd*(cx+dx*kk); z=cz+dz+14; o=sd*dx*.13; k1=len(B.P); B.rod(tb+s,GD,[(x,934,z+12),(x+o*.5,935,z+28),(x+o,949,z+44),(x+o*1.2,972,z+50),(x+o*1.2,993,z+45),(x+o*1.1,1003,z+37)],[(11.5*s_,10),(14*s_,14.5),(12.5*s_,12.5),(8.5*s_,9),(3.6,4),(.6,.6)],lambda t:.12-.30*t,8,3); B.blob(tb+s,'r_rjK',(x,967,z+12),(22*kk,14,22),-.05,None,10,8); fix_w(k1,tb+s)
EX('head2')
if STEP>1: EX('fur2')
if STEP>2: EX('kin2')
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
B.finish_ao(60)
B.save3('/home/claude/game/out/b_%s.glb'%n_)
