# 迷宮の円盤 (第2形態)
rg=np.random.RandomState(5); wb='ban'; DC=(512,1258,-60); NS='r_nuR'
def hako(c,sx,sy,sz,rot=0,mat=NS,wt='ban',tone=0,tp=0,jit=3):      # 石のかたまり (c=上の面の まん中)
    a=radians(rot); u=A_(cos(a),0,-sin(a)); w=A_(sin(a),0,cos(a)); P=[]
    for y,k in ((0,1.),(sy,1.-tp)):
        for i,j in ((-1,-1),(1,-1),(1,1),(-1,1)): P.append(tuple(A_(*c)+u*sx*i*k+w*sz*j*k+A_(0,y,0)+rg.uniform(-jit,jit,3)))
    hull_(wt,mat,P,tone)
def hull_(b,mat,P,tone=0):
    A=np.array(P,float); H=ConvexHull(A); ce=A.mean(0); vs=[];fs=[];cs=[]
    for s_,e in zip(H.simplices,H.equations): a,d,f=A[s_]; t=(a,d,f) if np.dot(np.cross(d-a,f-a),e[:3])>0 else (a,f,d); k=len(vs); vs+=[V(p) for p in t]; fs.append((k,k+1,k+2)); cs+=[(1.,.5+tone,.5)]*3
    B.put(b,mat,vs,fs,cs,False,rigid(B,b,len(vs))); B.keep.add(len(B.P)-1)
pt=lambda r,a,y=0:A_(DC[0]+r*sin(radians(a)),DC[1]+y,DC[2]+r*cos(radians(a)))
def wa(r0,r1,a0,a1,h,n,dep=0,tone=0,y=0):      # 石の輪: かたまりを並べる
    st=(a1-a0)/n
    for i in range(n): a=a0+st*(i+.5); m=(r0+r1)/2; w=m*radians(abs(st))*.5*.97; g=rg.uniform(0,1); hako(pt(m,a,y+rg.uniform(-3,3)),w,h+dep*g**2,(r1-r0)/2,a,tone=tone+rg.uniform(-.06,.06),tp=.12+.3*(dep>0)*g)
wa(312,372,0,360,36,54,dep=16,tone=-.04); wa(150,196,20,150,26,10); wa(150,196,200,330,26,10); wa(60,104,-30,250,22,12); wa(222,262,60,120,24,5); wa(222,262,240,300,24,5)
# 光る 石だたみの道(手本: 上の面が 紫に光り, 目地が 白っぽい桃色)
def _iro(col): q=B.P[-1]; B.P[-1]=(*q[:4],[lin(col)]*len(q[4]),q[5])
def men(r0,r1,a0,a1,y,cols,nr=1,na=None):      # 敷石: 1枚ずつ 色を少し変える
    na=na or max(6,int(abs(a1-a0)*radians(1)*(r0+r1)/2/26)); vs=[];fs=[];cs=[]
    for j in range(nr):
        ra,rb=r0+(r1-r0)*j/nr,r0+(r1-r0)*(j+1)/nr; of=(j%2)*.5
        for i in range(na):
            x0,x1=a0+(a1-a0)*(i+of)/na,a0+(a1-a0)*(i+1+of)/na; x0,x1=min(x0,a1) if a1-a0<359 else x0,min(x1,a1) if a1-a0<359 else x1
            if x1-x0<.2: continue
            q=[tuple(pt(r,x,y)) for r,x in ((ra,x0),(ra,(x0+x1)/2),(ra,x1),(rb,x1),(rb,(x0+x1)/2),(rb,x0))]; k=len(vs); vs+=q; f=(k,k+1,k+2,k+3,k+4,k+5); fs+=[f,f[::-1]]; c=lin(cols[rg.randint(len(cols))]); cs+=[c]*6
    put(B,'glow',np.array(vs),fs,.5,'ban',smooth=False); q=B.P[-1]; B.P[-1]=(*q[:4],cs,q[5])
def meji(r0,r1,a0,a1,y,nr,na=None,w=2.1,col='#ffb8ff',kake=.0):      # 目地: れんがのように 互いちがい
    na=na or max(6,int(abs(a1-a0)*radians(1)*(r0+r1)/2/26))
    def sen(P,w_): tube(B,'glow',P,w_,'ban',.35,out=(0,-1,0),raw=True,n=4,prof=[(0,1),(1,1)]); _iro(col)
    for j in range(nr+1): r=r0+(r1-r0)*j/nr; sen([pt(r,a,y) for a in np.linspace(a0,a1,max(4,int(abs(a1-a0)/5)))],w*(1.2 if j in(0,nr) else 1))
    for j in range(nr):
        for i in range(na):
            if rg.rand()<kake: continue
            a=a0+(a1-a0)*(i+(j%2)*.5)/na
            if a<=a1: sen([pt(r0+(r1-r0)*j/nr,a,y),pt(r0+(r1-r0)*(j+1)/nr,a+rg.uniform(-.6,.6),y)],w*.8)
