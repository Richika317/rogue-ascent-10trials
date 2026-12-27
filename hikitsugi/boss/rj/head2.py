# ==== 顔: 平たい額・深いまゆの張り出し・まっすぐな鼻すじ・ふくらんだ口もと・大きく開いた口 ====
C=Clay(X); h_=lambda c:(c[0],c[1]+HY,c[2])
e=lambda b,c,r,rot=(0,0,0),k=10,op='+',m=1:C.ell(b,h_(c),r,rot,k,op,m); c_=lambda b,a,d,ra,rb,k=10,op='+',m=1:C.cap(b,h_(a),h_(d),ra,rb,k,op,m)
e('head',(0,300,292),(84,62,86),m=0,k=20); e('head',(0,330,318),(76,58,64),m=0,k=20)                    # 頭
c_('head',(0,276,362),(0,352,440),27,20,k=16,m=0); e('head',(0,362,438),(24,13,17),m=0,k=9)            # 鼻すじ・鼻先
c_('head',(14,284,356),(20,346,420),13,13,k=12)                                                        # 鼻すじの両わきの面
e('head',(22,372,420),(25,17,29),(4,20,8),k=9); e('head',(38,367,394),(23,20,32),(0,30,0),k=14)      # 口もとのふくらみ
e('head',(0,300,398),(24,20,20),m=0,k=14); c_('head',(13,318,408),(48,301,392),9.5,12,k=9); c_('head',(48,301,392),(80,284,330),12,8,k=14); c_('head',(44,286,374),(70,270,320),16,12,k=20)       # まゆ: 外へはね上がる
c_('head',(42,350,378),(80,332,324),16,17,k=16); e('head',(64,352,314),(30,36,38),k=22); e('head',(54,386,322),(24,26,34),k=18)               # ほお骨
c_('head',(9,300,396),(15,330,418),6.5,6,k=7); c_('head',(22,336,406),(40,354,388),5,6,k=6)              # 鼻のしわ
e('head',(43,325,412),(29,10,33),(0,16,-24),k=3,op='-')                                              # 目のくぼみ
e('head',(9.5,366,455),(5.5,4,7),(0,20,30),k=3,op='-')                                                # 鼻の穴
c_('head',(0,370,452),(0,384,446),2.2,2,k=5,op='-',m=0)                                               # 人中
JD=22 if F2 else 3     # 第2形態は口がもっと開く
c_('jaw',(46,388,322),(17,432+JD,402),15,10,k=12); c_('jaw',(0,436+JD,366),(0,441+JD,402),20,15,k=12,m=0); e('jaw',(10,435+JD,408),(12,9,11),k=8); e('jaw',(48,396,318),(22,30,30),k=14); c_('jaw',(0,424,300),(0,440+JD,370),34,22,k=16,m=0)
e('head',(0,400,402),(29,16,66),(8,0,0),m=0,k=4,op='-'); e('jaw',(0,408+JD*.5,384),(23,22,60),(20,0,0),m=0,k=4,op='-'); e('head',(33,400,380),(11,13,30),(0,20,0),k=4,op='-')      # 口の中・口角
v,f,c=C.mesh(1.7,42000); w=C.bw(v,B.order,{n:B.N[n][0] for n in B.order},5)
def htone(x,y,z):
    y-=HY; o=abs(x-X); d=.07
    d-=.24*sst(17,5,abs(y-(325-(o-40)*.40)))*sst(10,24,o)*sst(78,60,o)      # 目のまわりの影
    d-=.13*sst(9,2,abs(o-(16+(y-290)*.10)))*sst(296,312,y)*sst(352,330,y)    # 鼻すじのわき
    d-=.10*sst(352,372,y)*sst(26,52,o)*sst(404,388,y)                        # 口もとの後ろ
    d-=.12*sst(56,110,o); d+=.07*sst(12,0,o)*sst(360,340,y)
    for i,(a,b_) in enumerate(((20,372),(28,378),(24,384))): d-=.16*sst(3.2,1.4,sqrt((o-a)**2+(y-b_)**2))*(z>380)      # ひげの点
    return d
