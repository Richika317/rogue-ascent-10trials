# 氷の女王 第1形態。px = 正面図の画素 (体は腕を下ろした形で作り, 立ちポーズで正面の絵の形にする)
from iqc import *
import iqc
import os; F2=os.environ.get('IQ')=='2'; EX=lambda f:exec(compile(open('/home/claude/boss/iq2/'+f+'.py').read(),f,'exec'),globals()); n_='icequeen1'; CXq=511; dkc_CX=CXq
import dkc,plate; dkc.CX=CXq; iqc.CX=CXq; CX=CXq; X=CXq
B=Boss3(217,CX,1405); GM=GO if F2 else SV; _put=B.put
def put_(bone,mat,vs,fs,cs,smooth=True,w=None): return _put(bone,mat,vs,fs,[(c[0],c[1]+.17,c[2]) for c in cs] if mat in (SV,GO) else cs,smooth,w)
B.put=put_; tb,Xb,Yb=back(1.12,22,512,103)
Zs=lambda xs:(440-xs)/1.13; Ys=lambda ys:(ys-20)/1.13+103
c0,c2=cl(n_,0),cl(n_,2); S0,S2=solid(n_,0),solid(n_,2); L0,L2=cloI(n_,0),cloI(n_,2); sh=L0.shape; yy,xx=np.mgrid[0:sh[0],0:sh[1]]
SHO,ELB,WRI=(84,468,-14),(158,622,-22),(228,752,-6)
q3=lambda o,y,z,g:(X+o*g,y,z)
BN=[('hips',None,(X,700,8)),('belly','hips',(X,625,16)),('chest','belly',(X,540,8)),('neck','chest',(X,446,-16)),('head','neck',(X,412,-18)),('halo','head',(X,372,-104)),
 *[(f'hb{i}','head' if i==1 else f'hb{i-1}',(X,y,z)) for i,y,z in ((1,400,-92),(2,540,-112),(3,690,-140),(4,840,-176),(5,985,-205))],
 *[(f'lcF{i}','hips' if i==1 else f'lcF{i-1}',(X+25,y,z)) for i,y,z in ((1,690,78),(2,860,96),(3,1040,112),(4,1220,134))]]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:q3(o,y,z,g)
    BN+=[('clav'+s,'chest',q(26,462,-6)),('arm'+s,'clav'+s,q(*SHO)),('fore'+s,'arm'+s,q(*ELB)),('hand'+s,'fore'+s,q(*WRI)),
     *[(f'f{i}a{s}','hand'+s,q(246+(1.5-abs(i-2.4))*2.5,786+(1.5-abs(i-2.4))*2,z)) for i,z in ((1,9),(2,2),(3,-5),(4,-12))],*[(f'f{i}b{s}',f'f{i}a{s}',q(256+(1.5-abs(i-2.4))*4,806+(1.5-abs(i-2.4))*5,z)) for i,z in ((1,10),(2,2),(3,-6),(4,-14))],('tha'+s,'hand'+s,q(231,766,6)),('thb'+s,'tha'+s,q(233,786,17)),
     ('leg'+s,'hips',q(41,730,10)),('shin'+s,'leg'+s,q(41,948,22)),('foot'+s,'shin'+s,q(40,1306,-8)),('toe'+s,'foot'+s,q(41,1384,46)),
     *[(f'hs{i}{s}','head' if i==1 else f'hs{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,50,392,8),(2,62,470,34),(3,74,560,52),(4,82,640,50))],
     *[(f'hr{i}{s}','head' if i==1 else f'hr{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,48,400,-80),(2,86,540,-118),(3,130,690,-150),(4,170,840,-178),(5,200,970,-190))],
     *[(f'cu{i}{s}','chest' if i==1 else f'cu{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,150,560,-120),(2,280,640,-150),(3,370,760,-165),(4,440,900,-170))],
     *[(f'skC{i}{s}','chest' if i==1 else f'skC{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,150,560,-80),(2,230,780,-90),(3,320,1000,-90),(4,410,1220,-80))],
     *[(f'skB{i}{s}','chest' if i==1 else f'skB{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,90,560,-110),(2,130,780,-190),(3,180,1000,-270),(4,230,1220,-360))],
     *[(f'dF{i}{s}','hips' if i==1 else f'dF{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,52,690,56),(2,110,860,74),(3,175,1040,86),(4,250,1220,96))],
     *[(f'dS{i}{s}','hips' if i==1 else f'dS{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,84,700,-4),(2,170,880,-24),(3,260,1060,-46),(4,350,1240,-70))],
     *[(f'sl{i}{s}','fore'+s if i==1 else f'sl{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,196,700,-40),(2,226,800,-66),(3,250,920,-92),(4,270,1040,-112))]]
if F2:
    BN.append(('weapon','handR',(X-250,792,-2)))
    for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*34,600,-96)),('wB'+s,'wA'+s,(X+g*76,500,-150)),('wC'+s,'wB'+s,(X+g*112,390,-190))]
for b,p,c in BN: B.bone(b,p,c)
R1=lambda b:(lambda P:rigid(B,b,len(P)))
# ==== はだの体 ====
C=Clay(CX)
C.cap('neck',(0,396,-22),(0,452,-12),14.5,17.5,k=10,m=0); C.cap('chest',(0,470,-8),(0,520,2),44,46,k=20,m=0); C.cap('chest',(18,462,-8),(72,468,-14),15,17,k=16); C.ell('chest',(34,507,48) if F2 else (33,506,46),(36,35,32) if F2 else (31,31,27),k=11); C.ell('chest',(0,488,14),(62,34,34),m=0,k=18)
C.cap('belly',(0,540,8),(0,610,20),44,41,k=20,m=0); C.ell('hips',(0,694,8),(72,52,54),m=0,k=24); C.ell('hips',(36,712,-22),(36,40,38),k=18)
C.cap('arm*',(80,470,-14),(118,540,-18),20,17,k=14); C.cap('arm*',(118,540,-18),ELB,17,13.5,k=12); C.cap('fore*',ELB,(186,674,-17),14,14,k=10); C.cap('fore*',(186,674,-17),WRI,13.5,8.6,k=10)
C.cap('hand*',WRI,(244,780,-2),9,12.5,k=8); C.ell('hand*',(240,772,-2),(8.5,18,15),(0,0,-28),k=6)
C.cap('leg*',(41,735,10),(43,850,16),44,34,k=20); C.cap('leg*',(43,850,16),(41,938,24),34,26,k=16); C.ell('shin*',(41,948,30),(23,26,20),k=10); C.cap('shin*',(41,955,20),(41,1060,8),27,29,k=14); C.cap('shin*',(41,1060,8),(40,1290,-8),29,16.5,k=14)
body(B,C,SK,2.6,46000,8,lambda x,y,z:-.10 if y>416 and y<446 and z>0 else 0,.05); BD=len(B.P)-1
for sd,s in ((-1,'R'),(1,'L')):     # 指
    for i in (1,2,3,4):
        a,b=V(B.N[f'f{i}a{s}'][1]),V(B.N[f'f{i}b{s}'][1]); e=b+(b-a)*(.95 if i in (2,3) else .82)+V((-sd*3,0,1)); m=b.lerp(e,.55)
        B.rod(f'f{i}a{s}',SK,[tuple(a.lerp(b,t)-(b-a)*.25*(t==0)) for t in (0,.3,.8,1)],[(4.6,4.6),(4.7,4.6),(4.1,4.1),(4.1,4.0)],.02,8,2); B.rod(f'f{i}b{s}',SK,[tuple(b),tuple(m),tuple(e),tuple(e+(e-b)*.16)],[(4.1,4.),(3.7,3.6),(2.9,2.8),(.6,.6)],.02,8,2)
    a,b=V(B.N['tha'+s][1]),V(B.N['thb'+s][1]); B.rod('tha'+s,SK,[tuple(a-(b-a)*.2),tuple(a.lerp(b,.5)),tuple(b)],[(5.6,5.6),(5.2,5.2),(4.6,4.6)],.02,8,2); B.rod('thb'+s,SK,[tuple(b),tuple(b+(b-a)*.6),tuple(b+(b-a)*1.05)],[(4.6,4.6),(4.,4.),(.8,.8)],.02,8,2)
# ==== 顔 ====
EX('kao')
# ==== 髪 ====
hw=lambda s:chw(B,[f'hs{i}{s}' for i in (1,2,3,4)],[400,470,560,640,730],'head'); hr=lambda s:chw(B,[f'hr{i}{s}' for i in (1,2,3,4,5)],[405,470,600,760,900,1040],'head'); hb=chw(B,[f'hb{i}' for i in (1,2,3,4,5)],[405,480,610,760,910,1050],'head'); cu=lambda s:chw(B,[f'cu{i}{s}' for i in (1,2,3,4)],[540,600,700,830,960],'chest')
hc=V((X,352,-30)); hout=lambda p:p-V((X,min(p.y,372),-30)); rg=random.Random(7)
def cap(u,v):   # 頭にかぶさる髪の土台
    a=2*pi*u; dg=abs((degrees(a)+180)%360-180); e=I(dg,[0,30,55,90,180],[-24,-14,14,58,70])*v+(1-v)*-90; e=radians(-90+(e+90)); return hc+V((sin(a)*cos(e)*64,sin(e)*66+0,cos(a)*cos(e)*70)),V((sin(a)*cos(e),sin(e),cos(a)*cos(e)))
B.sheet('head',HA,cap,40,14,3,0,0,lambda u,v:.05*sin(u*90)-.02,True,cu=True,wt=lambda T:rigid(B,'head',len(T)))
def onhead(x,y,k=5):
    """正面から見た点 → 髪の面(頭の少し外)"""
    r=1-((x-X)/(63+k))**2-((y-352)/(68+k))**2; z=-30+(72+k)*sqrt(max(0,r)); return V((x,y,max(z,I(y,[352,400],[ -8,16]) if abs(x-X)<52 else -30)))
BG=[([(0, 298), (-2, 322), (0, 350), (3, 379)], 10, 0.09), ([(-4, 299), (-9, 322), (-13, 346), (-10, 369)], 9, 0.0), ([(5, 299), (11, 322), (15, 348), (13, 373)], 9, 0.03), ([(-9, 299), (-19, 320), (-27, 342), (-25, 363)], 10, 0.06), ([(10, 299), (21, 320), (29, 342), (27, 361)], 10, 0.06), ([(-15, 300), (-35, 320), (-50, 344), (-60, 366)], 13, 0.08), ([(15, 300), (35, 320), (50, 344), (60, 366)], 13, 0.08), ([(-26, 308), (-45, 332), (-51, 360), (-46, 382), (-34, 399)], 8, -0.04), ([(26, 308), (45, 332), (51, 360), (46, 382), (34, 399)], 8, -0.04), ([(-34, 314), (-53, 344), (-59, 376), (-50, 404)], 9, -0.07), ([(34, 314), (53, 344), (59, 376), (50, 404)], 9, -0.07)]
for P,w,tn in BG: lock(B,[tuple(onhead(X+x,y,6+i*1.0)) for i,(x,y) in enumerate(P)],w,R1('head'),lambda t,tn=tn:tn+.06*sst(.1,.3,t)*(1-sst(.3,.5,t)),.30,hout)
for sd,s in ((-1,'R'),(1,'L')):
    o=lambda a,y,z:(X+sd*a,y,z)
    for P,w,tn in (([(40,330,20),(60,372,14),(56,430,28),(68,510,82),(84,585,70),(74,625,60),(48,612,70)],12,.06),([(48,330,8),(66,380,2),(64,440,14),(84,520,40),(112,600,44),(104,660,46),(70,650,52)],13,.0),([(52,335,-8),(70,390,-12),(74,460,-4),(66,530,28),(58,590,54),(70,640,58)],11,-.05),([(44,345,20),(56,385,16),(48,430,30),(44,474,70),(56,512,96),(50,566,88),(38,600,84)],8,.10)): lock(B,[o(*p) for p in P],w,hw(s),tn,.32,lambda p:V((p.x-CX,0,p.z+20)),seg=18)
    # 横と後ろの長い髪: 束ごとに波うち, 先は巻く
    for i in range(27):
        a=radians(70+i*4.15); cl_=i//3; w=(35,22,28)[i%3]*rg.uniform(.85,1.12); r0=V((X+sd*sin(a)*64,348-18*sin((a-1.3)*.9),-30+cos(a)*68)); y2=rg.uniform(900,1130)*(1 if degrees(a)>95 else .84); k=(i%3)/2; spr=I(degrees(a),[70,120,178],[1.25,1.05,.35]); ph=cl_*1.7+sd*.6; A=I(degrees(a),[70,120,178],[46,56,44])*rg.uniform(.8,1.15); cz=I(degrees(a),[70,110,178],[.55,.8,1.])
        r0=V((X+sd*sin(a)*61,352-16*sin((a-1.3)*.9),-30+cos(a)*64)); r0=V((X+sd*sin(a)*68,356-10*sin((a-1.3)*.9),-30+cos(a)*74)); P=[tuple(hc+V((sd*sin(a)*12,-68.5,cos(a)*13))),tuple(hc+V((sd*sin(a)*46,-52,cos(a)*50))),tuple(hc+V((sd*sin(a)*63,-26,cos(a)*69))),tuple(r0)]
        for t in (.10,.22,.36,.50,.64,.77,.89,1.): y=348+(y2-348)*t; wv=sin(t*6.6+ph)*A*sst(.12,.7,t); P.append((X+sd*(sin(a)*68+spr*(30*t+86*t*t))+wv,y,-30+cos(a)*74-cz*I(t,[0,.2,.5,1,1.1],[0,34,112,200,206])*(.80+.2*k)+cos(t*6.6+ph)*14*t-6*(i%3)))
        lock(B,P,w,hr(s) if a<radians(150) else hb,(.10,-.05,.03)[i%3]+rg.uniform(-.04,.04),.22,lambda p:V((p.x-CX,-.2*(p.y<360)*60,p.z+30)),seg=26,prof=((0,.12),(.05,.4),(.14,.72),(.3,1.),(.66,.94),(.84,.60),(.93,.30),(1,.02)))
    # 肩の後ろから横へ流れて, 先で大きく巻く髪
    for i in range(15):
        u=i/14; ex=I(u,[0,.5,1],[270,400,420])+rg.uniform(-26,26); ey=I(u,[0,.5,1],[800,930,1040])+rg.uniform(-26,26); cu_=1; w=(20,11,15)[i%3]*rg.uniform(.85,1.2); z=-112-10*(i%3); hook=rg.uniform(44,86)
        P=[(58,404,-86),(92+u*10,500,-104),(132+(ex-130)*.18,584+u*30,z),(132+(ex-130)*.52,I(.40,[0,1],[600,ey]),z-26),(132+(ex-130)*.86,I(.72,[0,1],[600,ey]),z-36),(ex+8,ey-10,z-34),(ex-hook*.55*cu_,ey+hook*.52,z-28),(ex-hook*1.25*cu_,ey+hook*.30,z-20)]
        lock(B,[o(*p) for p in P],w,cu(s),(.12,-.04,.05)[i%3]+rg.uniform(-.04,.04),.18,lambda p:V((0,-.25,1)),seg=30,prof=((0,.3),(.2,.6),(.5,1.),(.72,.92),(.88,.52),(1,.02)))
print('髪まで',len(B.P))
# ==== 冠(銀の帯・とげ・宝石) ====
def rp(d,y,k=0): a=radians(d); return V((X+sin(a)*(66+k),y,-28+cos(a)*(74+k)))
yb=lambda d:297+58*(abs(d)/100)**1.7
def band(u,v): d=-104+208*u; e_=max(.12,1-sst(78,104,abs(d))); j=5*abs(sin(radians(d*4.5)))*e_; return rp(d,yb(d)+(-9-j*(1-v)+18*v)*e_,1.5),rp(d,0)-V((X,0,-28))
if not F2:
    B.sheet('head',SV,band,60,5,5,.2,3,0,True,wt=lambda T:rigid(B,'head',len(T)))
    def prongs(d,h,lean,w,tw=0):
        b=rp(d,yb(d)-4,2); a=radians(d); t=b+V((sin(a)*lean,-h,cos(a)*lean*.6)); s=V((cos(a),0,-sin(a))); m=b.lerp(t,.22); k=len(B.P)
        o=(b-V((X,b.y,-28))).normalized(); vs=[];fs=[];cs=[]
        R=[b-s*w,m-s*w*.62,t,m+s*w*.62,b+s*w,b+V((0,8,0))]
        for sg in (1,-1):
            c=m+o*w*.8*sg
            for i in range(6): L=[R[i],R[(i+1)%6],c]; j=len(vs); vs+=L if sg<0 else L[::-1]; fs.append((j,j+1,j+2)); cs+=[(1.,.5+(.14,.0,-.16,.06,.0,-.08)[i],.5)]*3
        B.put('head',SV,vs,fs,cs,False,rigid(B,'head',len(vs)))
    for sd in (-1,1):
        for d,h,l,w in ((24,72,16,7),(42,50,28,7.5),(60,34,48,7.5),(78,20,44,7),(33,24,8,5),(51,20,14,5),(69,16,22,5),(92,30,30,6)): prongs(sd*d,h,l,w)
        for d in (16,28,38,48,57,66,75,84): p=rp(sd*d,yb(d)-3,7); a=radians(sd*d); dia(B,'head',*p,4.6,7,4.5,n=(sin(a),-.1,cos(a)))
        for d in (22,46,70): a=radians(sd*d); p=rp(sd*d,yb(d)+8,4); B.cone('head',SV,[tuple(p),tuple(p+V((0,9,0))),tuple(p+V((-sin(a)*3,18,-cos(a)*3)))],3.2,.10,4,.3)
        for k_,(a_,b_) in enumerate(((0,1.),(70,.62),(140,.62),(215,.6),(290,.66))): p=V((X+sd*74,372,-30)); q=radians(a_); B.spike('head',SV,tuple(p),tuple(p+V((sd*cos(q)*34*b_,-sin(q)*30*b_,-5))),6,4,.02*(k_%2))
        dia(B,'head',X+sd*76,372,-23,9,13,8,fr=.4,n=(sd*.6,0,.8))
    CR=[(0,205),(7,238),(12,262),(18,280),(31,279),(18,300),(8,316),(0,339),(-8,316),(-18,300),(-31,279),(-18,280),(-12,262),(-7,238)]
    chisel(B,'head',SV,[([(X-1+x,y) for x,y in CR][::-1],[])],lambda x,y:V((x,y,47-((x-X)/40)**2*9-(300-y)*.05)),10,9,0,8,0,6,wt=R1('head'),flat=True); crystal(B,'head',[(X-1,246),(X+14,282),(X-1,312),(X-15,282)],58,9,ap=(X-1,281),back=2)
else: EX('crown')
# ==== 後ろの輪(氷の光輪) ====
k0=len(B.P); hz=lambda x,y:-122+(425-y)*.24; HC=(X-1,425)
def ring_(R0,R1,a0,a1,h,n=60,mt=None):
    def fn(u,v):
        a=radians(a0+(a1-a0)*u); q=2*pi*v; r=(R0+R1)/2+(R1-R0)/2*cos(q)*(1+.05*sin(a*12)); x,y=HC[0]+sin(a)*r,HC[1]-cos(a)*r; return V((x,y,hz(x,y)+h*sin(q))),V((sin(a)*cos(q),-cos(a)*cos(q),sin(q)))
    vs=[];fs=[];cs=[]
    for i in range(n+1):
        for j in range(6): p,_=fn(i/n,j/6); vs.append(p); cs.append((1.,.5+(-.02,.10,.02,-.12,-.05,.05)[j]+.05*sin(i*.8),.5))
    for i in range(n):
        for j in range(6): fs.append((i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j))
    B.put('halo',mt or SV,vs,fs+[tuple(range(6))[::-1],tuple(n*6+j for j in range(6))],cs,False,rigid(B,'halo',len(vs)))
if not F2:
    ring_(204,226,-122,122,8)
    st=lambda P,h,mat=SV,**k:crystal(B,'halo',P,hz,h,mat,**k)
    chisel(B,'halo',SV,[([(508,102),(520,160),(532,184),(550,192),(528,204),(518,225),(510,262),(499,225),(489,204),(466,193),(484,184),(496,165)],[])],lambda x,y:V((x,y,hz(x,y)+3)),12,11,0,11,0,7,wt=R1('halo')); st([(509,140),(526,190),(509,218),(492,190)],15,IC,ap=(509,190))
    for sd in (-1,1):
        m=lambda P:[(2*(X-1)-x,y) for x,y in P][::-1] if sd>0 else P
        st(m([(407,160),(438,206),(462,284),(420,214)]),9,SV); st(m([(363,183),(399,224),(417,277),(379,238)]),9,SV); st(m([(364,240),(392,222),(420,212),(396,240)]),7,SV); st(m([(222,207),(322,284),(376,367),(285,311)]),15,IC,ap=(m([(306,296)])[0])); st(m([(130,432),(268,395),(335,429),(268,458)]),15,IC,ap=(m([(262,428)])[0]))
else: EX('halo')
print('輪まで',len(B.P))
# ==== 首かざり・胸の服 ====
C=Clay(CX); C.ell('chest',(35,513,52) if F2 else (34,511,50),(38,34,34) if F2 else (33,29,29),k=8); C.cap('chest',(0,532,6),(0,545,10),52,50,k=14,m=0); C.cap('belly',(0,545,10),(0,612,21),50,46,k=18,m=0); C.ell('hips',(0,694,9),(77,56,58),m=0,k=26); C.ell('hips',(37,712,-22),(39,42,41),k=18)
C.ell('chest',(0,452,30),(150,40,120),m=0,k=3,op='-'); C.ell('chest',(0,488,82),(16,24,30),m=0,k=8,op='-'); C.ell('hips',(0,800,0),(200,58,200),m=0,k=3,op='-')
C.L=[q for q in C.L]; body(B,C,WH,2.4,26000,9,lambda x,y,z:.15+.05*sin((x-X)*.12+z*.05)*sst(540,570,y),.08); DR=len(B.P)-1; DT=BVHTree.FromPolygons([V(p) for p in B.P[DR][2]],B.P[DR][3])
def ond(x,y,k=2,T=DT):
    r=T.ray_cast(V((x,y,300)),V((0,0,-1))); return (r[0] if r[0] is not None else V((x,y,20)))+V((0,0,k))
BT=BVHTree.FromPolygons([V(p) for p in B.P[BD][2]],B.P[BD][3]); onb=lambda x,y,k=2:ond(x,y,k,BT)
cwt=lambda P:np.stack([B.cw(['chest','belly','hips'],[float(np.interp(p.y,[530,580,625,680],[0,1,1,2]))])[0] for p in P])
for sd in (-1,1):   # 胸のふち
    E=[(X+sd*a,y) for a,y in ((68,500),(62,489),(50,482),(34,483),(18,494),(8,510))]; Q=[V((x,y,max(ond(x,y,1).z,onb(x,y,1).z,30))) for x,y in E]; B.rod('chest',DK if F2 else SV,[tuple(q) for q in Q],[(3,3),(7,3.4),(9,4),(10,4),(9,4),(5,3.5)] if F2 else [(3.2,3.2),(5.2,4),(6,4.4),(6,4.4),(5,4),(3.5,3.5)],.05,8,5)
    if F2:
        B.rod('chest',GO,[(q.x+sd*3,q.y+8,q.z+3) for q in Q],[(2,2)]*6,.05,6,4)
        for P in ([(52,548),(36,566),(26,590),(30,614)],[(62,560),(46,584),(24,604),(4,622)],[(46,520),(30,540),(12,552)]): B.rod('belly',GO,[tuple(ond(X+4+sd*a,y,1.5)) for a,y in P],[(2.4,2.2)]*len(P),.03,6,4); B.WT[len(B.P)-1]=cwt(B.P[-1][2])
    B.rod('chest',GM,[tuple(onb(X+sd*a,y,1.5)) for a,y in ((2,466),(18,460),(34,454),(48,448))],[(3.4,3),(3,2.6),(2.6,2.4),(2.2,2)],.05,7,4)
def nk(u,v): a=2*pi*u; return V((X+sin(a)*(18+3*v),424+20*v+(5*v if cos(a)>0 else -4*v)*abs(cos(a)),-15+cos(a)*(18+3.5*v))),V((sin(a),0,cos(a)))
B.sheet('neck',GM if F2 else WH,nk,24,3,2,.2,2,.0,True,cu=True,wt=lambda T:rigid(B,'neck',len(T)))
dia(B,'chest',X+4,452,onb(X+4,456,7).z,8,17,8,fr=.45,frm=GM,n=(0,-.35,1)); dia(B,'chest',X+9,527,86,13,24,11,fr=.55,frm=GM,n=(0,.05,1))
chisel(B,'belly',GM,[([(X+9,546),(X+24,560),(X+17,575),(X+13,590),(X+9,618),(X+5,590),(X+1,575),(X-6,560)],[])],lambda x,y:ond(x,y,2),7,7,0,4,wt=cwt,step=6); crystal(B,'belly',[(X+9,552),(X+15,563),(X+9,578),(X+3,563)],lambda x,y:ond(X+9,563,8).z,5)
for sd,s in ((-1,'R'),(1,'L')): dia(B,'clav'+s,X+sd*78,496,14,10,17,8,fr=.5,frm=GM,n=(sd*.5,0,.85))
# 腰の金具と宝石
HP=[(505,617),(493,592),(476,578),(462,582),(455,604),(438,612),(420,606),(406,622),(412,646),(396,664),(428,650),(446,634),(452,666),(462,638),(478,626),(505,632)]
k0=len(B.P)
for sd in (-1,1):
    fh=lambda x,y:V((x,y,10+70*sqrt(max(0,1-min(1,((x-X)/112)**2)))+I(y,[600,690],[-6,6])))
    for P,Rr in (([(6,656),(17,620),(44,602),(74,607),(95,594),(106,568)],[.8,6.4,8,7.4,4.6,.5]),([(26,616),(38,644),(35,692)],[6,5,.5]),([(58,606),(78,640),(84,706)],[6.4,5.4,.5]),([(76,608),(84,582),(80,548)],[5.4,3.8,.5]),([(92,598),(108,628),(114,678)],[5,4,.5]),([(46,604),(52,586),(47,566)],[4.6,3,.5])):
        n0=len(P); Q_=cat([tuple(V((X+sd*x,y,fh(X+sd*x,y).z+7))) for x,y in P],5*(n0-1)); B.rod('hips',GM,[tuple(q) for q in Q_],[(I(k/5,range(n0),Rr),I(k/5,range(n0),Rr)*.8) for k in range(len(Q_))],lambda t:.06-.08*t,6,1); B.WT[len(B.P)-1]=cwt(B.P[-1][2])
    P=[(X+sd*56,652),(X+sd*88,680),(X+sd*80,734),(X+sd*62,758),(X+sd*44,700)]; crystal(B,'hips',P[::sd],lambda x,y:fh(x,y).z+26,11,ap=(X+sd*68,692)); P=[(X+sd*98,686),(X+sd*112,716),(X+sd*100,770),(X+sd*88,724)]; crystal(B,'hips',P[::sd],lambda x,y:52-(abs(x-X)-80)*.9,9)
dia(B,'hips',X+13,676,92,17,30,13,fr=.95,frm=GM,low=1.3); 
for i in range(3): dia(B,'lcF1',X+15,738+i*18,95+i*2,5-i,11,4,wt=None)
# ==== 毛皮のえり ====
def fp(d,s):
    a=radians(d); A=abs((d+180)%360-180); rx=I(s,[0,.4,1],[92,128,170])*I(A,[30,70,110,180],[.86,1.08,1.08,.80]); rz=I(s,[0,.4,1],[46,60,84])*I(A,[40,90,180],[1.05,1.,1.12]); y=I(s,[0,.4,.75,1],[I(A,[40,90,180],[486,452,436]),I(A,[40,90,180],[480,446,438]),I(A,[40,90,180],[512,492,480]),I(A,[40,90,180],[556,560,536])]); return V((X+sin(a)*rx,y,-24+cos(a)*rz))
def fw(P):
    w=np.zeros((len(P),len(B.order)))
    for i,p in enumerate(P): t=sst(50,140,abs(p.x-X))*.8; w[i,B.order.index('chest')]=1-t; w[i,B.order.index('clav'+('R' if p.x<X else 'L'))]=t
    return w
def fb_(u,v): d=44+272*u; p=fp(d,v); a=radians(d); return p,V((sin(a),-.6,cos(a)))
B.sheet('chest',FU,fb_,50,10,4,0,0,-.14); B.WT[len(B.P)-1]=fw(B.P[-1][2])
rg=random.Random(4)
for k in range(12):
    s0=.01+k*.084; N=int(34+k*4)
    for i in range(N):
        d=42+276*(i+rg.random()*.9)/N; s=min(1,max(0,s0+rg.uniform(-.05,.05))); p=fp(d,s); a=radians(d); q=(fp(d,min(1,s+.06))-fp(d,max(0,s-.06))).normalized(); n=V((sin(a),-.75,cos(a))).normalized(); t=V((cos(a),0,-sin(a))); dr=q*.9+n*(rg.uniform(.02,.10) if 1<k<9 else rg.uniform(.10,.34))+t*rg.uniform(-.5,.5)+V((0,.18,0)); l=rg.uniform(26,40) if 1<k<9 else rg.uniform(46,68); tuft(B,'chest',FU,tuple(p),tuple(dr),tuple(n),l,rg.uniform(9,13),(.26-.012*k)+rg.uniform(-.02,.02),fw([p])[0],rg.uniform(-.22,.22),.22)
print('毛皮まで',len(B.P))
# ==== そで ====
for sd,s in ((-1,'R'),(1,'L')):
    A0,E0,W0=[V((X+sd*p[0],p[1],p[2])) for p in ((106,540,-18),ELB,WRI)]; ax=(W0-E0).normalized(); f=V((0,0,1)); f=(f-ax*f.z).normalized(); lat=ax.cross(f)*sd; lat=lat if lat.x*sd>0 else -lat
    slw=lambda P,s=s:np.stack([ (lambda t:np.eye(len(B.order))[B.order.index('arm'+s)]*(1-sst(585,650,p.y))+np.eye(len(B.order))[B.order.index('fore'+s)]*sst(585,650,p.y) if p.y<690 else B.cw(['fore'+s]+[f'sl{i}{s}' for i in (1,2,3,4)],[float(np.interp(p.y,[690,760,860,980,1090],[0,1,2,3,4]))])[0]*(1-t)+np.eye(len(B.order))[B.order.index('fore'+s)]*t)(sst(-20,34,p.z)*.75*(1-sst(790,850,p.y))) for p in P])
    slw_=globals().setdefault('slw_',{}); slw_[s]=slw
    def sf(u,v,k=0,sd=sd,A0=A0,E0=E0,W0=W0,f=f,lat=lat):
        a=2*pi*u; c=A0.lerp(E0,v/.4) if v<.4 else E0.lerp(W0,(v-.4)/.42) if v<.82 else W0+(W0-E0)*(v-.82)*.6; r=I(v,[0,.2,.4,.7,1],[30,34,36,48,66])+k; bk=.5-.5*cos(a); fo=I(v,[.3,1],[.4,5.5])*sin(a*7+v*2)+I(v,[.3,1],[0,4])*sin(a*4+1); p=c+f*cos(a)*(r+fo)*1.0+lat*sin(a)*(r+fo)*.95
        dr=sst(.45,1,v)**1.35; tip=(.88+.12*abs(sin(a*3.5))); p=p+V((sd*bk**1.4*dr*40,bk**1.25*dr*270*tip,-bk*dr*62)); return p
    ruffle(B,WH,sf,48,20,slw,lambda u,v:.06+.13*sin(2*pi*u*7+v*2)*sst(.2,.7,v)-.05*sst(.0,.3,.3-v),BL,-.04,2.6,'fore'+s)
    def cf(u,v,W0=W0,ax=ax,f=f,lat=lat): a=2*pi*u; return W0+ax*(-16+22*v-8*max(0,cos(a))*(v-.5))+f*cos(a)*(11.5+2*abs(2*v-1))+lat*sin(a)*(10.5+2*abs(2*v-1)),f*cos(a)+lat*sin(a)
    B.sheet('fore'+s,GM,cf,18,3,2.4,.25,2,.02,True,cu=True,wt=lambda T,s=s:rigid(B,'fore'+s,len(T)))
    for j,(y,o_,z,w,h) in enumerate(((880,268,-116,10,20),(990,292,-140,8,17))): k1=len(B.P); dia(B,f'sl{3+j}{s}',X+sd*o_,y,z+26,w,h,7,frm=GM,fr=.5,low=1.5,n=(sd*.5,0,.8)); [B.WT.__setitem__(q,slw(B.P[q][2])) for q in ()]
print('そでまで',len(B.P))
if F2: EX('sleeve')
# ==== ドレスのスカート ====
SF=[('dF','R',-34),('dF','L',34),('dS','L',92),('dS','R',-92),('skB','L',150),('skB','R',-150)]
fx=flex(B,[(a,[f'{n}{i}{s}' for i in (1,2,3,4)]) for n,s,a in SF],0,(680,760,'hips'))
fxL=lambda P:(lambda W:np.stack([w*(1-.30*k)+.30*k*np.eye(len(B.order))[B.order.index(('leg' if p.y<960 else 'shin')+('R' if p.x<X else 'L'))] for w,p,k in ((w,p,sst(740,900,p.y)*(1-sst(60,190,abs(p.x-X)))) for w,p in zip(W,P))]))(fx(P))
RX=lambda y:I(y,[640,700,760,860,960,1080,1200,1300,1405],[62,86,112,150,200,262,336,408,470]); RZ=lambda y:I(y,[640,700,760,960,1180,1405],[56,64,70,96,132,172]); RZK=lambda y:I(y,[640,700,760,960,1180,1405],[56,66,80,150,230,330])
def SS(a,y,k=0,sd=0): q=radians(a); k=k*sst(634,730,y); f,b=max(0,cos(q)),max(0,-cos(q)); z=RZ(y)*f-RZK(y)*b; x=sin(q)*(RX(y)+k); g=I(y,[712,760,900,1100,1405],[0,24,42,46,56])*max(0,min(1,cos(q)*2)); x=sd*max(sd*x,g) if sd else x; return V((X+x,y,8+z+cos(q)*k))
BO_=(500 if F2 else 268); hem=lambda a:1392-BO_*2.718**(-((a-180)/(19 if F2 else 17))**4)
fc_=flex(B,[(80,[f'skC{i}L' for i in (1,2,3,4)]),(-80,[f'skC{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)])],-40,(540,640,'chest'))
CZb_=lambda y:I(y,[540,640,800,1000,1200,1405],[70,96,160,240,336,448])
def und(u,v): a=68+224*u; y=650+(hem(a)-650)*v; return SS(a,y,-14+9*v*sin(u*70))
ruffle(B,BL if F2 else WH,und,90,14,fx,lambda u,v:-.12+.10*sin(u*70+1)*v,BL,-.02)
for sd in (-1,1):
    P=lambda a0,a1,y0,y1,w0,w1,**k:panel(B,lambda a,y,k,sd=sd:SS(a,y,k,sd),sd*a0,sd*a1,y0,y1,w0,w1,fxL,**k)
    # 下の長い布 (足もとまで)
    for q,(a0,a1,y1,w1,tn) in enumerate(((22,21,1398,62,.03),(38,36,1412,84,.10),(58,56,1406,96,.01),(82,82,1398,112,.09),(108,108,1402,120,.02),(140,130,1400,104,.08))): P(a0,a1,648,y1,26,w1,mat=(LB_ if q%2 else BL) if F2 and q<4 else WH,k=-4+4*(q%2),nf=1.7,amp=13,drop=.22,edge=8,ek=2.2,tone=tn,ph=q*1.7,wm=w1*.92,nu=30,nv=28)
    # 中の段
    for q,(a0,a1,y1,w1,tn) in enumerate(((27,26,1226,66,.13),(56,52,1262,88,.05),(90,88,1210,96,.13),(134,124,1236,96,.06))): P(a0,a1,642,y1,26,w1,k=12+3*(q%2),nf=1.5,amp=11,drop=.34,edge=7,ek=1.8,tone=tn,ph=q*2.1+.6,wm=w1,nu=28,nv=24)
    # 上の段
    for q,(a0,a1,y1,w1,tn) in enumerate(((25,25,1000,52,.05),(52,54,1046,74,.15),(92,94,1000,80,.05),(146,150,960,92,.13))): P(a0,a1,636,y1,24,w1,k=25+3*(q%2),nf=1.3,amp=9,drop=.42,edge=6,ek=1.5,tone=tn,ph=q*1.3+2,wm=w1,nu=26,nv=20)
    P(46,40,630,824,30,56,k=36,nf=1.3,amp=7,drop=.42,edge=8,ek=1.6,tone=.16,ph=.8,wm=56)
    # 切れこみのふち: 行ったり来たりしながら落ちるひだ
    def fall_(edge,att,n,A0,A1,wt,W,mat=WH,ph=0,nu=96,sd=sd):
        def fn(u,v):
            t=u; q=2*pi*n*t+ph; A=A0+(A1-A0)*t; e=V(edge(t)); a=V(att(t)); saw=sin(q)+.28*sin(2*q); h=e+V((sd*A*saw,-A*.35*cos(q),W*(cos(q)*.55+.6)*(.45+.55*t))); w=v**.85; p=a.lerp(h,w); return p
        ruffle(B,mat,fn,nu,5,wt,lambda u,v:.06+.15*cos(2*pi*n*u+ph+.9)*v+(.08 if v>.95 else 0),BL,-.02,2.4)
    gx=lambda y:I(y,[712,760,900,1100,1405],[14,28,46,50,60])
    for n_f,(ya,yb_,A0,A1,W_,k_) in enumerate(((726,1392,8,30,30,12),(700,1150,7,24,24,30))):
        ed=lambda t,ya=ya,yb_=yb_,A0=A0,A1=A1,k_=k_: (lambda y:(X+sd*(gx(y)+(A0+(A1-A0)*t)*1.25+n_f*(10+26*t)),y,8+RZ(y)*.965+k_))(ya+(yb_-ya)*t)
        at=lambda t,ya=ya,yb_=yb_,k_=k_: (lambda y:tuple(SS(I(y,[700,900,1400],[34,30,26])+n_f*9,y,k_-6,sd)))(ya-26+(yb_-ya-20)*t)
        fall_(ed,at,(6.5,4.5)[n_f],A0,A1,fxL,W_,ph=(0,1.6)[n_f])
    yt=1392-BO_; bx=lambda t:I(t,[0,.12,.4,1],[8,40,84 if not F2 else 96,150 if not F2 else 170])
    ed=lambda t:(lambda y:(X+sd*bx(t),y,-34-CZb_(y)*.985-10))(yt+(1386-yt)*t); at=lambda t:(lambda y:(X+sd*(bx(t)+34+40*t),y,-34-CZb_(y)*.975-2))(yt-46+(1360-yt+20)*t)
    def fb__(u,v): t=u; q=2*pi*(3.5 if not F2 else 5.5)*t; A=8+22*t; e=V(ed(t)); a=V(at(t)); h=e+V((sd*A*(sin(q)+.28*sin(2*q)),-A*.3*cos(q),-26*(cos(q)*.55+.6)*(.45+.55*t))); return a.lerp(h,v**.85)
    ruffle(B,WH,fb__,72,5,fc_,lambda u,v:.05+.15*cos(2*pi*(3.5 if not F2 else 5.5)*u+.9)*v+(.08 if v>.95 else 0),BL,-.02,2.4)
# 腰の前の布
for P_,w_,tn in (([(X-8,640,70),(X-12,720,92),(X-24,800,106),(X-10,892,112)],46,.02),([(X+30,640,68),(X+34,720,90),(X+40,800,102),(X+30,868,108)],40,.10),([(X+8,640,76),(X+12,710,98),(X+14,770,110),(X+10,836,116)],34,.16)): lock(B,P_,w_,lambda P:np.stack([B.cw(['hips','lcF1','lcF2'],[float(np.interp(p.y,[690,760,880],[0,1,2]))])[0] for p in P]),tn,.10,lambda p:V((0,-.05,1)),seg=14,mat=WH,prof=((0,.9),(.3,1.),(.6,.86),(.85,.44),(1,.02)),bone='hips')
if F2:   # 雪の模様
    for sd in (-1,1):
        for a,y,r in ((24,1290,30),(40,1200,22),(52,1310,34),(70,1230,24),(98,1290,28)): p=SS(sd*a,y,40,sd); k1=len(B.P); flake(B,'dF3'+('R' if sd<0 else 'L'),p.x,p.y,p.z,r,(sin(radians(sd*a)),-.15,cos(radians(sd*a))),LB_,0); [B.WT.__setitem__(q,fx(B.P[q][2])) for q in range(k1,len(B.P))]
print('スカートまで',len(B.P))
# ==== マント(内は青, 外は白と青) ====
fc=flex(B,[(80,[f'skC{i}L' for i in (1,2,3,4)]),(-80,[f'skC{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)])],-40,(540,640,'chest'))
CXm=lambda y:I(y,[540,600,700,850,1000,1150,1300,1405],[150,170,214,280,356,420,462,500]); CZb=lambda y:I(y,[540,640,800,1000,1200,1405],[70,96,160,240,336,448])
def SC(a,y,k=0): q=radians(a); b=-cos(q); z=-34-(CZb(y)*max(0,b)**.8 if b>0 else -30*(-b)); return V((X+sin(q)*(CXm(y)+k),y,z+cos(q)*k*.9))
def cap_(u,v): a=76+208*u; y=548+(hem(a)+6-548)*v*(1-.05*abs(sin(u*38))); return SC(a,y,-10+14*v*sin(u*62))
ruffle(B,BL,cap_,110,22,fc,lambda u,v:.05+.16*sin(u*62+.8)*sst(0,.4,v),BL,.0,bone='chest')
for sd in (-1,1):
    P=lambda a0,a1,y0,y1,w0,w1,**k:panel(B,SC,sd*a0,sd*a1,y0,y1,w0,w1,fc,bone='chest',**k)
    for q,(a0,a1,y1,w1,tn) in enumerate(((96,92,1330,44,.03),(108,108,1402,62,.10),(126,126,1410,70,.03),(146,136,1406,66,.10),(166,147,1400,58,.04))): P(a0,a1,556,y1,34,w1,mat=LB_ if F2 and q in (0,3) else WH,k=4+3*(q%2),nf=2.1,amp=11,drop=.18,edge=12,ek=3.4,tone=tn,ph=q*1.9,inner=BL,ti=.05,wm=w1*1.02)
    for q,(a0,a1,y1,w1,tn) in enumerate(((102,100,1170,40,.13),(120,118,1236,52,.06),(140,132,1196,54,.14),(166,154,1130,56,.07))): P(a0,a1,552,y1,34,w1,k=16+3*(q%2),nf=2,amp=10,drop=.22,edge=11,ek=3,tone=tn,ph=q*1.4+1,inner=BL,ti=.05,wm=w1*1.02)
print('マントまで',len(B.P))
# ==== ブーツと足かざり ====
if not F2:
    C=Clay(CX); C.cap('shin*',(41,985,18),(41,1060,8),29,31.5,k=10); C.cap('shin*',(41,1060,8),(40,1286,-8),31.5,19,k=12); C.cap('foot*',(40,1296,-10),(40,1340,-14),20,19,k=12); C.cap('foot*',(40,1342,-10),(41,1384,38),20,16,k=14); C.cap('toe*',(41,1386,40),(42,1399,92),16,3.5,k=10); C.cap('foot*',(40,1345,-24),(40,1405,-30),11,4.6,k=6)
    C.ell('foot*',(41,1426,20),(90,20.5,200),k=2,op='-'); C.ell('shin*',(41,960,20),(60,30,60),k=3,op='-')
    body(B,C,WH,2.2,18000,7,lambda x,y,z:.07,.10); BO=len(B.P)-1; OT=BVHTree.FromPolygons([V(p) for p in B.P[BO][2]],B.P[BO][3])
    lw=lambda s:(lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[920,970,1290,1330,1380,1396],[0,1,1,2,2,3])) for p in P]))
    for sd,s in ((-1,'R'),(1,'L')):
        cx=X+sd*41; g=lambda P:[(cx+x,y) for x,y in P]; m2_=lambda P:g(P+[(-x,y) for x,y in P[::-1] if abs(x)>.1]); fz=lambda x,y:ond(x,y,.5,OT)
        top=m2_([(0,1014),(10,1002),(20,1010),(31,990),(30,1022),(22,1042),(12,1034),(6,1050),(0,1096)][::-1]); chisel(B,'shin'+s,SV,[(top,[])],lambda x,y:V((x,y,I(abs(x-cx),[0,16,34],[45,36,10]))),6,6,0,4,step=6,wt=lw(s))
        for (y,w,h,z) in ((985,9,26,50),(1016,9,17,47),(1058,7,16,45)): dia(B,'shin'+s,cx,y,z,w,h,7,fr=.4 if y==1058 else 0)
        kz=fz(cx,1200).z; dia(B,'shin'+s,cx,1200,kz+3,12,22,8,fr=1.1,low=1.5)
        B.sheet('shin'+s,SV,lambda u,v,cx=cx:(lambda a:(V((cx+sin(a)*24,1192+16*v+5*cos(a*5)*(2*v-1),-3+cos(a)*24)),V((sin(a),0,cos(a)))))(2*pi*u),24,2,2,0,0,0,True,cu=True,wt=lambda T,s=s:rigid(B,'shin'+s,len(T)))
        chisel(B,'foot'+s,SV,[(m2_([(0,1310),(8,1318),(18,1304),(17,1330),(9,1346),(0,1368)][::-1]),[])],lambda x,y:fz(x,y),5,5,0,3,step=5,wt=lw(s)); p=fz(cx,1334); dia(B,'foot'+s,cx,1334,p.z+5,7,15,6,n=(0,-.5,.8))
        y0=785; B.sheet('leg'+s,SV,lambda u,v,cx=cx:(lambda a:(V((cx+sin(a)*39.5,782+11*v+5*cos(a*6)*(2*v-1),12.5+cos(a)*39.5)),V((sin(a),0,cos(a)))))(2*pi*u),30,2,2,0,0,0,True,cu=True,wt=lambda T,s=s:rigid(B,'leg'+s,len(T))); dia(B,'leg'+s,cx,788,54,11,24,8,fr=.7)
else: EX('legs')
# 布にさがる氷
for sd,s in ((-1,'R'),(1,'L')):
    for o,y,z,h in ((152,850,44,34),(196,690,-20,18)): k1=len(B.P); crystal(B,'dF2'+s,[(X+sd*o,y-h),(X+sd*(o+7),y),(X+sd*o,y+h),(X+sd*(o-7),y)][::sd],z,5); B.WT[k1]=fx(B.P[k1][2])
    for o,y,a,l in ((250,1300,38,70),(330,1330,30,60),(180,1260,20,44)):   # 後ろのすその氷
        q=radians(a)*sd; ex,ey=sin(q),cos(q); P=[(X+sd*o-ex*l,y-ey*l),(X+sd*o+ey*13,y-ex*13),(X+sd*o+ex*l,y+ey*l),(X+sd*o-ey*13,y+ex*13)]; k1=len(B.P); crystal(B,'skB3'+s,P,lambda x,y_:SC(180-sd*degrees(asin(max(-1,min(1,(x-X)/CXm(y_)))))*sd,y_,26).z,8); B.WT[k1]=fc(B.P[k1][2])
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
if F2 and not os.environ.get('NOSW'): EX('extra'); EX('staff')
B.finish_ao(44)
B.save3('/home/claude/game/out/b_icequeen%d.glb'%(2 if F2 else 1) if not os.environ.get('NOSW') else '/home/claude/game/out/b_iqns.glb')
