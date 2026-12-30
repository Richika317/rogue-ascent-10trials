# 二重に回る くずれた回廊 (第3形態)
rg=np.random.RandomState(9)
def hull_(b,mat,P,tone=0):
    A=np.array(P,float); H=ConvexHull(A); vs=[];fs=[];cs=[]
    for s_,e in zip(H.simplices,H.equations): a,d,f=A[s_]; t=(a,d,f) if np.dot(np.cross(d-a,f-a),e[:3])>0 else (a,f,d); k=len(vs); vs+=[V(p) for p in t]; fs.append((k,k+1,k+2)); cs+=[(1.,.42+tone,.5)]*3
    B.put(b,mat,vs,fs,cs,False,rigid(B,b,len(vs))); B.keep.add(len(B.P)-1)
def hako(b,c,u,w,sx,sy,sz,tone=0,tp=0,jit=2.5,mat=NT,up=None):      # c=上の面の まん中, 下へ sy
    up=A_(0,-1,0) if up is None else up; P=[]
    for y,k in ((0,1.),(sy,1.-tp)):
        for i,j in ((-1,-1),(1,-1),(1,1),(-1,1)): P.append(tuple(A_(*c)+u*sx*i*k+w*sz*j*k-up*y+rg.uniform(-jit,jit,3)))
    hull_(b,mat,P,tone)
def hashira(b,p,h,r,tone=0):      # 柱 (p=上のはし, 下へ h)
    a=np.linspace(0,2*pi,9)[:-1]; R=[]
    for y,k in ((0,1.5),(h*.05,1.5),(h*.09,1.0),(h*.9,.92),(h*.94,1.35),(h,1.4)): R.append(np.stack([p[0]+np.cos(a)*r*k,np.full(8,p[1]+y),p[2]+np.sin(a)*r*k],1))
    q=np.concatenate(R); I=np.arange(48).reshape(6,8); F=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4); f=F[2]; n=np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]]); F=F[:,::-1] if n@(q[f[0]]-p*A_(1,0,1)-A_(0,q[f[0]][1],0))<0 else F; put(B,NT,q,F.tolist()+[list(range(8)),list(range(40,48))[::-1]],.42+tone,b,smooth=False)
class Wa:
    def __init__(s,b,c,rx,rz,tilt,wd): s.b,s.c,s.rx,s.rz,s.t,s.w=b,A_(*c),rx,rz,tilt,wd
    def p(s,a,dr=0,dy=0): t=radians(a); z=(s.rz+dr)*cos(t); return s.c+A_((s.rx+dr)*sin(t),s.t*cos(t)+dy,z)
    def fr(s,a): d=unit(s.p(a+1)-s.p(a-1)); w=A_(sin(radians(a)),0,cos(radians(a))); w=unit(w-d*(w@d)); return d,w
    def michi(s,a0,a1,st=4.4,h=15,hang=70,ko=1):
        """道: 石の板を並べ, 下に 柱の列と アーチと 垂れた岩"""
        n=max(1,int((a1-a0)/st))
        for i in range(n):
            a=a0+(a1-a0)*(i+.5)/n; d,w=s.fr(a); L=nl(s.p(a+(a1-a0)/n/2)-s.p(a-(a1-a0)/n/2))/2; hako(s.b,s.p(a,0,rg.uniform(-2,2)),d,w,L*.98,h,s.w,rg.uniform(-.04,.08)); hako(s.b,s.p(a,2,h),d,w,L*.98,9,s.w*.84,-.10); 
            if ko and i%2==0:
                e=min(1,min(i+1,n-i)/3); hashira(s.b,s.p(a,s.w*.5,h+9),hang*e*rg.uniform(.75,1.1),6.2,-.04); hashira(s.b,s.p(a,-s.w*.5,h+9),hang*e*rg.uniform(.6,1.),6.2,-.08)
            if ko and i%2: q=s.p(a,0,h+9); [hako(s.b,q+d*g*L*.62,d,w,L*.42,16,s.w*.6,-.10,.6) for g in (-1,1)]
        for a in (a0,a1): d,w=s.fr(a); c=s.p(a,0,h+6); l=rg.uniform(70,120); hull_(s.b,NT,[tuple(c+d*x*k+w*z*k+A_(0,y,0)+rg.uniform(-4,4,3)) for y,k in ((0,1),(l*.45,.7)) for x,z in ((-15,-s.w*.7),(15,-s.w*.7),(15,s.w*.7),(-15,s.w*.7))]+[tuple(c+A_(0,l,0))],-.08)
    def tate(s,a0,a1,n,h,dr=0):
        """上に立つ 柱廊"""
        for i in range(n): a=a0+(a1-a0)*i/(n-1); q=s.p(a,dr,-h+12); hashira(s.b,q,h-12,7,.04)
        m=max(2,(n-1)*2)
        for i in range(m): a=a0+(a1-a0)*(i+.5)/m; d,w=s.fr(a); L=nl(s.p(a+(a1-a0)/m/2)-s.p(a-(a1-a0)/m/2))/2; hako(s.b,s.p(a,dr,-h),d,w,L*1.02,14,13,.10); hako(s.b,s.p(a,dr,-h-8),d,w,L*1.02,8,16,.14)
        for i in range(n-1):
            a=a0+(a1-a0)*(i+.5)/(n-1); da=(a1-a0)/(n-1)/2; d,w=s.fr(a)
            for g in (-1,1): hako(s.b,s.p(a+g*da*.62,dr,-h+13),d,w,9,17,9,.0,.55)
