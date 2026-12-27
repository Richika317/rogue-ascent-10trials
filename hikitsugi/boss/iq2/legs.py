# 白いタイツ(素体の脚の面を少しふくらませる) + はだの足 + 高いかかとのサンダル + 金具
_kp={i for i,p in enumerate(SO.vs) if p.y>838 and p.y<1306}; _fs=[f for f in SO.fs if all(i in _kp for i in f)]; _u=sorted({i for f in _fs for i in f}); _m={i:k for k,i in enumerate(_u)}; _N=[V((0,0,0)) for _ in SO.vs]
for f in SO.fs:
    n=(SO.vs[f[1]]-SO.vs[f[0]]).cross(SO.vs[f[2]]-SO.vs[f[0]])
    for i in f: _N[i]+=n
B.put('hips',WH,[SO.vs[i]+_N[i].normalized()*1.8 for i in _u],[tuple(_m[i] for i in f) for f in _fs],[(1.,.62,.5)]*len(_u),True,SO.W[_u]); cutbody(1300); az=LQ[1290][2]
lw=lambda s:(lambda P:B.cw(['leg'+s,'shin'+s,'foot'+s,'toe'+s],[float(np.interp(p.y,[920,970,1290,1330,1380,1396],[0,1,1,2,2,3])) for p in P]))
C=Clay(CX); C.tube('foot*',[(1282,LQ[1290][1],az,17,24,25),(1300,LQ[1290][1]+3,az,17,20,22),(1335,38,az,16.5,17,18)],k=12); C.cap('foot*',(40,1338,-8),(41,1376,34),16.5,14.5,k=14); C.cap('toe*',(41,1378,38),(41,1386,74),14,8,k=10); C.ell('foot*',(40,1346,-20),(15,16,16),k=10); body(B,C,SK,2.2,9000,7,None,.04)
C=Clay(CX); C.cap('foot*',(40,1366,-26),(40,1404,-28),9,5,k=8); C.cap('foot*',(41,1392,30),(41,1392,50),17,17,k=8); C.cap('toe*',(41,1396,52),(42,1398,88),16,8,k=10); C.cap('foot*',(40,1362,-26),(41,1390,28),9,8,k=10); C.ell('foot*',(41,1426,20),(90,20.5,200),k=2,op='-'); body(B,C,WH,2.2,7000,7,lambda x,y,z:.05,.08)
for sd,s in ((-1,'R'),(1,'L')):
    cx=X+sd*41
    J=lambda bone,y,h,w,n,g,am,jy,jw,jh,fr:(lambda q:dia(B,bone+s,q[0],jy,q[1]+3,jw,jh,7,frm=GO,fr=fr))(lring(bone,s,sd,GO,y,h,w,n,g,am))
    J('leg',806,6,6,6,2.5,6,806,8,17,.6); J('leg',850,8,9,7,3,6,858,11,22,.8); J('shin',1090,4,7,5,3,5,1088,8,14,.9); J('shin',1240,7,7,6,3.5,5,1250,10,20,.9)
    r_=LQ[1190]; dia(B,'shin'+s,X+sd*r_[1],1128,LQ[1130][2]+LQ[1130][4]+4,5,10,5,frm=GO,fr=.5); dia(B,'foot'+s,cx,1300,az+24,7,9,6,frm=GO,fr=.6); dia(B,'foot'+s,cx,1352,28,8,20,6,frm=GO,fr=.5,n=(0,-.7,.7))
    for q in (-1,1): B.rod('foot'+s,GO,[(cx+q*14,1312,0),(cx+q*4,1334,18),(cx-q*12,1366,34),(cx-q*17,1386,40)],[(2.6,2.4)]*4,.02,6,4)
