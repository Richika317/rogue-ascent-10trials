# 闇の騎士(第1・第2形態)の共通の道具。絵は色分けと輪郭だけ読む。px = 正面図の画素, z 手前
from plate import *
_pl=polys
def polys(m,box=None,eps=2.0,**k): return _pl(m,box,eps=eps,**k)
CX=512
_M={}
def cl(n,i):
    """金 赤 紫 板(明るい所) 暗 / 絵の地"""
    if (n,i) in _M: return _M[n,i]
    a=view(n,i); b=cv2.bilateralFilter(a,7,30,5); h=cv2.cvtColor(b,cv2.COLOR_RGB2HSV).astype(int); H,S,Vv=h[...,0]*2,h[...,1],h[...,2]; r,g,bl=[b[...,k].astype(int) for k in range(3)]
    bg=(r>232)&(g>228)&(bl>228); red=((H>=325)|(H<=8))&(S>105)&(Vv>60); gold=(r-bl>3)&(Vv>74)&~red&~bg&(S>12); gold=cv2.dilate(cv2.morphologyEx(gold.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8))>0; gold&=~red&~bg; vio=(H>=245)&(H<=300)&(S>90)&(Vv>95)
    _M[n,i]=dict(gold=gold,red=red,vio=vio,lit=(Vv>58)&~gold&~red&~bg&~vio,hi=(Vv>80)&~red&~bg&~vio,dark=Vv<=58,V=Vv,S=S,H=H,bg=bg,sil=sil(n,i)); return _M[n,i]
def reg(*P,sh=(1536,1024)): return pmask(sh,*P)
def mirP(P,cx=CX): return [(2*cx-x,y) for x,y in P][::-1]
def both(*P): return reg(*P,*[mirP(q) for q in P])
def back(sy,oy,cx=512,y0=0):
    """後ろの図の点 → 正面の px"""
    Y=lambda y:(y-oy)/sy+y0; Xx=lambda x:CX-(x-cx)/sy
    return (lambda P:[([(Xx(x),Y(y)) for x,y in O][::-1],[[(Xx(x),Y(y)) for x,y in h][::-1] for h in H_]) for O,H_ in P]),Xx,Y
def W_(B,b): return lambda P:rigid(B,b,len(P))
def fix(B,b,k0):
    B.__dict__.setdefault('nos',set()).update(range(k0,len(B.P)))
    for k in range(k0,len(B.P)): B.WT[k]=rigid(B,B.P[k][0] if b is None else b,len(B.P[k][2]))
from skimage.morphology import skeletonize
def snap(B,k0,body,rad=34,sink=2.5,far=70):
    """体から浮いた飾りを, 体の面までよせる (k0 から後の部品)。まわりのいちばん低い所をそろえるので彫りの高さは残る"""
    from scipy.spatial import cKDTree as T; P0=np.array([tuple(v) for v in B.P[body][2]]); W0=np.asarray(B.WT[body]); ok=W0[:,[i for i,x in enumerate(B.order) if x[:4] in ('armR','armL','fore','hand') or (x[0]=='f' and x[1].isdigit()) or x[:2]=='th']].sum(1)<.02; P0,W0=P0[ok],W0[ok]; t=T(P0); n=0   # 手と腕は相手にしない

    for k in range(k0,len(B.P)):
        q=B.P[k]
        if k in B.__dict__.get('nos',()) or q[1]=='glow' or len(q[2])<8: continue
        v=np.array([tuple(x) for x in q[2]]); d,i=t.query(v,k=6); c=P0[i].mean(1); D=c-v; g=np.linalg.norm(D,axis=1); nb=T(v).query_ball_point(v,rad); lo=np.array([g[j].min() for j in nb]); mv=np.clip(lo-sink-4,0,far)
        if k in B.WT: B.WT[k]=W0[i].mean(1)      # 体と同じ動き方
        if mv.max()<1: continue
        u=D/np.maximum(g,1e-3)[:,None]*mv[:,None]; u=np.array([u[j].mean(0) for j in nb]); B.P[k]=(q[0],q[1],[V(tuple(x)) for x in v+u],*q[3:]); n+=1
    print('よせた部品',n,'/',len(B.P)-k0)
