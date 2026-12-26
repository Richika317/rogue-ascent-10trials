# オークキング: 真正面・左・後ろ・右の4面図から。px = 正面図の画素, z = 手前
from sdf import *
CX=503; B=Boss3(228,CX,1497); X=CX
BN=[('hips',None,(X,790,20)),('belly','hips',(X,705,18)),('chest','belly',(X,590,5)),('neck','chest',(X,385,5)),('head','neck',(X,325,45)),('jaw','head',(X,312,70)),
 ('hair1','head',(X+12,178,12)),('hair2','hair1',(X+55,95,-50)),('hair3','hair2',(X+135,130,-130)),('hair4','hair3',(X+205,260,-190)),
 ('rib1','head',(X+20,182,5)),('rib2','rib1',(X+150,190,-120)),('rib3','rib2',(X+250,250,-190)),
 ('lcF1','hips',(X,800,165)),('lcF2','lcF1',(X,930,172)),('lcF3','lcF2',(X,1070,172)),('lcB1','hips',(X,775,-100)),('lcB2','lcB1',(X,920,-125)),('lcB3','lcB2',(X,1060,-135))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(70,385,-10)),('arm'+s,'clav'+s,q(255,430,-55)),('fore'+s,'arm'+s,q(318,690,-98)),('hand'+s,'fore'+s,q(376,930,-45)),
     *[(f'f{i}a{s}','hand'+s,q(388,1035,z)) for i,z in ((1,42),(2,8),(3,-26),(4,-56))],*[(f'f{i}b{s}',f'f{i}a{s}',q(382,1090,z)) for i,z in ((1,46),(2,12),(3,-22),(4,-52))],(f'tha{s}','hand'+s,q(345,955,30)),(f'thb{s}',f'tha{s}',q(306,1002,52)),
     ('leg'+s,'hips',q(130,810,30)),('shin'+s,'leg'+s,q(172,1125,28)),('foot'+s,'shin'+s,q(195,1400,-28)),('toe'+s,'foot'+s,q(238,1455,110)),('sk'+s,'hips',q(165,790,20)),('sc'+s,'clav'+s,q(200,450,60)),('sc2'+s,'sc'+s,q(205,560,75))]
BN.append(('weapon','handR',(X-345,1062,-5)))
for n,p,c in BN: B.bone(n,p,c)
C=Clay(CX)
# ---- 胴 ----
C.ell('chest',(0,500,0),(178,170,125),m=0,k=10); C.ell('belly',(0,650,16),(162,125,120),m=0,k=50); C.ell('hips',(0,790,18),(148,105,112),m=0,k=40)
C.cap('neck',(0,420,-10),(0,318,45),86,66,k=30,m=0)
C.cap('chest',(45,345,-25),(200,392,-45),52,46,k=34); C.cap('neck',(40,330,0),(120,392,60),18,13,k=16)          # 僧帽筋・鎖骨
C.ell('chest',(86,462,92),(100,80,66),(0,18,6),k=12); C.ell('chest',(60,500,112),(70,40,40),(0,10,0),k=16)       # 胸
C.ell('chest',(140,565,-15),(56,140,100),(0,0,-6),k=30)                                                     # 広背
for y,z in ((575,118),(628,128),(682,128)): C.ell('belly' if y>600 else 'chest',(36,y,z),(36,27,24),k=9)
for y,x,z in ((556,108,90),(592,116,86),(628,120,80)): C.ell('belly' if y>600 else 'chest',(x,y,z),(36,17,34),(0,40,-24),k=14)
C.ell('belly',(112,690,58),(42,50,60),(0,20,0),k=18)
C.ell('chest',(92,430,-92),(84,74,50),(0,0,18),k=16); C.ell('chest',(100,520,-88),(80,60,48),(0,0,-14),k=16); C.ell('chest',(64,350,-62),(58,44,40),(0,0,20),k=18)
C.cap('belly',(38,520,-88),(40,760,-80),38,36,k=34); C.cap('chest',(0,370,-152),(0,740,-134),8,8,k=26,op='-',m=0)
C.cap('chest',(0,425,190),(0,535,186),10,8,k=22,op='-',m=0)
C.ell('hips',(78,850,-52),(84,86,66),k=24)
# ---- 腕 ----
C.ell('arm*',(268,440,-55),(80,86,84),k=30); C.cap('arm*',(280,440,-60),(318,690,-98),56,46,k=20)
C.ell('arm*',(296,575,-42),(48,86,48),(8,0,-8),k=12); C.ell('arm*',(326,555,-108),(48,92,56),(8,0,-10),k=14); C.ell('arm*',(338,640,-70),(34,54,36),(0,0,-8),k=14)
C.cap('fore*',(318,690,-98),(376,925,-48),50,40,k=16); C.ell('fore*',(336,760,-72),(54,82,58),(-10,0,-12),k=14); C.ell('fore*',(318,780,-104),(42,80,46),(-10,0,-12),k=14)
# ---- 手: 手のひらは体のほう ----
C.ell('hand*',(382,985,-10),(34,66,66),(0,0,4),k=18); C.ell('hand*',(362,985,34),(30,46,30),k=14)
for i,(z,l,r) in enumerate(((42,1.,20),(8,1.06,21),(-26,1.,20),(-56,.88,18)),1):
    a,b=f'f{i}a*',f'f{i}b*'; C.cap(a,(388,1030,z),(384,1030+62*l,z+4),r+1,r,k=9); C.ell(a,(394,1034,z),(17,16,15),k=7); C.cap(b,(384,1030+62*l,z+4),(346,1030+88*l,z+8),r-.5,r-3,k=6)
