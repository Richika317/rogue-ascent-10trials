# ==== 顔 ====
PLN={}
def eye3(B,b,T,P,col,off,st=3,wt=None):
    v,F,_,_=tri(P,[],grid(P,st),st); q=[]
    for x,y in v: r=T.ray_cast(V((x,y,700)),V((0,0,-1))); q.append((r[0] if r[0] is not None else V((x,y,330)))+V((0,0,off)))
    A=np.array([(p.x,p.y,1) for p in q]); zz=np.array([p.z-off for p in q]); co=PLN.get(P[0][0]>X)
    if co is None: co=np.linalg.lstsq(A,zz,rcond=None)[0]; co[2]+=max(0,np.percentile(zz-A@co,92))*.75; PLN[P[0][0]>X]=co
    pl=A@co; q=[V((p.x,p.y,float(pl[i])+off)) for i,p in enumerate(q)]
    F=[t if (q[t[1]]-q[t[0]]).cross(q[t[2]]-q[t[0]]).z>0 else t[::-1] for t in F]
    B.put(b,'glow',q,F,[lin(col(x,y)) if callable(col) else lin(col) for x,y in v],False,rigid(B,b,len(q))); B.keep.add(len(B.P)-1)
hx=0; HY=-0 if not F2 else -26     # 第2形態は少し上
def H3(o,y,z): return (o,y+HY,z)
C=Clay(X); e=lambda b,c,r,rot=(0,0,0),k=10,op='+',m=1:C.ell(b,H3(*c),r,rot,k,op,m); c_=lambda b,a,d,ra,rb,k=10,op='+',m=1:C.cap(b,H3(*a),H3(*d),ra,rb,k,op,m)
e('head',(0,300,238),(92,84,94),m=0,k=20); e('head',(0,318,290),(74,60,62),m=0,k=20); c_('head',(0,292,322),(0,344,388),30,21,k=16,m=0); c_('head',(0,346,326),(0,356,376),42,30,k=14,m=0); e('head',(21,364,374),(25,18,25),(0,12,-8),k=9); e('head',(0,372,376),(12,10,18),m=0,k=8)
c_('head',(17,312,352),(72,286,304),13,13,k=9); c_('head',(56,344,322),(92,332,262),21,20,k=14); e('head',(40,326,348),(24,8.5,15),(0,24,-20),k=5,op='-'); c_('head',(30,346,352),(44,372,320),16,20,k=10); c_('head',(8,300,352),(10,322,372),7,6,k=8)
c_('jaw',(46,372,272),(20,418,338),18,12,k=12); c_('jaw',(0,414,322),(0,424,346),22,15,k=12,m=0); e('jaw',(14,415,344),(14,10,14),k=8)
e('head',(0,392,346),(33,20,62),(18,0,0),m=0,k=6,op='-'); e('jaw',(0,392,332),(30,20,62),(24,0,0),m=0,k=5,op='-')
v,f,c=C.mesh(2.0,34000); w=C.bw(v,B.order,{n:B.N[n][0] for n in B.order},5); B.put('head',FR,v,f,[(1.,.60+.14*float(c[i])-.10*sst(20,60,abs(v[i][0]-X))*sst(345+HY,390+HY,v[i][1]),.5) for i in range(len(v))],True,w); HT=BVHTree.FromPolygons([V(p) for p in v],f)
Rh=lambda k0,b='head':[B.WT.__setitem__(q,rigid(B,b,len(B.P[q][2]))) for q in range(k0,len(B.P))]
k0=len(B.P)
NO=[(-24,352),(-10,349),(0,351),(10,349),(24,352),(19,363),(8,371),(2,380),(-2,380),(-8,371),(-19,363)]
nf=lambda x,y:V((x,y,(lambda r:r[0].z if r[0] is not None else 380)(HT.ray_cast(V((x,y,600)),V((0,0,-1))))))
relief(B,'head','r_rjK',[([(X+x,y+HY) for x,y in NO],[])],nf,9,9,1,5,.10,step=5)
EYE=('#ffb400','#ffe14a','#fffbd0') if F2 else ('#1e6fe0','#58b8ff','#e6fbff')
for sd in (-1,1):
    m=lambda P,sd=sd:[(X+sd*(18+(x-24)*.86),y+HY) for x,y in P][::1 if sd>0 else -1]
    eye3(B,'head',HT,m([(24,340),(34,322),(52,310),(74,306),(76,320),(62,334),(44,341)]),'#0e0a1c',1,3)
    eye3(B,'head',HT,m([(31,337),(40,324),(54,316),(69,313),(68,322),(58,331),(44,337)]),lambda x,y:mix(EYE[0],EYE[1],min(1,max(0,(y-HY-314)/16))),2,3)
    eye3(B,'head',HT,m([(40,335),(46,325),(57,319),(63,320),(58,329),(49,335)]),lambda x,y:mix(EYE[1],EYE[2],min(1,max(0,(y-HY-320)/12))),3,3)
    if not F2: eye3(B,'head',HT,m([(50,334),(50.5,322),(53,321),(53.5,332)]),'#0a2a70',4,2)
    for (x,y,z,h,r,bk) in ((27,378,378,25,6.8,-3),(12,380,392,9,4,0),(4.5,381,394,8,3.6,0),(19.5,380,387,8,3.6,0)): B.cone('head','r_pale',[(X+sd*x,y+HY-3,z),(X+sd*(x+.6),y+HY+h*.6,z+1),(X+sd*x,y+HY+h,z+bk)],r,.20,7)
    for (x,y,z,h,r) in ((22,414,356,20,5.6),(11,413,362,8,3.6),(4,413,363,7,3.4),(30,404,330,8,4),(34,398,312,7,4)): k1=len(B.P); B.cone('jaw','r_pale',[(X+sd*x,y+HY,z),(X+sd*x,y+HY-h*.6,z+2),(X+sd*x,y+HY-h,z)],r,.20,7); Rh(k1,'jaw')
