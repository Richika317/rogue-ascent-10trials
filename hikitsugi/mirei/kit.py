# ミレイを作る道具。単位 u = 回る動画(low)の1画素 = 2mm。 X=横(本人の左が+) Y=940-py Z=前が+
import numpy as np,json,struct
from scipy.interpolate import PchipInterpolator as PC
from scipy.ndimage import map_coordinates,gaussian_filter
S=.002
BONES=[('root',None,(0,0,0)),('hips','root',(0,470,8)),('chest','hips',(0,592,15)),('head','chest',(0,722,2)),
 *[x for s,g in(('L',1),('R',-1)) for x in [('arm'+s,'chest',(54*g,690,-10)),('fore'+s,'arm'+s,(158*g,684,-10)),('hand'+s,'fore'+s,(275*g,682.3,-6.5)),('palm'+s,'hand'+s,(284*g,682.3,-5)),('weapon'+s,'hand'+s,(302*g,676,-3)),
  *[('fg'+s+f'{i}1','palm'+s,(x*g,y,z)) for i,x,y,z in((1,314.5,683.3,8.4),(2,316,684.3,.6),(3,314.5,683.6,-7.0),(4,311.5,681.9,-13.8))],*[('fg'+s+f'{i}2','fg'+s+f'{i}1',(x*g,y,z)) for i,x,y,z in((1,333,683.,10.),(2,336,684.2,.9),(3,333.5,683.2,-8.1),(4,326.5,681.4,-16.))],*[('fg'+s+f'{i}3','fg'+s+f'{i}2',(x*g,y,z)) for i,x,y,z in((1,344.5,681.2,10.6),(2,349,682.2,1.),(3,346,681.2,-8.6),(4,336,679.7,-17.))],
  ('fg'+s+'01','palm'+s,(287*g,678.6,6)),('fg'+s+'02','fg'+s+'01',(317*g,675.4,21.2)),
  ('leg'+s,'hips',(42*g,452,4)),('shin'+s,'leg'+s,(35*g,278,2)),('foot'+s,'shin'+s,(33*g,62,-10)),
  *[(f'cp{s}{i+1}'.replace('cp','tl'),('hips' if i==0 else f'tl{s}{i}'),p) for i,p in enumerate([(48*g,535,-45),(70*g,440,-85),(84*g,345,-105),(85*g,250,-128)])],
  *[(f'kb{s}{i+1}',('head' if i==0 else f'kb{s}{i}'),p) for i,p in enumerate([(40*g,775,22),(40*g,735,24)])]]],
 *[(f'kt{i+1}',('head' if i==0 else f'kt{i}'),p) for i,p in enumerate([(30,860,-42),(66,800,-72),(78,725,-86),(92,645,-88),(125,570,-84),(165,505,-76)])],('ahoge','head',(-16,852,8))]
NB=[b[0] for b in BONES];BI={n:i for i,n in enumerate(NB)};BP={b[0]:np.array(b[2],float) for b in BONES}
A_=lambda *a:np.array(a,float)
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def ss(a,b,x):t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
def tab(rows):      # [(鍵, 値..)] → なめらかな関数
    r=np.array(sorted(rows),float);f=[PC(r[:,0],r[:,i]) for i in range(1,r.shape[1])];lo,hi=r[0,0],r[-1,0];g=lambda y:tuple(q(np.clip(y,lo,hi)) for q in f);return (lambda y:g(y)[0]) if len(f)==1 else g
def cr(P,n=40,cl=False):      # 点をなめらかに つなぐ
    P=np.asarray(P,float);Q=np.r_[P[-1:],P,P[:2]] if cl else np.r_[2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]];k=len(Q)-3;t=np.linspace(0,k,n,endpoint=not cl);i=np.minimum(t.astype(int),k-1);u=(t-i)[:,None];a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]
    return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
def rs(P,n):        # 長さで 等しく
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=np.linspace(0,L[-1],n);return np.stack([np.interp(t,L,P[:,e]) for e in range(P.shape[1])],1)
def pl(P,n=40):P=np.asarray(P,float);t=np.linspace(0,len(P)-1,n);return np.stack([np.interp(t,np.arange(len(P)),P[:,e]) for e in range(P.shape[1])],1)
def lin(c):c=np.clip(np.asarray(c,float)/255,0,1);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
# ---- 重み
def W1(**k):
    def f(P):r=np.zeros((len(P),len(NB)));[r.__setitem__((slice(None),BI[b]),v) for b,v in k.items()];return r
    return f