def chisel(B,bone,mat,PL,fn,h=12,bev=10,off=0,back=5,tone=0,step=10,out=(0,0,1),wt=None,ed=-.06,flat=True):
    """角の立った彫り: ふちから, まん中の稜線へまっすぐ上がる面でできた金具や板"""
    for O,H in PL:
        if len(O)<3: continue
        a=np.array(O); x0,y0=np.floor(a.min(0)).astype(int)-3; x1,y1=np.ceil(a.max(0)).astype(int)+3; m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[np.round(a-(x0,y0)).astype(np.int32)],1)
        for q in H: cv2.fillPoly(m,[np.round(np.array(q)-(x0,y0)).astype(np.int32)],0)
        sk=skeletonize(m>0); ys,xs=np.where(sk); D0=cv2.distanceTransform(m,cv2.DIST_L2,5); od=np.argsort(-D0[ys,xs]); g=[]; oc=set()
        for i in od:
            x,y=xs[i],ys[i]
            if D0[y,x]<1.6: continue
            k=(int(x/step*1.35),int(y/step*1.35))
            if k in oc: continue
            oc.add(k); g.append((float(x+x0),float(y+y0)))
        if bev<30:     # 広い板は, ふちの斜面の内側に平らな所を残す
            for x,y in grid(O,step*1.7):
                xi,yi=int(x-x0),int(y-y0)
                if 0<=yi<m.shape[0] and 0<=xi<m.shape[1] and D0[yi,xi]>bev*1.3: g.append((x,y))
        v,F,D,_=tri(O,H,[],step) if not g else tri(O,H,g,step)
        if not F: continue
        P=[];Bk=[]
        for (x,y),d in zip(v,D): p,n=nrm(fn,x,y,out); P.append(p+n*(off+h*min(1,d/bev))); Bk.append(p+n*(off-back*(1 if d>0 else 0)))
        N=len(v); Fr=[]; C=[(1.,.5+tone+(ed if d<=0 else .05),nz(x,y,0,.04)) for (x,y),d in zip(v,D)]
        for t in F: a_,b_,c_=[P[i] for i in t]; q=nrm(fn,*v[t[0]],out)[1]; Fr.append(t if (b_-a_).cross(c_-a_).dot(q)>=0 else t[::-1])
        B.put(bone,mat,P+Bk,Fr+[tuple(N+i for i in t[::-1]) for t in Fr],C+[(1.,.38,.5)]*N,not flat,None if wt is None else np.concatenate([wt(P)]*2)); B.keep.add(len(B.P)-1)
def armor(B,bone,c,R,fn,wt,gold,plate,out=(0,0,1),tf=lambda P:P,h=(6,12),bev=(8,8),amin=(70,60),step=(9,7),red=None,off=(0,3),close=(1,2),hole=(60,40),th=None,back=(6,6)):
    """R の中の絵: 明るい板 → 低い盛り上がり, 金具 → その上の飾り"""
    m=c['lit'] if th is None else (c['V']>th)&~c['gold']&~c['red']&~c['bg']
    if plate:
        chisel(B,bone,plate,tf(polys(m&R&c['sil'],close=close[0]+1,open_=1,amin=amin[0],hole=hole[0],eps=2.6)),fn,h[0],bev[0],off[0],back[0],.02,step[0]*1.5,out,wt)
        chisel(B,bone,plate,tf(polys(c['hi']&~c['gold']&R&c['sil'],close=1,amin=30,hole=30,eps=1.8)),fn,h[0]+2.6,4,off[0],1,.24,step[0]*1.4,out,wt)
    if gold: chisel(B,bone,gold,tf(polys(c['gold']&R,close=close[1]+1,open_=1,amin=amin[1],hole=hole[1],eps=2.)),fn,h[1],bev[1]*1.5,off[1],back[1],0,step[1]*1.3,out,wt)
    if red: relief(B,bone,red,tf(polys(c['red']&R,close=2,amin=50,hole=60)),fn,5,7,1,3,.05,step=8,out=out,wt=wt)
