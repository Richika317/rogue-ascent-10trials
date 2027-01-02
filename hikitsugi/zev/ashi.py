# ---------------- 9. 足
AS=tab([(508,32.5,30.5,40,-33),(530,32.3,30.3,40,-32.5),(545,31.8,29.3,40,-31),(560,31.2,27.6,39.5,-29.5),(580,30.2,24.7,38,-27.5),(600,29,21.9,35.5,-25),(620,27.5,19.5,32,-22),(640,26.2,17.5,28.5,-20),(655,25.4,16.7,26,-19.3),(670,25.6,16.7,23.6,-20),(685,28,17.1,20.3,-22),(700,30,17.7,17.4,-24),(720,31,18.1,14,-25.5),(740,31,16.7,11.3,-25),(760,31,14.5,9,-22.5),(780,30.9,12,6.5,-20),(800,30.8,11.3,4.5,-18.5)])
def asi_p(ph,py,off=0,sg=1):
    cx,w,f,b=AS(py);zc=(f+b)/2-1;s,c=np.sin(ph),np.cos(ph);d=np.where(c>=0,f-zc,zc-b);r=((np.abs(s)/w)**2.1+(np.abs(c)/d)**2.1)**(-1/2.1)+off;return np.stack([sg*cx+np.sin(ph)*r,940-np.broadcast_to(py,np.shape(ph)),zc+np.cos(ph)*r],-1)
jiku=lambda sg,P:np.stack([np.broadcast_to(sg*AS(940-P[...,1])[0],P.shape[:-1]),P[...,1],P[...,2]*0+2],-1)
def LEG(s):return Wrow([(0,{'foot'+s:1}),(42,{'foot'+s:1}),(76,{'shin'+s:1}),(238,{'shin'+s:1}),(262,{'shin'+s:.65,'leg'+s:.35}),(284,{'shin'+s:.3,'leg'+s:.7}),(312,{'leg'+s:1}),(405,{'leg'+s:1}),(432,{'leg'+s:.75,'hips':.25})])
PH=np.linspace(0,2*np.pi,64,endpoint=False);TGT=(150,112,100)
for sg,s in((1,'L'),(-1,'R')):
    G,PY=np.meshgrid(PH,np.r_[np.linspace(521,560,22),np.linspace(563,792,50)]);P=asi_p(G,PY,-2.6*ss(529.5,525,PY),sg);kg=ss(1.2,-1.2,PY-(531+2.4*np.sin(G*3+sg)+1.2*np.sin(G*8)))[...,None];bk=(ss(.1,-.9,np.cos(G))*.7)[...,None];hz=np.exp(-((PY-664)/12)**2)*np.exp(-(((G+np.pi)%(2*np.pi)-np.pi)/.75)**2);P[...,2]+=1.3*hz
    C=np.array(SKIN)*(1-kg)+np.array((230,172,158))*kg;C=C*(1-bk)+np.array((236,196,184))*bk;C=C+np.array([-2,-14,-13])*(hz*.6)[...,None];e=27 if sg>0 else len(PY);surf(K,'skin',P[:e],C[:e],LEG(s),(P-jiku(sg,P))[:e],True,'asi')