PU=('#5a18b8','#6a22cc','#7a2ee0','#5216a6','#6420c4')
for r0,r1,a0,a1,nr in ((318,364,0,360,2),(154,192,20,150,2),(154,192,200,330,2),(64,100,-30,250,2),(225,259,60,120,1),(225,259,240,300,1)): men(r0,r1,a0,a1,-6,PU,nr); meji(r0+1,r1-1,a0,a1,-7.5,nr,kake=.12)
men(0.5,52,0,360,2,('#8a3cf0','#7a2ee0'),1,18); meji(16,50,0,360,0,2,14,w=2.,col='#ffd0ff')
annulus_=[pt(r,a,6) for r in (0,) for a in (0,)]
# うすい 光の面(すきまから 紫に光る)
th=np.linspace(0,2*pi,61); R0=np.stack([DC[0]+np.sin(th)*308,np.full(61,DC[1]+14.),DC[2]+np.cos(th)*308],1); vs=np.concatenate([[A_(DC[0],DC[1]+14,DC[2])],R0]); F=[(0,i+1,i+2) for i in range(60)]; F=F+[f[::-1] for f in F]; put(B,'r_gemV',vs,F,.42,'ban')
def hikaru(r0,r1,a0,a1,y,col):
    n=max(6,int(abs(a1-a0)/5)); A=np.linspace(a0,a1,n+1); vs=[tuple(pt(r,a,y)) for a in A for r in (r0,r1)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; F+=[f[::-1] for f in F]; put(B,'glow',np.array(vs),F,.5,'ban'); q=B.P[-1]; B.P[-1]=(*q[:4],[lin(col)]*len(q[4]),q[5])
for r0,r1,a0,a1,c in ((292,308,0,360,'#7a2ae0'),(268,274,0,360,'#a048ff'),(204,216,0,360,'#6a22cc'),(222,226,-60,60,'#b468ff'),(112,140,0,360,'#5a1ab4'),(124,129,0,360,'#c070ff'),(0,52,0,360,'#6a22cc'),(20,26,0,360,'#d79aff')): hikaru(r0,r1,a0,a1,8,c)
for a in range(0,360,30): hikaru(140 if a%60 else 52,292,a-1.1,a+1.1,7,'#9a44f4')
# 門と 柱 (絵の位置: 横 o, 奥 z)
def mon(r,a,w,h,d=20,gap=.5,rot=None):
    """石の門: 先のとがった アーチの穴。上のへりは うすい金茶, 足もとは 紫に光る"""
    c=pt(r,a,4); rot=a if rot is None else rot; q=radians(rot); u=A_(cos(q),0,-sin(q)); n=A_(sin(q),0,cos(q)); H=w/2; ih=H*.52; top=h*.80; U=np.linspace(-1,1,13); jj=rg.uniform(-2.2,2.2,13)
    inn=[(-ih,0)]+[(ih*x,-(h*.42+(top-h*.42)*(1-abs(x)**1.7)**.8)) for x in U]+[(ih,0)]; out=[(-H,0)]+[(H*x,-h+jj[i]) for i,x in enumerate(U)]+[(H,0)]; vs=[];fs=[];cs=[]
    P=lambda p,g:c+u*p[0]+A_(0,p[1],0)+n*g*d*.5
    def quad(Q,o,t):
        Q=[A_(*p) for p in Q]; nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]); Q=Q[::-1] if nn@o<0 else Q; k=len(vs); vs.extend(tuple(p) for p in Q); fs.append((k,k+1,k+2,k+3)); cs.extend([(1.,.5+t,.5)]*4)
    for i in range(len(inn)-1):
        for g in (-1,1): quad([P(out[i],g),P(out[i+1],g),P(inn[i+1],g),P(inn[i],g)],n*g,.02 if g>0 else -.06)
        quad([P(out[i],-1),P(out[i+1],-1),P(out[i+1],1),P(out[i],1)],A_(0,0,0)+(A_(0,-1,0) if 0<i<len(inn)-2 else u*(-1 if i==0 else 1)),.14 if 0<i<len(inn)-2 else -.02)
        m=(A_(*P(inn[i],0))+A_(*P(inn[i+1],0)))/2; quad([P(inn[i],-1),P(inn[i+1],-1),P(inn[i+1],1),P(inn[i],1)],P((0,-h*.3),0)-m,-.22)
    B.put('ban',NS,vs,fs,cs,False,rigid(B,'ban',len(vs))); B.keep.add(len(B.P)-1)
    for g in (-1,1): tube(B,GD,[P((x*H*1.02,-h+jj[i]-.6),g) for i,x in enumerate(U)],1.9,'ban',.8,out=tuple(n*g),raw=True,n=4,prof=[(0,1),(1,1)]); tube(B,GD,[P((p[0]*1.06,p[1]-2),g) for p in inn[1:-1]],1.5,'ban',.8,out=tuple(n*g),raw=True,n=4,prof=[(0,.3),(.5,1),(1,.3)])
    tube(B,'glow',[P((-ih,-3),0),P((0,-4),0),P((ih,-3),0)],ih*.5,'ban',.2,out=(0,-1,0),raw=True,n=4,prof=[(0,1),(1,1)]); _iro('#b45cff')
    hako(tuple(c+A_(0,-4,0)),H*1.06,12,d*.62,rot,tone=.04,jit=1.5)
