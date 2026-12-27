# 氷の女王 第1形態。px = 正面図の画素 (体は腕を下ろした形で作り, 立ちポーズで正面の絵の形にする)
from iqc import *
import iqc
import os; F2=os.environ.get('IQ')=='2'; EX=lambda f:exec(compile(open('/home/claude/boss/iq2/'+f+'.py').read(),f,'exec'),globals()); n_='icequeen1'; CXq=511; dkc_CX=CXq
import dkc,plate; dkc.CX=CXq; iqc.CX=CXq; CX=CXq; X=CXq
B=Boss3(217,CX,1405); GM=GO if F2 else SV; HA='r_hairP' if F2 else HA; _lk=lock; lock=lambda *a,mat=HA,**k:_lk(*a,mat=mat,**k); _put=B.put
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
     ('leg'+s,'hips',q(41,730,10)),('shin'+s,'leg'+s,q(41,985,-4)),('foot'+s,'shin'+s,q(40,1306,-8)),('toe'+s,'foot'+s,q(41,1384,46)),
     *[(f'hs{i}{s}','head' if i==1 else f'hs{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,50,392,8),(2,62,470,34),(3,74,560,52),(4,82,640,50))],
     *[(f'hr{i}{s}','head' if i==1 else f'hr{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,48,400,-80),(2,86,540,-118),(3,130,690,-150),(4,170,840,-178),(5,200,970,-190))],
     *[(f'cu{i}{s}','chest' if i==1 else f'cu{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,150,560,-120),(2,280,640,-150),(3,370,760,-165),(4,440,900,-170))],
     *[(f'skC{i}{s}','chest' if i==1 else f'skC{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,150,560,-80),(2,230,780,-90),(3,320,1000,-90),(4,410,1220,-80))],
     *[(f'skB{i}{s}','chest' if i==1 else f'skB{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,90,560,-110),(2,130,780,-190),(3,180,1000,-270),(4,230,1220,-360))],
     *[(f'dF{i}{s}','hips' if i==1 else f'dF{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,52,690,56),(2,110,860,74),(3,175,1040,86),(4,250,1220,96))],
     *[(f'dS{i}{s}','hips' if i==1 else f'dS{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,84,700,-4),(2,170,880,-24),(3,260,1060,-46),(4,350,1240,-70))],
     *[(f'sl{i}{s}','fore'+s if i==1 else f'sl{i-1}{s}',q(o,y,z)) for i,o,y,z in ((1,196,700,-40),(2,226,800,-66),(3,250,920,-92),(4,270,1040,-112))]]
if F2:
    BN.append(('weapon','handR',(X-234,788.7,-1.5)))
    for s,g in (('R',-1),('L',1)): BN+=[('wA'+s,'chest',(X+g*34,600,-96)),('wB'+s,'wA'+s,(X+g*76,500,-150)),('wC'+s,'wB'+s,(X+g*112,390,-190))]
for b,p,c in BN: B.bone(b,p,c)
R1=lambda b:(lambda P:rigid(B,b,len(P)))
if os.environ.get('KARA'): SK=iqc.SK='r_iqS'
# ==== はだの体 ====
EX('sotai')
legdz=lambda *a:None
# 手のひら: 手首から指の付け根まで(指の向きに平たい)
C=Clay(CX); C.cap('hand*',(226,746,-6),(233,763,-4),8.4,7.4,k=6); C.ell('hand*',(238.5,771,-2),(7,20,14.5),(0,0,-26),k=9); C.ell('hand*',(232,765,5),(6.5,11,8),(0,0,-15),k=7); body(B,C,SK,1.8,5000,6,lambda x,y,z:.03,.05)
for sd,s in ((-1,'R'),(1,'L')):     # 指
    for i in (1,2,3,4):
        a,b=V(B.N[f'f{i}a{s}'][1]),V(B.N[f'f{i}b{s}'][1]); e=b+(b-a)*(.95 if i in (2,3) else .82)+V((-sd*3,0,1)); m=b.lerp(e,.55)
        B.rod(f'f{i}a{s}',SK,[tuple(a.lerp(b,t)-(b-a)*.25*(t==0)) for t in (0,.3,.8,1)],[(4.6,4.6),(4.7,4.6),(4.1,4.1),(4.1,4.0)],.02,8,2); B.rod(f'f{i}b{s}',SK,[tuple(b),tuple(m),tuple(e),tuple(e+(e-b)*.16)],[(4.1,4.),(3.7,3.6),(2.9,2.8),(.6,.6)],.02,8,2)
    a,b=V(B.N['tha'+s][1]),V(B.N['thb'+s][1]); B.rod('tha'+s,SK,[tuple(a-(b-a)*.2),tuple(a.lerp(b,.5)),tuple(b)],[(5.6,5.6),(5.2,5.2),(4.6,4.6)],.02,8,2); B.rod('thb'+s,SK,[tuple(b),tuple(b+(b-a)*.6),tuple(b+(b-a)*1.05)],[(4.6,4.6),(4.,4.),(.8,.8)],.02,8,2)
# ==== 顔 ====
if os.environ.get('KARA'):
    pass
    B.finish_ao(44); B.save3('/home/claude/game/out/b_kara.glb'); raise SystemExit
# ==== 髪 ====
hw=lambda s:chw(B,[f'hs{i}{s}' for i in (1,2,3,4)],[400,470,560,640,730],'head'); hr=lambda s:chw(B,[f'hr{i}{s}' for i in (1,2,3,4,5)],[405,470,600,760,900,1040],'head'); hb=chw(B,[f'hb{i}' for i in (1,2,3,4,5)],[405,480,610,760,910,1050],'head'); cu=lambda s:chw(B,[f'cu{i}{s}' for i in (1,2,3,4)],[540,600,700,830,960],'chest')
hc=V((X,352,-30)); hout=lambda p:p-V((X,min(p.y,372),-30)); rg=random.Random(7)
def cap(u,v):   # 頭にかぶさる髪の土台
    a=2*pi*u; dg=abs((degrees(a)+180)%360-180); e=I(dg,[0,30,55,90,180],[-24,-14,14,58,70])*v+(1-v)*-90; e=radians(-90+(e+90)); return hc+V((sin(a)*cos(e)*64,sin(e)*66+0,cos(a)*cos(e)*70)),V((sin(a)*cos(e),sin(e),cos(a)*cos(e)))
B.sheet('head',HA,cap,40,14,3,0,0,lambda u,v:.05*sin(u*90)-.02,True,cu=True,wt=lambda T:rigid(B,'head',len(T)))
def onhead(x,y,k=5):
    """正面から見た点 → 髪の面(頭の少し外)"""
    r=1-((x-X)/(63+k))**2-((y-352)/(68+k))**2; z=-30+(72+k)*sqrt(max(0,r)); return V((x,y,max(z,I(y,[352,400],[ -8,16]) if abs(x-X)<52 else -30)))
EX('maegami')
for sd,s in ((-1,'R'),(1,'L')):
    o=lambda a,y,z:(X+sd*a,y,z)
    for P,w,tn in (([(48,318,-16),(66,356,-30),(76,420,-22),(80,506,58),(84,585,70),(74,625,60),(48,612,70)],12,.06),([(52,318,-22),(74,366,-36),(88,432,-26),(98,520,26),(112,600,44),(104,660,46),(70,650,52)],13,.0),([(54,326,-22),(78,382,-32),(94,460,-20),(88,530,14),(58,590,54),(70,640,58)],11,-.05),([(50,340,-20),(62,382,-26),(66,430,-6),(54,474,58),(56,512,96),(50,566,88),(38,600,84)],8,.10)): lk3=lambda dx,dy,k,t_: lock(B,[o(p[0]+dx*q/(len(P)-1),p[1]+dy*q/(len(P)-1),p[2]+2.5*abs(k)) for q,p in enumerate(P)],w*k,hw(s),tn+t_,.34,lambda p:V((p.x-CX,0,p.z+20)),seg=18,mat='r_iqNp' if F2 else 'r_iqNh'); lock(B,[o(*p) for p in P],w*.78,hw(s),tn,.32,lambda p:V((p.x-CX,0,p.z+20)),seg=18); lk3(-14,18,.36,.06); lk3(13,-24,.32,.10); lk3(22,30,.24,.02); lk3(-24,-40,.20,.12)
EX('kami')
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
        for k_,(a_,b_) in enumerate(((0,1.),(70,.62),(140,.62),(215,.6),(290,.66))): p=V((X+sd*74,372,-30)); q=radians(a_); B.spike('head',SV,tuple(p),tuple(p+V((sd*cos(q)*34*b_,-sin(q)*30*b_,-5))),6,4,.02*(k_%2))
        dia(B,'head',X+sd*76,372,-23,9,13,8,fr=.4,n=(sd*.6,0,.8))
    CR=[(0,205),(7,238),(12,262),(18,280),(31,279),(18,300),(8,316),(0,339),(-8,316),(-18,300),(-31,279),(-18,280),(-12,262),(-7,238)]
    crystal(B,'head',[(X-1,203),(X+7,246),(X+13,276),(X-1,341),(X-15,276),(X-9,246)],lambda x,y:41-(300-y)*.05,8,SV,ap=(X-1,272)); 0 and chisel(B,'head',SV,[([(X-1+x,y) for x,y in CR][::-1],[])],lambda x,y:V((x,y,47-((x-X)/40)**2*9-(300-y)*.05)),10,9,0,8,0,6,wt=R1('head'),flat=True); crystal(B,'head',[(X-1,246),(X+14,282),(X-1,312),(X-15,282)],58,9,ap=(X-1,281),back=2)
    CRA=[(500,319),(497.5,309),(490,304.5),(481,307),(475.5,313),(473.5,324),(469.5,318),(468.5,305),(476,297),(488,293),(499,297),(503,309)]
    for sd in (-1,1): chisel(B,'head',SV,[([(X-1+sd*(510-x),y) for x,y in CRA][::-sd],[])],lambda x,y:V((x,y,43-((x-X)/40)**2*13-(300-y)*.05)),6,5,0,6,0,5,wt=R1('head'),flat=True)
    for sd in (-1,1):       # 冠の横にかさなる宝石と銀の葉
        for d,dy,w_,h_,mt in ((36,4,6,9,IC),(47,8,8,11,IC),(58,3,7,10,IC),(67,12,8,12,IC),(77,4,7,10,IC),(41,-10,5,8,IC),(53,-9,6,9,IC),(63,-7,5,8,IC)): a=radians(sd*d); p=rp(sd*d,yb(d)+dy,11); dia(B,'head',*p,w_,h_,6,fr=.22,n=(sin(a),-.1,cos(a)))
        for d,dy,l_,an in ((38,10,24,-30),(50,12,28,-48),(60,8,30,-62),(72,14,30,-75),(84,8,26,-88),(44,-12,22,20),(56,-12,24,34),(68,-8,24,52)): a=radians(sd*d); p=rp(sd*d,yb(d)+dy,7); q=radians(an); shard(B,'head',p,(sd*abs(sin(q))*.9+sin(a)*.2,-cos(q),.05),(sin(a),0,cos(a)),l_,5,.6,.0,mat=SV,root=.5)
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
    st([(508,96),(521,168),(556,191),(522,218),(508,268),(494,218),(460,191),(495,168)],13,SV,ap=(508,190)); 0 and chisel(B,'halo',SV,[([(508,102),(520,160),(532,184),(550,192),(528,204),(518,225),(510,262),(499,225),(489,204),(466,193),(484,184),(496,165)],[])],lambda x,y:V((x,y,hz(x,y)+3)),12,11,0,11,0,7,wt=R1('halo')); st([(509,146),(523,190),(509,222),(495,190)],19,IC,ap=(509,190))
    for sd in (-1,1):
        m=lambda P:[(2*(X-1)-x,y) for x,y in P][::-1] if sd>0 else P
        st(m([(407,160),(438,206),(462,284),(420,214)]),9,SV); st(m([(363,183),(399,224),(417,277),(379,238)]),9,SV); st(m([(364,240),(392,222),(420,212),(396,240)]),7,SV); st(m([(222,207),(322,284),(376,367),(285,311)]),15,IC,ap=(m([(306,296)])[0])); st(m([(130,432),(268,395),(335,429),(268,458)]),15,IC,ap=(m([(262,428)])[0]))
else: EX('halo')
print('輪まで',len(B.P))
if os.environ.get('KAO'): B.finish_ao(44); B.save3('/home/claude/game/out/b_kao%d.glb'%(2 if F2 else 1)); raise SystemExit
# ==== 首かざり・胸の服 ====
EX('fuku')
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
EX('obi')
# ==== 毛皮のえり ====
EX('kegawa')
print('毛皮まで',len(B.P))
# ==== そで ====
for sd,s in ((-1,'R'),(1,'L')):
    A0,E0,W0=[V((X+sd*p[0],p[1],p[2])) for p in ((106,540,-18),ELB,WRI)]; ax=(W0-E0).normalized(); f=V((0,0,1)); f=(f-ax*f.z).normalized(); lat=ax.cross(f)*sd; lat=lat if lat.x*sd>0 else -lat
    slw=lambda P,s=s:np.stack([ (lambda t:np.eye(len(B.order))[B.order.index('arm'+s)]*(1-sst(585,650,p.y))+np.eye(len(B.order))[B.order.index('fore'+s)]*sst(585,650,p.y) if p.y<690 else B.cw(['fore'+s]+[f'sl{i}{s}' for i in (1,2,3,4)],[float(np.interp(p.y,[690,760,860,980,1090],[0,1,2,3,4]))])[0]*(1-t)+np.eye(len(B.order))[B.order.index('fore'+s)]*t)(max(sst(-20,34,p.z)*.75*(1-sst(790,850,p.y)),.92*(1-sst(740,830,p.y)))) for p in P])
    slw_=globals().setdefault('slw_',{}); slw_[s]=slw
    def sf(u,v,k=0,sd=sd,A0=A0,E0=E0,W0=W0,f=f,lat=lat):
        a=2*pi*u; c=A0.lerp(E0,v/.4) if v<.4 else E0.lerp(W0,(v-.4)/.42) if v<.82 else W0+(W0-E0)*(v-.82)*.6; r=I(v,[0,.2,.4,.7,1],[30,34,36,48,66])+k; bk=.5-.5*cos(a); fo=I(v,[.3,1],[.4,5.5])*sin(a*7+v*2)+I(v,[.3,1],[0,4])*sin(a*4+1); p=c+f*cos(a)*(r+fo)*1.0+lat*sin(a)*(r+fo)*.95
        dr=sst(.45,1,v)**1.35; tip=(.88+.12*abs(sin(a*3.5))); sb=.5-.5*cos(a+sd*0-.0); so_=max(0,sin(a))**1.2; p=p+V((sd*(so_*.9+bk*.35)*dr*96,(bk*.75+so_*.75)**1.2*dr*285*tip,-bk*dr*46)); return p
    ruffle(B,WH,sf,48,20,slw,lambda u,v:.06+.13*sin(2*pi*u*7+v*2)*sst(.2,.7,v)-.05*sst(.0,.3,.3-v),WH,-.17,2.6,'fore'+s)
    def cf(u,v,W0=W0,ax=ax,f=f,lat=lat): a=2*pi*u; return W0+ax*(-16+22*v-8*max(0,cos(a))*(v-.5))+f*cos(a)*(11.5+2*abs(2*v-1))+lat*sin(a)*(10.5+2*abs(2*v-1)),f*cos(a)+lat*sin(a)
    B.sheet('fore'+s,GM,cf,18,3,2.4,.25,2,.02,True,cu=True,wt=lambda T,s=s:rigid(B,'fore'+s,len(T)))
    for j,(y,o_,z,w,h) in enumerate(((880,268,-116,10,20),(990,292,-140,8,17))): k1=len(B.P); dia(B,f'sl{3+j}{s}',X+sd*(o_+74),y,z+66,w,h,7,frm=GM,fr=.5,low=1.5,n=(sd*.5,0,.8)); [B.WT.__setitem__(q,slw(B.P[q][2])) for q in ()]
print('そでまで',len(B.P))
if F2: EX('sleeve')
# ==== ドレスのスカート ====
SF=[('dF','R',-34),('dF','L',34),('dS','L',92),('dS','R',-92),('skB','L',150),('skB','R',-150)]
fx=flex(B,[(a,[f'{n}{i}{s}' for i in (1,2,3,4)]) for n,s,a in SF],0,(680,760,'hips'))
fxL=lambda P:(lambda W:np.stack([w*(1-.30*k)+.30*k*np.eye(len(B.order))[B.order.index(('leg' if p.y<960 else 'shin')+('R' if p.x<X else 'L'))] for w,p,k in ((w,p,sst(740,900,p.y)*(1-sst(60,190,abs(p.x-X)))) for w,p in zip(W,P))]))(fx(P))
BO_=(500 if F2 else 268); hem=lambda a:1392-BO_*2.718**(-((a-180)/(19 if F2 else 17))**4)
fc_=flex(B,[(80,[f'skC{i}L' for i in (1,2,3,4)]),(-80,[f'skC{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)])],-40,(540,640,'chest'))
CZb_=lambda y:I(y,[540,640,800,1000,1200,1405],[60,78,122,196,304,440])
EX('suso')
# 腰の前の布
for P_,w_,tn in (([(X-8,640,70),(X-12,720,92),(X-24,800,106),(X-10,892,112)],46,.02),([(X+30,640,68),(X+34,720,90),(X+40,800,102),(X+30,868,108)],40,.10),([(X+8,640,76),(X+12,710,98),(X+14,770,110),(X+10,836,116)],34,.16)): lock(B,P_,w_,lambda P:np.stack([B.cw(['hips','lcF1','lcF2'],[float(np.interp(p.y,[690,760,880],[0,1,2]))])[0] for p in P]),tn,.10,lambda p:V((0,-.05,1)),seg=14,mat=WH,prof=((0,.9),(.3,1.),(.6,.86),(.85,.44),(1,.02)),bone='hips')
if F2:   # 雪の模様
    for sd in (-1,1):
        for a,y,r in ((24,1290,30),(40,1200,22),(52,1310,34),(70,1230,24),(98,1290,28)): p=SS(sd*a,y,40,sd); k1=len(B.P); flake(B,'dF3'+('R' if sd<0 else 'L'),p.x,p.y,p.z,r,(sin(radians(sd*a)),-.15,cos(radians(sd*a))),LB_,0); [B.WT.__setitem__(q,fx(B.P[q][2])) for q in range(k1,len(B.P))]
print('スカートまで',len(B.P))
# ==== マント(内は青, 外は白と青) ====
fc=flex(B,[(80,[f'skC{i}L' for i in (1,2,3,4)]),(-80,[f'skC{i}R' for i in (1,2,3,4)]),(145,[f'skB{i}L' for i in (1,2,3,4)]),(-145,[f'skB{i}R' for i in (1,2,3,4)])],-40,(540,640,'chest'))
CXm=lambda y:I(y,[540,600,700,850,1000,1150,1300,1405],[140,156,200,272,362,440,506,556]); CZb=lambda y:I(y,[540,640,800,1000,1200,1405],[60,78,122,196,304,440])
def SC(a,y,k=0): q=radians(a); b=-cos(q); z=-34-(CZb(y)*max(0,b)**.8 if b>0 else -30*(-b)); return V((X+sin(q)*(CXm(y)+k),y,z+cos(q)*k*.9))
def cap_(u,v): a=112+136*u; y=548+(hem(a)+6-548)*v*(1-.05*abs(sin(u*38))); return SC(a,y,-10+18*v*sin(u*30))
ruffle(B,BL,cap_,84,20,fc,lambda u,v:.0+.12*sin(u*30+.8)*sst(0,.4,v),BL,.0,bone='chest')
for sd in (-1,1):
    P=lambda a0,a1,y0,y1,w0,w1,**k:panel(B,SC,sd*a0,sd*a1,y0,y1,w0,w1,fc,bone='chest',**k)
    for q,(a0,a1,y1,w1,tn) in enumerate(((124,118,1404,66,-.03),(146,136,1410,88,-.08),(168,148,1404,74,-.02))): P(a0,a1,556,y1,36,w1,mat=LB_ if F2 and q in (0,2) else WH,k=4+5*(q%2),nf=1.,amp=10,drop=.24,p=1.1,edge=15,ek=2.6,tone=tn,ph=q*1.9,inner=BL,ti=.05,wm=w1*.95,nu=34,nv=24)
    for q,(a0,a1,y1,w1,tn) in enumerate(((130,126,1210,56,.05),(158,150,1150,70,.02))): P(a0,a1,552,y1,34,w1,k=20+5*(q%2),nf=.9,amp=9,drop=.32,p=1.1,edge=14,ek=2.2,tone=tn,ph=q*1.4+1,inner=BL,ti=.05,wm=w1*.95,nu=30,nv=22)
print('マントまで',len(B.P))
# ==== ブーツと足かざり ====
kB=len(B.P)
def legrow(y,g=2.6):
    q=np.array([tuple(p) for p,sr,aw in zip(SO.vs,SO.src,SO.aw) if p.x>X+2 and abs(p.y-y)<9 and aw<.3]); x0,x1,z0,z1=q[:,0].min()-X,q[:,0].max()-X,q[:,2].min(),q[:,2].max(); zc=(z0+z1)/2; return (y,(x0+x1)/2,zc,(x1-x0)/2+g,z1-zc+g,zc-z0+g)
LQ={y:legrow(y,0) for y in range(780,1300,10)}
def lring(bone,s,sd,mat,y,h,w=5,n=6,g=3.5,amp=5):
    r=LQ[int(round(y/10)*10)]; cx=X+sd*r[1]
    B.sheet(bone+s,mat,lambda u,v:(lambda a:(V((cx+sin(a)*(r[3]+g),y+h*v+w*cos(a*n)*(2*v-1),r[2]+cos(a)*((r[4] if cos(a)>0 else r[5])+g))),V((sin(a),0,cos(a)))))(2*pi*u),30,2,2,0,0,0,True,cu=True,wt=lambda T:rigid(B,bone+s,len(T)))
    return cx,r[2]+r[4]+g
def cutbody(y0):
    q=B.P[BD]; keep=[f for f in q[3] if min(q[2][i][1] for i in f)<y0]; B.P[BD]=(q[0],q[1],q[2],keep)+tuple(q[4:])
print('足首',LQ[1290])
if not F2:
    cutbody(1050)
    C=Clay(CX); C.tube('shin*',[legrow(y,4 if y<1050 else 2.8) for y in (1022,1040,1070,1100,1140,1180,1220,1255,1290)],k=9); LR=lambda y:legrow(y,3)
    C.cap('foot*',(LR(1290)[1],1292,LR(1290)[2]),(41,1330,LR(1290)[2]-2),21,20,k=12); C.cap('foot*',(41,1330,LR(1290)[2]+2),(42,1378,40),20,16,k=14); C.cap('toe*',(42,1380,40),(42,1400,92),15,5,k=12); C.ell('foot*',(41,1338,LR(1290)[2]-10),(17,22,16),k=12)
    C.cap('foot*',(41,1350,LR(1290)[2]-14),(41,1410,LR(1290)[2]-18),9,4.5,k=8)
    C.ell('foot*',(41,1430,20),(90,24,200),k=2,op='-'); C.ell('shin*',(41,1004,-10),(70,30,70),k=3,op='-')
    body(B,C,WH,2.2,18000,7,lambda x,y,z:.07,.10); BO=len(B.P)-1; OT=BVHTree.FromPolygons([V(p) for p in B.P[BO][2]],B.P[BO][3])
    lw=lambda s:(lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[920,970,1290,1330,1380,1396],[0,1,1,2,2,3])) for p in P]))
    for sd,s in ((-1,'R'),(1,'L')):
        cx=X+sd*LQ[1100][1]; g=lambda P:[(cx+x,y) for x,y in P]; m2_=lambda P:g(P+[(-x,y) for x,y in P[::-1] if abs(x)>.1]); fz=lambda x,y:ond(x,y,.5,OT); zz=lambda y:fz(cx,y).z
        top=m2_([(0,1036),(9,1040),(20,1026),(34,996),(33,1040),(24,1064),(13,1056),(7,1072),(0,1124)][::-1]); chisel(B,'shin'+s,SV,[(top,[])],lambda x,y:V((x,y,I(abs(x-cx),[0,14,27,34],[zz(1050)+3,zz(1050)-1,zz(1050)-14,zz(1050)-28]))),6,6,0,4,step=6,wt=lw(s))
        for (y,w,h,dz_) in ((996,10,30,9),(1046,9,17,8),(1092,7,16,4)): dia(B,'shin'+s,cx,y,zz(max(1046,y))+dz_,w,h,7,fr=.4 if y==1092 else 0)
        lring('shin',s,sd,SV,1206,14,5,5,4); dia(B,'shin'+s,cx,1214,zz(1214)+4,13,24,8,fr=1.1,low=1.5)
        chisel(B,'foot'+s,SV,[(m2_([(0,1300),(8,1312),(18,1300),(17,1328),(9,1346),(0,1372)][::-1]),[])],lambda x,y:fz(x,y),5,5,0,3,step=5,wt=lw(s)); p=fz(cx,1336); dia(B,'foot'+s,cx,1336,p.z+5,7,15,6,n=(0,-.5,.8))
        c_,z_=lring('leg',s,sd,SV,806,11,5,6,2.5); dia(B,'leg'+s,c_,812,z_+4,12,26,8,fr=.7)
else: EX('legs')
legdz(B,range(kB,len(B.P)),X)
# 布にさがる氷
for sd,s in ((-1,'R'),(1,'L')):
    for o,y,z,h in ((152,850,44,34),(196,690,-20,18)): k1=len(B.P); crystal(B,'dF2'+s,[(X+sd*o,y-h),(X+sd*(o+7),y),(X+sd*o,y+h),(X+sd*(o-7),y)][::sd],z,5); B.WT[k1]=fx(B.P[k1][2])
    for o,y,a,l in ((250,1300,38,70),(330,1330,30,60),(180,1260,20,44)):   # 後ろのすその氷
        q=radians(a)*sd; ex,ey=sin(q),cos(q); P=[(X+sd*o-ex*l,y-ey*l),(X+sd*o+ey*13,y-ex*13),(X+sd*o+ex*l,y+ey*l),(X+sd*o-ey*13,y+ex*13)]; k1=len(B.P); crystal(B,'skB3'+s,P,lambda x,y_:SC(180-sd*degrees(asin(max(-1,min(1,(x-X)/CXm(y_)))))*sd,y_,26).z,8); B.WT[k1]=fc(B.P[k1][2])
print('部品',len(B.P),'三角',sum(sum(len(f)-2 for f in q[3]) for q in B.P))
if F2 and not os.environ.get('NOSW'): EX('extra'); EX('staff')
B.finish_ao(44)
B.save3('/home/claude/game/out/b_icequeen%d.glb'%(2 if F2 else 1) if not os.environ.get('NOSW') else '/home/claude/game/out/b_iqns.glb')