def glowline(B,bone,PL,fn,col,h=2,off=0,step=9,out=(0,0,1),wt=None):
    k=len(B.P); relief(B,bone,'glow',PL,fn,h,3,off,1,step=step,out=out,wt=wt)
    for j in range(k,len(B.P)): q=B.P[j]; B.P[j]=(q[0],q[1],q[2],q[3],[col]*len(q[4]),q[5])
def clay(B,C,mat,h=3.4,tris=52000,tau=8,k=.14): body(B,C,mat,h,tris,tau,None,k)
def ellz(cx,cy,cz,rx,ry,rz): return lambda x,y:V((x,y,cz+rz*sqrt(max(0,1-((x-cx)/rx)**2-((y-cy)/ry)**2))))
def cyl(cxf,rxf,czf,rzf,pw=2,sg=1):
    """縦の筒の面: 中心, 横の太さ, 奥行きの中心, 奥行き"""
    return lambda x,y:V((x,y,czf(y)+sg*rzf(y)*max(0,1-min(1,abs((x-cxf(y))/rxf(y)))**pw)**.5))
def fingers(B,s,sd,mat,pos,L=1.,r=7.5,crv=0):
    """籠手の指: pos=(手首からの指の付け根 x,y,z)"""
    x0,y0,z0=pos; o=lambda a,y,z:(CX+sd*(x0+a),y0+y,z0+z)
    for i,(z,l) in enumerate(((27,1.),(9,1.1),(-9,1.04),(-26,.88)),1):
        a,b,c,d=o(0,0,z),o(-2,36*l*L,z+2),o(-12,66*l*L,z+5),o(-26,92*l*L,z+8)
        for bn,p,q,ra,rb in ((f'f{i}a{s}',a,b,r*1.1,r),(f'f{i}b{s}',b,c,r,r*.86)):
            p,q=V(p),V(q); B.rod(bn,mat,[tuple(p.lerp(q,t)) for t in (0,.12,.5,.84,.96,1)],[(ra*k_,ra*k_*1.05) for k_ in (.9,1.2,1.0,.98,1.12,.8)],.04,8,1)
        B.cone(f'f{i}b{s}',mat,[c,tuple(V(c).lerp(V(d),.55)),d],r*.95,.08,8)
    B.rod('tha'+s,mat,[o(-30,-34,22),o(-42,-8,34)],[(r*1.15,r*1.15),(r,r)],.04,8,2); B.cone('thb'+s,mat,[o(-42,-8,34),o(-46,16,40),o(-42,38,42)],r*.95,.08,8)