MC=[q for q in C.L if q[4]=='-' and q[0]=='e'][-5:]; dm=np.min([C.d(q,v) for q in MC],0); ms=[max(dm[i] for i in t)<1.6 for t in f]
def part_(F,mat,cf):
    ix=sorted({i for t in F for i in t}); m={a:b for b,a in enumerate(ix)}; B.put('head',mat,[v[i] for i in ix],[tuple(m[i] for i in t) for t in F],[cf(i) for i in ix],True,w[ix]); B.keep.add(len(B.P)-1)
part_([t for t,q in zip(f,ms) if not q],FB,lambda i:(1.,.53+.20*float(c[i])+htone(*v[i]),nz(*v[i],.05))); HP=len(B.P)-1; ob={i for t,q in zip(f,ms) if not q for i in t}; LK=__import__('scipy.spatial',fromlist=['cKDTree']).cKDTree(np.array([v[i] for i in ob])); dl=LK.query(v)[0]; lip=[max(dl[i] for i in t)<6.5 for t in f]
part_([t for t,q,l in zip(f,ms,lip) if q and l],'r_rjK',lambda i:(1.,.40,.5)); part_([t for t,q,l in zip(f,ms,lip) if q and not l],'r_rjM',lambda i:(1.,.34-.24*sst(410,350,v[i][2]),.5))
HT=BVHTree.FromPolygons([V(p) for p in v],f); HP=len(B.P)-1
Rh=lambda k0,b='head':fix_w(k0,b)
def nf(x,y,o=0): r=HT.ray_cast(V((x,y,700)),V((0,0,-1))); return V((x,y,(r[0].z if r[0] is not None else 380)+o))
k0=len(B.P)
relief(B,'head','r_rjK',[([(X+x,y+HY) for x,y in ((-23,353),(-13,350),(0,352),(13,350),(23,353),(21,362),(13,369),(5,372),(2,381),(-2,381),(-5,372),(-13,369),(-21,362))],[])],lambda x,y:nf(x,y),5,5,1,4,.12,step=4)
# 目: くぼみの中の平たい玉。まゆの下にうずめて, 上を斜めに切る
PLN={}
def plate(P,mat,col,off,b='head'):
    q=[nf(X+x,y+HY) for x,y in P]; k='R' if P[0][0]<0 else 'L'
    if k not in PLN: sg=1 if k=='L' else -1; m_=[HT.ray_cast(V((X+sg*x,y+HY,700)),V((0,0,-1)))[0].z for x,y in ((36,326),(44,323),(52,320),(46,326))]; z0=max(m_)+5.5; PLN[k]=np.array([-.62*sg,-.10,z0+.62*sg*(X+sg*46)+.10*(323+HY)])
    co=PLN[k]; cx,cy=sum(p.x for p in q)/len(q),sum(p.y for p in q)/len(q); Z=lambda x,y,o:float(co[0]*x+co[1]*y+co[2])+o
    vs=[V((p.x,p.y,Z(p.x,p.y,off))) for p in q]+[V((cx,cy,Z(cx,cy,off)))]; n=len(q); fs=[(i,(i+1)%n,n) for i in range(n)]
    if (vs[1]-vs[0]).cross(vs[n]-vs[0]).z<0: fs=[t[::-1] for t in fs]
    B.put(b,mat,vs,fs,[col(p.x-X,p.y-HY) for p in vs] if mat!='glow' else [lin(col(p.x-X,p.y-HY)) for p in vs],False,rigid(B,b,len(vs))); B.keep.add(len(B.P)-1)
