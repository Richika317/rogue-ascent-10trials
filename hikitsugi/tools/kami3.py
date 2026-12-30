# 髪(横・後ろ): 「左右の線を となりと共有する束」で作る (学びのメモ 1章=凡ジニアさん, 9-3=hair-from-video)。kami_astral.py から exec。 使う物: on, HC, hair_, n, ss, nz, PchipInterpolator
r3_=np.random.default_rng(21);KM=dict(tani=.0030,kabu=.0009,mogu=.0016)
def iro(m,t,k=1.):      # 陰の色: 毛先ほど 少し あたたかく。束ごとの色むらは付けない
    c=HC*k*np.stack([m**.85,m**1.12,m**1.32],-1);return c*(1-ss(.45,1.,t)[...,None]*np.array((.10,.21,.27)))
def dan(P,tol=.00035):      # 省いても 形が .35mm も変わらない段を外す
    keep=[0,len(P)-1];st=[(0,len(P)-1)]
    while st:
        a,b=st.pop()
        if b-a<2:continue
        s=np.linspace(0,1,b-a+1)[1:-1,None,None];d=np.linalg.norm(P[a+1:b]-(P[a]*(1-s)+P[b]*s),axis=-1).max(1);i=d.argmax()
        if d[i]>tol:keep.append(a+1+i);st+=[(a,a+1+i),(a+1+i,b)]
    ym=P[...,1].mean(1);keep+=[i for i in range(len(P)) if 1.482<ym[i]<1.530]      # つやの所は 色のために 段を残す
    return np.array(sorted(set(keep)))
def oku(TH,Y,of,m,t,uu,k=1.,ura=None,nb=.30):      # 面を置く。法線は 頭の丸みの法線と まぜて なめらかに
    P,N=on(TH,Y,of);r=dan(P);G=n.gn(P);G=np.where((G*N).sum(-1,keepdims=True)<0,-G,G);G=nz(G*(1-nb)+N*nb);uv=np.stack([np.broadcast_to(uu,Y.shape),np.broadcast_to(t,Y.shape)],-1);P,G,m,t,uv=P[r],G[r],np.broadcast_to(m,Y.shape)[r],np.broadcast_to(t,Y.shape)[r],uv[r]
    c=iro(m,t,k);F=n.grid(len(r),Y.shape[1]);hair_.append((P,G if ura is None else -G,c if ura is None else c*np.array(ura),F,uv))
