# ---- 16. 水色の 長い布(後ろ, 左右2枚)。後ろの絵の画素で りんかくを なぞった
UZ=lambda y:np.interp(y,[385,420,460,510,560,620,700,760,840],[-50,-65,-80,-95,-107,-118,-130,-138,-149])      # 横の絵: 高さ → 後ろへの出
def hane(s,OUT,IN,tip,name,hida,seed):
    """OUT,IN=外がわ/内がわの線(px,py)。tip=すその 折れ線 [(u, py)] : 列 u の 下のはし"""
    nc,nr=72,46;u=np.linspace(0,1,nc);O,I=np.array(OUT,float),np.array(IN,float);ty=np.interp(u,[a for a,_ in tip],[b for _,b in tip]);fo=lambda y:np.interp(y,O[:,1],O[:,0]);fi=lambda y:np.interp(y,I[:,1],I[:,0]);t=np.linspace(0,1,nr)[:,None];Y=386+(ty[None]-386)*t
    sm=lambda f:(lambda y:sum(f(np.clip(y+d,398,840)) for d in(-8,-4,0,4,8))/5);X=sm(fo)(Y)*(1-u)+sm(fi)(Y)*u;x=360-X;g=ss(400,560,Y)
    wv=np.sin(u*hida*np.pi*2+seed)+.4*np.sin(u*hida*3.7*np.pi+seed*2);Z=UZ(Y)-(3+5*g)*wv*ss(440,500,Y)+ (np.abs(x)/110)**2*(18-13*ss(560,760,Y))*ss(440,540,Y)+1.5*np.sin(Y/45+seed)*g;xx=np.clip(x,-96,96);zs=np.array([SUK.p(SUK.th(360-xx[i],np.minimum(Y[i],540),'b'),np.minimum(Y[i],540),3.6+2*ss(404,428,Y[i])+ss(455,495,Y[i])*14)[:,2] for i in range(nr)]);k_=ss(420,500,Y);Z=zs*(1-k_)+np.minimum(Z,zs)*k_;EZ=np.interp(Y[:,0],[386,413,440,480,555,640,760],[-50,-57,-62,-70,-84,-100,-118] if s<0 else [-26,-27,-30,-35,-50,-76,-112])[:,None];k2=np.clip(1-u/.34,0,1)[None]**1.5;Z=Z*(1-k2)+np.maximum(Z,EZ)*k2
    top=SUK.r(np.pi+np.arctan2(-x,60)*0,np.minimum(Y,500.))*0;P=np.stack([x,940-Y,Z],-1);c1,c2=np.array((122,154,198.)),np.array((166,190,224.));q=ss(400,640,Y)[...,None];C=c1*(1-q)+c2*q;C=C*(1-.07*ss(.2,-1.,wv)[None,:,None]*ss(398,470,Y)[...,None])
    nm=[f'tl{"L" if s>0 else "R"}{i}' for i in(1,2,3,4)];Wc=Wchain(nm)
    def W(Q):r=Wc(Q);k=ss(545,500,Q[:,1]);k=ss(510,545,Q[:,1]);r*=(1-k)[:,None];r[:,BI['hips']]+=k;return r
    sheet(K,'sora',P,C,W,(0,0,-1),.9,C*.93,name=name,ao=1-.25*ss(.2,-1.2,wv)[None]*ss(430,520,Y))
