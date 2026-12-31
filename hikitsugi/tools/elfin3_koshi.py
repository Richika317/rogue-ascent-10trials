# 腰: ベスト(1周つながった布, 金のふち, ぬい目) + 左の ポーチ + ななめのベルト(横で交差)
n.drop(A,'body',[7,8,9,10,117,118,33,39,43,48,51,152,158,160,164,167, 5, 11,19,20]);n.drop(A,'metal',[0,6,7,10,13,15])
for c in np.unique(tl['L']):       # 古いベストの 線
    q=tl['L']==c;P=tl['a']['POSITION'][q]
    if P[:,1].min()>.72 and P[:,1].max()<.965 and (np.abs(P[:,0]).max()>.10 or (P[:,2].max()>.138 and np.abs(P[:,0]).max()>.012)):tl['keep'][q]=0
FO=lambda y:np.interp(y,[.76,.86,.948],[25.,22.,14.])        # 前のあき(向き, 度)
def vh(f):a=np.abs(f);X=[0,25,55,88,120,180];return np.where(np.asarray(f)>0,PchipInterpolator(X,[.757,.757,.774,.772,.775,.782])(a),PchipInterpolator(X,[.777,.777,.806,.836,.802,.782])(a))
def vp(f,y,o=0.):       # ベストの面: f=向き, y=高さ, o=外へ
    f,y=np.broadcast_arrays(np.asarray(f,float),np.asarray(y,float));q=(.948-y)/.17;r=np.radians(f);c,s=np.cos(r),np.sin(r);X=[-.2,0,.35,1.,1.4];rx=np.interp(q,X,[.0885,.0885,.138,.222,.255])+o;rf=np.interp(q,X,[.0785,.0785,.096,.122,.132])+o;rb=np.interp(q,X,[.0745,.0745,.098,.130,.145])+o;cz=np.interp(q,X,[.051,.051,.040,.024,.016]);w=.0045*np.sin(r*8+.6)*np.clip(q,0,1)
    return np.stack([np.sign(s)*np.abs(s)**.90*(rx+w),y,cz+np.sign(c)*np.abs(c)**.90*(np.where(c>0,rf,rb)+w)],-1)
def vn(f,y):e=.6;a=vp(np.asarray(f)+e,y)-vp(np.asarray(f)-e,y);b=vp(f,np.asarray(y)+.004)-vp(f,np.asarray(y)-.004);q=nz(np.cross(a,b));P=vp(f,y);r=P*np.array((1,0,1.))-np.array((0,0,.03));return np.where((q*r).sum(-1,keepdims=True)<0,-q,q)
def vW(P):P=np.asarray(P).reshape(-1,3);W=n.W({'hips':1},len(P));q=ss(.90,.96,P[:,1])[:,None];return W*(1-q)+n.W({'hips':.5,'chest':.5},len(P))*q
t=np.linspace(0,1,121)[None,:];v=np.linspace(0,1,18)[:,None]
def vg(t,v):       # t:0..1 1周(左の あきから 右の あきへ), v:上→すそ
    f=180*np.asarray(t)*2
    for _ in range(3):
        g=np.where(f>180,f-360,f);y=.950+(vh(g)-.950)*v;o_=FO(y);f=o_+(360-2*o_)*t
    return np.where(f>180,f-360,f),y
fg,yg=vg(t,v);P=vp(fg,yg);N=vn(fg,yg);F=n.grid(18,121);W=vW(P);fd=np.sin(np.radians(fg)*8+.6);sh=1.04-.13*np.clip(-fd,0,1)*v-.16*np.exp(-(v/.07)**2)+.05*np.clip(fd,0,1)*v;n.add('body',P+N*.0012,N,CHA*1.05*sh[...,None],W,F);n.add('body',P-N*.0012,-N,CHA*.42*np.ones(P.shape),W,F)
def vr(f,y,wd,h_,col,o=0.,mat='metal',cl=False,taper=None):f=np.asarray(f,float);y=np.asarray(y,float)*np.ones_like(f);Q=vp(f,y,o);n.rt(Q,vn(f,y),wd,h_,col,vW(Q),mat=mat,sides=8,cl=cl,taper=taper)
tt_=np.linspace(0,1,170);f,y=vg(tt_,.985);vr(f,y,.0052,.0030,KIN)
for e in(0,1):f,y=vg(np.full(30,e),np.linspace(.0,.985,30));vr(f,y,.0048,.0030,KIN)
f=np.linspace(14,346,120);vr(np.where(f>180,f-360,f),np.full(120,.948),.0038,.0030,CHA*.55,mat='body')        # 腰の つぎ目
ST=np.array((168,112,80.))
for k in range(74):a=(k+.5)/74;f,y=vg(np.linspace(a-.0032,a+.0032,3),.90);vr(f,y,.0011,.0009,ST,.0014,'body')      # ぬい目
for e in(0,1):
    for k in range(9):b=.10+k*.088;f,y=vg(np.full(3,.026 if e==0 else .974),np.linspace(b,b+.045,3));vr(f,y,.0011,.0009,ST,.0014,'body')
    J=lambda x:x if e==0 else 1-x
    for q in([(.030,.86),(.045,.70),(.062,.66)],[(.030,.86),(.055,.80),(.078,.83)],[(.030,.86),(.036,.68),(.030,.58)],[(.050,.86),(.075,.88),(.095,.84)]):
        q=np.array(q);t_=np.linspace(0,1,8);c_=CubicSpline([0,.5,1],q)(t_);f,y=vg(np.array([J(x) for x in c_[:,0]]),c_[:,1]);vr(f,y,.0018,.0012,KIN,.0012,'body')