def sen(nodes,y):return PchipInterpolator(nodes[0][::-1],nodes[1][::-1])(y)
YN=np.array([1.5533,1.530,1.500,1.450,1.400,1.345,1.290,1.240])
def hako(TL,TR,wd,y0,ytip,ysp,off,sub,k=1.,naka=0.,hane=0.,tani=KM['tani'],seed=0,lean=.10,wari=1.,fut=1.7,mag=1.7):      # 1段ぶん: 左の端の線 TL から 右の端の線 TR まで wd の割合で 束を ならべる
    rg=np.random.default_rng(seed);e=np.r_[0,np.cumsum(wd)];e=e/e[-1];tl,tr_=np.array(TL,float),np.array(TR,float);sw=[rg.uniform(-2.2,2.2,3) for _ in e]
    def L(j,y):      # 線 j の 向き(度)。共有するので となりと ぴったり
        f=e[j];b=sen((YN,tl),y)*(1-f)+sen((YN,tr_),y)*f;d=ss(1.50,1.30,y)*(1 if 0<j<len(e)-1 else 0);return b+d*(sw[j][0]*.55*np.sin((1.5-y)*15+sw[j][1])+(b-180)*.045*ss(1.42,1.28,y))
    st_=rg.uniform(.05,1.,len(e))      # 上のほうの 谷の線は 1本ごとに 強さを変える
    for j in range(len(wd)):
        up=j%2;w0=wd[j]/max(wd);ns=sub[0] if w0<.55 else sub[1] if w0<.85 else sub[2];ys=ysp+(rg.uniform(-.012,.034) if w0>.5 else rg.uniform(-.024,.012))*wari;R=46;y=np.linspace(y0,ys,R)[:,None]
        a,b=L(j,y[:,0]),L(j+1,y[:,0]);rad=.112;ov=np.degrees((KM['kabu'] if up else KM['mogu'])/rad);C=15;s=np.linspace(-1,1,C)[None,:];ex=1+ov/np.maximum((b-a)/2,1)
        TH=(a+b)[:,None]/2+(b-a)[:,None]/2*ex[:,None]*s;Y=np.broadcast_to(y,TH.shape);t=(y0-Y)/(y0-ytip(180.));dk=ss(1.535,1.42,Y);W=(b-a)[:,None]*np.pi/180*rad
        def pro(s,Y,W):      # 断面: まん中が ふくらみ, 両はしは谷
            q=np.abs(s);d=ss(1.535,1.42,Y);return off(Y)+np.minimum(.0042,W*.16)*(1-q**2.2)*d-tani*d*np.exp(-((1-np.minimum(q,1))*W/2/.0032)**2)-(.0012 if not up else 0.)*d*q**6
        ks=np.where(s<0,st_[j],st_[j+1]);dk=ss(1.549,1.49,Y)*(ks+(1-ks)*ss(1.455,1.40,Y));sh=1-.62*dk*np.exp(-((1-np.minimum(np.abs(s),1))*W/2/.0015)**2)-.10*dk*np.exp(-((1-np.minimum(np.abs(s),1))*W/2/.0060)**2);u0=rg.uniform(.15,.85);oku(TH,Y,pro(s,Y,W),sh,t,u0+s*.10,k)
        # 先を割る: 大・中・小, 長さは ばらばら
        se=np.r_[0,np.cumsum({1:[1.],2:[.64,.36],3:[.50,.30,.20],4:[.40,.26,.20,.14]}[ns] if rg.uniform()<.5 else {1:[1.],2:[.36,.64],3:[.22,.50,.28],4:[.16,.36,.22,.26]}[ns])]
        for i in range(ns):
            wi=se[i+1]-se[i];p=np.linspace(0,1,20)[:,None];x=np.linspace(-1,1,9)[None,:];s0=se[i]+se[i+1]-1;hs=wi*1.03;ca=(a[-1]+b[-1])/2+(b[-1]-a[-1])/2*s0*ex[-1];hw=(b[-1]-a[-1])/2*hs*ex[-1]
            yt=ytip(ca)+(1-wi)*rg.uniform(.004,.030)*wari+rg.uniform(-.005,.005)*wari;ln_=(ca-184)*lean+rg.uniform(-7,7)*(1.3-wi)*wari;yy=(ys+.004)+(yt-ys-.004)*p;da=(L(j,ys)-L(j,ys+.02)+L(j+1,ys)-L(j+1,ys+.02))/2/.02
            cc=ca-da*(ys-yy)*-1*0+da*np.minimum(.02,ys-yy)*.6+ln_*p**mag+1.2*np.sin(np.pi*p)*np.sign(ln_)*-1;hh=hw*np.maximum(1-p**fut,.012)*(1+.06*np.sin(np.pi*p));TH=cc+hh*x;Y=np.broadcast_to(yy,TH.shape);sg=(s0+hs*x)*(1-p)+x*p*0+p*(s0);W2=np.broadcast_to(hh*2*np.pi/180*rad,TH.shape)
            mz=ss(.02,.40,p);base=(pro(sg*ex[-1],Y,np.full(Y.shape,W[-1,0]))+.0001)*(1-mz)+(off(Y)+np.minimum(.0042,W[-1]*.16)*(1-np.abs(s0)**2.2)*(1-p)+np.minimum(.0034,W2*.32)*(1-x**2)-.0008*(i%2))*mz;cur=naka*p**2+hane*p**2.4*np.interp(ca,[60,120,200,240,300],[1.,.5,.5,1.4,1.4]);tt=(y0-Y)/(y0-ytip(180.));sh=(1-.30*np.abs(x)**7*ss(.05,.35,p))*((1-.55*np.exp(-((1-np.minimum(np.abs(sg*ex[-1]),1))*W[-1,0]/2/.0015)**2)-.10*np.exp(-((1-np.minimum(np.abs(sg*ex[-1]),1))*W[-1,0]/2/.0060)**2))*(1-mz)+mz);u1=rg.uniform(.15,.85)
            oku(TH,Y,base+cur,sh,tt,u1+x*.06,k,nb=.28);oku(TH,Y,base+cur-np.minimum(.0050,W2*.45)*np.sqrt(np.clip(1-x**2,0,1))-.0008,sh,tt,u1+x*.06,k,ura=(.90,.77,.69),nb=.40)