def kake(b,c,r,tone=0): P=[tuple(A_(*c)+unit(rg.normal(size=3))*r*rg.uniform(.6,1.2)*A_(.7,1.3,.7)) for _ in range(9)]; hull_(b,NT,P,tone)
# 外の輪(後ろが高く, 前が低い)
W1=Wa('wa1',(512,1092,-60),452,268,112,24)
W1.michi(-150,-62); W1.michi(-52,-30,ko=1); W1.michi(62,150); W1.michi(34,54)
W1.tate(-116,-96,5,86); W1.tate(96,116,5,86); hashira('wa1',W1.p(-128,0,-120),120,10); hashira('wa1',W1.p(130,0,-140),140,11); W1.tate(-46,-34,4,60)
# 内の輪(前が さらに低い)
W2=Wa('wa2',(512,1216,-30),300,190,56,22)
W2.michi(-104,-6,hang=52); W2.michi(16,96,hang=56); W2.michi(116,150,hang=44); W2.michi(210,244,hang=44)
W2.tate(-86,-66,4,66); W2.tate(58,74,4,96); W2.tate(-24,-10,3,110); hashira('wa2',W2.p(-30,0,-116),116,9)
for i in range(26):
    a=rg.uniform(0,360); r=rg.uniform(.35,1.1); b='wa1' if i%2 else 'wa2'; W=W1 if i%2 else W2; c=W.p(a); c=A_(512+(c[0]-512)*r,c[1]+rg.uniform(60,190),-40+(c[2]+40)*r); kake(b,c,rg.uniform(9,24),-.04)
for c,r in (((432,1330,90),30),((560,1396,60),20),((455,1392,40),13),((335,1320,60),26),((690,1330,70),24),((206,930,-120),15),((225,950,-100),12),((820,905,-120),14)): kake('wa1',c,r)
# 紫の すじが 回廊を つたう
for W,a0,a1,dy in ((W1,70,118,60),(W1,-120,-80,70),(W2,-70,-20,46),(W2,30,86,46)):
    Q=[W.p(a,rg.uniform(-10,24),dy+rg.uniform(-14,14)) for a in np.linspace(a0,a1,9)]; tube(B,GM,Q,9,W.b,.5,out=(0,-1,0),seg=22,sharp=True,prof=[(0,.1),(.4,1),(.7,.6),(1,.05)],tone=-.12)
