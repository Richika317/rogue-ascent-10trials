# 氷の女王(第1・第2形態)の共通の道具。絵は色分けと輪郭だけ読む。px = 正面図の画素, z 手前
from dkc import *
from mathutils.bvhtree import BVHTree
SK,WH,BL,SV,IC,GO,HA,FU='r_iqSk','r_iqW','r_iqB','r_iqS','r_iqG','r_iqGd','r_hairI','r_furI'
def solid(n,i,th=9):
    """白い服と白い地: ふちの線で囲まれた中を中身とみなす"""
    a=view(n,i).astype(int); bg=np.median(np.concatenate([a[:20].reshape(-1,3),a[:,:8].reshape(-1,3)]),0); near=(np.abs(a-bg).max(2)<=th).astype(np.uint8); near=cv2.erode(near,np.ones((3,3),np.uint8)); k,L=cv2.connectedComponents(near); ed=set(np.unique(np.concatenate([L[0],L[:,0],L[:,-1]])))-{0}; out=np.isin(L,list(ed)); out=cv2.dilate(out.astype(np.uint8),np.ones((3,3),np.uint8))>0; return ~out
def cloI(n,i,med=9):
    """1 白 2 うす紫 3 影 4 青 5 こい青"""
    a=cv2.bilateralFilter(view(n,i),9,40,7); h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); H,S,Vv=h[...,0]*2,h[...,1],h[...,2]; L=np.full(H.shape,2,np.uint8); L[(S<22)&(Vv>228)]=1; L[(S>52)&(Vv<232)]=3; L[(S>112)&(Vv>=128)]=4; L[(S>100)&(Vv<128)]=5; return cv2.medianBlur(cv2.medianBlur(L,med),med)
CMI={1:(WH,.17),2:(WH,.02),3:(WH,-.17),4:(BL,.10),5:(BL,-.14)}
def eye3(B,b,T,P,col,off,st=3,wt=None):
    """顔の面にはる薄い板(目・口)。col=(x,y)→色"""
    v,F,_,_=tri(P,[],grid(P,st),st); q=[]
    for x,y in v:
        r=T.ray_cast(V((x,y,300)),V((0,0,-1))); q.append((r[0] if r[0] is not None else V((x,y,0)))+V((0,0,off)))
    F=[t if (q[t[1]]-q[t[0]]).cross(q[t[2]]-q[t[0]]).z>0 else t[::-1] for t in F]
    B.put(b,'glow',q,F,[lin(col(x,y)) if callable(col) else lin(col) for x,y in v],False,rigid(B,b,len(q))); B.keep.add(len(B.P)-1)
def oval(cx,cy,rx,ry,n=18): return [(cx+rx*cos(2*pi*i/n),cy+ry*sin(2*pi*i/n)) for i in range(n)]
def line_(P,w,n=14):
    """太さの変わる線 → 輪郭"""
    Q=cat([(x,y,0) for x,y in P],n); a=[];b=[]
    for i,p in enumerate(Q):
        t=(Q[min(n,i+1)]-Q[max(0,i-1)]).normalized(); m=V((-t.y,t.x,0)); k=I(i/n,[j/(len(w)-1) for j in range(len(w))],w)/2+.06; a.append((p.x+m.x*k,p.y+m.y*k)); b.append((p.x-m.x*k,p.y-m.y*k))
    return a+b[::-1]