# ---- ベルト ----
def obi(f,y):       # ベストの外, すそより下は スカートの外
    f=np.asarray(f,float);y=np.asarray(y,float);A_=vp(f,y,.0035);g=np.where(np.abs(f)<42,np.sign(f+1e-9)*42,f);hm=suso(g,0);B_=np.array([suk(a,np.clip((vh(a)+.022-b)/(vh(a)+.022-h),0,1),0,.35)[0] for a,b,h in zip(g,y,hm)]);d=ss(-.012,.045,vh(f)-y)*ss(20,50,np.abs(f));r=np.radians(f);B_=B_+np.stack([np.sin(r)*.013,0*r,np.cos(r)*.013],-1);P=A_*(1-d[:,None])+B_*d[:,None];P[:,1]=y;return P
BT=np.array((26,8.,7.));BT2=np.array((60,30,24.))
def belt(pts,wd=.0105,m=90):
    p=np.array(pts,float);L=np.linspace(0,1,len(p));t=np.linspace(0,1,m);c=PchipInterpolator(L,p)(t);P=obi(c[:,0],c[:,1])
    for _ in range(14):P[1:-1]=P[1:-1]*.4+.3*(P[:-2]+P[2:])
    r=P*np.array((1,0,1.))-np.array((0,0,.02));N=nz(r);n.rt(P,N,wd,.0032,BT,vW(P),mat='body',sides=10)
    for s in(-1,1):T=nz(np.gradient(P,axis=0));B_=nz(np.cross(T,N));n.rt(P+B_*wd*.78*s+N*.0030,N,.0007,.0006,BT2,vW(P),mat='body',sides=5)
    return P,N
BP,BN=belt([(38,.882),(12,.856),(-14,.825),(-40,.792),(-62,.757),(-90,.715),(-115,.675),(-142,.64)],m=130);belt([(-128,.775),(-108,.745),(-93,.721)],.0085,40)
belt([(62,.892),(85,.880),(110,.866),(150,.852)],.0085,50);belt([(66,.862),(88,.848),(112,.835),(150,.825)],.0070,50)
def ita(c,rg,up,nr,L,col,wd=.0020):Q=np.array([c+rg*a+up*b for a,b in L]);n.rt(np.r_[Q,Q[:1]] if 0 else Q,nr,wd,.0018,col,vW(Q),cl=True,sides=8)
i=16;T=nz(BP[i+1]-BP[i-1]);u_=nz(np.cross(BN[i],T));c=BP[i]+BN[i]*.004;ita(c,T,u_,BN[i],[(-.011,-.014),(.011,-.014),(.011,.014),(-.011,.014)],np.array((150,146,150.)),.0022);ita(c,T,u_,BN[i],[(-.001,-.013),(.001,-.013),(.001,.013),(-.001,.013)],np.array((150,146,150.)),.0014)
for i in(26,31,36):n.tama(BP[i]+BN[i]*.0030,.0016,KIN,vW(BP[i:i+1])[0])
# ---- ポーチ(左) ----
fc_,yc2=58.,.872;c=vp(fc_,yc2);nr=vn(fc_,yc2);up=nz(np.array((0,1.,0))-nr*nr[1]);rg=nz(np.cross(up,nr))
def hako(w,h,d,y0,col,rd=.010,ex=4.):      # ふくらんだ 箱: |x/w|^ex+|y/h|^ex=1
    a=np.arange(28)/28*2*np.pi;L=np.linspace(0,1,8)[:,None];sx=np.sign(np.cos(a))*np.abs(np.cos(a))**(2/ex);sy=np.sign(np.sin(a))*np.abs(np.sin(a))**(2/ex);R=np.r_[[1.,1.0,.97,.90,.72,.45,.2,0.]][:,None];Z=np.array([0,.55,.82,.96,1.03,1.06,1.07,1.07])[:,None]*d;P=c+up*y0+(sx*w*R)[...,None]*rg+(sy*h*R)[...,None]*up+(Z*np.ones_like(a))[...,None]*nr;N=n.gn(P,True);N=np.where((N*(P-(c+up*y0-nr*.01))).sum(-1).mean()<0,-N,N);n.add('body',P,N,col*(np.array([.62,.85,1.,1.1,1.05,1.,1.,1.])[:,None,None])*np.ones(P.shape),vW(P),n.grid(8,28,True))