def Wrow(rows,ax=1):      # 場所 ax の値ごとの 重み
    ks=np.array([r[0] for r in rows],float);o=np.argsort(ks);bs=sorted({b for _,d in rows for b in d})
    def f(P):
        r=np.zeros((len(P),len(NB)));v=P[:,ax] if np.isscalar(ax) else ax(P)
        for b in bs:r[:,BI[b]]=np.interp(v,ks[o],np.array([rows[i][1].get(b,0) for i in o],float))
        return r
    return f
def Wchain(names,pts=None,soft=.5):      # 骨のつながりに そって なめらかに
    Q=np.array([BP[n] for n in names] if pts is None else pts,float)
    def f(P):
        # いちばん近い 折れ線の位置
        b=np.full(len(P),1e9);t=np.zeros(len(P));E=np.r_[Q,Q[-1:]+(Q[-1:]-Q[-2:-1])]
        for i in range(len(E)-1):
            d=E[i+1]-E[i];u=((P-E[i])@d)/(d@d);u=np.clip(u,0 if i else -.3,1);q=np.linalg.norm(P-E[i]-u[:,None]*d,axis=1);m=q<b;b[m]=q[m];t[m]=(i+u)[m]
        r=np.zeros((len(P),len(NB)));t=np.clip(t-.5,0,len(names)-1);i=np.minimum(t.astype(int),len(names)-2);u=ss(0,1,t-i)
        for k in range(len(names)-1):m=i==k;r[m,BI[names[k]]]=1-u[m];r[m,BI[names[k+1]]]=u[m]
        return r
    return f
TORSO=Wrow([(0,{'hips':1}),(545,{'hips':1}),(600,{'chest':1}),(900,{'chest':1})])
# ---- 入れ物
class Kit:
    def __init__(s):s.L=[]
    def add(s,mat,P,N,C,W,F,name='',ao=None,uv=None,keep=0):
        P=np.asarray(P,float).reshape(-1,3);N=nz(np.asarray(N,float).reshape(-1,3));C=np.asarray(C,float);C=np.tile(C,(len(P),1)) if C.ndim==1 else C.reshape(-1,3);F=np.asarray(F,int).reshape(-1,3)
        f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ok=np.linalg.norm(f,axis=1)>1e-9;F,f=F[ok],f[ok];b=(f*N[F].sum(1)).sum(1)<0;b=b if not keep else np.full(len(F),b.mean()>.5);F=F.copy();F[b]=F[b][:,[0,2,1]];W=W(P) if callable(W) else np.asarray(W,float);W=W/np.maximum(W.sum(1,keepdims=True),1e-9)
        assert np.isfinite(P).all() and np.isfinite(N).all(),name;s.L.append(dict(mat=mat,P=P,N=N,C=C,W=W,F=F,name=name,ao=np.ones(len(P)) if ao is None else np.asarray(ao,float).ravel(),uv=uv));return s.L[-1]
    def merge(s,o,M=None):s.L+=o.L
def grid(R,C,cl=False):
    a=np.arange(R*C).reshape(R,C);a=np.c_[a,a[:,:1]] if cl else a;A,B,D,E=a[:-1,:-1].ravel(),a[:-1,1:].ravel(),a[1:,:-1].ravel(),a[1:,1:].ravel();return np.r_[np.c_[A,D,B],np.c_[B,D,E]]
def gn(P,cl=False,out=None):
    dc=np.roll(P,-1,1)-np.roll(P,1,1) if cl else np.gradient(P,axis=1);n=np.cross(dc,np.gradient(P,axis=0));bad=np.linalg.norm(n,axis=-1)<1e-7
    if bad.any():
        m=n.copy();m[bad]=0
        for _ in range(3):q=np.pad(m,((1,1),(1,1),(0,0)),mode='edge');m=np.where(bad[...,None],q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:],m)
        n=m
    n=nz(n)
    if out is not None:n=np.where((n*np.broadcast_to(out,n.shape)).sum()<0,-n,n)
    return n
def col(c,sh):return (np.asarray(c,float)*np.asarray(sh,float)[...,None]).clip(0,255)
def surf(K,mat,P,C,W,out,cl=False,name='',ao=None):      # 1枚の面(表だけ)
    N=gn(P,cl,out);C=np.asarray(C,float);C=np.broadcast_to(C,P.shape) if C.ndim<3 else C;K.add(mat,P,N,C,W,grid(*P.shape[:2],cl),name,ao);return N