EH=1.
def face(B,T,cx,sc=1.,ey=373,ex=22,iris=('#1f4fae','#3f9fe6','#a6e6fb'),lash='#2a1c34',lid=0):
    """目・まゆ・口。cx 顔の中心, ey 目の高さ, ex 中心から目まで"""
    for sd in (-1,1):
        m=lambda P,sd=sd:[(cx+sd*(ex+x*sc),ey+y*sc*EH) for x,y in P][::1 if sd>0 else -1]
        W=[(-11,3.2),(-9,-.2),(-5,-3.4),(1,-5),(7,-4.2),(13,-1),(10.5,3),(6,5.8),(0,6.6),(-6,5.8)]
        eye3(B,'head',T,m(W),lambda x,y:mix('#cfd6ee','#ffffff',(y-ey+5)/6),.5)
        I_=[(max(-7.2,min(7.2,7.4*cos(t))),max(-4.7,7.2*sin(t)+.2)) for t in [2*pi*i/22 for i in range(22)]]; P=m(I_)
        eye3(B,'head',T,P,lambda x,y:mix(iris[0],iris[1],(y-ey+6*sc)/(6*sc)) if y<ey else mix(iris[1],iris[2],(y-ey)/(7*sc)),.9,2)
        eye3(B,'head',T,m(oval(0,-.2,2.9,3.9,12)),'#16306e',1.25,2); eye3(B,'head',T,m(oval(-2.6*sd,-3.0,2.3,2.1,10)),'#ffffff',1.6,2); eye3(B,'head',T,m(oval(2.8*sd,3.6,1.3,1.2,8)),'#e8fbff',1.6,2)
        eye3(B,'head',T,m(line_([(-12,3.0),(-8.5,-1.8),(-1,-5.5),(7,-4.8),(13,-1.2),(18.5,-3.8)],[.8,2.2,3.0,3.6,3.2,.3])),lash,1.9,2); eye3(B,'head',T,m(line_([(12.6,-1),(11.2,3),(7.5,6.2)],[1.6,1.3,.3],8)),lash,1.7,2)
        eye3(B,'head',T,m(line_([(-8,-6.8),(0,-9.6),(9,-7.8),(14,-5.4)],[.4,.9,.9,.2],10)),'#a8707e',.7,2); eye3(B,'head',T,m(line_([(-11,-14.5),(-2,-18.5),(8,-18),(16,-14)],[1.4,1.9,1.5,.3],10)),'#a9a6d2',.8,2)
        if EH==1.: eye3(B,'head',T,m(oval(4,13.5,7.5,2.6,14)),'#f7dcd6',.35,3)
def mouth(B,T,cx,y,w=6): eye3(B,'head',T,line_([(cx-w,y-.5),(cx-w*.3,y+.3),(cx+w*.3,y+.3),(cx+w,y-.5)],[.2,.75,.75,.2],10),'#b06a74',.7,2); eye3(B,'head',T,oval(cx,y+3.4,2.4,.7,10),'#f0c4bc',.4,2)
def crystal(B,b,P,z,h,mat=IC,ap=None,tone=0,back=None,ins=.46,n=(0,0,1)):
    """氷の結晶: 外の輪郭 → 内がわの面 → 平らな頂き。前後とも"""
    P=[V((x,y,0)) for x,y in P]; c=V((*ap,0)) if ap else sum(P,V((0,0,0)))/len(P); m=len(P); vs=[];fs=[];cs=[]; zf=z if callable(z) else (lambda x,y:z); rg=random.Random(int(c.x*3+c.y*7))
    Q=lambda p,k:V((p.x,p.y,zf(p.x,p.y)+k))
    def add(L,g): k=len(vs); vs.extend(L); fs.append(tuple(range(k,k+len(L)))); cs.extend([(1.,.5+tone+g,.5)]*len(L))
    for sg,hh in ((1,h),(-1,h if back is None else back)):
        J=[p.lerp(c,ins+.10*rg.uniform(-1,1)) for p in P]
        for i in range(m):
            a,d,a2,d2=P[i],P[(i+1)%m],J[i],J[(i+1)%m]; g=(.40,.12,.26,-.02,.34,.06)[i%6]; L=[Q(a,0),Q(d,0),Q(d2,hh*sg*.8),Q(a2,hh*sg*.8)]; add(L if sg>0 else L[::-1],g); L=[Q(a2,hh*sg*.8),Q(d2,hh*sg*.8),Q(c,hh*sg)]; add(L if sg>0 else L[::-1],(-.12,.16,-.22,.06,-.02,.24)[i%6])
    B.put(b,mat,vs,fs,cs,False,rigid(B,b,len(vs)))
def dia(B,b,x,y,z,w,h,d,mat=IC,fr=0,frm=SV,n=(0,0,1),wt=None,low=1.25):
    """ひし形の宝石 + 金具のわく(四方にとがる)"""
    k=len(B.P)
    if fr:
        n_=V(n).normalized(); u=V((0,-1,0)); u=(u-n_*u.dot(n_)).normalized(); s=u.cross(n_); c=V((x,y,z)); A=[(0,h*1.55),(w*.62,h*.62),(w*(1+fr),0),(w*.62,-h*.62*low),(0,-h*1.75*low),(-w*.62,-h*.62*low),(-w*(1+fr),0),(-w*.62,h*.62)]; vs=[];fs=[];cs=[]
        for sg in (1,-1):
            for i in range(8): p,q=A[i],A[(i+1)%8]; L=[c+s*p[0]+u*p[1],c+s*q[0]+u*q[1],c+n_*d*.55*sg]; j=len(vs); vs+=L if sg<0 else L[::-1]; fs.append((j,j+1,j+2)); cs+=[(1.,.5+(.16,-.10,.06,-.16,.0,.18,-.06,.12)[i],.5)]*3
        B.put(b,frm,vs,fs,cs,False,rigid(B,b,len(vs)))
    gem(B,b,mat,x,y,z,w*.72,h,d,n,(0,-1,0) if abs(V(n).normalized().y)<.9 else (0,0,-1))
    if wt:
        for q in range(k,len(B.P)): B.WT[q]=wt(B.P[q][2])