# 外の段: てっぺんから 放射に流れる
TL=[56,58,61,70,87,94,97,98];TR=[306,300,285,276,268,263,261,261]
hako(TL,TR,[9,14,6,12,8,15,5,11,13,6,10,7],1.5525,lambda th:float(np.interp(th,[92,120,150,180,215,240,268],[1.300,1.302,1.297,1.299,1.303,1.312,1.322])),1.362,lambda Y:.0010+.0030*ss(1.548,1.49,Y),(1,2,3),hane=.0060,seed=4)
# 流れの束: 手本の後ろの絵で 上に重なって見える 5本 (線は なめらかに 面から出る)
def bv(p):
    x=-(p[0]-405)*.51e-3;y=1.60-p[1]*.51e-3;lo,hi=0.,89.
    for _ in range(40):
        m=(lo+hi)/2
        if rs(180-m*np.sign(x) if x else 180.,y)*np.sin(np.radians(m))<abs(x):lo=m
        else:hi=m
    return (180-np.sign(x)*lo,y)
def nagare(path,w,tip_hane,o=.0052,seed=0):
    rg=np.random.default_rng(seed);p=cc([bv(q) for q in path],40);t=np.linspace(0,1,40)[:,None];wd=np.interp(t[:,0],np.linspace(0,1,len(w)),w)[:,None]/2;x=np.linspace(-1,1,13)[None,:];TH=p[:,:1]+wd*x;Y=np.broadcast_to(p[:,1:],TH.shape);W=wd*2*np.pi/180*.112;r=ss(.12,.55,t);of=.0010+.0030*ss(1.548,1.49,Y)+r*(o-.003)+np.minimum(.0046,W*.22)*np.sqrt(np.clip(1-x**2,0,1))*r-.0030*(1-r)+tip_hane*t**4;sh=1-.34*np.abs(x)**7*r;u=rg.uniform(.2,.8);oku(TH,Y,of,sh,t,u+x*.08);oku(TH,Y,of-np.minimum(.0040,W*.35)*np.sqrt(np.clip(1-x**2,0,1))*r-.0008,sh,t,u+x*.08,ura=(.90,.77,.69))
nagare([(396,120),(372,210),(338,310),(292,410),(236,492),(160,556)],[10,14,15,13,8,0],.010,seed=1)
nagare([(418,120),(452,200),(496,300),(540,400),(604,486),(700,534)],[10,14,15,13,8,0],.014,.0060,seed=2)
nagare([(408,140),(412,240),(424,340),(452,430),(492,506),(552,566)],[8,11,12,11,7,0],.007,.0070,seed=3)
nagare([(392,140),(366,260),(352,360),(340,440),(312,520),(268,582)],[8,10,11,9,6,0],.006,.0066,seed=4)
nagare([(430,120),(520,200),(590,300),(632,390),(664,455),(690,512)],[10,13,14,12,7,0],.020,.0050,seed=5)
# 中の段: えりあし。内巻き
TL2=[66,68,72,82,98,103,106,108];TR2=[296,294,291,281,262,257,254,252]
hako(TL2,TR2,[10,13,7,15,9,12,6,14,9],1.455,lambda th:float(np.interp(th,[100,130,180,230,262],[1.281,1.271,1.264,1.270,1.280])),1.318,lambda Y:-.0058+0*Y,(1,2,3),k=.90,naka=-.0165,seed=9,lean=-.085,wari=.60,fut=2.3,mag=2.6)
# 内がわの 幕: 首のうしろに すき間を見せない。すじを付けない 1枚
th=np.linspace(98,262,60)[None,:];v=np.linspace(0,1,20)[:,None];Y=(1.45-(1.45-1.283)*v)*np.ones_like(th)
for sg,o_,q_ in((1,-.0200,.74),(-1,-.0220,.68)):
    P,N=on(th*np.ones_like(v),Y,o_-.010*v**2);hair_.append((P,N*sg,HC*q_*np.array((.94,.80,.72))*np.ones(P.shape),n.grid(20,60),np.full(Y.shape+(2,),.5)))

