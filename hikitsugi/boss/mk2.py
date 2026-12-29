# 魔王の影 第2形態(白い鎧): 頭・髪・翼は hd2.py。鎧は絵の線を 1枚ずつ読んだ板。px=正面図の画素
from mkc import *
import pickle
from scipy.spatial import ConvexHull
X=512; SOLE=1503; B=Boss3(236,X,SOLE); HD=pickle.load(open('/tmp/w/hd2.pkl','rb'))
WH,GD,CW,CV,BK,HN,GM='r_mkW','r_mkG','r_mkC','r_mkV','r_mkK','r_mkH','r_gemV'
SHO,ELB,WRI=(114,446,-34),(168,606,-52),(219,752,-38)
BN=[('hips',None,(X,720,4)),('belly','hips',(X,610,6)),('chest','belly',(X,510,4)),('neck','chest',(X,388,-10)),('head','neck',(X,352,-4)),('halo','head',(X,150,-30))]
for s,g in (('R',-1),('L',1)):
    q=lambda o,y,z,g=g:(X+o*g,y,z)
    BN+=[('clav'+s,'chest',q(44,420,-8)),('arm'+s,'clav'+s,q(*SHO)),('fore'+s,'arm'+s,q(*ELB)),('hand'+s,'fore'+s,q(*WRI)),
     *[(f'f{i}a{s}','hand'+s,q(246,816,z-40)) for i,z in ((1,25),(2,8),(3,-9),(4,-25))],*[(f'f{i}b{s}',f'f{i}a{s}',q(249,850,z-38)) for i,z in ((1,25),(2,8),(3,-9),(4,-25))],('tha'+s,'hand'+s,q(222,782,-14)),('thb'+s,'tha'+s,q(216,808,-2)),
     ('leg'+s,'hips',q(54,772,4)),('shin'+s,'leg'+s,q(86,1030,10)),('foot'+s,'shin'+s,q(112,1362,-22)),('toe'+s,'foot'+s,q(122,1462,46)),
     *[(f'sF{i}{s}','hips' if i==1 else f'sF{i-1}{s}',q(*p)) for i,p in ((1,(86,712,64)),(2,(130,860,96)),(3,(160,980,122)),(4,(176,1100,146)))],
     *[(f'sS{i}{s}','hips' if i==1 else f'sS{i-1}{s}',q(*p)) for i,p in ((1,(130,730,-6)),(2,(210,900,-30)),(3,(280,1050,-64)),(4,(330,1200,-96)))],
     *[(f'sB{i}{s}','hips' if i==1 else f'sB{i-1}{s}',q(*p)) for i,p in ((1,(110,740,-62)),(2,(160,930,-120)),(3,(200,1110,-180)),(4,(220,1290,-220)))],
     *[(f'st{i}{s}','chest' if i==1 else f'st{i-1}{s}',q(*p)) for i,p in ((1,(98,456,40)),(2,(98,560,46)),(3,(112,640,44)))]]
BN+=[(f'tF{i}','hips' if i==1 else f'tF{i-1}',(X,y,z)) for i,y,z in ((1,730,84),(2,820,92),(3,900,96))]+[(f'tB{i}','hips' if i==1 else f'tB{i-1}',(X,y,z)) for i,y,z in ((1,730,-66),(2,870,-130),(3,1010,-240))]
for b,p,c in BN: B.bone(b,p,c)
for n in HD['order']:
    if n not in B.N and n[:2] in ('hs','hr','hb','wA','wB','wC'): B.bone(n,HD['N'][n][0],HD['N'][n][1])
ix={n:i for i,n in enumerate(B.order)}; EY=np.eye(len(B.order)); w1=lambda b:W_(B,b)
NW=__import__('os').environ.get('NW')
for bo,mt,vs,fs,cs,sm,W,kp,wg in HD['P']:       # 頭・髪・翼を写す
    if wg and NW: continue
    k=np.zeros((len(vs),len(B.order)))
    if W is None: k[:,ix[bo]]=1
    else:
        for j,n in enumerate(HD['order']): k[:,ix.get(n,ix['chest'])]+=W[:,j]
    B.put(bo,mt,[V(p) for p in vs],fs,cs,sm,k); B.keep.add(len(B.P)-1)
KB=len(B.P); C_=lambda n:tuple(n)
def tri_flat(bone,mat,P,tone=0,wt=None):      # とがった多面体
    A=np.array([tuple(p) for p in P],float); H=ConvexHull(A); vs=[];fs=[];cs=[]
    for s_,e in zip(H.simplices,H.equations):
        a,d,f=A[s_]; t=(a,d,f) if np.dot(np.cross(d-a,f-a),e[:3])>0 else (a,f,d); k=len(vs); vs+=[V(p) for p in t]; fs.append((k,k+1,k+2)); cs+=[(1.,.52+tone,.5)]*3
    B.put(bone,mat,vs,fs,cs,False,wt(vs) if wt else rigid(B,bone,len(vs))); B.keep.add(len(B.P)-1)