hako(.031,.027,.017,-.012,CHA*1.02);hako(.034,.016,.024,.010,CHA*1.12)
for s in np.linspace(-.026,.026,8):Q=np.array([c+nr*.0245+rg*(s-.0018)-up*.001,c+nr*.0245+rg*(s+.0018)-up*.001]);n.rt(Q,nr,.0010,.0009,ST,vW(Q),mat='body',sides=5)
# 輪・玉・ふさを 手本の場所へ
def ugoku(mat,ids,d):
    t=n.prim(A,mat)
    for c_ in ids:t['a']['POSITION'][t['L']==c_]+=np.asarray(d,'f4')
ring=n.prim(A,'metal');qr=ring['L']==12;cr=ring['a']['POSITION'][qr].mean(0);d=(c+nr*.034-up*.014+rg*.0)-cr;ugoku('metal',[12],d);gp=n.prim(A,'body');cg=gp['a']['POSITION'][gp['L']==168].mean(0);d2=c+nr*.030-up*.066+rg*.012-cg;ugoku('metal',[14,16],d2);ugoku('body',[168]+list(range(169,182)),d2)

# 玉は 少し前へ 向ける
for mat,c_ in(('body',168),('metal',14)):
    t=n.prim(A,mat);q=t['L']==c_;o=cg+d2;a=np.radians(-22);R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]).T;t['a']['POSITION'][q]=((t['a']['POSITION'][q]-o)@R.T+o).astype('f4')

# ---- ブーツ: つま先を 丸く ふっくら。白い光の点を けす ----
tb_=n.prim(A,'body');PB=tb_['a']['POSITION'];CB=tb_['a']['COLOR_0'];kt=len(tb_['L'])
for ids,cx_,z1 in(((44,41,49),-.079,.179),((119,115,120),.062,.160)):
    for t in n.T:
        if t['mn']!=A or t['mat'] not in('body','line','metal'):continue
        P=t['a']['POSITION'].astype(float);s_=1 if cx_>0 else -1;q=(P[:,1]<.135)&(P[:,0]*s_>.004)&(P[:,2]>z1-.125);P_=P[q];u=np.clip((P_[:,2]-(z1-.115))/.115,0,1);b=ss(0,.55,u);h=np.clip((P_[:,1]-.030)/.045,0,1)
        P_[:,0]=cx_+(P_[:,0]-cx_)*(1+.13*b);P_[:,1]+=.017*b*h*(1-ss(.075,.13,P_[:,1])*.6);low=1-ss(.02,.036,P_[:,1]);y0=.026*ss(.55,1.,u)*0;P_[:,2]-=.010*b;t['a']['POSITION'][q]=P_.astype('f4')
    for c_ in ids[:1]:
        q=np.where(tb_['L']==c_)[0];C=CB[q][:,:3].astype(float);m=np.median(C,0);w=C.max(1)>m.max()*2.4;CB[q[w],:3]=m
for t in n.T:
    if t['mn']!=A:continue
    for c_ in np.unique(t['L']):
        q=t['L']==c_;P=t['a']['POSITION'][q]
        if P[:,2].min()>.09 and P[:,1].max()<.14 and P[:,1].min()>.045 and np.ptp(P,0).max()<.022:t['keep'][q]=0

