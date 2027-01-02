# 顔の面: エルフィン第3版(本人OK)の 面の式を, ミレイの 顔の長さ・あごの線に 合わせて使う
_mm=lambda y:np.where(y<1299,y,y)      # 目の高さ 1299mm = py160.5
KZ_=PC([1205,1215,1223,1225.7,1229,1235,1242,1249,1255,1262,1270,1278,1285,1292,1300,1307,1316,1330,1345,1360,1375,1395,1415,1435,1450],[52,62,69.5,71.4,74.2,78.8,83.5,88,91,92.6,91.5,88.5,85.3,84.4,85.6,88.2,91,93.5,93.6,92,88.5,81,70,50,30])
KHB_=PC([1215,1225.6,1226.2,1228.5,1232,1239,1246.6,1255,1264,1272,1280,1290,1300,1310,1330,1360,1390,1410,1430,1450],[1,2,6.5,15,25.5,40,50,56.5,61.5,66.5,71.5,77.5,81.5,84,85.5,84.5,79,72,60,40])
NH_=PC([1252,1259,1264,1271,1275.5,1278.1,1281.2,1283.7,1287.7,1291],[0,.8,2.4,6.4,10.2,12.2,7.6,3.6,.7,0]);NW_=PC([1252,1264,1271,1278,1284,1291],[7.5,7,6.6,5.6,5,5])
CF_=[PC([1225.7,1231,1246.6,1264,1280,1297,1330,1390,1450],v) for v in([52,44,26,22,22,16,12,8,4],[1.8,1.8,1.75,1.8,1.75,2.2,2.1,2.1,2.],[1.9,2.0,2.1,2.2,2.3,2.6,2.2,2.,2.])]
MY=160.5;FV=(207.3-MY)*2/(1299-1225.6)
def ym(py):d=(MY-np.asarray(py,float))*2;return 1299+np.where(d<0,d/FV,d/1.10)
def pyof(y):d=np.asarray(y,float)-1299;return MY-np.where(d<0,d*FV,d*1.10)/2
def face_z(X,py,hana=True):
    x=np.asarray(X,float)*2;y=np.clip(ym(py),1215,1450);W=KHB_(y);z0=KZ_(y);c=[f(np.maximum(y,1225.7)) for f in CF_];s=np.clip(np.abs(x)/W,0,1);z=c[0]+(z0-c[0])*np.maximum(1-s**c[1],0)**(1/c[2])
    k=np.exp(-((np.abs(x)-46)/27)**4)*np.where(y>1303,np.exp(-((y-1303)/27)**4),np.exp(-((y-1303)/21)**4));z=z*(1-k)+np.interp(np.abs(x),[0,10,23,33,42,53,62,69,76,84],[84,82.5,76.5,72,68,63.5,58.5,50.5,38,26])*k
    return (z+(NH_(np.clip(y,1252,1291))*np.exp(-np.abs(x/NW_(np.clip(y,1252,1291)))**1.7) if hana else 0))/2-3-3.5*ss(130,108,py)
HD=W1(head=1)
ysf=np.r_[np.arange(1225.6,1230,.55),np.arange(1230,1254,1.5),np.arange(1254,1297,.8),np.arange(1297,1350,2.),np.arange(1350,1392,4.)];tt=np.linspace(-1,1,125);sx=np.sign(tt)*np.abs(tt)**1.3;pyf=pyof(ysf)[:,None]*np.ones(125);Xf=KHB_(ysf)[:,None]*sx/2;F_=np.stack([Xf,940-pyf,face_z(Xf*.9999,pyf)],-1)
uvf=lambda P:np.stack([(P[...,0]+44)/88,(940-P[...,1]-121)/88],-1).reshape(-1,2).clip(.002,.998)
K.add('face',F_,gn(F_,out=(0,0,1)),(255,255,255),HD,grid(*F_.shape[:2]),'kao',uv=uvf(F_));SKUV=lambda n:np.tile((.5,.93),(n,1))
k0=int(np.argmin(np.abs(ysf-1262)));v=np.linspace(0,1,7)[:,None]
for c_ in(0,124):
    e=F_[k0:,c_];sg=np.sign(sx[c_]);b=np.stack([e[:,0]*.72,e[:,1],np.full(len(e),-16.)],1);Q=e[None]*(1-v[...,None])+b[None]*v[...,None];Q[...,0]+=sg*2.2*np.sin(np.pi*v);K.add('skin',Q,gn(Q,out=(sg,0,0)),SKIN,HD,grid(*Q.shape[:2]),'kao_yoko')
B_=np.r_[F_[k0:0:-1,0],F_[0,::4],F_[1:k0+1,124]];wb=ss(.72,1.,np.abs(B_[:,0])/np.abs(B_[:,0]).max());b=np.stack([B_[:,0]*(.60+.10*wb),np.full(len(B_),940-201.)+wb*(F_[k0,0,1]-739),-1-14*wb],1);Q=B_[None]*(1-v[...,None])+b[None]*v[...,None];Q[...,1]-=1.2*np.sin(np.pi*v)*(1-wb)*0;K.add('skin',Q,gn(Q,out=(0,-1,0)),SKIN,HD,grid(*Q.shape[:2]),'ago')
# 耳
for sg in(1,-1):
    R_=Rz(-sg*10)@Ry(sg*20);c=A_(sg*44.5,940-170,0);tama(K,'skin',c,(2.6,10.2,6.0),SKIN,HD,R_,(12,20),2.1,'mimi');tama(K,'skin',c+R_@A_(sg*1.35,-.3,.7),(1.9,7.4,3.9),(232,150,142),HD,R_,(10,16),2.1,'mimi_naka')
MEZ=[float(face_z(x,161.,False)) for x in(-21,21)];print('目の面 z(m)',np.array(MEZ)*S,'場所',(.042,(940-161)*S))