def sheet(K,mat,P,C,W,out,t=1.2,back=None,cl=False,name='',ao=None,edge=True,ns=0):      # 厚みのある布: 表・裏・ふち (ns=光の向きを ならす)
    N=gn(P,cl,out);
    if ns:N=nz(gaussian_filter(N,(ns,ns,0),mode=('nearest','wrap' if cl else 'nearest','nearest')));
    R,Q=P.shape[:2];C=np.asarray(C,float);C=np.broadcast_to(C,P.shape) if C.ndim<3 else C;B=C*.72 if back is None else np.broadcast_to(np.asarray(back,float),P.shape);A=P+N*t/2;D=P-N*t/2;K.add(mat,A,N,C,W,grid(R,Q,cl),name,ao);K.add(mat,D,-N,B,W,grid(R,Q,cl),name+'_ura',None if ao is None else ao)
    if edge:
        E=[(A[0],D[0],C[0]),(A[-1],D[-1],C[-1])]+([] if cl else [(A[:,0],D[:,0],C[:,0]),(A[:,-1],D[:,-1],C[:,-1])]);ce=P.reshape(-1,3).mean(0)
        for i,(a,d,c) in enumerate(E):
            a_,d_,c_=(np.r_[a,a[:1]],np.r_[d,d[:1]],np.r_[c,c[:1]]) if cl else (a,d,c);T=np.gradient(a_,axis=0);n=nz(np.cross(T,a_-d_));q=P[1] if i==0 else P[-2] if i==1 else P[:,1] if i==2 else P[:,-2];q=np.r_[q,q[:1]] if cl else q;v=(a_+d_)/2-q;n=np.where((n*v).sum(1,keepdims=True)<0,-n,n);K.add(mat,np.stack([a_,d_]),np.stack([n,n]),np.stack([c_,c_])*.92,W,grid(2,len(a_)),name+'_fuchi')
    return N
def himo(K,mat,Q,N,w,h,C,W,sides=8,cl=False,taper=None,caps=True,name=''):      # 平たいひも
    Q=np.asarray(Q,float);n=len(Q);T=nz(np.roll(Q,-1,0)-np.roll(Q,1,0)) if cl else nz(np.gradient(Q,axis=0));N=np.broadcast_to(np.asarray(N,float),Q.shape);N=nz(N-(N*T).sum(1,keepdims=True)*T);B=np.cross(T,N);k=np.ones(n) if taper is None else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(taper)),np.asarray(taper,float));a=(np.arange(sides)+.5)/sides*2*np.pi;ca,sa=np.cos(a),np.sin(a);w=np.broadcast_to(w,n)*k;h=np.broadcast_to(h,n)*k
    P=Q[:,None]+B[:,None]*(ca*w[:,None])[...,None]+N[:,None]*(sa*h[:,None])[...,None];M=B[:,None]*(ca/np.maximum(w,1e-3)[:,None])[...,None]+N[:,None]*(sa/np.maximum(h,1e-3)[:,None])[...,None];C=np.asarray(C,float);C=np.broadcast_to(C if C.ndim==1 else C[:,None],P.shape)
    i=np.arange(n*sides).reshape(n,sides);i=np.c_[i,i[:,:1]];i=np.r_[i,i[:1]] if cl else i;A,Bq,D,E=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();W_=W
    K.add(mat,P,M,C,W_,np.r_[np.c_[A,D,Bq],np.c_[Bq,D,E]],name)
    if caps and not cl:
        for e,sg in((0,-1),(n-1,1)):
            if k[e]>.05:K.add(mat,np.r_[Q[e:e+1],P[e]],np.tile(T[e]*sg,(sides+1,1)),np.r_[C[e,:1],C[e]],W_,[(0,1+q,1+(q+1)%sides) for q in range(sides)],name)
def tama(K,mat,c,r,C,W,R=None,n=(10,16),p=2.,name=''):      # 球・角の丸い箱(p 大きいほど 四角)
    v=np.linspace(0,np.pi,n[0]);u=np.linspace(0,2*np.pi,n[1],endpoint=False);f=lambda x:np.sign(x)*np.abs(x)**(2/p);x=np.stack([f(np.sin(v))[:,None]*f(np.cos(u)),np.broadcast_to(f(np.cos(v))[:,None],(n[0],n[1])),f(np.sin(v))[:,None]*f(np.sin(u))],-1);N=np.sign(x)*np.abs(x)**(p-1)/np.asarray(r,float);P=x*np.asarray(r,float);R=np.eye(3) if R is None else R
    K.add(mat,P@R.T+np.asarray(c,float),N@R.T,C,W,grid(n[0],n[1],True),name)
