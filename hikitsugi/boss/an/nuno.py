# 布・飾りの共通の道具。WX=横の広がり ZF/ZM/ZK=前/まん中/うしろの奥行き(高さごと)
def fix_(k0,b):
    for q in range(k0,len(B.P)): B.WT[q]=rigid(B,b,len(B.P[q][2])); B.keep.add(q)
def orn(b,p,w,h,d,up,dn,side,n,wt=None,mat=GR,sdw=8):
    """ひし形の宝石 + 上下左右へのびる刃"""
    n=V(n).normalized(); u=V((0,-1,0)); u=(u-n*u.dot(n)).normalized(); s=u.cross(n); p=V(p); Z=lambda a,b_,c=0:p+s*a+u*b_+n*c; g_=lambda *a,**k:blade(b,*a,wt=wt,**k)
    g_([Z(0,h*.5,-2),Z(0,h+up*.4,0),Z(0,h+up,-5)],[w*.9,w*.42,.3],[6,5,.3],n); g_([Z(0,-h*.5,-2),Z(0,-h-dn*.4,0),Z(0,-h-dn,-4)],[w*.9,w*.42,.3],[6,5,.3],n)
    for q in (-1,1): g_([Z(q*w*.4,0,-3),Z(q*(w+side*.45),-2,-2),Z(q*(w+side),h*.24,-12)],[h*.42,h*.20,.3],[6,5,.3],n)
    gem_(b,tuple(p+n*3),w,h,d,mat,tuple(n),wt)
fold_=lambda x,y:sin((x-X)/max(60,WX(y))*21+sin(y/130)*1.2)*.5+.3*sin((x-X)/max(60,WX(y))*47+y/90)
def cpos(x,y,k=0): r=min(1,abs(x-X)/WX(y)); e=sqrt(max(0,1-r**2.4)); q=V((x,y,ZM(y)+(ZF(y)-ZM(y))*e+fold_(x,y)*11*sst(620,900,y))); return q+V(((1 if x>X else -1)*r*.8,-.05,max(.25,e))).normalized()*k
def kpos(xb,y,k=0): x=2*X-xb; r=min(1,abs(x-X)/WX(y)); e=(max(0,1-r**1.9))**.8; q=V((x,y,ZM(y)+(ZK(y)-ZM(y))*e-fold_(x,y)*13*sst(620,900,y))); return q+V(((1 if x>X else -1)*r*.8,-.05,-max(.25,e))).normalized()*k
def cls(i,rgn):
    a=cv2.bilateralFilter(view3(n_,i),9,40,7); h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); H,S,Vv=h[...,0]*2,h[...,1],h[...,2]; bd=np.median(np.concatenate([a[:16].reshape(-1,3),a[:400,:10].reshape(-1,3)]),0); bg=~solid(n_,i,11 if AN==1 else 13); nr=(np.abs(a.astype(int)-bd).max(2)<7).astype(np.uint8); nr=cv2.morphologyEx(nr,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); kc,lc,sc_,_=cv2.connectedComponentsWithStats(nr); bg|=np.isin(lc,[j for j in range(1,kc) if sc_[j,4]>260]); R_=np.zeros(a.shape[:2],np.uint8); [cv2.fillPoly(R_,[np.array(P,np.int32)],1) for P in rgn]; R_=R_>0
    red=R_&~bg&INK(H,S,Vv); wh=R_&~bg&(S<WHS)&(Vv>112)&~red; gold=cv2.dilate(cg(i)['gold'].astype(np.uint8),np.ones((3,3),np.uint8))>0; big=lambda m,n,q:cv2.morphologyEx(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((n,n),np.uint8)),cv2.MORPH_OPEN,np.ones((q,q),np.uint8)).astype(np.uint8)
    return big(wh|(gold&R_),11,5),big(red,9,3),cv2.GaussianBlur(Vv.astype(np.float32),(0,0),7)
INK=lambda H,S,Vv:((H>=325)|(H<=8))&(S>95); WHS=62; mP=lambda P:[(1024-x,y) for x,y in P]
def skirt(rf,rk):
    for i,rg_,ps in ((0,rf,cpos),(2,rk,kpos)):
        w_,r_,L=cls(i,[rg_,mP(rg_)]); shade=lambda x,y,L=L:-.20*(1-sst(150,215,float(L[min(1535,max(0,int(y))),min(1023,max(0,int(x)))]))); dk=lambda x,y,L=L:.30*(sst(40,125,float(L[min(1535,max(0,int(y))),min(1023,max(0,int(x)))]))-.55)
        un=cv2.dilate(r_,np.ones((25,25),np.uint8))&((w_|r_|(cv2.morphologyEx(w_|r_,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))))>0).astype(np.uint8)
        cloth_(mask_poly(un,2.,500,300),lambda x,y,ps=ps:ps(x,y,-9),AK,AK,tone=dk if AN>1 else (lambda x,y:0.),fold=lambda x,y:.10*fold_(x,y)); cloth_(mask_poly(w_,2.,420,300),lambda x,y,ps=ps:ps(x,y,2),SI,SI,tone=shade,fold=lambda x,y:.13*fold_(x,y))