def sword(B,name,GP,SC,guardY,bladeY,steel,gold,glow,gem_,gemat,wid=150,side=1,core=(40,.5)):
    """剣: 絵の輪郭から。GP=にぎりの中心(絵の px) → weapon の骨。刃は手前(+z)へのびる"""
    k0=len(B.P); a=cl(name,0); yy=np.arange(1536)[:,None]; xx=np.arange(1024)[None]; cx=GP[0]; w=W_(B,'weapon'); H,S,Vv=a['H'],a['S'],a['V']; SS=np.zeros((1536,1024),np.uint8); _cs,_=cv2.findContours(cv2.morphologyEx(sil(name,0,18).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(SS,[c for c in _cs if cv2.contourArea(c)>3000],-1,1,-1); SS=SS>0
    gl=(((H>=335)|(H<=12)) if glow=='red' else ((H>=258)&(H<=305)))&(S>(130 if glow=='red' else 95))&(Vv>(120 if glow=='red' else 170))
    zf=lambda z,sg:(lambda x,y:V((x,y,sg*z)))
    bl=polys(SS&(yy>bladeY[0])&(yy<bladeY[1])&(abs(xx-cx)<wid),close=4,amin=1500,eps=2.2,hole=99999); bl=[(p,[]) for p,_ in bl]
    gd=[(p,[]) for p,_ in polys(SS&(yy>guardY[0])&(yy<guardY[1]),close=2,amin=400,eps=1.8)]
    for sg in (1,-1):
        o=(0,0,sg); relief(B,'weapon',steel,bl,zf(1,sg),13,core[0],0,2,step=12,out=o,wt=w)
        # 刃の中の暗い芯
        dk=cv2.erode((SS&(yy>bladeY[0]-10)&(yy<bladeY[1]-70)&(abs(xx-cx)<wid)).astype(np.uint8),np.ones((3,3)),iterations=int(core[0]*core[1])); dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)))
        relief(B,'weapon','r_blade',[(p,[]) for p,_ in polys(dk>0,close=3,amin=900,eps=2.4)],zf(12.5,sg),4,8,0,10,step=13,out=o,wt=w)
        gg=polys(gl&(yy>guardY[1]-60)&(yy<bladeY[1]-40)&SS,close=1,amin=26,eps=.9,hole=30); glowline(B,'weapon',gg,zf(16.5,sg),(1.,.10,.16) if glow=='red' else (.62,.16,1.),2.4,0,8,o,w)
        cr=polys(gl&(Vv>232)&(yy>guardY[1]-60)&(yy<bladeY[1]-40),close=1,amin=14,eps=.8,hole=30); glowline(B,'weapon',cr,zf(18.6,sg),(1.,.62,.62) if glow=='red' else (.92,.72,1.),1.2,0,8,o,w)
        relief(B,'weapon','r_dkD',gd,zf(3,sg),9,14,0,3,step=12,out=o,wt=w)
        lit=(Vv>104)&~a['bg']&~gl&SS&(yy>guardY[0])&(yy<guardY[1]); chisel(B,'weapon',gold,polys(lit,close=3,open_=1,amin=80,eps=1.8,hole=60),zf(8,sg),18,18,0,8,0,10,o,w)
        if gem_: gem(B,'weapon',gemat,gem_[0],gem_[1],sg*22,gem_[2],gem_[3],20,o)
    if side:       # 横に出たつばの羽
        s1=cl(name,1); S1=sil(name,1,24); lit=(s1['V']>90)&S1&(yy>guardY[0])&(yy<guardY[1])
        for sg in (1,-1): chisel(B,'weapon',gold,polys(lit,close=3,open_=1,amin=90,eps=1.8,hole=60),lambda x,y,sg=sg:V((cx+sg*3,y,(x-512)*side)),9,12,0,3,0,10,(sg,0,0),w)
    y0,y1=GP[2],GP[3]; B.rod('weapon','r_night',[(cx,y0,0),(cx,(y0+y1)/2,0),(cx,y1,0)],[(19,18),(17,16),(19,18)],.12,12,4)
    n=int((y1-y0)/19)
    for i in range(n): B.rod('weapon','r_dkA',cat([(cx+20.5*cos(t),y0+8+i*19+7*t/6.28,19*sin(t)) for t in [6.28*j/12 for j in range(13)]],12),[(2.7,2.7)]*13,.08,6,1)
    pm=polys(SS&(yy<y0+16),close=2,amin=200,eps=1.4)
    for p,_ in pm:
        yb=[q[1] for q in p]; B.pyr('weapon',gold,p,0,(cx,(min(yb)+max(yb))/2+18,24))
    fix(B,'weapon',k0); WP=B.N['weapon'][1]
    for k in range(k0,len(B.P)): q=B.P[k]; B.P[k]=(q[0],q[1],[V((WP.x+p.z*SC,WP.y+(p.x-cx)*SC,WP.z+(p.y-GP[1])*SC)) for p in q[2]],*q[3:])
    print('剣 刃先',(max(q[1] for O,_ in bl for q in O)-GP[1])*SC/B.S,'柄頭',(GP[1]-10)*SC/B.S)
def fillL(L,m):
    """穴の所の色を, いちばん近い布の色でうめる"""
    from scipy.ndimage import distance_transform_edt as edt
    ix=edt(m,return_distances=False,return_indices=True); r=L[ix[0],ix[1]]; return cv2.medianBlur(np.where(m,r,L).astype(np.uint8),13)