def lock(B,P,w,wt,tone=0,th=.34,ctr=None,n=None,seg=12,mat=HA,prof=((0,.55),(.18,.92),(.45,1.),(.72,.72),(.9,.34),(1,.02)),bone='head',tw=0):
    """髪の束: 平たい葉の形。ctr(p)→外向き"""
    Q=cat(P,seg); vs=[];cs=[];fs=[]; ctr=ctr or (lambda p:V((p.x-CX,0,p.z+30))); K=((-1,0),(-.55,.62),(0,.92),(.55,.62),(1,0),(0,-.45)); m=len(K); T=tone if callable(tone) else (lambda t:tone)
    for i,p in enumerate(Q):
        t=i/seg; d=(Q[min(seg,i+1)]-Q[max(0,i-1)]).normalized(); o=ctr(p); o=(o-d*o.dot(d)); o=o.normalized() if o.length>1e-3 else V((0,0,1)); s=d.cross(o)
        if tw: a=tw*t; o,s=o*cos(a)+s*sin(a),s*cos(a)-o*sin(a)
        r=w*I(t,[a for a,_ in prof],[b for _,b in prof])
        for a,b in K: vs.append(p+s*r*a+o*r*th*b); cs.append((1.,.5+T(t)+(.05 if a==0 and b>0 else -.10 if abs(a)==1 else 0),.5+.25*sin(i*.9+w)))
    for i in range(seg):
        for k in range(m): fs.append((i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k))
    fs+=[tuple(range(m))[::-1],tuple(seg*m+k for k in range(m))]; B.put(bone,mat,vs,fs,cs,True,wt(vs))
def chw(B,ch,ys,root=None):
    """鎖の骨へ, 高さで割りふる"""
    return lambda P:B.cw(([root] if root else [])+ch,[float(np.interp(p.y,ys,range(len(ys)))) for p in P])