C.cap('hand*',(360,950,20),(345,960,36),34,26,k=18); C.cap('tha*',(345,955,30),(306,1002,52),25,20,k=12); C.cap('thb*',(306,1002,52),(290,1052,56),19,15,k=7)
# ---- 脚 ----
C.cap('leg*',(112,830,32),(170,1120,30),76,66,k=30); C.ell('leg*',(166,965,78),(68,112,54),(6,0,-4),k=16); C.ell('leg*',(206,990,28),(46,115,70),(0,0,-3),k=16); C.ell('leg*',(112,985,70),(48,105,48),(4,0,-8),k=14); C.ell('leg*',(146,960,-38),(68,110,48),(0,0,-4),k=18); C.ell('leg*',(136,1072,82),(36,38,30),k=12); C.ell('leg*',(202,1058,76),(32,36,30),k=12)
C.ell('shin*',(172,1130,74),(44,40,30),k=14); C.cap('shin*',(172,1125,22),(192,1390,-28),66,50,k=16); C.ell('shin*',(176,1220,-40),(58,90,50),k=18)
C.ell('foot*',(196,1445,-52),(54,50,58),k=20); C.cap('foot*',(200,1425,-10),(236,1452,100),52,42,k=24); C.ell('foot*',(228,1450,70),(74,44,70),(0,-14,0),k=20)
TO=[(178,1462,148,30,26),(222,1465,160,25,20),(262,1467,152,24,19),(298,1469,134,22,17),(330,1471,106,20,15)]
for x,y,z,r,q in TO: C.cap('toe*',(214+(x-214)*.72,1452,92 if x<300 else 72),(x,y,z),r+2,r,k=9); C.ell('toe*',(x+2,y+1,z+14),(r-1,r-3,r),k=6)
# ---- 頭 ----
C.ell('head',(0,248,58),(64,66,78),m=0,k=20); C.ell('head',(0,285,92),(56,58,52),m=0,k=20)
C.cap('head',(7,252,146),(50,232,114),12.5,11,k=7); C.cap('head',(14,257,146),(45,247,124),4.5,4,k=4); C.ell('head',(0,222,118),(46,24,26),m=0,k=14); C.ell('head',(47,279,105),(18,13,22),(0,30,-16),k=9)
C.cap('head',(0,252,140),(0,282,156),9,14,k=8,m=0); C.ell('head',(15,288,145),(10,9,12),k=5); C.ell('head',(9,297,152),(4,3,5),k=3,op='-'); C.ell('head',(0,290,148),(9,8,12),m=0,k=5)
for y in (212,222,232): C.cap('head',(0,y,152-(232-y)*.5),(26,y-3,144-(232-y)*.5),2.6,1.4,k=5,op='-')
C.cap('head',(0,238,156),(0,250,153),3,2.4,k=5,op='-',m=0)
C.ell('head',(26,260,139),(15,8,9),(0,18,-10),k=7,op='-')                                              # 目のくぼみ
C.cap('head',(17,292,146),(42,312,122),3,2.4,k=6,op='-')                                               # ほうれい線
C.cap('head',(0,302,140),(36,305,112),13,12,k=10)                                                      # 上くちびる
C.ell('jaw',(0,350,92),(46,20,46),m=0,k=10); C.cap('jaw',(56,300,58),(30,356,118),19,16,k=12); C.cap('jaw',(0,346,140),(34,342,120),12,11,k=8); C.ell('jaw',(0,360,122),(22,14,22),m=0,k=9)
C.ell('head',(0,323,128),(36,15,34),m=0,k=7,op='-')
C.cap('head',(56,268,46),(84,250,34),17,13,k=12); C.cap('head',(84,250,34),(126,226,14),12,3,k=8); C.cap('head',(70,266,58),(108,238,36),8,3,k=7,op='-')
def tone(x,y,z):
    o=abs(x-CX); t=0
    if y<330 and z>60: t+=.03
    return t