def folds(L,m,tones,cx=512,vy=None,edge=26,seed=0):
    """腕や足にかくれた布: たてに流れるひだの色でうめる。さかい目もひだにそってゆらす (vy=裏地の色が出はじめる高さ,その色)"""
    yy,xx=np.mgrid[0:L.shape[0],0:L.shape[1]].astype(np.float32); u=(xx-cx)/(1+.00055*(yy-300)); f=np.sin(u*.071+seed+.9*np.sin(yy*.0055+u*.01))+.7*np.sin(u*.163+1.3+seed+.6*np.sin(yy*.008))+.35*np.sin(u*.37+yy*.004)
    d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5); T=np.full(L.shape,tones[1],np.uint8); T[f<-.55]=tones[0]; T[f>.95]=tones[2]
    if vy is not None: T[(f>.35)&(yy>vy[0]+90*np.sin(u*.05+2))]=vy[1]; T[(f>1.1)&(yy>vy[0]+150)]=vy[2]
    near=fillL(L,m); k=d<edge*(1+.9*np.sin(u*.21+yy*.013)); return cv2.medianBlur(np.where(m,np.where(k,near,T),L).astype(np.uint8),9)
def chainsF(n): return [n+str(i) for i in (1,2,3,4)]
def cape(B,n,sideM,mFront,LF,mBack,LB,CM,tf,Xb,Yb,CZ,RZ,RXf,RXb,front,inner,backm,top=(430,560),ang=(-78,-140),name='skC'):
    """マント: front=前へ回る布の奥行き(y) / 内側は後ろの布の裏と同じ曲がり"""
    fx=flex(B,[(-78,[f'skC{i}R' for i in (1,2,3,4)]),(-138,[f'skB{i}R' for i in (1,2,3,4)]),(180,chainsF('lcB')),(138,[f'skB{i}L' for i in (1,2,3,4)]),(78,[f'skC{i}L' for i in (1,2,3,4)])],-60,(*top,'chest'))
    wave=lambda o,y:10*sin(o*.052+y*.005)*sst(480,760,y)
    def fin(x,y): o=x-CX; r=min(1,abs(o)/RXb(y)); c=max(0,1-r**2.4)**.75; return V((x,y,CZ(y)-(RZ(y)-36)*c+wave(o,y)*c))
    def ffr(x,y): o=x-CX; r=min(1,abs(o)/RXf(y)); return V((x,y,front(y)*sqrt(max(0,1-(r*.92)**2))*1.0+CZ(y)*(1-sqrt(max(0,1-(r*.92)**2)))+wave(o,y)*.8))
    def fbk(xb,yb):
        y=Yb(yb); x=Xb(xb); o=x-CX; r=min(1,abs(o)/RXb(y)); c=max(0,1-r**2.4)**.75; return V((x,y,CZ(y)-RZ(y)*c+wave(o,y)*c-4))
    mi,mf=mFront
    if mi is not None: card(B,'chest',mi,LF,CM,fin,fx,step=16,es=9,back=backm,amin=2600)
    card(B,'chest',mf,LF,CM,ffr,fx,step=15,es=9,back=inner)
    card(B,'chest',mBack,LB,CM,fbk,fx,out=lambda p:V((p.x-CX,0,p.z+60)),step=16,es=9,back=inner)
    if sideM is not None:      # 横の布: 前のふちと背中の間をうめる
        m1,L1,zo=sideM; m1=m1.copy(); xs=np.arange(m1.shape[1])
        for y in range(m1.shape[0]): m1[y]&=(zo-xs)>CZ(y)-.74*RZ(y)
        for sd in (-1,1):
            def fs(x,y,sd=sd):
                z=zo-x; k=min(1,max(0,(CZ(y)-z)/RZ(y))); c=max(0,1-k**1.33)**(1/2.4); return V((CX+sd*(RXb(y)*c*.88-4+8*sin(z*.06+y*.004)),y,z))
            card(B,'chest',m1,L1,CM,fs,fx,out=(sd,0,0),step=16,es=9,back=backm)
    return fx,fin,ffr,fbk