# 本人の右(後ろの絵の右)
hane(-1,[(402,386),(409,400),(422,424),(440,450),(465,490),(496,540),(521,575),(544,640),(556,700),(559,760),(556,840)],[(335,398),(330,420),(332,470),(345,530),(355,620),(366,700),(385,760),(400,790),(436,840)],[(0,548),(.03,566),(.055,596),(.085,610),(.11,596),(.15,574),(.2,612),(.24,690),(.27,760),(.295,757),(.33,722),(.40,676),(.46,652),(.52,664),(.56,700),(.60,742),(.68,772),(.78,790),(.86,806),(.93,830),(1,792)],'hane_R',2.2,.4)
# 本人の左
hane(1,[(312,386),(302,398),(279,424),(259,455),(232,500),(210,555),(195,590),(205,640),(225,680),(250,720)],[(322,398),(318,425),(310,460),(304,520),(301,600),(298,650),(289,712),(287,760)],[(0,578),(.05,594),(.12,570),(.22,604),(.32,636),(.40,664),(.55,678),(.72,686),(.84,694),(.94,714),(1,690)],'hane_L',1.6,2.1)
# ---- 17. 足  (py: 中心X, 半分の幅, 前z, 後ろz) 左右対称
ASI=tab([(440,40,41,44,-46),(470,42,41,45,-44),(500,43,39.5,42,-40),(520,43,39,41.5,-36),(540,42.5,37.5,41.5,-32),(560,42,36,41,-30.5),(580,40,33,40,-29),(600,37.5,29.5,37,-27),(620,36,26.5,33.5,-25),(640,34.8,24,29.5,-23.5),(655,34.3,23,27.5,-23),(668,34.6,23,26.5,-24),(682,36,23,21,-27),(700,39,23.3,16.5,-34),(720,41,23.8,13.5,-40.5),(740,41,23.3,11.5,-43),(760,40,22.5,10.5,-43)])
def asi_r(ph,py,n=2.1):
    cx,w,f,b=ASI(py);zc=(f+b)/2-1;s,c=np.sin(ph),np.cos(ph);d=np.where(c>=0,f-zc,zc-b);r=((np.abs(s)/w)**n+(np.abs(c)/d)**n)**(-1/n);return cx,zc,r
def asi_p(ph,py,off=0,sg=1):cx,zc,r=asi_r(ph,py);r=r+off;return np.stack([(cx+np.sin(ph)*r*sg)*sg if 0 else sg*cx+np.sin(ph)*r,940-np.broadcast_to(py,np.shape(ph)),zc+np.cos(ph)*r],-1)
def LEG(s):return Wrow([(0,{'foot'+s:1}),(40,{'foot'+s:1}),(74,{'shin'+s:1}),(238,{'shin'+s:1}),(268,{'shin'+s:.65,'leg'+s:.35}),(292,{'shin'+s:.3,'leg'+s:.7}),(322,{'leg'+s:1}),(900,{'leg'+s:1})])
NA=64;PH=np.linspace(0,2*np.pi,NA,endpoint=False)
def asi(sg,s):
    G,PY=np.meshgrid(PH,np.r_[np.linspace(478,534,34),np.linspace(537,752,46)]);P=asi_p(G,PY,0,sg);KGE=ss(1.2,-1.2,PY-(517+3.2*np.sin(G*5+sg)+2*np.sin(G*11)))[...,None];SKC=np.array(SKIN)*(1-KGE)+np.array((230,166,154))*KGE;BK=(ss(.1,-.9,np.cos(G))*.75)[...,None];SKC=SKC*(1-BK)+np.array((234,188,178))*BK;ax=np.stack([np.broadcast_to(sg*ASI(PY)[0],PY.shape),P[...,1],asi_r(G,PY)[1]],-1);hz=np.exp(-((PY-668)/11)**2)*np.exp(-((G-np.pi)%(2*np.pi)-np.pi)**2/.5) ;P[...,2]+=1.6*hz
    if sg>0:surf(K,'skin',P,SKC+np.array([2,-16,-14])*(hz*.55)[...,None],LEG(s),P-ax,True,'asi_hada');return
    surf(K,'skin',P[:38],SKC[:38],LEG(s),(P-ax)[:38],True,'asi_hada')
    # くつ下: 上は 前が 535, 横 526 。濃いレース
    top=536-9*np.sin(PH)**2-4*(np.cos(PH)<0)*np.cos(PH)**2;u=np.linspace(0,1,60)[:,None];PY=top+(752-top)*u**1.05;G=np.broadcast_to(PH,PY.shape);P=asi_p(G,PY,.9,sg);ax=np.stack([np.broadcast_to(sg*ASI(PY)[0],PY.shape),P[...,1],asi_r(G,PY)[1]],-1);surf(K,'tights',P,(106,76,74),LEG(s),P-ax,True,'kutsusita')
    # レースの帯(下のはしは 花びらの形)
    sc=560+9.5*np.abs(np.sin(PH2*4.5))**.7+3*np.sin(PH2*9+.5) if 0 else None;a=np.linspace(0,2*np.pi,216,endpoint=False);tp=np.interp(a,np.r_[PH,2*np.pi],np.r_[top,top[:1]]);bo=562+11*np.abs(np.sin(a*5))**.75;u=np.linspace(0,1,9)[:,None];PY=tp+(bo-tp)*u;P=asi_p(np.broadcast_to(a,PY.shape),PY,1.5,sg);surf(K,'tights',P,(70,48,50),LEG(s),(P-A_(sg*42,0,4))*A_(1,0,1),True,'lace')
    for k in range(10):
        c=(k+.5)*np.pi/5
        for dx,y0,r,ro in((-.11,557,4.6,1),(.11,557,4.6,-1),(0,566,3.6,1),(-.2,547,3.4,-1),(.2,547,3.4,1)):
            L=uzu(0,0,r,90,1.3,16,ro);ph=c+dx+L[:,0]/36;P=asi_p(ph,y0+L[:,1],2.0,sg);himo(K,'linem',P,nz((P-A_(sg*42,0,4))*A_(1,0,1)),.42,.2,(40,24,28),LEG(s),4,name='lace_moyo')
    for off in(0.,11.5):
        P=asi_p(a[::2],(tp+off)[::2],1.9,sg);himo(K,'linem',P,nz((P-A_(sg*42,0,4))*A_(1,0,1)),.6,.35,(44,27,31),LEG(s),4,True,name='lace_fuchi')