EYC=('#8a4a00','#ffc21a','#fff3a0') if F2 else ('#0a2f9a','#2f8cf4','#c4f2ff')
hexm=lambda a,b,t:'#%02x%02x%02x'%tuple(int(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in (1,3,5))
for sd in (-1,1):
    M=lambda P:[(sd*x,y) for x,y in P][::1 if sd>0 else -1]
    plate(M([(16,341),(22,330),(34,319),(50,309),(70,299),(75,301),(67,315),(58,327),(45,335),(30,340)]),'glow',lambda x,y:'#120c22',1.2)            # ふちどり
    plate(M([(25,335),(30,327),(41,319),(54,313.5),(62,311),(59,319),(51,327),(41,332.5)]),'glow',lambda x,y:hexm('#0c2a80','#7fc6ff',min(1,max(0,(y-314)/16))) if not F2 else hexm('#8a4a00','#ffe28a',min(1,max(0,(y-314)/16))),2.4)
    plate(M([(31,334),(32,326),(40,319.5),(53,314.5),(57,318),(52,327.5),(41,333.5)]),'glow',lambda x,y:hexm(EYC[0],EYC[1],min(1,max(0,(y-316)/9))),3.6)
    plate(M([(35,332),(36,326),(42,322),(50,320),(51,325),(45,331)]),'glow',lambda x,y:hexm(EYC[1],EYC[2],min(1,max(0,(y-321)/7))),4.8)
    if not F2: plate(M([(42.4,331.5),(43,319.5),(44.6,319),(45,331)]),'glow',lambda x,y:'#0a1440',6.)
# 歯・歯ぐき・舌
for sd in (-1,1):
    k1=len(B.P)
    for (x,y,z,h,r,bk) in ((24,385,426,27,7.2,-5),(14.5,384,436,8,4.4,0),(5,384,439,7.5,4.6,0),(33,389,402,10,5.4,0),(36,391,384,9,5.4,0)): B.cone('head','r_eyew',[(X+sd*x,y+HY-6,z),(X+sd*(x+.8),y+HY+h*.55,z+2),(X+sd*(x-.6),y+HY+h,z+bk)],r,.22,8)
    fix_w(k1,'head'); k1=len(B.P)
    for (x,y,z,h,r) in ((17.5,430,409,24,6.2),(9.5,431,414,8,4),(3.2,431,415,7.5,3.6),(23,425,392,10,5),(27,419,376,9,5)): B.cone('jaw','r_eyew',[(X+sd*x,y+JD+HY+4,z),(X+sd*(x+.6),y+JD+HY-h*.6,z+2.5),(X+sd*x,y+JD+HY-h,z-1)],r,.22,8)
    B.rod('jaw','r_rjM',[(X+sd*x,y+JD*g+HY,z) for x,y,z,g in ((3,434,411,1),(16,433,404,1),(25,425,384,1),(32,412,358,.7))],[(5,4),(6,5),(6,5),(5,4)],.0,7,3); fix_w(k1,'jaw'); k1=len(B.P)
    B.rod('head','r_rjM',[(X+sd*x,y+HY,z) for x,y,z in ((3,386,434),(18,385,429),(30,388,412),(36,392,384))],[(5,3.5),(6,4.5),(6,5),(5,4)],-.02,7,3); fix_w(k1,'head')
k1=len(B.P); B.blob('jaw','r_rjM',(X,419+JD+HY,376),(19,11,46),.22,None,16,10); B.rod('jaw','r_rjM',[(X,411+JD+HY,340),(X,409+JD+HY,366),(X,413+JD+HY,400)],[(2,2),(2.4,2),(1.5,1.5)],-.18,6,3); fix_w(k1,'jaw')
k1=len(B.P); B.blob('head','r_rjM',(X,402+HY+JD*.3,334),(33,22+JD*.4,22),-.34,None,18,12); fix_w(k1,'head')
for sd in (-1,1): k1=len(B.P); B.blob('head','r_rjM',(X+sd*31,401+HY+JD*.35,366),(6,14+JD*.45,20),-.16,None,14,10); q=len(B.P)-1; hj=IXB['head'],IXB['jaw']; w_=np.zeros((len(B.P[q][2]),len(B.order))); jt=np.array([sst(394+HY,414+HY+JD,p.y) for p in B.P[q][2]]); w_[:,hj[0]]=1-jt; w_[:,hj[1]]=jt; B.WT[q]=w_
HW=lambda P:rigid(B,'head',len(P)); JW=lambda P:rigid(B,'jaw',len(P))
for q in range(k0,len(B.P)):
    if q not in B.WT: B.WT[q]=rigid(B,B.P[q][0],len(B.P[q][2]))