body(B,C,'r_oskin',2.8,170000,8,tone)
g2=lambda f:[f(-1,'R'),f(1,'L')]
# ---- 顔の部品 ----
for sd in (-1,1):
    B.blob('head','r_eyew',(X+27*sd,263,131),(12,6,8)); B.blob('head','r_iris',(X+24*sd,262.5,138),(4.2,4.4,3)); B.blob('head','r_mouth',(X+24*sd,262.5,140.6),(1.7,2.2,1.5),-.4)
    pass
    B.cone('jaw','r_bone',[(X+31*sd,350,122),(X+34*sd,332,136),(X+33*sd,312,143),(X+29*sd,296,145)],8.5,.04)        # 下の大きいきば
    B.cone('head','r_bone',[(X+27*sd,306,126),(X+27*sd,318,132),(X+26*sd,330,133)],6,.04)
    for i,x in enumerate((6,16)): B.cone('jaw','r_bone',[(X+x*sd,342,132-i*3),(X+x*sd,332,134-i*3)],4.2); B.cone('head','r_bone',[(X+x*sd,307,136-i*3),(X+x*sd,316,137-i*3)],4)
B.blob('jaw','r_mouth',(X,338,100),(33,9,32),.0); B.blob('jaw','r_tongue',(X,334,112),(17,7,24)); B.blob('head','r_mouth',(X,312,92),(35,16,30),-.25)
def torus(b,m,c,R,r,n1,n2,ax='x',tone=0,a0=0,a1=360):
    P=[]
    for i in range(n1+1):
        a=radians(a0+(a1-a0)*i/n1); e=(0,R*sin(a),R*cos(a)) if ax=='x' else (R*cos(a),R*sin(a),0) if ax=='z' else (R*cos(a),0,R*sin(a)); P.append((c[0]+e[0],c[1]+e[1],c[2]+e[2]))
    B.rod(b,m,P,r,tone,n2,1)
torus('head','r_metal',(X+76,288,40),15,3.4,16,7,'z',.2); torus('head','r_metal',(X-76,292,38),13,3.2,16,7,'z',.2)
# ---- あごひげ ----
rg=random.Random(4)
for i in range(18):
    a=2*pi*i/18; r=17*(1 if i%2 else .55); B.cone('jaw','r_hair',[(X+r*cos(a),362+4*sin(a*3),128+r*.6*sin(a)),(X+r*1.25*cos(a),388,140+r*.6*sin(a)),(X+12*cos(a),420,146+10*sin(a))],8,rg.uniform(-.14,.14),6,.35)
for k in range(3): torus('jaw','r_metal',(X,418+k*10,146),16-k,5,16,7,'y',.02)
for i in range(16):
    a=2*pi*i/16; r=13*(1 if i%2 else .5); L=rg.uniform(.75,1.05); B.cone('jaw','r_hair',[(X+r*cos(a),438,147+r*sin(a)),(X+r*1.7*cos(a),470,152+r*1.2*sin(a)),(X+r*1.1*cos(a)+3,438+92*L,158+r*.5*sin(a))],9,rg.uniform(-.16,.14),6)