# ---- 足: 手本は ももと すねが 9% 太い。ブーツは 3.4cm 高く 6% 太い ----
for t in n.T:
    if t['mn']!=A:continue
    P=t['a']['POSITION'].astype(float);J=t['a']['JOINTS_0'];W_=t['a']['WEIGHTS_0'].astype(float);W_/=np.maximum(W_.sum(1,keepdims=True),1e-9)
    for sd in 'LR':
        w=(W_*np.isin(J,[NM.index(k+sd) for k in('leg','shin','foot')])).sum(1);q=(w>.35)&(P[:,1]<.79);yb=np.array([B0['foot'+sd][1],B0['shin'+sd][1],B0['leg'+sd][1]]);ax=np.interp(P[:,1],yb,[B0['foot'+sd][0],B0['shin'+sd][0],B0['leg'+sd][0]]);az_=np.interp(P[:,1],yb,[B0['foot'+sd][2],B0['shin'+sd][2],B0['leg'+sd][2]]);k=1+.09*w*(1-ss(.70,.79,P[:,1]))*ss(.02,.12,P[:,1]);P[:,0]=np.where(q,ax+(P[:,0]-ax)*k,P[:,0]);P[:,2]=np.where(q,az_+(P[:,2]-az_)*k,P[:,2])
    for c_ in np.unique(t['L']):
        q=t['L']==c_
        if P[q][:,1].max()<.31 and P[q][:,1].min()<.26 and t['mat']!='skin':P[q,1]+=.034*ss(.05,.24,P[q,1])
    t['a']['POSITION'][:]=P.astype('f4')

# ---- 色: 左の長いくつ下は こげ茶, コルセットのひもは こい茶, ふさは 明るい草色 ----
for t in n.T:
    if t['mn']!=A or t['mat'] not in('body','metal'):continue
    P=t['a']['POSITION'];C=t['a']['COLOR_0'];c=C[:,:3].astype(float)
    q=(P[:,1]>.17)&(P[:,1]<.63)&(P[:,0]>.005)&(P[:,0]<.16)&(np.abs(P[:,2])<.12)&(c[:,0]>c[:,1]*1.5)&(c[:,0]<70)&(t['mat']=='body');C[q,:3]=np.clip(c[q]*np.array((.60,.66,.72)),0,255)
    c=C[:,:3].astype(float);q=(P[:,1]>.93)&(P[:,1]<1.02)&(np.abs(P[:,0])<.045)&(P[:,2]>.10)&(c[:,0]>c[:,2]*1.8)&(c[:,0]>90);C[q,:3]=np.clip(c[q]*np.array((.42,.36,.34)),0,255)
    c=C[:,:3].astype(float);q=(P[:,1]<.85)&(P[:,1]>.45)&(c[:,1]>c[:,0]*1.25)&(c[:,1]>c[:,2]*1.25);C[q,:3]=np.clip(c[q]*np.array((1.45,1.18,1.25)),0,255)
for t in n.T:      # くつの ひも: 金 → こい茶。金の もようは おさえる。リボンは 明るい緑
    if t['mn']!=A or t['mat'] not in('body','metal'):continue
    P=t['a']['POSITION'];C=t['a']['COLOR_0'];c=C[:,:3].astype(float);q=(P[:,1]<.34)&(P[:,1]>.06)&(c[:,0]>c[:,2]*1.8)&(c[:,0]>c[:,1]*1.15)&(c[:,0]>85);C[q,:3]=np.clip(c[q]*np.array((.50,.36,.36)),0,255)
    c=C[:,:3].astype(float);q=(P[:,1]<.40)&(c[:,1]>c[:,0]*1.25)&(c[:,1]>c[:,2]*1.2);C[q,:3]=np.clip(c[q]*np.array((1.7,1.35,1.5)),0,255)

for sd_ in(-1,1):      # くつの後ろのリボン: 手本は ひとまわり小さい
    G=[]
    for t in n.T:
        if t['mn']!=A or t['mat'] not in('body','metal'):continue
        P=t['a']['POSITION'];c=t['a']['COLOR_0'][:,:3].astype(float);q=(P[:,1]<.42)&(P[:,0]*sd_>0)&(c[:,1]>c[:,0]*1.2)&(c[:,1]>c[:,2]*1.15)&(t['keep'].astype(bool));G.append((t,q))
    X=np.concatenate([t['a']['POSITION'][q] for t,q in G]);c0=np.median(X,0)+np.array((0,.03,.02));print('くつのリボン',sd_,len(X),X.min(0).round(3),X.max(0).round(3))
    for t,q in G:t['a']['POSITION'][q]=(c0+(t['a']['POSITION'][q]-c0)*.74).astype('f4')
