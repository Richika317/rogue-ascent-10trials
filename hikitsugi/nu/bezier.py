# 髪: 1束 = 3次ベジェ曲線 + 幅の表。断面は うすい三日月(表=ゆるい山, 裏=平ら)。先は 幅も厚みも0 → 1つの頂点
# (X の @zzfujixx さんの 作り方の考え方を読んで, 自分で書いた物)
BEZ=[]      # 検査用: 作った束の (先の頂点の数, 三角の数, 曲線の数)
HABA=[(0,.34),(.10,.72),(.30,1.),(.55,.94),(.75,.66),(.90,.28),(1,0)]
def bez3(C,t):
    """C=3n+1 個の点 → t(0〜1) の位置と 向き"""
    C=np.asarray(C,float); n=(len(C)-1)//3; u=np.clip(t,0,1)*n; i=np.minimum(u.astype(int),n-1); u=(u-i)[:,None]; a,b,c,d=(C[3*i+k] for k in range(4)); v=1-u
    return v**3*a+3*v*v*u*b+3*v*u*u*c+u**3*d, 3*(v*v*(b-a)+2*v*u*(c-b)+u*u*(d-c))
def awase(P,n=1):
    """なぞった点の列に いちばん近い 3次ベジェ(n 本つなぎ, つぎ目は なめらか)"""
    Q=cr(P,60); s=np.linspace(0,1,60)
    if n==1:
        B1=3*(1-s)**2*s; B2=3*(1-s)*s*s; R=Q-((1-s)**3)[:,None]*Q[0]-(s**3)[:,None]*Q[-1]; X_,*_=np.linalg.lstsq(np.stack([B1,B2],1),R,rcond=None); return [Q[0],X_[0],X_[1],Q[-1]]
    T=np.gradient(Q,axis=0)*59; o=[Q[0]]
    for k in range(n): i,j=round(59*k/n),round(59*(k+1)/n); o+=[Q[i]+T[i]/(3*n),Q[j]-T[j]/(3*n),Q[j]]
    return o
def taba(C,w,wt,mat=None,tone=0,atsu=.30,out=None,haba=None,seg=None,c=(512,-40),ura=-.20):
    """1束。C=ベジェの点, w=幅の半分, atsu=厚み(幅に対して)"""
    C=np.asarray(C,float); n=(len(C)-1)//3; q,_=bez3(C,np.linspace(0,1,24)); L=nl(np.diff(q,axis=0),axis=1).sum(); d_=unit(np.diff(q,axis=0)); mg=np.degrees(np.arccos(np.clip((d_[1:]*d_[:-1]).sum(1),-1,1))).sum(); seg=seg or int(np.clip(5+mg/16+L/90,6,15)); t=np.linspace(0,1,seg+1); Q,T=bez3(C,t); T=unit(T); T[-1]=T[-2] if nl(T[-1])<.5 else T[-1]
    o=out(Q) if callable(out) else (np.broadcast_to(A_(*out),Q.shape) if out is not None else Q-np.stack([np.full(len(Q),c[0]*1.),Q[:,1]+50,np.full(len(Q),c[1]*1.)],1)); o=unit(o-T*(o*T).sum(1,keepdims=True)); s=np.cross(T,o); h=np.array(haba or HABA,float); r=w*np.interp(t,h[:,0],h[:,1])
    K=np.array([(-1,0),(-.52,.74),(0,1.),(.52,.74),(1,0)]); m=seg; V_=(Q[:m,None]+s[:m,None]*(r[:m,None]*K[:,0])[...,None]+o[:m,None]*(r[:m,None]*K[:,1]*atsu)[...,None]).reshape(-1,3); tip=Q[-1:]; P=np.vstack([V_,tip]); N=len(V_); I=np.arange(N).reshape(m,5)
    F=[]
    for a in range(m-1):
        for b in range(4): F.append((I[a,b],I[a+1,b],I[a+1,b+1],I[a,b+1]))
    F+=[(I[m-1,b],N,I[m-1,b+1]) for b in range(4)]
    G=[(I[a,4],I[a+1,4],I[a+1,0],I[a,0]) for a in range(m-1)]+[(I[m-1,4],N,I[m-1,0])]+[tuple(I[0,::-1])]
    f=F[2*4 if m>3 else 0]; q=P[list(f)]
    if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),o[2 if m>3 else 0])<0: F=[g[::-1] for g in F]; G=[g[::-1] for g in G]
    tt=np.r_[np.repeat(t[:m],5),1.]; e=np.r_[np.tile([-.17,-.02,.05,-.02,-.17],m),0]; Tn=.5+tone+e-.14*np.clip(.16-tt,0,1)/.16
    mat=mat or NH; put(B,mat,P,F,Tn,wt); put(B,mat,P,G,Tn+ura,wt,smooth=False); BEZ.append((1,2*len(F)+2*len(G),n))
class Men:
    """髪の外がわの面: 高さ y ごとの 横幅・後ろの奥ゆき。phi=0 後ろ, ±90 横"""
    def __init__(s,OY,ZY,gap=None,zc=-14,y0=226): s.OY,s.ZY,s.gap,s.y0=PC(*zip(*OY)),PC(*zip(*ZY)),gap,y0; Z_=PC(*zip(*zc)) if not np.isscalar(zc) else None; s.zc=(lambda y:float(Z_(min(zc[-1][0],max(zc[0][0],y))))) if Z_ else (lambda y:zc); s.lo,s.hi=OY[0][0],OY[-1][0]
    def at(s,phi,y,k=1.):
        a=radians(phi); sx,cz=sin(a),max(0,cos(a)); yy=min(s.hi,max(s.lo,y)); g=s.gap(y) if s.gap else 0; q=np.sign(sx) if sx else 1; return A_(X+q*(g+(float(s.OY(yy))*k-g)*abs(sx)**.8),y,s.zc(y)+(float(s.ZY(yy))*k-s.zc(y))*cz**.8)
    def sen(s,phi,ya,ye,k=1.,ka=.92,dp=0,hane=(0,0,0),n=2):
        """面にそう ベジェ。ya=始まり, ye=先, dp=途中で 横へ流れる角, hane=先の はね"""
        E=lambda t:s.at(phi+dp*t*t,ya+(ye-ya)*t,ka+(k-ka)*min(1,t*1.6)); e=1e-3; D=lambda t:(E(min(1,t+e))-E(max(0,t-e)))/(min(1,t+e)-max(0,t-e)); C=[E(0)]
        for i in range(n): a,b=i/n,(i+1)/n; C+=[E(a)+D(a)/(3*n),E(b)-D(b)/(3*n),E(b)]
        H=A_(*hane); C[-1]=C[-1]+H; C[-2]=C[-2]+H*.10+A_(0,abs(H[1])*.35,0); return C
def kensa(name):
    print(f'髪の検査 {name}: 束 {len(BEZ)} 先が1頂点 {sum(q[0]==1 for q in BEZ)} 三角 {sum(q[1] for q in BEZ)}')
