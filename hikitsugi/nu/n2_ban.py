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
wa(312,372,0,360,44,38,dep=34); wa(150,196,20,150,26,10); wa(150,196,200,330,26,10); wa(60,104,-30,250,22,12); wa(222,262,60,120,24,5); wa(222,262,240,300,24,5)
# 光る みぞ
def hikari(r,a0,a1,w=4.2,y=-3,col='#b04cff'): A=np.linspace(a0,a1,max(4,int(abs(a1-a0)/5))); tube(B,'glow',[pt(r,a,y) for a in A],w,'ban',.4,out=(0,-1,0),raw=True,n=4,prof=[(0,1),(1,1)]); q=B.P[-1]; B.P[-1]=(*q[:4],[lin(col)]*len(q[4]),q[5])
for r in (326,342,358): hikari(r,0,360)
for r in (162,174,186): hikari(r,20,150); hikari(r,200,330)
for r in (72,84,96): hikari(r,-30,250)
for i in range(44):
    a=rg.uniform(0,360); r=rg.choice([326,342]); A=[pt(r,a,-3),pt(r+16,a+rg.uniform(-1,1),-3)]; tube(B,'glow',A,2.6,'ban',.4,out=(0,-1,0),raw=True,n=4,prof=[(0,1),(1,1)]); q=B.P[-1]; B.P[-1]=(*q[:4],[lin('#d88cff')]*len(q[4]),q[5])