def side_skirt(r1,hp0,mw=None):
    mw=mw or {1:1030,2:1035,3:1030}[AN]; r1_,hp1=[(mw-x,y) for x,y in r1],[(mw-x,y) for x,y in hp0]
    # 横がわの布: 横の絵のりんかくを, 前と後ろの間の面へ
    def spos(i,sd):
        def f(x,y,k=0):
            z=(_AX[1][2]-x) if i==1 else (x-_AX[3][2]); m=ZM(y); t=(z-m)/(ZF(y)-m) if z>m else (m-z)/(m-ZK(y)); t=min(1,abs(t)); o=WX(y)*(1-t**2.3)**(1/2.3); q=V((X+sd*o*I(y,[640,800,1500],[1,.93,.84]),y,z)); r=o/WX(y); q+=V((sd*(sin(z/19+sin(y/110))*9+4*sin(z/8))*sst(620,900,y)*(1-t*.5),0,0)); return q+V((sd*max(.3,r),-.05,(1 if z>m else -1)*t*.8)).normalized()*k
        return f
    for i,sd in ((1,1),(3,-1)):
        R_=r1 if i==1 else r1_; w_,r_,L=cls(i,[R_]); hand=np.zeros_like(w_); hp=hp0 if i==1 else hp1; cv2.fillPoly(hand,[np.array(hp,np.int32)],1); w_=((w_>0)|((hand>0)&(r_==0))).astype(np.uint8)
        shade=lambda x,y,L=L,hand=hand:0. if hand[min(1535,int(y)),min(1023,int(x))] else -.20*(1-sst(150,215,float(L[min(1535,max(0,int(y))),min(1023,max(0,int(x)))]))); ps=spos(i,sd); f_=lambda x,y:.08*sin(x/17+sin(y/110))
        yy_,xx_=np.mgrid[0:1536,0:1024]; z_=((_AX[1][2]-xx_) if i==1 else (xx_-_AX[3][2])).astype(float); m_,f_z,k_z=[np.array([g(y) for y in range(1536)])[:,None] for g in (ZM,ZF,ZK)]; lim=np.where(z_>m_,(z_-m_)/(f_z-m_)<.80,(m_-z_)/(m_-k_z)<.72); w_=(w_*lim).astype(np.uint8); r_=(r_*lim).astype(np.uint8)
        un=cv2.dilate(r_,np.ones((25,25),np.uint8))&(cv2.morphologyEx(w_|r_,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))>0).astype(np.uint8)
        cloth_(mask_poly(un,2.,500,300),lambda x,y,ps=ps:ps(x,y,-12),AK,AK,fold=f_); cloth_(mask_poly(w_,2.,420,300),lambda x,y,ps=ps:ps(x,y,5),SI,SI,tone=shade,fold=f_)

def tab(PT,zf,sg,ch,wo,mt=None):
    mt=mt or KU
    wt_=lambda P:B.cw(['hips']+ch,[I(p.y,[cr-130,cr-60,cr+130,cr+330],[0,1,2,3]) for p in P]); ps=lambda x,y:V((x,y,zf(y)-sg*((x-X)/60)**2*9)); PL=[([(X+o,y) for o,y in PT]+[(X-o,y) for o,y in PT[::-1] if o>0],[])]; cloth_(PL,ps,mt,mt,wt=wt_,step=15,fold=lambda x,y:.05*sin((x-X)/7.+y/90)*sst(cr,cr+160,y))
    for sd in (-1,1): Q=[ps(X+sd*o,y)+V((0,0,sg*2)) for o,y in cat2(PT,22)]; B.rod('hips',GD,[tuple(q) for q in Q],[(wo*I(i/22,[0,.1,.8,1],[.7,1,.9,.5]),)*2 for i in range(23)],.02,6,1); B.WT[len(B.P)-1]=wt_(B.P[-1][2]); B.keep.add(len(B.P)-1)
    return ps,wt_

def star4(b,p,r,h,n=(0,0,1),wt=None,mat=None):
    """十字の星(鎖の先の飾り)"""
    n=V(n).normalized(); u=V((0,-1,0)); u=(u-n*u.dot(n)).normalized(); s=u.cross(n); p=V(p); mat=mat or GD
    for a,b_,l in ((0,1,r),(0,-1,h),(1,0,r*.85),(-1,0,r*.85)): d=s*a+u*b_; blade(b,[p-d*2,p+d*l*.35,p+d*l],[r*.24,r*.15,.2],[r*.18,r*.12,.2],n,mat,.0,wt,3)
def chain_(b,P,r=1.7,wt=None):
    Q=cat([tuple(p) for p in P],max(4,int(sum((V(P[i+1])-V(P[i])).length for i in range(len(P)-1))/7))); B.rod(b,GD,[tuple(q) for q in Q],[(r*(1.35 if i%2 else .6),)*2 for i in range(len(Q))],.0,6,1); B.WT[len(B.P)-1]=wt(B.P[-1][2]) if wt else rigid(B,b,len(B.P[-1][2])); B.keep.add(len(B.P)-1)
def sleeve_cape(PW,PI,s,sd,zf):
    """腕から垂れる布: 白い表と こい色の内がわ"""
    wt=lambda P:B.cw(['arm'+s,'fore'+s],[.75*sst(G['sho'][1]+60,G['wri'][1],p.y) for p in P])
    for P,mt,k in ((PI,AK,-7 if AN!=2 else -16),(PW,SI,0)): cloth_([([(X+sd*(x-512),y) for x,y in P],[])],lambda x,y,k=k:V((x,y,zf(abs(x-X),y)+k+6*sin(x/13+y/90))),mt,mt,wt=wt,step=15,fold=lambda x,y:.12*sin(x/12+y/80))