asi(1,'L');asi(-1,'R')
fl=lambda px,sg,py:np.arcsin(np.clip((px-360-sg*ASI(py)[0])/ASI(py)[1],-.98,.98))      # 正面の横の場所 → 足の φ
# ガーター: 右 x=315..320 (505→545)
def obi(L,sg,s,w,off,C,name,mat='leather',W=None):
    P=np.array([asi_p(np.array(fl(x,sg,y)),np.array(float(y)),off,sg) for x,y in cr(np.array(L,float),24)]);N=nz((P-np.array([[sg*ASI(940-p[1])[0],p[1],2] for p in P])));himo(K,mat,P,N,w,.7,C,W or LEG(s),8,name=name);return P,N
P,N=obi([(313,478),(314.5,505),(316,522),(317,538)],-1,'R',3.6,1.4,(104,56,50),'garter_R');c=P[-1];enban(K,'metal',c+N[-1]*.6,N[-1],(3.4,4.6),1.6,(168,138,92),LEG('R'),16,'garter_kana')
P,N=obi([(415,478),(412,505),(409.5,525),(408,545)],1,'L',4.6,1.4,(116,65,57),'garter_L');obi([(408,556),(407,570),(405.5,586)],1,'L',5.0,1.5,(116,65,57),'garter_shita')
# ふとももの ベルト(左)
a=np.linspace(0,2*np.pi,90,endpoint=False);yb2=551-2.5*np.cos(a)*0+2*np.sin(a)**2*-1;rows=[asi_p(a,yb2+d,o,1) for d,o in((-8.2,.3),(-7.4,1.7),(-3,2.1),(3,2.1),(7.4,1.7),(8.2,.3))];P=np.stack(rows);surf(K,'leather',P,(120,68,59),LEG('L'),(P-A_(42,0,4))*A_(1,0,1),True,'momo_belt')
def waku2(px,py,w,h,sg,s,off=3.2,pin=0):
    ph=float(fl(px,sg,py));c=asi_p(np.array(ph),np.array(float(py)),off,sg);N=nz((c-A_(sg*ASI(py)[0],0,4))*A_(1,0,1));T=nz(np.cross(A_(0,1,0),N));q=np.linspace(0,2*np.pi,26,endpoint=False);sgn=lambda v:np.sign(v)*np.abs(v)**.35;himo(K,'metal',c+T*(sgn(np.cos(q))*w)[:,None]+A_(0,1,0)*(sgn(np.sin(q))*h)[:,None],N,.85,.8,BRASS,LEG(s),7,True,name='momo_kana')
    if pin:himo(K,'metal',[c-T*w,c+N*.8,c+T*w],A_(0,1,0),.7,.7,BRASS,LEG(s),6,name='momo_bo')