def ruffle(B,mat,fn,nu,nv,wt,tone=0,inner=BL,ti=-.02,th=2.4,bone='hips'):
    """ひだの布: fn(u,v)→点。表と裏で色がちがう"""
    G=[[fn(i/nu,j/nv) for i in range(nu+1)] for j in range(nv+1)]; vs=[p for r in G for p in r]; N=[]
    for j in range(nv+1):
        for i in range(nu+1): a=G[j][min(nu,i+1)]-G[j][max(0,i-1)]; b=G[min(nv,j+1)][i]-G[max(0,j-1)][i]; q=b.cross(a); N.append(q.normalized() if q.length>1e-6 else V((0,0,1)))
    out=sum(((p-V((CX,p.y,-20))).dot(q) for p,q in zip(vs,N))); N=[q if out>0 else -q for q in N]; T=tone if callable(tone) else (lambda u,v:tone); W=wt(vs); I2=lambda i,j:j*(nu+1)+i
    fs=[(I2(i,j),I2(i+1,j),I2(i+1,j+1),I2(i,j+1)) for j in range(nv) for i in range(nu)]; a,b,c=[vs[k] for k in fs[len(fs)//2][:3]]; fs=fs if (b-a).cross(c-a).dot(N[fs[len(fs)//2][0]])>0 else [f[::-1] for f in fs]
    B.put(bone,mat,vs,fs,[(1.,.5+T(i/nu,j/nv),nz(vs[I2(i,j)].x,vs[I2(i,j)].y,0,.03)) for j in range(nv+1) for i in range(nu+1)],True,W); B.keep.add(len(B.P)-1)
    inner={WH:'r_iqNw',BL:'r_iqNb',LB_:'r_iqNb'}.get(inner,inner); th=max(th,4.2)   # 裏地は線なし(表へ線が出ない様に)
    B.put(bone,inner,[p-q*th for p,q in zip(vs,N)],[f[::-1] for f in fs],[(1.,.5+ti+.10*sin(i*.9),.5) for j in range(nv+1) for i in range(nu+1)],True,W); B.keep.add(len(B.P)-1)
def fingersG(B,s,pos,dr,nr,mat=SK,L=1.,r=4.4):
    """細い手: pos 手首, dr 指の向き, nr 手のひらの向き → 骨は f1a.. tha.. """
    pass
def panel(B,S,a0,a1,y0,y1,w0,w1,wt,k=0,nf=2.5,amp=8,drop=.30,p=1.5,edge=9,ek=3.2,tone=0,nu=22,nv=22,mat=WH,inner=WH,ti=-.20,ph=0,sk=0,bone='hips',wm=None):
    """先のとがった一枚の布。S(角度,高さ,外へ)→点。w は布の半分の幅(px), drop はすその斜めの深さ, edge は横のふちの波"""
    wm=wm or max(w0,w1)
    def fn(U,v):
        u=2*U-1; au=abs(u); ym=y1-(y1-y0)*drop*au**p*(1+sk*u)-9*sst(.2,.9,au)*(1+sin(u*19+ph*2)); y=y0+(ym-y0)*v; tt=(y-y0)/(y1-y0); a=a0+(a1-a0)*tt; w=I(tt,[0,.55,1],[w0,wm,w1]); c=S(a,y,0); r=max(40,hypot(c.x-CX,c.z+20)); e=sst(.62,1,au); f=amp*sst(0,.45,tt)*(cos(u*pi*nf+ph)+.4*sin(u*pi*nf*1.9+ph*2))+amp*.30*sst(.10,.55,tt)*sin(u*pi*nf*5.6+ph*3+tt*1.6)*(1-.4*au); wv=edge*e*sin(tt*pi*2*ek+ph+(u>0)*1.3)*sst(.05,.4,tt)
        d=a+degrees((u*w+wv*1.5*(1 if u>0 else -1))/r); return S(d,y,k+f+wv+(4*e*tt))
    ruffle(B,mat,fn,nu,nv,wt,lambda U,v:tone+(.13*cos((2*U-1)*pi*nf+ph+.7)-.05)*sst(.02,.35,v)+.05*v+.085*sin((2*U-1)*pi*nf*5.6+ph*3+v*1.6+.8)*sst(.08,.45,v)+.045*sin((2*U-1)*pi*nf*11.3+ph+v*2)*sst(.3,.8,v)+(.10 if abs(2*U-1)>.93 else 0),inner,ti,2.2,bone)

LB_,DK='r_iqL','r_iqK'
def shard(B,b,p,d,n,L,w,th=.5,tone=0,mat=IC,pk=.34,root=.25):
    """長い氷のかけら: 根もと → いちばん太い所 → とがった先"""
    p,d,n=V(p),V(d).normalized(),V(n).normalized(); s=d.cross(n).normalized(); n=s.cross(d); A=p+d*L*pk; T=p+d*L; vs=[];fs=[];cs=[]; R0=[p+s*w*root,p+n*w*th*root,p-s*w*root,p-n*w*th*root]; R1=[A+s*w,A+n*w*th+d*L*.05,A-s*w,A-n*w*th+d*L*.05]; R2=[A+d*L*.30+s*w*.60,A+d*L*.36+n*w*th*.72,A+d*L*.26-s*w*.64,A+d*L*.34-n*w*th*.72]
    def q(l,g): k=len(vs); vs.extend(l); fs.append(tuple(range(k,k+len(l)))); cs.extend([(1.,.5+tone+g+(.10 if i>=2 else 0),.5) for i in range(len(l))])
    G=((-.20,.12,.30),(.34,.02,.16),(-.10,-.24,.24),(.10,.26,-.06))
    for i in range(4): j=(i+1)%4; q([R0[i],R0[j],R1[j],R1[i]],G[i][0]); q([R1[i],R1[j],R2[j],R2[i]],G[i][1]); q([R2[i],R2[j],T],G[i][2])
    q(R0[::-1],-.2); B.put(b,mat,vs,fs,cs,False,rigid(B,b,len(vs)))
def flake(B,b,x,y,z,r,n=(0,0,1),mat=IC,core=1):
    """雪の結晶"""
    n=V(n).normalized(); u=V((0,-1,0)); u=(u-n*u.dot(n)).normalized(); s=u.cross(n); c=V((x,y,z)); vs=[];fs=[];cs=[]; P=[]
    for i in range(16): a=2*pi*i/16; k=r*(1 if i%4==0 else .72 if i%4==2 else .24); P.append(c+u*k*cos(a)+s*k*sin(a))
    for sg in (1,-1):
        for i in range(16): l=[P[i],P[(i+1)%16],c+n*r*.26*sg]; k=len(vs); vs+=l if sg<0 else l[::-1]; fs.append((k,k+1,k+2)); cs+=[(1.,.5+(.34 if i%2 else .08),.5)]*2+[(1.,.85,.5)]
    B.put(b,mat,vs,fs,cs,False,rigid(B,b,len(vs)))