def spk(bone,a,b,w,d=None,mat=GD,n=(0,0,1),mid=.18,tone=0,wt=None):      # ひし形の断面の とげ
    a,b=V(a),V(b); t=(b-a).normalized(); n=V(n); n=(n-t*n.dot(t)).normalized(); s=t.cross(n); d=d or w*.6; m=a.lerp(b,mid); tri_flat(bone,mat,[a,m+s*w,m-s*w,m+n*d,m-n*d,b],tone,wt)
def star(bone,c,R,n,up=(0,-1,0),w=.24,d=9,mat=GD,wt=None):      # 四方に のびる星。R=上右下左の長さ
    c=V(c); n=V(n).normalized(); u=V(up); u=(u-n*u.dot(n)).normalized(); r=u.cross(n)*-1; D=[u,r,-u,-r]; Q=[c+D[i]*R[i] for i in range(4)]; J=[c+(D[i]+D[(i+1)%4])*(min(R[i],R[(i+1)%4])*w) for i in range(4)]; tp,bt=c+n*d,c-n*d*.6; vs=[];fs=[];cs=[]
    for i in range(4):
        for a,b in ((Q[i],J[i]),(J[i],Q[(i+1)%4])):
            for t in ((tp,a,b),(bt,b,a)):
                g=1 if (t[1]-t[0]).cross(t[2]-t[0]).dot(n if t[0] is tp else -n)>0 else -1; t=t if g>0 else (t[0],t[2],t[1]); k=len(vs); vs+=[V(p) for p in t]; fs.append((k,k+1,k+2)); cs+=[(1.,.52,.5)]*3
    B.put(bone,mat,vs,fs,cs,False,wt(vs) if wt else rigid(B,bone,len(vs))); B.keep.add(len(B.P)-1)
def glr(bone,P,fn,w,wt=None,mat=GD,sd=-1,k=2.,seg=None):       # 面をはう 金の線
    Q=cat([(x,y,0) for x,y in P],seg or max(6,len(P)*4)); m=len(Q); L=[fn((p.x if sd<0 else 2*X-p.x),p.y) for p in Q]; o=[V((0,0,1)) if len(q_:=(p,))==0 else p for p in L]
    B.rod(bone,mat,[tuple(p+V((0,0,k if p.z>=-20 else -k))) for p in o],[(max(.5,w*I(i/(m-1),[0,.15,.5,.85,1],[.3,.9,1.,.8,.15])),)*2 for i in range(m)],.05,5,1); B.WT[len(B.P)-1]=wt(B.P[-1][2]) if wt else rigid(B,bone,len(B.P[-1][2]))