B.blob('jaw','r_rjM',(X,402+HY,322),(19,9,40),.05,None,14,10); Rh(len(B.P)-1,'jaw'); B.blob('head','r_rjK',(X,388+HY,292),(36,30,26),-.1,None,14,10)
for q in range(k0,len(B.P)):
    if q not in B.WT: B.WT[q]=rigid(B,B.P[q][0],len(B.P[q][2]))
HW=lambda P:rigid(B,'head',len(P)); JW=lambda P:rigid(B,'jaw',len(P)); hout=lambda p:V((p.x-X,(p.y-HY-330)*.6,60))
rh=random.Random(3)
# 顔のまわりの短い毛
for sd in (-1,1):
    o=lambda a,y,z:(X+sd*a,y+HY,z)
    for P,w,t in (([(62,296,300),(92,272,270),(122,246,240)],13,.10),([(74,304,286),(112,288,256),(146,270,226)],14,.02),([(80,322,284),(120,314,256),(156,306,222)],14,.08),([(82,340,280),(122,344,254),(158,352,216)],15,.0),([(76,356,284),(112,374,262),(140,398,226)],15,.08),([(64,370,290),(90,398,276),(106,430,246)],14,-.02),([(48,384,292),(62,418,288),(66,452,264)],13,.06),([(48,284,316),(66,256,296),(80,226,268)],12,.06),([(30,282,326),(38,250,314),(42,214,290)],13,.10)): lock(B,[o(*p) for p in P],w,HW,t,.34,hout,seg=9,mat=FR)
    for P,w in (([(86,268,238),(112,232,216),(118,196,196)],24),): lock(B,[o(*p) for p in P],w,HW,.0,.4,lambda p:V((0,0,1)),seg=8,mat=NV if not F2 else PU)     # 耳
    for P,w,t in (([(18,424,340),(20,444,338),(12,466,326)],9,.06),([(8,426,350),(8,452,350),(3,482,334)],10,.12),([(30,412,322),(38,436,312),(36,462,294)],9,-.02)): lock(B,[o(*p) for p in P],w,JW,t,.34,hout,seg=8,mat=FR)