def enban(K,mat,c,nrm,r,h,C,W,n=20,name='',up=(0,1,0)):      # まるいボタン
    z=nz(A_(*nrm));x=nz(np.cross(A_(*up),z));y=np.cross(z,x);pr=[(0,1.),(.55,1.),(.82,.86),(1.,.45),(1.,0)];a=np.linspace(0,2*np.pi,n,endpoint=False);r=np.broadcast_to(r,2);P=np.stack([[c+(x*np.cos(t)*r[0]+y*np.sin(t)*r[1])*q+z*h*k for t in a] for q,k in pr]);N=np.stack([[x*np.cos(t)*m+y*np.sin(t)*m+z for t in a] for m in(.0,.15,.7,1.6,6)]);K.add(mat,P,N,C,W,grid(len(pr),n,True),name)
def Rx(d):c,s=np.cos(np.radians(d)),np.sin(np.radians(d));return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(d):c,s=np.cos(np.radians(d)),np.sin(np.radians(d));return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(d):c,s=np.cos(np.radians(d)),np.sin(np.radians(d));return np.array([[c,-s,0],[s,c,0],[0,0,1]])
# ---- 体の半径の表: R(θ,Y)。θ=0 前, +で本人の左
class Maru:
    def __init__(s,ys,tb,zc):s.ys=np.asarray(ys,float);s.T=np.asarray(tb,float);s.zc=zc;s.n=s.T.shape[1]
    def r(s,th,py):
        th=np.asarray(th,float);py=np.broadcast_to(np.asarray(py,float),th.shape);i=np.interp(py,s.ys,np.arange(len(s.ys)));j=(np.mod(th,2*np.pi))/(2*np.pi)*s.n;return map_coordinates(s.T,[i.ravel(),j.ravel()],order=1,mode='grid-wrap').reshape(th.shape)
    def p(s,th,py,off=0):
        r=s.r(th,py)+off;th=np.asarray(th,float);py=np.broadcast_to(np.asarray(py,float),th.shape);return np.stack([np.sin(th)*r,940-py,s.zc(py)+np.cos(th)*r],-1)
    def th(s,px,py,side='f'):      # 正面(f)/後ろ(b) の絵の横の場所 → θ。 px は その絵の画素
        px=np.atleast_1d(np.asarray(px,float));py=np.broadcast_to(np.asarray(py,float),px.shape);o=np.zeros(len(px));x=px-360 if side=='f' else 360-px
        for k in range(len(px)):
            t=np.linspace(-np.pi*.5,np.pi*.5,181);q=np.sin(t)*s.r(t if side=='f' else np.pi-t,np.full(181,py[k]));q=np.maximum.accumulate(q);v=np.interp(x[k],q+np.arange(181)*1e-7,t);o[k]=v if side=='f' else (np.pi-v)
        return o
    def on(s,P,side='f',off=0):P=np.asarray(P,float);return s.p(s.th(P[:,0],P[:,1],side),P[:,1],off)
def maku(M,up,lo,nr,off=0,pw=1.):      # (θ,py) の上の線 up と 下の線 lo の間に 張る
    t=(np.linspace(0,1,nr)**pw)[:,None,None];Q=up[None]*(1-t)+lo[None]*t;return M.p(Q[...,0],Q[...,1],off),Q