for r,a,w,h in ((340,-122,56,92),(338,-146,44,96),(340,126,60,100),(330,40,84,104),(334,152,50,60),(340,-70,60,60),(336,86,66,66),(330,-24,40,44)): mon(r,a,w,h)
for i in range(26): a=rg.uniform(0,360); r=rg.choice([150,198,310,372,58,106]); h=rg.uniform(12,40); hako(tuple(pt(r,a,-h)),rg.uniform(8,16),h+6,rg.uniform(6,10),a+rg.uniform(-6,6),tone=.03,jit=2)
# ふちの下に ぶら下がる 石のかたまり(横から見て うすい輪, 前だけ 長い)
for i in range(46):
    a=i*360/46+rg.uniform(-3,3); fr=max(0,cos(radians(a)))**2; l=rg.uniform(10,34)+fr*rg.uniform(10,58); w=rg.uniform(15,26); hako(tuple(pt(rg.uniform(336,350),a,30)),w,l,rg.uniform(15,24),a,tone=rg.uniform(-.12,-.02),tp=rg.uniform(.25,.7),jit=4)
for i in range(16): a=rg.uniform(0,360); hako(tuple(pt(rg.choice([172,240,82]),a,20)),rg.uniform(14,26),rg.uniform(8,26),rg.uniform(14,22),a,tone=-.10,tp=.4)
# 4つの 大きな 剣の柱: 暗い石の板, とがった門の形の 金わく, 羽のような 光, 下は 金のひし形
def tsurugi(a,k=1.):
    n=unit(A_(sin(radians(a)),0,cos(radians(a)))); u=A_(cos(radians(a)),0,-sin(radians(a))); c=pt(374,a); b='ken0' if a==0 else 'ban'; Q=lambda o,y,d=0:tuple(c+u*o*k+A_(0,(y-1258)*k,0)+n*d); on_=tuple(n)
    hull_(b,NS,[Q(o,y,d) for o,y in ((-46,1262),(46,1262),(52,1290),(44,1330),(42,1440),(-42,1440),(-44,1330),(-52,1290)) for d in (-16,8)],-.06)
    hull_(b,GM,[Q(o,y,d) for o,y,d in ((-24,1336,9),(24,1336,9),(-26,1436,9),(26,1436,9),(0,1308,10),(0,1452,10),(0,1340,18),(0,1430,18))],-.14)
    def hik(P,w,col): tube(B,'glow',[Q(o,y,d) for o,y,d in P],w,b,.5,out=on_,n=4,seg=max(3,len(P)*2),prof=[(0,.3),(.5,1),(1,.2)]); q=B.P[-1]; B.P[-1]=(*q[:4],[lin(col)]*len(q[4]),q[5])
    hik([(0,1322,20),(0,1380,22),(0,1444,20)],3.2,'#f6d8ff')
    for y in range(1350,1444,15):
        for g in (-1,1): hik([(0,y,21),(g*10,y-9,18),(g*20,y-22,13)],2.2,'#d48cff')
    for g in (-1,1):
        for P,w in (([(0,1266,16),(g*22,1278,14),(g*44,1272,12),(g*62,1258,10)],8),([(0,1290,16),(g*14,1302,15),(g*28,1326,13),(g*33,1362,12),(g*33,1410,12),(g*30,1446,12)],7),([(g*28,1420,13),(g*44,1440,12),(g*50,1452,10)],7),([(g*44,1440,13),(g*34,1462,13),(g*18,1486,12),(0,1522,8)],8),([(g*30,1446,13),(g*16,1456,14),(0,1450,15)],6),([(g*46,1290,12),(g*50,1312,11),(g*46,1336,10)],5)): tube(B,GD,[Q(*p) for p in P],w,b,.8,out=on_,sharp=True,smooth=False,seg=10,prof=[(0,.7),(.4,1),(.8,.75),(1,.12)])
    star(b,Q(0,1276,22),(30,30,34,30),on_,d=10,w=.36); hull_(b,NS,[Q(o,y,d) for o,y in ((-30,1446),(30,1446),(0,1506)) for d in (-8,8)],-.1); gem(B,b,GM,*Q(0,1474,18),13,24,9,on_); B.WT[len(B.P)-1]=rigid(B,b,len(B.P[-1][2]))
tsurugi(0); tsurugi(90,.62); tsurugi(180,.62); tsurugi(270,.62)
for a,o in ((46,0),(-40,0)): c=pt(360,a,60); gem(B,'ban',GM,c[0],c[1]+60,c[2],16,46,16,(sin(radians(a)),0,cos(radians(a)))); B.WT[len(B.P)-1]=rigid(B,'ban',len(B.P[-1][2]))