waku2(408.5,551,7.6,9,1,'L');waku2(379,551,4.2,6.6,1,'L',pin=1);waku2(434,551,1.2,8.6,1,'L')
for px in(394,421):ph=float(fl(px,1,551));c=asi_p(np.array(ph),np.array(551.),2.2,1);enban(K,'body',c,(c-A_(42,c[1],4)),1.1,.3,(52,26,28),LEG('L'),10,'ana')
# ---- 18. ブーツ  (py: 中心X, 半分の幅, 前z, 後ろz, 角ばり)
BT=tab([(744,40,21,13,-40,2),(760,39,21.3,15.5,-41.5,2),(780,38.3,20.6,17.5,-41.5,2),(800,37.5,20,15.5,-40,2),(820,36,18,13.5,-37,2),(840,34,15,12,-33,2),(852,33,14,11,-32,2),(862,33,15.6,11.5,-32.8,2),(872,33,16,13,-31.8,2),(882,32.5,15,18,-34.5,2.05),(892,32.3,15.5,25,-38.5,2.1),(900,32.5,16.5,32,-41,2.15),(906,33,18,42,-41.8,2.25),(912,33,19.6,54,-42.2,2.3),(917,33,20.8,62,-42.3,2.4),(923,33,21.6,67,-42,2.45),(929,33,21.8,68.5,-41,2.5),(933.5,33,21,67.5,-40,2.5)])
def bt_p(ph,py,off=0,sg=1):
    cx,w,f,b,n=BT(py);zc=np.interp(py,[744,870,905,934],[-13,-10,-4,0]);s,c=np.sin(ph),np.cos(ph);d=np.where(c>=0,f-zc,zc-b);n=np.where(c>=0,n,2.);toe=1+.0*ss(895,925,py);ww=w*(1+.06*ss(900,925,py)*np.sin(np.pi*np.clip(c,0,1))-.10*ss(900,925,py)*np.clip(-c,0,1)-.05*ss(880,905,py)*(c<0));r=((np.abs(s)/ww)**n+(np.abs(c)/d)**n)**(-1/n)+off;return np.stack([sg*cx+np.sin(ph)*r+sg*3.0*ss(905,925,py)*np.clip(c,0,1)**2*0,940-np.broadcast_to(py,np.shape(ph)),zc+np.cos(ph)*r],-1)