# ---- GLB
def save(K,path,img=None,mats=None):
    G={};
    for p in sorted(K.L,key=lambda p:{'hairm':0,'hairk':0,'linem':8,'lineh':8,'face':9}.get(p['mat'],5)):G.setdefault(p['mat'],[]).append(p)      # 髪 → 服 → 顔 の順(前髪の影が 髪に のらないように)
    B=bytearray();bv=[];ac=[];js=dict(asset={'version':'2.0'},scene=0,scenes=[{'nodes':[0]}],nodes=[],meshes=[],materials=[],accessors=ac,bufferViews=bv,buffers=[{}],skins=[])
    def put(a,t,ct,norm=False,tg=34962):
        while len(B)%4:B.append(0)
        o=len(B);a=np.ascontiguousarray(a);B.extend(a.tobytes());bv.append({'buffer':0,'byteOffset':o,'byteLength':a.nbytes,**({'target':tg} if tg else {})});d={'bufferView':len(bv)-1,'componentType':ct,'count':len(a),'type':t}
        if norm:d['normalized']=True
        if t=='VEC3' and ct==5126:d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
        ac.append(d);return len(ac)-1
    n0=1;js['nodes'].append({'name':'Mirei_Rig','children':[1]})
    for i,(n,pa,p) in enumerate(BONES):
        o=BP[n]-(BP[pa] if pa else 0);js['nodes'].append({'name':n,'translation':(o*S).tolist()})
    for i,(n,pa,p) in enumerate(BONES):
        if pa:js['nodes'][1+BI[pa]].setdefault('children',[]).append(1+i)
    ib=np.tile(np.eye(4,dtype='f4'),(len(BONES),1,1))
    for i,n in enumerate(NB):ib[i,3,:3]=-BP[n]*S
    js['skins'].append({'joints':list(range(1,1+len(BONES))),'inverseBindMatrices':put(ib.reshape(-1,16),'MAT4',5126,tg=None),'skeleton':1})
    tot=0
    for mi,(m,L) in enumerate(G.items()):
        P=np.concatenate([p['P'] for p in L])*S;N=np.concatenate([p['N'] for p in L]);C=np.concatenate([lin(p['C']) for p in L]);O=np.concatenate([p['ao'] for p in L]);W=np.concatenate([p['W'] for p in L]);o=np.cumsum([0]+[len(p['P']) for p in L]);F=np.concatenate([p['F']+a for p,a in zip(L,o)])
        j=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,j,1);w/=w.sum(1,keepdims=True);j[w<=0]=0;wi=np.round(w*65535).astype(int);wi[:,0]+=65535-wi.sum(1);tot+=len(F)
        at={'POSITION':put(P.astype('f4'),'VEC3',5126),'NORMAL':put(N.astype('f4'),'VEC3',5126),'JOINTS_0':put(j.astype('u1'),'VEC4',5121),'WEIGHTS_0':put(wi.astype('u2'),'VEC4',5123,True)}
        if m=='face':at['TEXCOORD_0']=put(np.concatenate([p['uv'] for p in L]).astype('f4'),'VEC2',5126)
        else:at['COLOR_0']=put(np.round(np.c_[C,np.clip(O,0,1)]*65535).astype('u2'),'VEC4',5123,True)
        mt={'name':m,'pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':1}}
        if m=='face' and img:
            while len(B)%4:B.append(0)
            b=open(img,'rb').read();bv.append({'buffer':0,'byteOffset':len(B),'byteLength':len(b)});B.extend(b);js.update(images=[{'name':'mirei_face','mimeType':'image/png','bufferView':len(bv)-1}],textures=[{'source':0,'sampler':0}],samplers=[{'magFilter':9729,'minFilter':9987,'wrapS':33071,'wrapT':33071}]);mt['pbrMetallicRoughness']['baseColorTexture']={'index':0}
        js['materials'].append(mt);js['meshes'].append({'name':'face' if m=='face' else 'Mirei_'+m,'primitives':[{'attributes':at,'indices':put(F.astype('u4').ravel(),'SCALAR',5125,tg=34963),'material':mi}]});js['nodes'].append({'name':'Head_Face' if m=='face' else 'Mirei_'+m,'mesh':mi,'skin':0});js['nodes'][0]['children'].append(len(js['nodes'])-1);print(f'  {m:8s} 三角 {len(F)}')
    while len(B)%4:B.append(0)
    js['buffers'][0]['byteLength']=len(B);J=json.dumps(js,separators=(',',':'),ensure_ascii=False).encode();J+=b' '*((4-len(J)%4)%4);open(path,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(B))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B));print('三角 合計',tot,'骨',len(BONES))