# うすい タイツ(左だけ): 上の はしに 濃い帯
u=np.linspace(0,1,64)[:,None];tp=565.5-1.5*np.cos(PH);PY=tp+(794-tp)*u;G=np.broadcast_to(PH,PY.shape);P=asi_p(G,PY,.8,1);surf(K,'usui',P,(88,68,64),LEG('L'),(P-jiku(1,P))*A_(1,0,1),True,'taitu')
PY=tp+np.linspace(0,12.5,6)[:,None];P=asi_p(np.broadcast_to(PH,PY.shape),PY,1.25,1);surf(K,'usui',P,(58,46,46),LEG('L'),(P-jiku(1,P))*A_(1,0,1),True,'taitu_obi')
for o in(0,12.5):P=asi_p(PH,tp+o,1.5,1);himo(K,'linem',P,nz((P-jiku(1,P))*A_(1,0,1)),.5,.3,(38,28,28),LEG('L'),4,True,name='taitu_sen')
# ふとももの 革ベルト 2本(右)
fl=lambda px,sg,py:float(np.arcsin(np.clip((px-360-sg*AS(py)[0])/AS(py)[1],-.98,.98)))
a=np.linspace(0,2*np.pi,90,endpoint=False);WR=LEG('R')
for y0,tl in((562,2.2),(595,2.2)):
    yb=y0+tl*.5*np.sin(a)*-1-1.0*np.cos(a)*0;rows=[asi_p(a,yb+d,o,-1) for d,o in((-6.8,.3),(-6.2,1.6),(-2.5,1.9),(2.5,1.9),(6.2,1.6),(6.8,.3))];P=np.stack(rows);surf(K,'kuro',P,KAWA,WR,(P-jiku(-1,P))*A_(1,0,1),True,'momo_obi')
    for d in(-4.8,4.8):Q=asi_p(a,yb+d,2.1,-1);himo(K,'linem',Q,nz((Q-jiku(-1,Q))*A_(1,0,1)),.26,.14,(92,92,102),WR,4,True,name='momo_nui')
    ph=fl(327.5 if y0<570 else 328.5,-1,y0);c=asi_p(np.array(ph),np.array(float(y0)),2.3,-1);kana(c,(c-jiku(-1,c))*A_(1,0,1),5.4,7.0,-2,WR,.8,pin=-1);ph=fl(341 if y0<570 else 342,-1,y0);c=asi_p(np.array(ph),np.array(float(y0)),2.3,-1);n=nz((c-jiku(-1,c))*A_(1,0,1));himo(K,'kuro',[c+A_(0,7.4,0),c+n*.3,c-A_(0,7.4,0)],n,1.9,1.0,(58,58,66),WR,8,name='momo_wa')
# ホルスター(右の外がわ)+ 輪の付いた クナイの柄
Rh=Rz(8)@Ry(-90+4);ch=A_(-63.5,940-584,9);f=lambda q:np.asarray(q,float)@Rh.T+ch
L_=np.array([(-10,27),(-10.5,10),(-9,-8),(-3,-24),(1,-28)],float);R_=np.array([(9.5,29),(9.8,12),(10.4,-6),(10.2,-22),(6,-27)],float);l,r=rs(cr(L_,40),14),rs(cr(R_,40),14);v=np.linspace(0,1,9)[None,:,None];Q=l[:,None]*(1-v)+r[:,None]*v
for m in(1,-1):z=m*(4.2*(1-np.abs(2*v[...,0]-1)**4))*np.ones((14,1));P=np.concatenate([Q,z[...,None]],-1);surf(K,'kuro',f(P),(54,52,59),WR,np.broadcast_to(A_(0,0,m)@Rh.T,P.shape)+1e-3*P,name='horusuta')
for L in(l,r):himo(K,'kuro',f(np.c_[L,0*L[:,0]]),A_(0,0,1)@Rh.T,1.0,2.2,(54,54,62),WR,6,name='horusuta_fuchi')
himo(K,'kuro',f([(-9.5,26,2.5),(0,28.5,4.6),(9.4,28.4,2.5)]),A_(0,0,1)@Rh.T,1.5,.8,(60,60,68),WR,6,name='horusuta_kuchi')
kunai(f([(1.0,9,5.0)])[0],11,2.6,(206,46,60),(150,24,38),WR,Rh,.5,'ruby')
himo(K,'body',f([(-1,28,0),(-1.5,38,0)]),A_(0,0,1)@Rh.T,1.9,1.7,(40,40,48),WR,8,name='e');q=np.linspace(0,2*np.pi,28,endpoint=False);himo(K,'body',f(np.stack([-2+np.cos(q)*6.2,46+np.sin(q)*7.4,0*q],1)),A_(0,0,1)@Rh.T,1.9,1.7,(40,40,48),WR,8,True,name='e_wa')
# ---------------- 10. ブーツ
BT=tab([(786,31,20.5,10.5,-25,2),(800,30,18.6,11.5,-25.5,2),(815,29.3,17.9,11.5,-25.8,2),(830,28.9,17.7,11.3,-26,2),(848,28.5,17.3,10.6,-26,2),(856,28.4,18.3,11,-26.8,2),(863,28.3,19.3,11.4,-27.4,2),(870,28.1,16.9,11.5,-25.3,2),(877,28,17.3,12.8,-25.2,2),(884,28,18,18,-27,2.05),(890,28,18.6,26.5,-29,2.1),(896,28,19.2,37,-30.3,2.15),(902,28,20,47.5,-31.2,2.25),(908,28,20.8,53,-31.6,2.35),(914,28,21.4,55.5,-31.6,2.45),(919,28,21.5,55.6,-31.2,2.5)])
BJ=lambda P,sg:np.stack([np.full(P.shape[:-1],sg*28.5),P[...,1]-2,np.interp(940-P[...,1],[786,884,919],[-7,-5,10])],-1)
def bt_p(ph,py,off=0,sg=1):
    cx,w,f,b,n=BT(py);zc=np.interp(py,[786,875,900,919],[-7,-6,0,4]);s,c=np.sin(ph),np.cos(ph);d=np.where(c>=0,f-zc,zc-b);n=np.where(c>=0,n,2.1);r=((np.abs(s)/w)**n+(np.abs(c)/d)**n)**(-1/n)+off;return np.stack([sg*cx+np.sin(ph)*r,940-np.broadcast_to(py,np.shape(ph)),zc+np.cos(ph)*r],-1)
