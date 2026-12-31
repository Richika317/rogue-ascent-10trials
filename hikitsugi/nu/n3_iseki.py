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
def kake(b,c,r,tone=0): P=[tuple(A_(*c)+unit(rg.normal(size=3))*r*rg.uniform(.6,1.2)*A_(.7,1.3,.7)) for _ in range(9)]; hull_(b,NT,P,tone)
class Wa:
    def __init__(s,b,c,rx,rz,tilt,wd): s.b,s.c,s.rx,s.rz,s.t,s.w=b,A_(*c),rx,rz,tilt,wd
    def p(s,a,dr=0,dy=0): t=radians(a); z=(s.rz+dr)*cos(t); return s.c+A_((s.rx+dr)*sin(t),s.t*cos(t)+dy,z)
    def fr(s,a): d=unit(s.p(a+1)-s.p(a-1)); w=A_(sin(radians(a)),0,cos(radians(a))); w=unit(w-d*(w@d)); return d,w
    def obi(s,a0,a1,sec,n,tone,mat=NT,jit=0.,smooth=False):      # 断面 sec=[(dr,dy),..] を 輪にそって 通す(面ごとに 色を少し変える)
        A=np.linspace(a0,a1,n+1); k=len(sec); vs=[];fs=[];cs=[]; J=rg.uniform(-jit,jit,(n+1,k))
        G=np.array([[s.p(a,dr+J[i,j]*.6,dy+J[i,j]) for j,(dr,dy) in enumerate(sec)] for i,a in enumerate(A)]); ce=G.mean(1)
        for i in range(n):
            tl=rg.uniform(-.05,.05)
            for j in range(k):
                q=[G[i,j],G[i,(j+1)%k],G[i+1,(j+1)%k],G[i+1,j]]; nn=np.cross(q[1]-q[0],q[2]-q[0]); q=q[::-1] if nn@(q[0]+q[2]-ce[i]-ce[i+1])<0 else q; m=len(vs); vs+=[tuple(p) for p in q]; fs.append((m,m+1,m+2,m+3)); cs+=[(1.,.42+tone[j]+tl,.5)]*4
        for i,e in ((0,-1),(n,1)):
            q=[tuple(p) for p in G[i]]; d=s.p(A[i]+.5)-s.p(A[i]-.5); nn=np.cross(G[i,1]-G[i,0],G[i,2]-G[i,0]); q=q[::-1] if (nn@d)*e<0 else q; m=len(vs); vs+=q; fs.append(tuple(range(m,m+k))); cs+=[(1.,.36,.5)]*k
        B.put(s.b,mat,vs,fs,cs,False,rigid(B,s.b,len(vs))); B.keep.add(len(B.P)-1)
    def arch(s,a0,a1,nb,yt,hs,hc,dr=0,t=5.,r=4.2,tone=0,kake_=0,naga=None):
        """アーチの列: 上は つながり, 下は 柱。kake_=柱の下の くずれ"""
        st=(a1-a0)/nb; U=np.linspace(0,1,9); vs=[];fs=[];cs=[]
        for i in range(nb):
            f=lambda u,g,y:s.p(a0+st*(i+u),dr+g*t,y); lo=yt+hs*(1-np.sqrt(np.maximum(0,1-(2*U-1)**2))**.9*.84); c0=f(.5,0,yt+hs*.1)
            for q0 in range(8):
                u0,u1=U[q0],U[q0+1]; l0,l1=lo[q0],lo[q0+1]
                for g in (-1,1): Q=[f(u0,g,yt),f(u1,g,yt),f(u1,g,l1),f(u0,g,l0)]; w=f(u0,g*2,yt)-f(u0,0,yt); nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]); Q=Q[::-1] if nn@w<0 else Q; m=len(vs); vs+=[tuple(p) for p in Q]; fs.append((m,m+1,m+2,m+3)); cs+=[(1.,.40+tone+(.04 if g>0 else -.06),.5)]*4
                Q=[f(u0,-1,l0),f(u1,-1,l1),f(u1,1,l1),f(u0,1,l0)]; nn=np.cross(Q[1]-Q[0],Q[2]-Q[0]); Q=Q[::-1] if nn@(f(.5,0,yt+hs*1.3)-Q[0])<0 else Q; m=len(vs); vs+=[tuple(p) for p in Q]; fs.append((m,m+1,m+2,m+3)); cs+=[(1.,.20+tone,.5)]*4
        B.put(s.b,NT,vs,fs,cs,False,rigid(B,s.b,len(vs))); B.keep.add(len(B.P)-1)
        for i in range(nb+1):
            h=hc if not kake_ else hc*rg.uniform(.45,1.15)*min(1,(min(i,nb-i)+1.5)/3.); q=s.p(a0+st*i,dr,yt+hs-3); hashira(s.b,q,h,r,.02+tone)
            if kake_ and rg.rand()<.75: d,w=s.fr(a0+st*i); c=q+A_(0,h,0); l=rg.uniform(16,46); hull_(s.b,NT,[tuple(c+d*x*7+w*z*7+A_(0,rg.uniform(-3,6),0)) for x in(-1,1) for z in(-1,1)]+[tuple(c+d*rg.uniform(-3,3)+A_(0,l,0))],-.12)
    def michi(s,a0,a1,st=3.2,h=9,hang=70,ko=1):
        """道: つながった 石の道(上は明るい敷石, へりは 2段), 下は アーチの列と 垂れた岩"""
        n=max(3,int((a1-a0)/st)); w=s.w*.78
        s.obi(a0,a1,[(-w,0),(w,0),(w,h*.55),(w*.86,h*.62),(w*.86,h*1.3),(-w*.86,h*1.3),(-w*.86,h*.62),(-w,h*.55)],n,[.17,.06,-.02,.0,-.20,-.06,-.08,-.02],jit=1.2)
        for g in (-1,1): s.obi(a0+.6,a1-.6,[(g*w-2.4,-4),(g*w+2.4,-4),(g*w+2.4,.5),(g*w-2.4,.5)],n,[.24,.10,-.1,.02],jit=1.5)
        nb=max(1,int(round((a1-a0)/7.5))); s.arch(a0+1,a1-1,nb,h*1.25,hang*.42,hang*.62,dr=w*.42,tone=-.02,kake_=1)
        if ko: s.arch(a0+1,a1-1,nb,h*1.25,hang*.42,hang*.5,dr=-w*.5,tone=-.10,kake_=1,r=3.6)
        for a in (a0,a1):       # くずれた はし: 下へ とがる 岩
            d,w_=s.fr(a); c=s.p(a,0,h*.8); l=rg.uniform(80,135); hull_(s.b,NT,[tuple(c+d*x*k+w_*z*k+A_(0,y,0)+rg.uniform(-3,3,3)) for y,k in ((0,1),(l*.40,.72),(l*.7,.42)) for x,z in ((-11,-w*.9),(11,-w*.9),(11,w*.9),(-11,w*.9))]+[tuple(c+A_(0,l,0))],-.04)
        for i in range(int((a1-a0)/9)): a=rg.uniform(a0+3,a1-3); d,w_=s.fr(a); kake(s.b,s.p(a,rg.uniform(-w,w)*1.1,h+rg.uniform(60,120)*hang/70),rg.uniform(5,12),-.06)
    def tate(s,a0,a1,n,h,dr=0):
        """上に立つ 柱廊: 柱 → アーチ → 2段の のき"""
        H=h*.92; s.arch(a0,a1,n-1,-H,H*.40,H*.60,dr=dr,t=5.4,r=4.4,tone=.04); m=max(4,int((a1-a0)/2.4)); e=1.6
        s.obi(a0-e,a1+e,[(dr-10,-H-7),(dr+10,-H-7),(dr+10,-H-1),(dr+7.5,-H+3),(dr-7.5,-H+3),(dr-10,-H-1)],m,[.22,.10,.0,-.16,-.04,.04],jit=.8); s.obi(a0-e*.4,a1-e*1.2,[(dr-7,-H-13),(dr+7,-H-13),(dr+7,-H-7),(dr-7,-H-7)],m,[.20,.08,-.1,.02],jit=1.6)
        s.obi(a0-e,a1+e,[(dr-9,-4),(dr+9,-4),(dr+9,1),(dr-9,1)],m,[.16,.08,-.1,.0],jit=.5)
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