def blade(B,bone,mat,O,H,fn,h,bev,off,back,tone,step,out,wt,ed=.2,rd=.26,lw=2.4,crease=24):
    """平らな面と くっきりした稜線の板 (面は稜線で分ける)"""
    a=np.array(O); K=3; x0,y0=np.floor(a.min(0)).astype(int)-3; x1,y1=np.ceil(a.max(0)).astype(int)+3; m=np.zeros(((y1-y0)*K,(x1-x0)*K),np.uint8); f=lambda P:[np.round((np.array(P)-(x0,y0))*K).astype(np.int32)]
    cv2.fillPoly(m,f(O),1); [cv2.fillPoly(m,f(q),0) for q in H]; D0=cv2.distanceTransform(m,cv2.DIST_L2,5)/K; mx=float(D0.max()); full=mat==GD or bev>=mx*.8; bev=mx*1.02 if full else bev
    sk=skeletonize(m>0)&(D0>min(3.,mx*.35)); n_,lb,st,_=cv2.connectedComponentsWithStats(sk.astype(np.uint8),connectivity=8); sk=sk&np.isin(lb,[k for k in range(1,n_) if st[k,4]>10]); 
    ys,xs=np.where(sk); od=np.argsort(-D0[ys,xs]); g=[]; oc=np.zeros_like(m)
    for i in od:
        if oc[ys[i],xs[i]] or (not full and D0[ys[i],xs[i]]>bev*1.05): continue
        cv2.circle(oc,(int(xs[i]),int(ys[i])),int(step*K*.9),1,-1); g.append((float(xs[i]/K+x0),float(ys[i]/K+y0)))
    if not full:
        for c in cv2.findContours((D0>bev).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
            if len(c)>12: g+=[(float(p[0][0]/K+x0),float(p[0][1]/K+y0)) for p in c[::int(step*K*.9)]]
        g+=[p for p in grid(O,step*1.5) if 0<=int((p[1]-y0)*K)<m.shape[0] and 0<=int((p[0]-x0)*K)<m.shape[1] and D0[int((p[1]-y0)*K),int((p[0]-x0)*K)]>bev+3]
    v,F,D,_=tri(O,H,g,step)
    if not F: return
    P=[];Bk=[]
    for (x,y),d in zip(v,D): p,n=nrm(fn,x,y,out); P.append(p+n*(off+h*min(1,d/bev))); Bk.append(p+n*(off-back*(1 if d>0 else 0)))
    Fr=[]
    for t in F: a_,b_,c_=[P[i] for i in t]; nq=nrm(fn,*v[t[0]],out)[1]; Fr.append(tuple(t) if (b_-a_).cross(c_-a_).dot(nq)>=0 else tuple(t[::-1]))
    N=[(P[t[1]]-P[t[0]]).cross(P[t[2]]-P[t[0]]) for t in Fr]; Nn=[n.normalized() if n.length>1e-9 else n for n in N]; up_=list(range(len(Fr))); E={}
    def fd_(i):
        while up_[i]!=i: up_[i]=up_[up_[i]]; i=up_[i]
        return i
    for i,t in enumerate(Fr):
        for j in range(3): E.setdefault(tuple(sorted((t[j],t[(j+1)%3]))),[]).append(i)
    cc=cos(radians(crease))
    for L in E.values():
        if len(L)==2 and (Nn[L[0]].dot(Nn[L[1]])>cc or min(N[L[0]].length,N[L[1]].length)<3): up_[fd_(L[0])]=fd_(L[1])
    ix={}; V2=[];C2=[];F2=[]
    for i,t in enumerate(Fr):
        q=[]
        for k in t:
            y_=(k,fd_(i))
            if y_ not in ix: ix[y_]=len(V2); V2.append(P[k]); C2.append((1.,.5+tone+(ed if D[k]<=0 else .03),.5))
            q.append(ix[y_])
        F2.append(tuple(q))
    B.put(bone,mat,V2,F2,C2,True,None if wt is None else wt(V2)); B.keep.add(len(B.P)-1)
    B.put(bone,mat,Bk,[t[::-1] for t in Fr],[(1.,.36,.5)]*len(v),True,None if wt is None else wt(P)); B.keep.add(len(B.P)-1)
import mkc; mkc.blade=blade
# ==== 体(黒い服) ====
rx=lambda y:I(y,[380,440,500,560,605,680,760,860],[74,104,92,74,66,82,96,102]); rz=lambda y:I(y,[380,440,500,560,620,720,850],[46,66,80,66,60,58,62]); cz=lambda y:I(y,[380,450,560,700],[-8,2,6,4])
C=Clay(X); C.ell('chest',(0,480,2),(94,76,66),m=0,k=20); C.ell('chest',(44,476,34),(46,46,34),k=22); C.ell('chest',(0,424,-14),(92,42,46),m=0,k=22); C.ell('belly',(0,585,6),(66,84,56),m=0,k=24); C.ell('hips',(0,712,2),(80,66,54),m=0,k=24)
C.cap('neck',(0,430,-14),(0,350,-6),27,25,m=0,k=12); C.cap('clav*',(40,424,-14),(112,442,-34),34,40,k=18)
C.cap('leg*',(52,784,2),(80,1000,14),49,40,k=18); C.ell('shin*',(86,1032,18),(37,42,38),k=12); C.cap('shin*',(88,1060,0),(110,1350,-24),38,25,k=14); C.ell('shin*',(94,1130,-14),(39,86,42),k=16)
C.cap('foot*',(112,1350,-24),(114,1430,-22),27,28,k=10); C.cap('foot*',(114,1440,-26),(122,1470,30),24,24,k=10)
C.cap('arm*',SHO,ELB,27,23,k=14); C.ell('arm*',ELB,(23,24,24),k=10); C.cap('fore*',ELB,WRI,22,16,k=12); C.ell("hand*",(234,786,-36),(15,36,27),k=10)
clay(B,C,BK,3.2,46000); BD=len(B.P)-1
tw=lambda P:B.cw(['chest','belly','hips'],[float(np.interp(p.y,[500,570,620,690],[0,1,1,2])) for p in P]); fT0=cyl(lambda y:X,rx,cz,rz,2.4)
bst=lambda x,y:20*exp(-(((abs(x-X)-40)/34)**2+((y-502)/(40 if y<502 else 30))**2)); fT=lambda x,y:fT0(x,y)+V((0,0,bst(x,y)+6*sst(700,560,y)*0))
up=lambda d,f=fT:(lambda x,y:f(x,y)+V((0,0,d))); W=dict(wt=tw)
BR=[(512,472),(504,455),(490,447),(476,446),(462,452),(452,466),(446,484),(450,500),(462,512),(474,530),(482,555),(488,572),(500,590),(512,604)]
plt8(B,'chest',WH,mirh(BR),lambda x,y:fT(x,y),9,9,3,14,ed=.06,**W)
spk('chest',(512,468,fT(X,470).z+15),(512,622,fT(X,600).z+8),3.4,4,mid=.35,wt=tw)
for sd in (-1,1):
    plt8(B,'chest',GD,[(427,488),(431,474),(444,455),(460,441),(480,433),(498,434),(506,450),(512,476),(512,494),(505,478),(497,458),(486,447),(473,445),(458,452),(446,464),(437,478)],up(8),9,7,0,12,sd=sd,**W)
    for P,w in (([(455,466),(467,464),(480,472),(491,478),(494,494),(488,486),(478,482)],2.6),([(470,478),(473,492),(470,506),(478,516),(484,530),(486,552),(496,564),(506,584)],2.6),([(449,484),(454,497),(463,512)],2.2),([(484,530),(478,540),(474,530)],1.8),([(491,500),(486,494)],1.6),([(504,500),(503,520),(507,545),(505,570)],1.8)): glr('chest',P,up(11.5),w,tw,sd=sd)
    plt8(B,'chest',WH,[(462,430),(468,416),(478,406),(490,402),(503,402),(494,414),(486,428),(476,434)],up(6),7,8,0,10,sd=sd,**W); gemP(B,'chest',X+sd*29,410,fT(X+sd*29,410).z+8,12,9,6,mat=GM); glr('chest',[(460,428),(468,414),(480,403),(496,398)],up(13),2.2,tw,sd=sd)
gz=lambda y:fT(X,y).z
plt8(B,'chest',GD,mirh([(512,391),(503,402),(494,414),(484,430),(494,434),(502,447),(508,464),(512,482)]),up(10),9,9,0,16,**W); gem(B,'chest',GM,X,432,gz(432)+17,24,36,12,(0,-.30,1)); fix(B,'chest',len(B.P)-1)
gem(B,'belly',GM,X,636,gz(636)+10,14,13,8); spk('belly',(X,640,gz(650)+6),(X,678,gz(670)+6),11,8,mid=.3); spk('belly',(X,634,gz(630)+6),(X,612,gz(612)+6),12,7,mid=.3); fix(B,'belly',len(B.P)-1)
for sd in (-1,1): spk('chest',(X+sd*14,404,gz(410)+16),(X+sd*18,384,gz(410)+6),4.5); spk('chest',(X+sd*26,404,gz(410)+12),(X+sd*37,383,gz(410)-2),4.5)
spk('chest',(X,398,gz(400)+18),(X,374,gz(400)+10),6)
# えり
for sd in (-1,1):
    def col(u,v,sd=sd): a=radians(14+150*u); r=I(v,[0,1],[50,33]); y=I(v,[0,1],[414,I(u,[0,.25,.6,1],[372,356,352,350])]); return V((X+sd*sin(a)*r,y,-8+cos(a)*r*.92)),V((sd*sin(a),-.2,cos(a)))
    B.sheet('neck',BK,col,18,6,4,.08,2,-.1,True); B.WT[len(B.P)-1]=np.stack([EY[ix['chest']]*t+EY[ix['neck']]*(1-t) for t in [sst(372,412,p.y) for p in B.P[-1][2]]]); K=[col(u,1)[0] for u in np.linspace(0,1,14)]; B.rod('neck',GD,[tuple(p) for p in K],[(1.8,1.8)]*14,.05,5,1); fix(B,'neck',len(B.P)-1)
    K=[col(.0,v)[0] for v in np.linspace(0,1,6)]; B.rod('neck',GD,[tuple(p) for p in K],[(1.8,1.8)]*6,.05,5,1); fix(B,'neck',len(B.P)-1)
# ==== 背中の鎧 ====
fbt=lambda x,y:V((x,y,cz(y)-(rz(y)+4)*max(0,1-min(1,abs((x-X)/(rx(y)+4)))**2.4)**.5)); Kb=dict(out=(0,0,-1),wt=tw); bu=lambda d:(lambda x,y:fbt(x,y)-V((0,0,d)))
for sd in (-1,1):
    plt8(B,'chest',WH,[(511,425),(478,432),(442,460),(430,500),(438,545),(444,590),(444,640),(452,690),(511,712)],bu(2),7,20,0,8,sd=sd,ed=.10,**Kb)
    for P,w in (([(505,520),(490,505),(478,488),(474,474)],2.4),([(504,560),(486,545),(470,532),(458,512)],2.4),([(504,610),(488,596),(484,575),(468,555),(452,548)],2.4),([(505,640),(488,634),(478,620),(476,600)],2.6),([(500,650),(484,648),(470,660),(462,640)],2.4),([(504,672),(492,666),(488,682)],2.2)): glr('chest',P,bu(9),w,tw,sd=sd)
for i in range(9): y=424+i*33; spk('chest',(X,y-8,fbt(X,y).z-9),(X,y+38,fbt(X,min(700,y+38)).z-9),6 if i else 13,7,n=(0,0,-1),mid=.3,wt=tw)
for i in range(4): y=600+i*24; [spk('belly',(X+sd*2,y,fbt(X,y).z-11),(X+sd*(26-3*i),y-10,fbt(X,y).z-6),4,n=(0,0,-1),wt=tw) for sd in (-1,1)]
# ==== 腰の金具 ====
hw=lambda P:rigid(B,'hips',len(P)); hrx=lambda y:I(y,[560,620,680,740,800],[92,98,150,176,186]); hrz=lambda y:I(y,[560,620,680,740,800,960],[70,72,72,70,72,84])
fH=lambda x,y:V((x,y,4+hrz(y)*max(0,1-min(1,abs(x-X)/hrx(y))**2.2)**.55)); ho=lambda d:(lambda x,y:fH(x,y)+V((0,0,d))); Kh=dict(wt=hw)
H1=[(348,693),(370,692),(395,682),(420,666),(438,659),(453,659),(468,667),(485,684),(500,706),(512,738),(512,776),(500,746),(485,713),(468,692),(450,680),(430,682),(410,692),(392,702),(370,704)]
H2=[(417,573),(432,590),(445,612),(450,622),(444,642),(434,660),(422,668),(427,640),(427,610),(423,590)]; H3=[(453,564),(468,575),(482,590),(490,605),(499,612),(488,622),(478,634),(476,647),(490,684),(477,670),(462,650),(453,632),(452,618),(463,622),(468,608),(466,592),(456,588)]
H4=[(452,640),(456,626),(470,614),(486,612),(488,622),(477,642),(486,672),(470,666),(454,657),(440,660),(442,646)]
for sd in (-1,1):
    plt8(B,'hips',BK,[(512,600),(470,590),(432,600),(415,640),(400,690),(430,735),(512,770)],ho(-6),5,18,0,6,sd=sd,ed=0,**Kh); plt8(B,'hips',WH,H4,ho(8),9,9,0,12,sd=sd,**Kh); plt8(B,'hips',GD,H3,ho(12),10,8,0,12,sd=sd,**Kh); plt8(B,'hips',GD,H2,ho(12),11,8,0,13,sd=sd,**Kh); plt8(B,'hips',GD,H1,ho(12),13,10,0,12,sd=sd,**Kh)
    k=len(B.P); p=fH(X+sd*52,602); gem(B,'hips',GM,X+sd*52,600,p.z+8,14,17,8,(sd*.3,0,1)); p=fH(X+sd*100,650); gem(B,'hips',GM,X+sd*99,646,p.z+3,13,34,8,(sd*.8,0,1)); fix(B,'hips',k)
    # 横と うしろの帯
    fs=lambda z,y,sd=sd:V((X+sd*hrx(y)*max(0,1-min(1,abs((z-4)/(hrz(y)+3)))**2.2)**.5,y,z))
    for yy,w in ((690,5),(700,3)): Q=[V((X+sd*sin(a)*hrx(yy)*1.02,yy-26*sin(a)**2+(4 if yy>695 else 0),4+cos(a)*(hrz(yy)+(16 if a<1.6 else 6)))) for a in np.linspace(.95,pi-.1,26)]; B.rod('hips',GD,[tuple(q) for q in Q],[(w,w*.8)]*26,.03,5,1); fix(B,'hips',len(B.P)-1)
    for a,l in ((1.2,34),(1.9,30),(2.4,34)): p=V((X+sd*sin(a)*hrx(688)*1.03,688-26*sin(a)**2,4+cos(a)*(hrz(688)+8))); star('hips',p,(l*.8,l*.7,l,l*.7),(sd*sin(a),0,cos(a)),d=9)
# ==== 布 ====
yy_,xx_=np.mgrid[0:1536,0:1024]
CMc={1:(CW,.0),2:(GD,.0),3:(CV,.0),4:(BK,.0)}; I_=(CV,-.02)
from mathutils.geometry import delaunay_2d_cdt
def card(B,bone,m,L,mats,fn,wt,out=(0,0,1),step=15,es=8,back=None,th=2.5,tone=None,amin=20,eps=.8):
    L=np.where(m>0,L,0).astype(np.uint8); PT=[];E=[]
    def ad(c,cl):
        c=cv2.approxPolyDP(c,eps,True)[:,0].astype(float); n=len(c)
        if n<3: return
        q=[]
        for i in range(n):
            a,b=c[i],c[(i+1)%n]; k=max(1,int(np.hypot(*(b-a))/es)); q+=[a+(b-a)*j/k for j in range(k)]
        k0=len(PT); PT.extend(q); E.extend((k0+i,k0+(i+1)%len(q)) for i in range(len(q)))
    M=(L>0).astype(np.uint8)
    for c in cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c)>amin: ad(c,0)
    ks,kn=np.unique(L[L>0],return_counts=True)
    for k in [k for k in ks if k!=ks[kn.argmax()]]:
        for c in cv2.findContours((L==k).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[0]:
            if cv2.contourArea(c)>amin: ad(c,k)
    ys,xs=np.where(M); D=cv2.distanceTransform(M,cv2.DIST_L2,5); 
    for y in np.arange(ys.min(),ys.max(),step*.87):
        for x in np.arange(xs.min()+(step/2 if int((y-ys.min())/(step*.87)+.5)%2 else 0),xs.max(),step):
            if D[int(y),int(x)]>step*.35: PT.append(np.array([x,y]))
    if len(PT)<3: return
    r=delaunay_2d_cdt([V((float(a),float(b))) for a,b in PT],E,[],0,.9); v=[tuple(p) for p in r[0]]; F=[]
    for f in r[2]:
        for i in range(1,len(f)-1):
            t=(f[0],f[i],f[i+1]); c=[int(round(sum(v[k][j] for k in t)/3)) for j in (0,1)]; ar=abs((v[t[1]][0]-v[t[0]][0])*(v[t[2]][1]-v[t[0]][1])-(v[t[2]][0]-v[t[0]][0])*(v[t[1]][1]-v[t[0]][1]))
            if ar<.05: continue
            l=int(L[min(1535,c[1]),min(1023,c[0])])
            if l==0 and ar<12:
                w_=L[max(0,c[1]-1):c[1]+2,max(0,c[0]-1):c[0]+2].ravel(); w_=w_[w_>0]; l=int(np.bincount(w_).argmax()) if len(w_)>4 else 0
            if l: F.append((t,l))
    q=[nrm(fn,x,y,out) for x,y in v]; w=wt([p for p,_ in q]); by={}; A=[]
    for t,l in F:
        a,b,c=[q[i][0] for i in t]; t=t if (b-a).cross(c-a).dot(q[t[0]][1])>=0 else t[::-1]; by.setdefault(l,[]).append(t); A.append(t)
    def emit(mat,T,o,rv,tn):
        ids=sorted({i for t in T for i in t}); ix={i:j for j,i in enumerate(ids)}
        B.put(bone,mat,[q[i][0]+q[i][1]*o for i in ids],[tuple(ix[i] for i in (t[::-1] if rv else t)) for t in T],[(1.,.5+tn+(tone(*v[i],mat) if tone and not rv and mat!=GD else 0),nz(v[i][0],v[i][1],0,.03)) for i in ids],True,w[ids]); B.keep.add(len(B.P)-1)
    for l,T in by.items(): emit(mats[l][0],T,0,False,mats[l][1])
    if back: emit(back[0],A,-th,True,back[1])
def cloth(bone,O,G,fn,wt,sd,inner=I_,tone=None,step=13,out=(0,0,1),base=1,G3=(),ura=0):
    M=lambda P:(lambda q:q if sd<0 else mirP(q))(crv(P,4,46)); m=reg(M(O)); L=np.full((1536,1024),base,np.uint8)
    for g in G: L[reg(M(g))]=2
    for g in G3: L[reg(M(g))]=3
    card(B,bone,m,L,CMc,fn,wt,step=step,es=7,back=inner,tone=tone or (lambda x,y,m_:0),out=out,amin=20)
    if ura: card(B,bone,m,L,CMc,lambda x,y:fn(x,y)-V((0,0,5)),wt,step=step,es=7,back=inner,tone=tone or (lambda x,y,m_:0),out=(0,0,-1),amin=20)
def chn(n,s,ys): return lambda P:B.cw([f'{n}{i}{s}' for i in range(1,len(ys)+1)],[float(np.interp(p.y,ys,range(len(ys)))) for p in P])
O=lambda x:abs(x-X)
fd=lambda k,ph,a=.10:(lambda x,y,m:a*sin(O(x)*k+y*.012+ph)*sst(740,960,y))
for sd,s in ((-1,'R'),(1,'L')):
    # 肩から たれる帯
    fS=lambda x,y,sd=sd:V((x,y,I(y,[424,460,520,600,690],[34,46,58,52,46])-max(0,O(x)-84)**1.15*.78-max(0,84-O(x))*.1+3*sin(O(x)*.12)))
    cloth('st1'+s,[(404,422),(430,422),(430,500),(434,524),(440,544),(420,553),(412,572),(406,620),(402,650),(399,688),(384,680),(379,640),(374,615),(366,598),(384,585),(396,550),(403,500)],[[(440,532),(443,546),(421,556),(412,580),(410,568),(416,550),(428,540)],[(364,597),(384,583),(381,602),(384,645),(381,660),(378,632),(372,612)]],fS,chn('st',s,[460,560,650]),sd,inner=(BK,0),step=11)
    # 前の布: 上の段と 折れた 下の段
    zf=lambda y:I(y,[690,760,840,900,960,1060,1215],[66,96,130,150,176,186,204]); fF=lambda x,y,k=0:V((x,y,zf(y)-(O(x)/250)**2*84-(max(0,O(x)-40)/110)**2*22*(1-sst(740,940,y))-k+8*sin(O(x)*.05+.6)*sst(760,1000,y))); wF=chn('sF',s,[740,870,990,1110])
    cloth('sF1'+s,[(470,694),(440,684),(405,700),(385,735),(350,800),(330,870),(312,925),(300,958),(320,943),(355,926),(399,915),(408,880),(425,810),(445,752)],[[(399,892),(399,916),(355,927),(320,944),(299,960),(316,935),(350,908),(376,898)],[(470,694),(456,726),(430,752),(392,782),(350,815),(324,842),(330,822),(362,785),(405,750),(420,738),(424,706),(446,704)]],lambda x,y:fF(x,y)+V((0,0,10)),wF,sd,inner=(CW,-.24),tone=fd(.055,.4))
    cloth('sF2'+s,[(400,900),(390,1000),(387,1217),(355,1160),(320,1110),(285,1084),(257,1086),(272,1056),(296,1010),(322,958),(340,900)],[[(388,1130),(387,1219),(355,1162),(318,1110),(285,1085),(256,1087),(272,1062),(295,1060),(322,1072),(350,1100),(372,1140)],[(330,985),(338,1015),(352,1040),(368,1060),(370,1085),(388,1130),(388,1165),(366,1140),(355,1100),(342,1080),(354,1068),(354,1050),(338,1022),(332,1005)]],fF,wF,sd,inner=(CW,-.24),tone=fd(.06,1.3))
    # 内がわの 紫の布
    fP=lambda x,y:V((x,y,I(y,[720,900,1100,1360],[10,-10,-46,-96])-((O(x)-180)/90)**2*14+9*sin(O(x)*.075+y*.006)*sst(800,1000,y)))
    cloth('sB1'+s,[(440,740),(395,740),(330,830),(300,920),(280,1100),(270,1257),(300,1268),(320,1286),(334,1322),(352,1358),(362,1300),(376,1200),(392,1040),(410,880)],[],fP,chn('sB',s,[760,930,1110,1290]),sd,base=3,inner=(CV,-.10),tone=fd(.085,.2,.16))
    # 横の布(短い) と 紫のすそ
    fA=lambda x,y,k=0:V((x,y,I(y,[700,860,1000,1080],[2,-18,-38,-60])-k+7*sin(O(x)*.05))); wS=chn('sS',s,[740,900,1050,1200])
    cloth('sS1'+s,[(400,700),(362,712),(320,770),(262,866),(232,912),(198,980),(172,1030),(152,1081),(176,1052),(210,1026),(234,1012),(262,985),(290,930),(330,840),(385,760)],[[(290,880),(276,915),(250,940),(222,962),(196,990),(174,1025),(151,1083),(176,1044),(200,1010),(228,984),(256,958),(276,925),(296,892)]],lambda x,y:fA(x,y,-6),wS,sd,ura=1,inner=(CW,-.2),tone=fd(.05,.9),G3=[[(276,925),(256,958),(228,984),(200,1010),(176,1044),(165,1060),(210,1030),(262,990),(296,930)]])
    fA2=lambda x,y:V((x,y,I(y,[720,960,1160,1370],[-4,-44,-80,-124])+8*sin(O(x)*.06+1)))
    cloth('sS1'+s,[(390,730),(330,790),(275,900),(240,980),(205,1090),(172,1160),(150,1235),(140,1290),(144,1330),(155,1371),(164,1290),(188,1225),(220,1165),(252,1120),(290,1010),(340,880)],[[(300,880),(276,935),(262,1010),(256,1080),(250,1128),(262,1090),(272,1010),(288,940),(306,900)],[(200,1140),(184,1165),(168,1190),(165,1230),(152,1290),(150,1330),(155,1373),(166,1285),(188,1215),(208,1160),(214,1110)],[(150,1235),(140,1290),(144,1330),(155,1372),(146,1320),(148,1275),(156,1235)]],fA2,wS,sd,ura=1,inner=(CW,-.2),tone=fd(.05,2.),G3=[[(168,1190),(156,1210),(147,1260),(147,1310),(153,1280),(164,1235),(170,1200)]])
    # 長い すそ(前とうしろの どちらからも見える)
    fL=lambda x,y,k=0:V((x,y,I(y,[730,900,1080,1250,1445],[-46,-86,-134,-176,-206])+(O(x)-200)*.12+k+9*sin(O(x)*.055+.4))); wB=chn('sB',s,[760,930,1110,1290])
    cloth('sB1'+s,[(405,742),(372,742),(330,810),(285,920),(250,1040),(222,1150),(196,1235),(187,1280),(200,1330),(232,1390),(273,1446),(262,1390),(259,1330),(268,1260),(292,1160),(330,1000),(365,870),(395,790)],[[(222,1180),(205,1235),(187,1280),(200,1330),(232,1390),(273,1448),(262,1390),(258,1330),(262,1270),(252,1240),(240,1278),(243,1320),(240,1372),(222,1345),(210,1310),(210,1282),(232,1258),(228,1220),(230,1180)],[(404,742),(386,742),(376,800),(340,905),(305,1030),(276,1150),(258,1260),(259,1330),(268,1262),(292,1160),(330,1000),(366,870),(396,790)]],fL,wB,sd,ura=1,inner=(CW,-.2),tone=fd(.05,.5),step=14)
    # うしろ: 中の段・紫
    fM=lambda x,y,k=0:V((x,y,I(y,[700,860,1000,1165,1270],[-68,-128,-206,-288,-316])+O(x)*.22*sst(760,1000,y)+k+6*sin(O(x)*.08)))
    cloth('sB1'+s,[(400,800),(392,870),(376,960),(367,1020),(372,1100),(385,1180),(407,1270),(425,1200),(442,1120),(455,1050),(442,1000),(420,930)],[[(367,1010),(372,1100),(385,1180),(407,1272),(426,1200),(446,1110),(458,1050),(448,1040),(434,1100),(418,1160),(410,1156),(405,1165),(410,1200),(407,1222),(394,1170),(382,1100),(377,1030),(372,990)]],lambda x,y:fM(x,y,10),wB,sd,out=(0,0,-1),tone=fd(.06,.2),inner=(CW,-.24))
    fV=lambda x,y:V((x,y,I(y,[740,900,1060,1250,1380],[-60,-122,-190,-280,-336])+8*sin(O(x)*.09+y*.008)))
    cloth('sB1'+s,[(420,740),(385,745),(372,830),(350,950),(318,1080),(290,1200),(277,1256),(300,1272),(322,1288),(340,1330),(375,1381),(358,1310),(352,1220),(362,1100),(385,960),(402,860)],[],fV,wB,sd,base=3,out=(0,0,-1),inner=(CV,-.12),tone=fd(.09,.2,.16))
# 横から見える すそ: 横の絵(z)で切り, 外を向いた面にはる
for sd,s in ((-1,'R'),(1,'L')):
    zq=lambda x:485-x; wZ=lambda P,s=s:B.cw([f'sB{i}{s}' for i in (1,2,3,4)],[float(np.interp(p.y,[760,930,1110,1290],[0,1,2,3])) for p in P])
    def fZ(x,y,k=0,sd=sd): z=zq(x); return V((X+sd*(I(y,[700,860,1000,1185,1380],[116,146,176,214,226])+k-I(y,[700,1000,1380],[10,26,44])*((z-I(y,[700,1000,1380],[-90,-190,-250]))/90)**2*.5+7*sin(z*.07+y*.004)*sst(760,960,y)),y,z))
    def cz_(O_,G,k,base,tone,inner,G3=()):
        m=reg(crv(O_,4,46)); L=np.full((1536,1024),base,np.uint8)
        for g in G: L[reg(crv(g,4,46))]=2
        card(B,'sB1'+s,m,L,CMc,lambda x,y:fZ(x,y,k),wZ,step=13,es=7,back=inner,tone=tone,out=(sd,0,0),amin=20)
    cz_([(555,730),(560,860),(600,920),(650,985),(700,1055),(760,1130),(797,1187),(775,1110),(740,1030),(700,945),(655,850),(610,760),(585,715)],[[(553,850),(553,872),(600,935),(650,1000),(700,1068),(760,1142),(799,1190),(775,1105),(752,1055),(735,1020),(752,1080),(764,1112),(740,1080),(715,1040),(700,1002),(706,1040),(650,965),(600,897)]],8,1,lambda x,y,m:.09*sin((x*.86-y*.5)*.06),(CV,-.1))
    cz_([(520,880),(530,930),(548,985),(575,1090),(598,1210),(600,1310),(584,1381),(625,1335),(655,1285),(666,1250),(660,1200),(652,1172),(675,1205),(712,1238),(760,1270),(800,1310),(833,1380),(838,1330),(826,1270),(800,1190),(740,1100),(660,990),(590,890),(560,850)],[],-14,3,lambda x,y,m:.15*sin((x*.9-y*.42)*.055+.6),(CV,-.16))
# 中央のしっぽ布(うしろ)
wt_=lambda P:B.cw(['tB1','tB2','tB3'],[float(np.interp(p.y,[740,880,1020],[0,1,2])) for p in P]); fC=lambda x,y:V((x,y,I(y,[690,780,860,1000,1165],[-72,-94,-134,-222,-318])+O(x)*.10*sst(760,1000,y)))
for sd in (-1,1): cloth('tB1',[(512,690),(440,690),(420,740),(400,850),(396,872),(420,930),(448,1000),(456,1050),(484,1110),(512,1166)],[[(392,868),(396,880),(420,935),(446,1000),(454,1050),(484,1112),(512,1168),(512,1024),(506,1060),(500,1090),(484,1072),(466,1040),(458,1000),(460,965),(450,985),(436,950),(412,895)],[(470,700),(458,760),(462,830),(482,890),(500,950),(512,985),(512,960),(505,935),(492,890),(474,825),(468,765),(478,702)]],fC,wt_,sd,out=(0,0,-1),inner=(BK,.06))
for i in range(8): y=700+i*36; spk('tB1',(X,y,fC(X,y).z-3),(X,y+44,fC(X,y+44).z-3),6,6,n=(0,0,-1),mid=.3,wt=wt_)
# 前だれ
wf=lambda P:B.cw(['tF1','tF2','tF3'],[float(np.interp(p.y,[740,830,910],[0,1,2])) for p in P]); fD=lambda x,y:V((x,y,I(y,[690,760,860,960],[82,88,96,102])-(O(x)/40)**2*8))
for sd in (-1,1): cloth('tF1',[(512,700),(484,690),(470,712),(462,725),(476,745),(480,790),(484,850),(477,895),(495,922),(512,960)],[[(476,892),(490,902),(503,912),(510,890),(512,870),(512,962),(495,924)],[(470,712),(460,725),(474,742),(478,790),(482,790),(480,742),(470,726),(478,712)]],fD,wf,sd,inner=(CW,-.24),step=9); plt8(B,'tF1',BK,[(512,772),(503,790),(499,812),(504,842),(512,872)],lambda x,y:fD(x,y)+V((0,0,2)),4,8,0,3,sd=sd,wt=wf)
plt8(B,'tF1',GD,mirh([(512,730),(505,752),(508,775),(512,808)]),lambda x,y:fD(x,y)+V((0,0,7)),9,6,0,8,wt=wf)
print('布まで',len(B.P))
exec(open('/home/claude/boss/mk2b.py').read())
B.finish_ao(44); B.save3('/home/claude/game/out/b_maou2'+('n' if NW else '')+'.glb')