# 顔の横〜耳のうしろの 巻き毛: 手本では 左(リボン側)に ゆるい巻き毛が 肩へ落ちる
def maki(path,w,thk=.0062,col=1.,suji=2):
    q=np.array(path,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];t=np.linspace(0,s[-1],40);C=np.stack([PchipInterpolator(s,q[:,i])(t) for i in range(3)],-1);C=gf1(C,1.5,axis=0,mode='nearest');T=nz(np.gradient(C,axis=0));R_=nz(C*[1,0,1]-np.array((0,0,-.01)));V=nz(np.cross(T,R_));ww=np.interp(np.linspace(0,1,40),np.linspace(0,1,len(w)),w)[:,None]/2;tab3((C-V*ww).tolist(),(C+V*ww).tolist(),thk=thk,k=34,c=13,col=col,suji=suji,arch=.10,dk_=.10)
maki([(.090,1.462,-.026),(.108,1.420,-.030),(.121,1.382,-.026),(.127,1.346,-.004),(.119,1.312,.026),(.098,1.287,.046)],[.018,.026,.026,.022,.015,.0005])
maki([(.094,1.455,-.036),(.113,1.408,-.040),(.125,1.360,-.030),(.131,1.322,-.004),(.143,1.298,.022),(.160,1.290,.026)],[.018,.026,.025,.019,.011,.0005],col=.97)
maki([(.090,1.435,-.034),(.103,1.392,-.036),(.111,1.350,-.022),(.107,1.312,.006),(.112,1.284,.022)],[.014,.022,.021,.014,.0005],col=.94)
maki([(-.094,1.462,-.030),(-.111,1.415,-.038),(-.120,1.370,-.038),(-.124,1.328,-.026),(-.116,1.292,-.010),(-.103,1.272,.004)],[.016,.026,.027,.022,.014,.0005],col=.98)
maki([(-.092,1.450,-.042),(-.109,1.400,-.050),(-.119,1.350,-.046),(-.128,1.312,-.032),(-.146,1.292,-.028)],[.016,.024,.024,.016,.0005],col=.95)
# 耳のうしろを うめる 幅の広い束(下地を 見せない)
for sg in(-1,1):
    d_=.0105 if sg>0 else .0045;maki([(sg*.078,1.468,-.010+d_),(sg*.083,1.425,-.020+d_),(sg*.082,1.385,-.022+d_),(sg*.082,1.345,-.020+d_),(sg*.087,1.305,-.014+d_*.5),(sg*.080,1.280,.000)],[.020,.036,.040,.034,.020,.0005],col=.84,suji=3)
    maki([(sg*.074,1.440,-.006+d_),(sg*.076,1.400,-.014+d_),(sg*.076,1.360,-.016+d_),(sg*.077,1.318,-.014+d_),(sg*.075,1.288,-.016+d_)],[.020,.034,.036,.024,.0005],col=.88,suji=2)
# 左: 耳のうしろから 首の前へ 流れる 大きな束 (手本 60°/90°: 首の横を かくす)
maki([(.078,1.425,-.004),(.0780,1.385,-.002),(.0770,1.350,.0040),(.0770,1.322,.0190),(.0700,1.303,.0390),(.0600,1.294,.0600)],[.020,.032,.036,.032,.020,.0005],col=.97,suji=3)
maki([(.082,1.410,-.018),(.0840,1.365,-.014),(.0880,1.330,.0020),(.0870,1.304,.0220),(.0780,1.288,.0420)],[.018,.030,.032,.022,.0005],col=1.,suji=2)
# 右: こめかみから 耳の上を通って うしろへ 流れる束 (手本 270°: 耳の上が 少しかくれる)
maki([(-.0920,1.485,.030),(-.1050,1.445,.0160),(-.1065,1.415,.0000),(-.0990,1.385,-.0140),(-.0940,1.335,-.0200)],[.012,.024,.026,.018,.0005],col=1.,suji=2)
maki([(-.0940,1.470,.012),(-.1070,1.430,-.0050),(-.1050,1.395,-.0200),(-.1010,1.355,-.0260),(-.0980,1.315,-.0250)],[.012,.022,.024,.017,.0005],col=.97,suji=2)