annulus_=[pt(r,a,6) for r in (0,) for a in (0,)]
# うすい 光の面(すきまから 紫に光る)
th=np.linspace(0,2*pi,61); R0=np.stack([DC[0]+np.sin(th)*308,np.full(61,DC[1]+14.),DC[2]+np.cos(th)*308],1); vs=np.concatenate([[A_(DC[0],DC[1]+14,DC[2])],R0]); F=[(0,i+1,i+2) for i in range(60)]; F=F+[f[::-1] for f in F]; put(B,'r_gemV',vs,F,.42,'ban')
def hikaru(r0,r1,a0,a1,y,col):
    n=max(6,int(abs(a1-a0)/5)); A=np.linspace(a0,a1,n+1); vs=[tuple(pt(r,a,y)) for a in A for r in (r0,r1)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; F+=[f[::-1] for f in F]; put(B,'glow',np.array(vs),F,.5,'ban'); q=B.P[-1]; B.P[-1]=(*q[:4],[lin(col)]*len(q[4]),q[5])
for r0,r1,a0,a1,c in ((292,308,0,360,'#7a2ae0'),(268,274,0,360,'#a048ff'),(204,216,0,360,'#6a22cc'),(222,226,-60,60,'#b468ff'),(112,140,0,360,'#5a1ab4'),(124,129,0,360,'#c070ff'),(0,52,0,360,'#6a22cc'),(20,26,0,360,'#d79aff')): hikaru(r0,r1,a0,a1,8,c)
for a in range(0,360,30): hikaru(140 if a%60 else 52,292,a-1.1,a+1.1,7,'#9a44f4')
# 門と 柱 (絵の位置: 横 o, 奥 z)
def mon(r,a,w,h,d=20,gap=.5,rot=None):
    c=pt(r,a); rot=a if rot is None else rot; q=radians(rot); u=A_(cos(q),0,-sin(q)); hw=w/2
    for g in (-1,1): hako(tuple(c+u*g*hw*.72+A_(0,-h*.72,0)),hw*.30,h*.74,d,rot)
    hako(tuple(c+A_(0,-h,0)),hw*1.06,h*.32,d*1.1,rot,tone=.06); tube(B,GD,[tuple(c-u*hw+A_(0,-h-1,0)),tuple(c+u*hw+A_(0,-h-1,0))],2.4,'ban',.6,out=(0,-1,0),raw=True,n=4,prof=[(0,1),(1,1)])
for r,a,w,h in ((340,-122,56,92),(338,-146,44,96),(340,126,60,100),(330,40,84,104),(334,152,50,60),(340,-70,60,60),(336,86,66,66),(330,-24,40,44)): mon(r,a,w,h)
for i in range(26): a=rg.uniform(0,360); r=rg.choice([172,330,82]); h=rg.uniform(16,46); hako(tuple(pt(r,a,-h)),rg.uniform(9,18),h,rg.uniform(9,16),a+rg.uniform(-10,10))
# 下の 岩: 先が とがる
for i in range(56):
    a=rg.uniform(0,360); r=360*sqrt(rg.uniform(.05,1)); l=(70*(1-(r/372)**1.6)+rg.uniform(14,52)); s_=rg.uniform(22,40); c=pt(r*.96,a,34); P=[]
    for j in range(6): q=j*pi/3+rg.uniform(-.3,.3); P+=[tuple(c+A_(cos(q)*s_,0,sin(q)*s_)),tuple(c+A_(cos(q)*s_*.55,l*.5,sin(q)*s_*.55)+rg.uniform(-4,4,3))]
    P.append(tuple(c+A_(rg.uniform(-6,6),l,rg.uniform(-6,6)))); hull_('ban',NS,P,-.06+rg.uniform(-.06,.05))
# 4つの 剣の柱
def tsurugi(a,k=1.):
    n=unit(A_(sin(radians(a)),0,cos(radians(a)))); u=A_(cos(radians(a)),0,-sin(radians(a))); c=pt(372,a); b='ken0' if a==0 else 'ban'; Q=lambda o,y,d=0:tuple(c+u*o*k+A_(0,(y-1258)*k,0)+n*d)
    hull_(b,NS,[Q(o,y,d) for o,y in ((-60,1290),(60,1290),(40,1420),(-40,1420),(-56,1330),(56,1330)) for d in (-14,8)],-.05)
    hull_(b,GM,[Q(o,y,d) for o,y,d in ((-22,1330,10),(22,1330,10),(-24,1420,10),(24,1420,10),(0,1452,12),(0,1312,12),(0,1380,20))],-.10)
    for P,w in (([(-3,1322),(0,1380),(2,1446)],3),): tube(B,'glow',[Q(o,y,22) for o,y in P],w,b,.5,out=tuple(n),n=4,seg=6,prof=[(0,.2),(.5,1),(1,.2)]); q=B.P[-1]; B.P[-1]=(*q[:4],[lin('#f6d8ff')]*len(q[4]),q[5])
    for g in (-1,1):
        for P,w in (([(0,1284,14),(g*30,1296,14),(g*62,1294,12)],9),([(g*8,1306,14),(g*32,1322,14),(g*44,1350,12),(g*40,1384,10)],8),([(g*10,1440,14),(g*26,1430,14),(g*38,1450,12),(g*18,1482,10),(0,1508,8)],8)): tube(B,GD,[Q(*p) for p in P],w,b,.8,out=tuple(n),sharp=True,seg=12,prof=[(0,.8),(.4,1),(.8,.8),(1,.2)])
    star(b,Q(0,1292,20),(34,34,30,34),tuple(n),d=10,w=.4); hull_(b,GD,[Q(*p) for p in ((-38,1450,8),(38,1450,8),(0,1508,8),(0,1450,20),(0,1440,-6))]); gem(B,b,GM,*Q(0,1466,20),12,22,8,tuple(n)); B.WT[len(B.P)-1]=rigid(B,b,len(B.P[-1][2]))
tsurugi(0); tsurugi(90,.62); tsurugi(180,.62); tsurugi(270,.62)
for a,o in ((46,0),(-40,0)): c=pt(360,a,60); gem(B,'ban',GM,c[0],c[1]+60,c[2],16,46,16,(sin(radians(a)),0,cos(radians(a)))); B.WT[len(B.P)-1]=rigid(B,'ban',len(B.P[-1][2]))