# ---- 髪: 生えぎわの白い毛と, 高い位置でしばったたば ----
def scalp(u,v):
    a=radians(-200+400*u*.9999); a=2*pi*u; el=v; hl=I(abs(((u*360+180)%360)-180),[0,40,70,100,180],[.36,.40,.62,.78,.92])   # 0=前
    p=radians(8+92*hl*el*1.25); d=V((sin(p)*sin(a),-cos(p),sin(p)*cos(a))); return (X+d.x*66,247+d.y*68,57+d.z*80),d
B.sheet('head','r_hair',scalp,40,12,2.5,0,0,lambda u,v:.10*sin(u*2*pi*17+v*3)-.10*(1-v),cu=True)
for i in range(46):
    a=2*pi*i/46; hl=I(degrees(a) if a<pi else 360-degrees(a),[0,40,70,100,180],[.36,.40,.62,.78,.92]); P=[]
    for q in (1.13,.7,.3,.08):
        p=radians(8+92*hl*q); P.append((X+sin(p)*sin(a)*68+(12 if q<.1 else 0),247-cos(p)*70,57+sin(p)*cos(a)*82-(30 if q<.1 else 0)*0))
    B.cone('head','r_hair',P,7,rg.uniform(-.14,.14),5,.5,.35)
for k in range(5): torus('hair1','r_red',(X+11,171+k*7,16),25+(k%2)*1.5,5.2,20,7,'y',-.04+.05*(k%2))
HB=['hair1','hair2','hair3','hair4']
def lock(P,r,t,fl=.30):
    Q_=cat(P,9); B.rod('hair1','r_hair',[tuple(p) for p in Q_],[(r*w+.4,(r*w+.4)*fl) for w in (.55,.8,1,1.05,1.05,.98,.84,.62,.34,.02)],lambda t_:t+.10*(1-t_)**2*0+.08*t_,7,2); q=B.P[-1]; H=[B.N[b][1] for b in HB]; T=[]
    for v in q[2]:
        d=[(v-h).length for h in H]; i=int(np.argmin(d)); 
        a=H[min(i,2)] if i<3 else H[2]; b_=H[min(i,2)+1] if i<3 else H[3]; j=min(i,2); u=(v-H[j]).dot(H[j+1]-H[j])/(H[j+1]-H[j]).length_squared; 
        if u<0 and j>0: j-=1; u=(v-H[j]).dot(H[j+1]-H[j])/(H[j+1]-H[j]).length_squared
        T.append(j+max(0,min(1.6,u)))
    B.WT[len(B.P)-1]=B.cw(HB,T)
END=[(775,293,-190),(740,330,-215),(766,560,-215),(752,520,-240),(735,430,-250),(700,470,-235),(690,250,-225),(805,350,-200),(725,180,-190),(712,110,-150),(660,90,-120),(640,60,-90),(790,230,-215),(705,390,-265),(675,330,-270),(745,250,-255),(650,210,-245),(760,470,-200),(600,45,-60)]
for i,(ex,ey,ez) in enumerate(END):
    for j in range(2):
        o=V((rg.uniform(-14,14),rg.uniform(-10,10),rg.uniform(-14,14))); e=V((ex,ey,ez))+o*1.6; a=2*pi*rg.random(); b=V((X+12+16*cos(a),166,16+16*sin(a))); up=V((X+10+(ex-X)*.10+20*cos(a),122-rg.uniform(0,22),-10+16*sin(a)+ez*.05)); m1=up.lerp(e,.40)+V((14,-26-(ey-150)*.13-rg.uniform(0,16),-40)); m2=up.lerp(e,.76)+V((26,-14-(ey-150)*.12,-30)); lock([tuple(b),tuple(up),tuple(m1),tuple(m2),tuple(e)],rg.uniform(27,37),rg.uniform(-.10,.16))