def boots(sg,s):
    yb=lambda z:np.interp(z,[-60,-13,-4,6,18,30,80],[914.5,915.5,919,926,932.5,935.2,935.5])      # 底の 高さ: かかとの上 → 土ふまず → つま先
    a=np.linspace(0,2*np.pi,84,endpoint=False);py=np.r_[np.linspace(744,850,26),np.linspace(852,886,18),np.linspace(888,933.5,26)];G,PY=np.meshgrid(a,py);P=bt_p(G,PY,0,sg);fo=np.exp(-((PY-866)/11)**2)*(np.sin(G*2+PY*.42+sg)*1.1+np.sin(G*3-PY*.3)*.7);ax=np.stack([np.full(PY.shape,sg*33.),P[...,1]-2,np.interp(PY,[744,890,934],[-13,-8,8])],-1);P+=nz((P-ax)*A_(1,0,1))*fo[...,None];zb=bt_p(a,np.full(84,933.),0,sg)[:,2];yt=yb(zb);P[...,1]=np.where(PY>876,940-(876+(PY-876)*(yt-876)[None]/57.5),P[...,1]);surf(K,'leather',P,BOOT,LEG(s),P-ax,True,'boots',ao=1-.35*ss(.3,-1.2,fo))
    # 底: 前の うすい底 / かかと
    def soko(rows,C):
        L=np.stack(rows);surf(K,'body',L,C,LEG(s),L-L.mean((0,1)),True,'soko');K.add('body',np.r_[[L[-1].mean(0)],L[-1]],np.tile(A_(0,-1,0),(len(a)+1,1)),C,LEG(s),[(0,1+i,1+(i+1)%len(a)) for i in range(len(a))],'soko_shita')
    b0=bt_p(a,np.full(84,933.),1.0,sg);mk=lambda d,o:np.stack([sg*33+(b0[:,0]-sg*33)*o,940-(yb(b0[:,2])+d),13+(b0[:,2]-13)*o],1);soko([mk(-1.6,.995),mk(-.8,1.03),mk(3.4,1.03),mk(4.4,1.0)],(46,34,38))
    h=lambda y,k,zc=-26.5:np.stack([sg*33+np.sign(np.sin(a))*np.abs(np.sin(a))**.75*18.4*k,np.full(84,940.-y),zc+np.where(np.cos(a)>0,np.sign(np.cos(a))*np.abs(np.cos(a))**.45*15.5*k,np.cos(a)*15.8*k)],1);soko([h(914.5,1.03),h(917,1.02),h(930,.93),h(939,.90),h(940,.88)],(44,33,37))
    # つま先と かかとの 縫い目
    Q=cr([bt_p(np.array(x),np.array(float(y)),.35,sg) for x,y in((-1.25,921),(-.95,911),(-.6,903),(-.28,898),(0,896),(.28,898),(.6,903),(.95,911),(1.25,921))],40);himo(K,'linem',Q,nz(Q-A_(sg*33,20,5)),.5,.25,(84,42,40),LEG(s),4,name='nui_saki')
    for m in(1,-1):Q=cr([bt_p(np.array(m*x),np.array(float(y)),.35,sg) for x,y in((1.75,917),(1.85,908),(2.15,896),(2.6,886),(3.14,882))],24);himo(K,'linem',Q,nz(Q-A_(sg*33,30,-20)),.45,.25,(84,42,40),LEG(s),4,name='nui_kakato')
    # ひも: 金の穴と ばってん
    ph=lambda y:.47-.05*ss(780,860,y)+.10*ss(866,893,y);ys_=[776,797,820,844,866,880,892]
    for m in(1,-1):
        Q=cr([bt_p(np.array(m*(ph(y)-.10)),np.array(float(y)),.5,sg) for y in np.linspace(752,893,14)],44);himo(K,'linem',Q,nz(Q-A_(sg*33,0,-12)*1-Q*A_(0,1,0)),.6,.35,(88,44,42),LEG(s),5,name='mae_fuchi')
        for y in ys_[1:]:q=bt_p(np.array(m*ph(y)),np.array(float(y)),.4,sg);enban(K,'metal',q,q-A_(sg*33,q[1]-2,-12),1.5,.9,BRASS,LEG(s),10,'ana_kin')
        for y0,y1 in zip(ys_[:-1],ys_[1:]):
            L=[bt_p(np.array(m*ph(y0)*k0+(-m)*ph(y1)*k1),np.array(y0*(1-u)+y1*u),1.1+.5*(m>0)*np.sin(np.pi*u),sg) for u,k0,k1 in((t_,1-t_,t_) for t_ in np.linspace(0,1,8))];himo(K,'body',L,nz(np.array(L)-np.array(L)*A_(0,1,0)-A_(sg*33,0,-12)),1.0,.7,(74,40,42),LEG(s),6,name='himo')
    c=bt_p(np.array(0.),np.array(770.),2.2,sg);tama(K,'body',c,(2.3,1.9,1.5),(74,40,42),LEG(s),name='musubi',n=(7,12))
    for m in(1,-1):
        himo(K,'body',cr([c,c+A_(m*4,1.5,1.5),c+A_(m*9,-5,2),c+A_(m*10.5,-16,2),c+A_(m*7,-21,2),c+A_(m*3.5,-13,2.2),c+A_(0,-1,.6)],30),(0,0,1),1.15,.75,(74,40,42),LEG(s),6,name='chou');himo(K,'body',cr([c,c+A_(m*2.5,-10,1.2),c+A_(m*4,-24,1),c+A_(m*4.5,-38,.6)],16),(0,0,1),1.15,.7,(74,40,42),LEG(s),6,name='himo_saki');himo(K,'body',cr([c,c+A_(m*6,2.5,.6),c+A_(m*10.5,3.5,-1.5)],10),(0,0,1),1.0,.7,(74,40,42),LEG(s),6,name='himo_ue')
    # 白い 折り返し: 前が開く
    nc=88;ph=np.linspace(.50,2*np.pi-.50,nc);e=np.minimum(ph,2*np.pi-ph);ph2=np.linspace(.95,2*np.pi-.95,nc);yt=np.interp(e,[.5,.9,1.6,2.4,3.14],[748,742,736,734,733.5]);yl=np.interp(e,[.5,.62,.8,1.2,1.7,2.4,3.14],[799,802,798,789,781,777,775.5]);rows=[];u=np.linspace(0,1,13)
    def at(ph,y,rx,rf,rb,cx=40.5,zc=-14):c=np.cos(ph);return np.stack([sg*cx+np.sin(ph)*rx,940-y,zc+np.where(c>0,c*rf,c*rb)],-1)
    rows=[at(ph,yt+9,22.5,26,28),at(ph,yt+3,23.4,27,29),at(ph,yt-.4,24.6,28.4,30.5),at(ph,yt+.4,26.0,29.8,32)]
    for q in u[1:]:
        k=q**.9;p=ph*(1-q)+(ph*(1-.55*np.exp(-(e-.5)/.35)*0)+0)*q;wv=.9*np.sin(ph*7+sg)*q;rows.append(at(p+np.sign(np.pi-p)*.0,yt+(yl-yt)*q,26+10.5*k+wv,30+3*k+wv,32+10*k+wv))
    P=np.stack(rows);o=P-np.stack([np.full(P.shape[:2],sg*40.5),P[...,1],np.full(P.shape[:2],-14.)],-1)+A_(0,2,0);W=LEG(s);N=sheet(K,'white',P,WHITE,W,o,1.3,(216,214,230),name='orikaeshi')
    R=len(rows);k=lambda r,c,i=.9:P[r,c]+N[r,c]*i;pts=[(r,0) for r in range(4,R)]+[(R-1,c) for c in range(1,nc)]+[(r,nc-1) for r in range(R-2,3,-1)];H=np.array([k(*q) for q in pts]);ce=np.array([k(min(max(q[0],5),R-2),min(max(q[1],1),nc-2)) for q in pts]);H=H+nz(ce-H)*1.2;H=rs(H,190);Nq=nz(rs(np.array([N[q] for q in pts]),190));himo(K,'body',H,Nq,1.9,.75,(190,162,116),W,6,name='ori_kin')
    pts=[(r,2) for r in range(5,R-2)]+[(R-3,c) for c in range(2,nc-2)]+[(r,nc-3) for r in range(R-3,4,-1)];H=rs(np.array([k(*q,.75) for q in pts]),150);himo(K,'linem',H,nz(rs(np.array([N[q] for q in pts]),150)),.3,.2,(176,172,196),W,4,name='ori_nui')
boots(1,'L');boots(-1,'R')