def tuft(B,bone,mat,p,d,n,l,w,tone,wt,curl=0,drop=.35):
    """毛の房: 先がとがって垂れる, まん中に筋のある葉の形"""
    p,d,n=V(p),V(d).normalized(),V(n).normalized(); a=d.cross(n); a=a.normalized() if a.length>.05 else V((1,0,0)); n=a.cross(d); n=n if n.dot(V((p.x-CX,0,p.z+55)))>=0 else -n; vs=[];cs=[];fs=[]
    for t,k in ((-.1,.55),(.15,.95),(.42,1.),(.70,.62),(.88,.26),(1.,0)):
        c=p+d*l*t+V((0,1,0))*(l*drop*t*t)+a*(curl*l*t*t)+n*(l*.16*sin(pi*min(1,max(0,t))))
        for u,h in ((-1,0),(-.45,.40),(0,.52),(.45,.40),(1,0)): vs.append(c+a*(w*k*u+.15*u)+n*(w*k*h)); cs.append((1.,.5+tone-.10*(1-t)+.10*t-(.07 if abs(u)==1 else 0)+(.05 if u==0 else 0),.5))
    m=5
    for i in range(5):
        for j in range(4): q=(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j); fs.append(q)
    x=(vs[1]-vs[0]).cross(vs[5]-vs[0]); fs=fs if x.dot(n)>0 else [f[::-1] for f in fs]; N=len(vs); B.put(bone,mat,vs+[v-n*1.5 for v in vs],fs+[tuple(N+i for i in f[::-1]) for f in fs],cs+[(1.,c[1]-.12,.5) for c in cs],True,np.repeat(wt[None],2*N,0)); B.keep.add(len(B.P)-1)
def blade_horn(B,b,mat,c,R,z,wt,h=24,bev=26,lean=0):
    """正面の絵の輪郭から, 前後に厚みのある角"""
    P=[(p,[]) for p,_ in polys(c['sil']&R,close=3,open_=1,amin=300,eps=1.5)]
    for sg in (1,-1): chisel(B,b,mat,P,lambda x,y,sg=sg:V((x,y,z+lean*(300-y)+sg*.5)),h,bev,0,1,.0,11,(0,0,sg),wt)
def collar(B,mat,cy,rows,seed=5,tone=None,L=1.):
    """肩の毛皮: rows=[(角度の範囲(0=前), 首からの半径x, 半径z, 高さ関数, 長さ, 本数, 明るさ, 垂れ)]"""
    rg=random.Random(seed); ix={n:i for i,n in enumerate(B.order)}; E=np.eye(len(B.order))
    for a0,a1,rx,rz,yf,l,n,tn,dn,w in rows:
        P=[];Wt=[]
        for i in range(n):
            for sd in (-1,1):
                d=a0+(a1-a0)*(i+rg.random())/n; a=radians(d)*sd; p=V((CX+sin(a)*rx,yf(d)+rg.uniform(-8,8),-55+cos(a)*rz)); e=V((sin(a),0,cos(a))); dr=e*(1-abs(dn)*.55)+V((0,dn,0))+V((rg.uniform(-.25,.25),rg.uniform(-.2,.2),rg.uniform(-.2,.2))); P.append((tuple(p),tuple(dr),tuple(e*.8+V((0,-.7,0))),rg.uniform(.75,1.3))); s='R' if sd<0 else 'L'; u=sst(110,230,abs(p.x-CX))*.55; Wt.append(E[ix['chest']]*(1-u)+E[ix['clav'+s]]*u)
        [tuft(B,'chest',mat,p,d,nn,l*L*q*(.62+.38*sst(30,95,abs(degrees(atan2(p[0]-CX,p[2]+55))))),w*rg.uniform(.8,1.25),tn+rg.uniform(-.09,.09),wt_,rg.uniform(-.22,.22)) for (p,d,nn,q),wt_ in zip(P,Wt)]