for e in ((440,120,-10),(425,145,-20),(452,80,-15),(470,60,-20),(436,95,-45)): lock([(X+6,166,18),(X-20,120,6),tuple((V((X-20,120,6))+V(e))*.5+V((0,-16,0))),e],13,rg.uniform(-.1,.12))
# ---- 赤いぼろ布(髪のひも) ----
def ribbon(P,W,chain,seed,mat='r_red',teeth=7,tail=1.3):
    g=random.Random(seed); n=22; Q=cat(P,n); vs=[];cs=[];T=[]
    for i,p in enumerate(Q):
        t=i/n; d=(Q[min(n,i+1)]-Q[max(0,i-1)]).normalized(); up=V((0,1,0)); up=(up-d*up.dot(d)).normalized(); w=I(t,[0,.12,.7,1],[W*.35,W*.8,W,W*.1]); j=(1 if i%3 else .62)*g.uniform(.85,1.1) if t>.3 else 1; k=(1 if i%4 else .7)
        for y in (-w*k,0,w*j): vs.append(p+up*y+d.cross(up)*(5*sin(t*9+y*.05))); cs.append((1.,.5+.16*sin(t*11+y*.1)-.04,.5)); T.append(t*(len(chain)-1)*1.05)
    N=len(vs); fs=[]
    for i in range(n):
        for k in (0,1): a=i*3+k; fs+=[(a,a+1,a+4,a+3)]
    vs2=vs+[v+V((.6,.6,3)) for v in vs]; f2=fs+[tuple(N+q for q in f)[::-1] for f in fs]; B.put(chain[0],mat,vs2,f2,cs*2,True,B.cw(chain,T*2))
RB=['rib1','rib2','rib3']
ribbon([(X+34,186,0),(X+110,200,-90),(X+190,196,-190),(X+262,225,-250),(X+318,280,-270),(X+362,400,-280)],15,RB,1); ribbon([(X+32,180,-2),(X+110,170,-90),(X+180,196,-180),(X+236,186,-240),(X+285,205,-300)],12,RB,2)
# ---- 傷 ----
def scar(b,P,w=4.5):
    T=getattr(scar,'T',None)
    if T is None:
        q=B.P[0]; T=scar.T=BVHTree.FromPolygons(q[2],q[3])
    Q=cat([tuple(p) for p in P],14); O=[]
    for p in Q:
        h=T.find_nearest(p); O.append(h[0]+h[1].normalized()*(.6 if (h[1].dot(p-V((X,p.y,0))))>0 else -.6))
    q0=len(B.P); B.rod(b,'r_scar',[tuple(p) for p in O[::2]],[(w*(.35+.65*sin(pi*i/7)),2.2) for i in range(8)],.05,6,2); w=np.zeros((len(B.P[-1][2]),len(B.order)))
    src=B.WT[0]; V0=np.array([tuple(p) for p in B.P[0][2]]); 
    for i,p in enumerate(B.P[-1][2]): w[i]=src[((V0-np.array(tuple(p)))**2).sum(1).argmin()]
    B.WT[q0]=w
scar('chest',[(588,425,180),(615,455,185),(645,492,170)],6); scar('chest',[(648,430,170),(605,480,190),(560,545,180),(530,590,170)],5); scar('armL',[(782,540,20),(800,575,20),(822,625,10)],3.5)
scar('chest',[(X-95,330,-120),(X-130,390,-140),(X-100,410,-150)],4); scar('chest',[(X+90,350,-150),(X+60,400,-160),(X+35,450,-150)],5); scar('armR',[(X-345,470,-60),(X-352,510,-20),(X-335,560,10)],5)
exec(open('/home/claude/boss/orc_gear.py').read())
# 腰の毛皮と板: 上は腰に, 下は腿の動きに半分ついていく
ix={n:i for i,n in enumerate(B.order)}
for k,q in enumerate(B.P):
    if q[0] in ('skR','skL'):
        w=np.zeros((len(q[2]),len(B.order))); s_=q[0][-1]
        for i,p in enumerate(q[2]): t=sst(790,900,p.y); f=t*.78*sst(-120,-10,p.z); w[i,ix['hips']]=1-t; w[i,ix['leg'+s_]]=f; w[i,ix[q[0]]]=t-f
        B.WT[k]=w
B.finish_ao(60)
B.save3('/home/claude/game/out/b_orc.glb')
