# 顔の面を 手本の横顔(74コマ目)・ななめ(68,64,60,55,45コマ目)・正面(18コマ目)の線から作り直す。数字は mm(モデルの座標)
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix as _coo,diags as _dg
from scipy.sparse.linalg import spsolve as _sp
# まん中の線(鼻なし): 高さ, 前への出
KZ=PchipInterpolator([1215,1223,1225.7,1229,1235,1242,1249,1255,1262,1270,1278,1285,1292,1300,1307,1316,1330,1345,1360,1375,1395,1415,1435,1450],[62,69.5,71.4,74.2,78.8,83.5,88,91,92.6,91.5,88.5,85.3,84.4,85.6,88.2,91,93.5,93.6,92,88.5,81,70,50,30])
KHB=PchipInterpolator([1215,1225.6,1226.2,1228.5,1232,1239,1246.6,1255,1264,1272,1280,1290,1300,1310,1330,1360,1390,1410,1430,1450],[1,2,5.5,12.5,22,36,46.5,54,60,65.5,71,77.5,81.5,84,85.5,84.5,79,72,60,40])      # 半分の幅
NH=PchipInterpolator([1252,1259,1264,1271,1275.5,1278.1,1281.2,1283.7,1287.7,1291],[0,.8,2.4,6.4,10.2,12.2,7.6,3.6,.7,0]);NW=PchipInterpolator([1252,1264,1271,1278,1284,1291],[7.5,7,6.6,5.6,5,5])      # 鼻: 出っぱり, 半分の幅
# ななめの線(出っぱり = x sin t + z cos t): 高さ: {向き: 値}
NA={1264:{21.6:89.6,29.5:88,45.7:86},1255:{21.6:86.5,29.5:85.5,45.7:82},1246.6:{21.6:81.2,29.5:80.5,45.7:75.5},1238.8:{21.6:75,29.5:74,45.7:66.5},1231:{21.6:68.5,29.5:66.3,45.7:55}}
def _kv(x,y,c):W,z0=KHB(y),KZ(y);s=np.clip(np.abs(x)/W,0,1);return c[0]+(z0-c[0])*np.maximum(1-s**c[1],0)**(1/c[2])
_c=[]
for y_,v_ in NA.items():
    xx=np.linspace(0,1,200)*KHB(y_)
    def _r(c):z=_kv(xx,y_,c);return [np.max(xx*np.sin(np.radians(a))+z*np.cos(np.radians(a)))-b for a,b in v_.items()]+[(c[0]-np.interp(y_,[1228,1238,1250],[52,34,22]))*(.35 if y_<1240 else .08),(c[1]-1.8)*1.2,(c[2]-2)*1.2]
    s_=least_squares(_r,[20,1.8,2.],bounds=([-10,1.6,1.5],[60,3.5,4]));_c.append((y_,*s_.x));print('あご %d'%y_,s_.x.round(2),'残り',np.round(s_.fun[:3],1))
_c+=[(1225.7,52,1.8,1.9),(1280,24,1.75,2.3),(1297,16,2.2,2.6),(1330,12,2.1,2.2),(1390,8,2.1,2.),(1450,4,2.,2.)];_c=np.array(sorted(_c));CF=[PchipInterpolator(_c[:,0],_c[:,k]) for k in(1,2,3)]
def kao_z(x,y,hana=True):      # mm
    y=np.clip(y,1215,1450);W=KHB(y);z0=KZ(y);c=[f(np.maximum(y,1225.7)) for f in CF];s=np.clip(np.abs(x)/W,0,1);z=c[0]+(z0-c[0])*np.maximum(1-s**c[1],0)**(1/c[2])
    k=np.exp(-((np.abs(x)-46)/27)**4)*np.where(y>1303,np.exp(-((y-1303)/27)**4),np.exp(-((y-1303)/21)**4));z=z*(1-k)+np.interp(np.abs(x),[0,10,23,33,42,53,62,69,76,84],[84,82.5,76.5,72,68,63.5,58.5,50.5,38,26])*k       # 目の所は たてに まっすぐ(横から見て 目が かたむかない)
    return z+(NH(np.clip(y,1252,1291))*np.exp(-np.abs(x/NW(np.clip(y,1252,1291)))**1.7) if hana else 0)