def boots(sg,s):
    W=LEG(s);a=np.linspace(0,2*np.pi,84,endpoint=False);py=np.r_[np.linspace(790,845,18),np.linspace(847,884,20),np.linspace(886,919,20)];G,PY=np.meshgrid(a,py);P=bt_p(G,PY,0,sg)
    fo=np.exp(-((PY-863)/13)**2)*(np.sin(G*2+PY*.36+sg)*1.5+np.sin(G*3-PY*.27)*1.0);P+=nz((P-BJ(P,sg))*A_(1,0,1))*fo[...,None]
    yb=lambda z:np.interp(z,[-60,-11,-4,6,18,28,80],[908.5,911,914,918.5,922.5,920.5,918.5]);zb=bt_p(a,np.full(84,919.),0,sg)[:,2];yt=yb(zb);P[...,1]=np.where(PY>880,940-(880+(PY-880)*(yt-880)[None]/39),P[...,1]);surf(K,'kuro',P,(56,54,61),W,P-BJ(P,sg),True,'boots',ao=1-.35*ss(.3,-1.6,fo))
    r_=np.linspace(0,1,5)[:,None,None];e_=bt_p(a,np.full(84,797.),-.3,sg);P=e_.mean(0)*(1-r_)+e_[None]*r_;surf(K,'kuro',P,(26,24,29),W,(0,1,0),True,'futa');e_=bt_p(a,np.full(84,789.),-.4,sg);P=np.stack([e_,bt_p(a,np.full(84,797.),-.4,sg)]);surf(K,'kuro',P,(30,28,33),W,BJ(P,sg)-P,True,'uchi')
    # 厚い底(つま先がわ) + かかと
    b0=bt_p(a,np.full(84,919.),1.6,sg);z=b0[:,2];yl=np.interp(z,[-60,-7,-2,6,13,20,80],[917,919,921,927,934,938.3,938.3]);mk=lambda y,o:np.stack([sg*28+(b0[:,0]-sg*28)*o,940-y,12+(z-12)*o],1)
    def soko(L,C,nm='soko'):L=np.stack(L);surf(K,'kuro',L,C,W,L-L.mean((0,1)),True,nm);K.add('kuro',np.r_[[L[-1].mean(0)],L[-1]],np.tile(A_(0,-1,0),(len(a)+1,1)),C,W,[(0,1+i,1+(i+1)%len(a)) for i in range(len(a))],nm+'_s')
    ya=yb(z);soko([mk(ya-1.5,.985),mk(ya-.3,1.02),mk(ya+2.6,1.02),mk(ya+3.2,1.0),mk(np.maximum(ya+4,yl-3),1.0),mk(yl,.99)],(50,48,55));Q=mk(ya+2.9,1.026);himo(K,'linem',Q,nz((Q-A_(sg*28,0,10))*A_(1,0,1)),.55,.3,(20,20,24),W,4,True,name='soko_sen')
    h=lambda y,k,zc=-20.5:np.stack([sg*28+np.sign(np.sin(a))*np.abs(np.sin(a))**.62*17.2*k,np.full(84,940.-y),zc+np.sign(np.cos(a))*np.abs(np.cos(a))**.62*11.9*k],1);soko([h(907,1.05),h(909,1.06),h(912,1.04),h(925,.99),h(938.5,.97),h(939.6,.95)],(52,50,57),'kakato')
    # 縫い目・つやの線
    for L in([(-1.25,915),(-.95,909),(-.66,904),(-.30,900.5),(0,899.5),(.30,900.5),(.66,904),(.95,909),(1.25,915)],[(1.72,911),(1.8,900),(2.05,889),(2.5,881),(3.14,878)],[(-1.72,911),(-1.8,900),(-2.05,889),(-2.5,881),(-3.14,878)]):Q=cr([bt_p(np.array(x),np.array(float(y)),.35,sg) for x,y in L],36);himo(K,'linem',Q,nz(Q-BJ(Q,sg)),.5,.25,(98,98,110),W,4,name='nui')
    for L,w in(([(.55,911),(.25,909.5),(-.1,911)],1.7),([(1.9,834),(2.1,845),(2.0,855)],2.2),([(-2.3,862),(-1.8,868),(-1.3,866)],1.8),([(1.3,864),(1.8,869),(2.5,866)],1.8),([(2.9,889),(3.05,896),(2.95,904)],1.6),([(3.0,884),(3.14,894),(3.05,906)],2.6),([(3.3,866),(2.9,871),(2.5,868)],1.7),([(3.0,836),(3.1,845),(2.9,853)],3.2),([(-2.9,862),(-2.4,870),(-1.9,873)],1.5),([(-1.5,842),(-1.3,852),(-1.5,860)],2.0),([(.9,846),(.75,856),(.9,864)],1.5)):Q=cr([bt_p(np.array(x),np.array(float(y)),.45,sg) for x,y in L],16);himo(K,'linem',Q,nz(Q-BJ(Q,sg)),w,.08,(92,92,106),W,6,taper=np.interp(np.linspace(0,1,16),[0,.4,1],[.1,1,.05]),name='tuya')
    # 赤い ひも
    ph=lambda y:np.interp(y,[798,830,868,880,888,896],[.54,.52,.50,.44,.33,.25]);ys_=[824,840,855,868,879,888,895]
    for m in(1,-1):
        Q=cr([bt_p(np.array(m*(ph(y)-.12)),np.array(float(y)),.5,sg) for y in np.linspace(798,897,14)],44);himo(K,'linem',Q,nz((Q-BJ(Q,sg))*A_(1,0,1)),.55,.3,(84,84,96),W,5,name='mae_fuchi')
        for y in ys_[1:]:q=bt_p(np.array(m*ph(y)),np.array(float(y)),.4,sg);enban(K,'metal',q,q-BJ(q,sg),1.4,.9,(150,128,92),W,10,'ana_kin')
        for y0,y1 in zip(ys_[:-1],ys_[1:]):
            L=[bt_p(np.array(m*ph(y0)*(1-t_)-m*ph(y1)*t_),np.array(y0*(1-t_)+y1*t_),1.2+.6*(m>0)*np.sin(np.pi*t_),sg) for t_ in np.linspace(0,1,9)];himo(K,'body',L,nz((np.array(L)-BJ(np.array(L),sg))*A_(1,0,1)),1.25,.85,HIMO,W,6,name='himo')
    L=[bt_p(np.array(t_),np.array(896.),1.3,sg) for t_ in np.linspace(-ph(895),ph(895),9)];himo(K,'body',L,nz((np.array(L)-BJ(np.array(L),sg))*A_(1,0,1)),1.25,.85,HIMO,W,6,name='himo')
    c=bt_p(np.array(0.),np.array(809.),2.6,sg);tama(K,'body',c,(2.6,2.2,1.7),HIMO,W,name='musubi',n=(7,12))
    for m in(1,-1):
        himo(K,'body',cr([c,c+A_(m*4,1.5,1.6),c+A_(m*9.5,-4,1.6),c+A_(m*11.5,-12,.6),c+A_(m*7.5,-16,1),c+A_(m*3.5,-9,1.8),c+A_(0,-1,.6)],30),(0,0,1),1.35,.85,HIMO,W,6,name='chou');himo(K,'body',cr([c,c+A_(m*2.5,-10,1.4),c+A_(m*6,-21,1.2),c+A_(m*8,-31,.9)],16),(0,0,1),1.35,.8,HIMO,W,6,name='himo_saki');himo(K,'body',cr([c,c+A_(m*6,2.5,.4),c+A_(m*11,3.6,-2)],10),(0,0,1),1.2,.8,HIMO,W,6,name='himo_ue')
    # 黒い 折り返し(前が開く, 金のふち)
    nc=88;ph=np.linspace(.42,2*np.pi-.42,nc);e=np.minimum(ph,2*np.pi-ph);yt=np.interp(e,[.42,.8,1.6,2.4,3.14],[790,786,781,783,784]);yl=np.interp(e,[.42,.55,.75,1.1,1.7,2.4,3.14],[818,824,823,817,813,814,815]);u=np.linspace(0,1,13)
    def at(ph,y,rx,rf,rb,cx=30.,zc=-8):c=np.cos(ph);return np.stack([sg*cx+np.sin(ph)*rx,940-y,zc+np.where(c>0,c*rf,c*rb)],-1)
    rows=[at(ph,yt+12,20.4,19.5,18.6),at(ph,yt+4,21.3,20.3,19.5),at(ph,yt+.2,22.4,21.6,20.6),at(ph,yt+.6,23.8,23,22)]
    for q in u[1:]:k=q**.9;wv=.6*np.sin(ph*6+sg)*q;rows.append(at(ph,yt+(yl-yt)*q,23.8+4.6*k+wv,23+2.6*k+wv,22+5*k+wv))
    P=np.stack(rows);o=P-np.stack([np.full(P.shape[:2],sg*30.),P[...,1],np.full(P.shape[:2],-8.)],-1)+A_(0,2,0);N=sheet(K,'kuro',P,(60,58,66),W,o,1.4,KAWA2,name='orikaeshi_b')
    R=len(rows);k=lambda r,c,i=.95:P[r,c]+N[r,c]*i;pts=[(r,0) for r in range(4,R)]+[(R-1,c) for c in range(1,nc)]+[(r,nc-1) for r in range(R-2,3,-1)];H=np.array([k(*q) for q in pts]);ce=np.array([k(min(max(q[0],5),R-2),min(max(q[1],1),nc-2)) for q in pts]);H=rs(H+nz(ce-H)*1.5,190);Nq=nz(rs(np.array([N[q] for q in pts]),190));himo(K,'metal',H,Nq,2.0,.8,KIN,W,6,name='ori_kin')
boots(1,'L');boots(-1,'R')