# ---- 形の式(距離) → きれいな四角の網(surface nets) → 面を へらす(平らな所だけ 大きい三角に)
def ami(f,lo,h,n_tri=None,smooth=2):
    """f[x,y,z] 符号つき距離 → 点と三角。細いとがった三角が できない"""
    s_=f<0;sh=f.shape;c=np.zeros(tuple(a-1 for a in sh),int)
    for d in np.ndindex(2,2,2):c+=s_[d[0]:sh[0]-1+d[0],d[1]:sh[1]-1+d[1],d[2]:sh[2]-1+d[2]]
    act=(c>0)&(c<8);idx=-np.ones(act.shape,int);ix=np.argwhere(act);idx[act]=np.arange(len(ix));P=np.zeros((len(ix),3));W=np.zeros(len(ix))
    for a in range(3):
        o=[b for b in range(3) if b!=a]
        for d in np.ndindex(2,2):
            e=np.zeros(3,int);e[o[0]],e[o[1]]=d;i0=ix+e;i1=i0.copy();i1[:,a]+=1;v0,v1=f[tuple(i0.T)],f[tuple(i1.T)];m=(v0<0)!=(v1<0);t=np.where(m,v0/np.where(v0-v1==0,1,v0-v1),0);q=e[None]+0.;q=np.repeat(q,len(ix),0);q[:,a]=t;P[m]+=q[m];W[m]+=1
    P=P/W[:,None]+ix;F=[]
    for a in range(3):
        o1,o2=(a+1)%3,(a+2)%3;A=s_;B=np.roll(s_,-1,a);ch=A!=B;sl=[slice(1,-1)]*3;M=np.zeros_like(ch);M[tuple(sl)]=ch[tuple(sl)];I=np.argwhere(M);e1=np.zeros(3,int);e1[o1]=1;e2=np.zeros(3,int);e2[o2]=1
        q=np.stack([idx[tuple((I-e1-e2).T)],idx[tuple((I-e2).T)],idx[tuple(I.T)],idx[tuple((I-e1).T)]],1);fl=~A[tuple(I.T)];q[fl]=q[fl][:,::-1];F.append(q)
    F=np.concatenate(F);F=F[(F>=0).all(1)]
    from scipy.ndimage import map_coordinates as mc
    G=np.gradient(f);val=lambda P:mc(f,P.T,order=1);nr=lambda P:nz(np.stack([mc(g,P.T,order=1) for g in G],1))
    E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]];dg=np.bincount(E.ravel(),minlength=len(P))+1e-9
    for _ in range(smooth):
        L=np.stack([np.bincount(E[:,0],P[E[:,1],k],len(P))+np.bincount(E[:,1],P[E[:,0],k],len(P)) for k in range(3)],1)/dg[:,None];P=P+(L-P)*.6
        for _ in range(2):N=nr(P);P=P-N*(val(P)[:,None]/np.maximum(np.linalg.norm(np.stack([mc(g,P.T,order=1) for g in G],1),axis=1),.3)[:,None])
    T=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]];V=P*h+lo
    if n_tri and len(T)>n_tri:
        import bpy;me=bpy.data.meshes.new('a');me.from_pydata(V.tolist(),[],F.tolist());ob=bpy.data.objects.new('a',me);bpy.context.scene.collection.objects.link(ob);md=ob.modifiers.new('d','DECIMATE');md.ratio=n_tri/len(T);md.use_collapse_triangulate=True;dg_=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg_).to_mesh();V=np.array([v.co for v in e.vertices]);T=np.array([p.vertices for p in e.polygons]);bpy.data.objects.remove(ob)
        import bmesh      # 細い とがった三角を なくす: 辺を 入れかえる → 面の上で ならす をくり返す
        for it in range(6):
            bm=bmesh.new();vs=[bm.verts.new(v) for v in V]
            for t_ in T:
                try:bm.faces.new([vs[j] for j in t_])
                except ValueError:pass
            bmesh.ops.beautify_fill(bm,faces=bm.faces[:],edges=[e_ for e_ in bm.edges if len(e_.link_faces)==2 and e_.calc_face_angle(3.)<.5],use_restrict_tag=False,method='ANGLE');bm.verts.index_update();V=np.array([v.co for v in bm.verts]);T=np.array([[v.index for v in fc.verts] for fc in bm.faces]);be=np.array([[v.index for v in e_.verts] for e_ in bm.edges]);fx=np.zeros(len(V),bool)
            for e_ in bm.edges:
                if len(e_.link_faces)!=2:fx[[v.index for v in e_.verts]]=True
            bm.free();dg=np.bincount(be.ravel(),minlength=len(V))+1e-9;Lp=np.stack([np.bincount(be[:,0],V[be[:,1],k],len(V))+np.bincount(be[:,1],V[be[:,0],k],len(V)) for k in range(3)],1)/dg[:,None];d_=(Lp-V)*.45;p_=(V-lo)/h;n_=nr(p_);d_-=n_*(d_*n_).sum(1,keepdims=True);d_[fx]=0;V=V+d_;p_=(V-lo)/h;n_=nr(p_);g_=np.maximum(np.linalg.norm(np.stack([mc(g,p_.T,order=1) for g in G],1),axis=1),.3);st=np.clip(val(p_)/g_,-.6,.6);st[fx]=0;V=V-n_*(st*h)[:,None]
    N=nr((V-lo)/h);return V,T,N