def kao_naosu(fc_):      # 古い顔の面は 絵の場所(UV)だけ借りて, 新しい面を 1枚で張る
    t=fc_;a=t['a'];P=a['POSITION'].astype(float)*1000;I=t['I'];uv=a['TEXCOORD_0'].astype(float);tr=BVHTree.FromPolygons(P.tolist(),I.tolist(),all_triangles=True);Y=P[:,1];fr=np.zeros(len(P),bool)
    for i,p in enumerate(P):
        h=tr.ray_cast(Vector((p[0],p[1],400)),Vector((0,0,-1)));fr[i]=h[0] is not None and abs(h[0].z-p[2])<1.5 and p[2]>14
    hy=np.arange(1216,1452,2.);wc=np.array([max(3,np.abs(P[np.abs(Y-h)<3.5][:,0]).max()) if (np.abs(Y-h)<3.5).any() else np.nan for h in hy]);wc=np.interp(hy,hy[~np.isnan(wc)],wc[~np.isnan(wc)]);wc=gf1(wc,1.2);lo=Y.min();yo=np.linspace(lo,1452,500);yn=yo+(1226.5-lo)*(1-ss(lo+6,lo+42,yo))
    A=np.c_[P[fr][:,0],P[fr][:,1],np.ones(fr.sum())];cu=np.linalg.lstsq(A,uv[fr],rcond=None)[0];w_=np.ones(fr.sum())
    for _ in range(10):e=np.abs(A@cu-uv[fr]).max(1);w_=1/(1+(e/200)**2);cu=np.linalg.lstsq(A*w_[:,None],uv[fr]*w_[:,None],rcond=None)[0]
    print('絵の場所の ずれ(画素)',np.percentile(np.abs(A@cu-uv[fr]).max(1)/65535*1536,[50,90,99]).round(1))
    def UV(x,y):yo_=np.interp(np.interp(y,[1225.6,1256.6,1276.6,1300,1460],[1225.6,1244.6,1267.7,1300,1460]),yn,yo);kx=1+(KHB(np.clip(yo_,1215,1450))/np.interp(yo_,hy,wc)-1)*(1-ss(1395,1440,yo_));xo=np.clip(x/kx,-78,78);return np.stack([xo*cu[0,e]+yo_*cu[1,e]+cu[2,e] for e in(0,1)],-1)
    ys=np.r_[np.arange(1225.6,1230,.55),np.arange(1230,1254,1.5),np.arange(1254,1297,.8),np.arange(1297,1350,2.),np.arange(1350,1428,4.)];t_=np.linspace(-1,1,125);sx=np.sign(t_)*np.abs(t_)**1.30;yy=ys[:,None]*np.ones(125);x=KHB(ys)[:,None]*sx;z=kao_z(x*.9999,yy);F=np.stack([x,yy,z],-1);R_=len(ys)
    N=n.gn(F);N=N*np.sign((N[...,2]).sum());V=[F.reshape(-1,3)];Nn=[N.reshape(-1,3)];U=[UV(x,yy).reshape(-1,2)];FF=[n.grid(R_,125)];o=len(V[0])
    # 横(ほお → 耳の後ろ) と あごの下
    k0=int(np.argmin(np.abs(ys-1262)));v=np.linspace(0,1,7)[:,None]
    for c in(0,124):
        e=F[k0:,c];sg=np.sign(sx[c]);b=np.stack([e[:,0]*.66,e[:,1],np.full(len(e),-6.)],1);S=e[None]*(1-v[...,None])+b[None]*v[...,None];S[...,0]+=sg*3*np.sin(np.pi*v);Nq=n.gn(S);Nq=Nq*np.sign((Nq[...,0]*sg).sum());V.append(S.reshape(-1,3));Nn.append(Nq.reshape(-1,3));U.append(np.tile(UV(np.array([sg*62.]),np.array([1262.])),(S.shape[0]*S.shape[1],1)));FF.append(n.grid(7,len(e))+o);o+=S.shape[0]*S.shape[1]
    B=np.r_[F[k0:0:-1,0],F[0,::4],F[1:k0+1,124]];b=np.stack([B[:,0]*.62,np.full(len(B),1240.),np.full(len(B),2.)],1);wb=ss(.72,1.,np.abs(B[:,0])/np.abs(B[:,0]).max());b=np.stack([B[:,0]*(.62+.04*wb),1240+(ys[k0]+.6-1240)*wb,2-8*wb],1);S=B[None]*(1-v[...,None])+b[None]*v[...,None];S[...,1]+=2.5*np.sin(np.pi*v);Nq=n.gn(S);Nq=Nq*np.sign(-(Nq[...,1]).sum());V.append(S.reshape(-1,3));Nn.append(Nq.reshape(-1,3));U.append(np.tile(UV(np.array([20.]),np.array([1240.])),(S.shape[0]*S.shape[1],1)));FF.append(n.grid(7,len(B))+o)
    V=np.concatenate(V)/1000;Nn=nz(np.concatenate(Nn));U=np.concatenate(U);FF=np.concatenate(FF);f=np.cross(V[FF[:,1]]-V[FF[:,0]],V[FF[:,2]]-V[FF[:,0]]);bad=(f*Nn[FF].sum(1)).sum(1)<0;FF[bad]=FF[bad][:,[0,2,1]];K_=len(V);J=np.zeros((K_,4),a['JOINTS_0'].dtype);J[:,0]=NM.index('head');Wt=np.zeros((K_,4),a['WEIGHTS_0'].dtype);Wt[:,0]=255 if a['WEIGHTS_0'].dtype.kind in 'iu' else 1
    nd=a['NORMAL'].shape[1];No=np.zeros((K_,nd),a['NORMAL'].dtype);No[:,:3]=np.round(Nn*32767) if a['NORMAL'].dtype.kind in 'iu' else Nn;a.update(POSITION=V.astype('f4'),NORMAL=No,TEXCOORD_0=U.clip(0,65535).round().astype(a['TEXCOORD_0'].dtype) if a['TEXCOORD_0'].dtype.kind in 'iu' else U.astype('f4'),JOINTS_0=J,WEIGHTS_0=Wt);t['tg']=[{q:np.zeros((K_,3),g[q].dtype) for q in g} for g in t['tg']];t['I']=FF;t['L']=np.zeros(K_,int);t['keep']=np.ones(K_,bool);print('顔の点',K_)
