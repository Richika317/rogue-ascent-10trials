# 頭のリボンを とじた ふくろの形で 作り直す(49章): python3 ribon_naosu.py   (kami_muki.py 直す の後)
# 赤い長いたれは 今の物を使い 上のはしだけ 結び目の裏へ しまう。輪と 結び目は 新しい面に 入れかえる。ほかの点は そのまま
import json,struct,sys,numpy as np
from scipy.interpolate import PchipInterpolator
from kami_muki import glb
c=np.array((.1350,1.4625,.0070));nr=np.array((.743,.04,.669));nr/=np.linalg.norm(nr);up=np.array((0,1.,0));rg=np.cross(up,nr);rg/=np.linalg.norm(rg);PX=.4400e-3;ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
TY={5126:'<f4',5122:'<i2',5121:'u1',5123:'<u2',5125:'<u4',5120:'i1'};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def arr(j,bn,ai):
    a=j['accessors'][ai];assert 'sparse' not in a;v=j['bufferViews'][a['bufferView']];ty=TY[a['componentType']];nc=NC[a['type']];sz=np.dtype(ty).itemsize*nc;o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',sz);ix=(o+np.arange(a['count'])[:,None]*s+np.arange(sz)[None]).astype(int);return np.frombuffer(np.frombuffer(bytes(bn),np.uint8)[ix].tobytes(),ty).reshape(a['count'],nc).copy()
BR=np.array((27,20.5,24.));RD=np.array((128,5,14.))
def cv(L,m):L=np.array(L,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];t=np.linspace(0,s[-1],m);return np.stack([PchipInterpolator(s,L[:,i])(t) for i in(0,1)],-1)
def fukuro(up_,out,low,puff,z0,col,fold,K,T,mage=0,haji=.34,lip=0):
    """輪: 手本の 上・外・下の線を 前から見た形にして, 前後に ふくらませた とじた面。mage=先が 前(+)か 後ろ(-)へ 曲がる m"""
    R=41;a,b,o_=cv(up_,K),cv(low,K),cv(out,R);s0=np.linspace(a[0],b[0],R);u=np.linspace(0,1,K)**.9;th=np.arange(T)/T*2*np.pi;v=(1-np.cos(th))/2;rv=np.linspace(0,1,R);ip=lambda L,x:np.stack([np.interp(x,rv,L[:,i]) for i in(0,1)],-1)
    a,b=[np.stack([np.interp(u,np.linspace(0,1,K),L[:,i]) for i in(0,1)],-1) for L in(a,b)];U=u[:,None,None];V=v[None,:,None];Q=(1-V)*a[:,None]+V*b[:,None]+(1-U)*ip(s0,v)[None]+U*ip(o_,v)[None]-((1-V)*(1-U)*a[0]+(1-V)*U*a[-1]+V*(1-U)*b[0]+V*U*b[-1])
    U,V=np.meshgrid(u,v,indexing='ij');pr=np.interp(U,[0,.12,.35,.62,1],[.42,.55,.92,1,1])*np.sqrt(np.clip(1-(np.clip(U-(1-haji),0,1)/haji)**2.4,0,1));f=sum(d*np.exp(-((V-.5-q0-q1*U)/w0)**2)*(1-ss(.40,.80,U)) for q0,q1,w0,d in fold);sn=np.sin(th)[None]*np.ones_like(U);z=np.sign(sn)*np.abs(sn)**.75*puff*pr*(1-.42*f)
    P=c+(Q[...,0]*PX)[...,None]*rg-(Q[...,1]*PX)[...,None]*up+(z0+z+mage*U**1.6)[...,None]*nr;sh=np.clip(1.06-.60*f-.10*ss(.7,1,V)-lip*ss(.8,1,U)-.10*(sn<0),.35,1.15);C=np.clip(np.array(col)*sh[...,None],0,255)
    I=np.arange(K*T).reshape(K,T);J=np.roll(I,-1,1);F=np.concatenate([np.stack([I[:-1],J[:-1],J[1:]],-1).reshape(-1,3),np.stack([I[:-1],J[1:],I[1:]],-1).reshape(-1,3)]);P=P.reshape(-1,3);e=P[F[len(F)//4]];n_=np.cross(e[1]-e[0],e[2]-e[0]);F=F if n_@(e.mean(0)-P.mean(0))>0 else F[:,::-1];return P,C.reshape(-1,3),F
def nuno(top,hem,col,ura,m,n_,nami):
    """小さい 赤い たれ: 上の2点 → すそ(点の列)。m: rg/up/nr の mm"""
    L=lambda p:c+(p[0]*rg+p[1]*up+p[2]*nr)*1e-3;h=np.array([L(p) for p in hem]);h=np.stack([PchipInterpolator(np.linspace(0,1,len(h)),h[:,i])(np.linspace(0,1,m)) for i in range(3)],-1);t=np.linspace(L(top[0]),L(top[1]),m);u=np.linspace(0,1,n_)[:,None,None];P=t[None]*(1-u)+h[None]*u;s=np.linspace(0,1,m);P=P+(np.sin(s*7+.6)[None,:,None]*u**1.3*nami*1e-3)*rg;sh=(1.02-.42*(np.sin(s*7+.6)<-.2)[None]*ss(.9,.1,u[...,0])-.25*ss(.35,0,u[...,0]))
    I=np.arange(m*n_).reshape(n_,m);F=np.concatenate([np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:]],-1).reshape(-1,3),np.stack([I[:-1,:-1],I[1:,1:],I[1:,:-1]],-1).reshape(-1,3)]);P=P.reshape(-1,3);e=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]).sum(0);e/=np.linalg.norm(e);F,e=(F,e) if e@rg>0 else (F[:,::-1],-e);C=np.clip(np.array(col)*sh[...,None]*np.ones((n_,m,1)),0,255).reshape(-1,3);k=len(P);return np.r_[P+e*6e-4,P-e*6e-4],np.r_[C,np.tile(ura,(k,1))],np.r_[F,F[:,::-1]+k]
def tsukuru(q):      # q=0 近く, 1 中, 2 遠く
    K,T=((15,22),(9,12),(6,8))[q];m,n_=((11,7),(7,4),(4,3))[q];r=((14,10),(8,6),(6,4))[q]
    A=[fukuro([(9,-13),(42,-55),(92,-80),(134,-83)],[(134,-82),(141,-74),(134,-34),(126,16),(114,62),(98,80)],[(9,13),(56,50),(98,80)],.0215,-.004,BR,((-.12,.10,.10,.60),(.20,-.1,.07,.35)),K,T,mage=-.006),
     fukuro([(-9,-13),(-17,-48),(-31,-90),(-46,-116),(-57,-124)],[(-57,-124),(-68,-119),(-86,-84),(-100,-20),(-102,30),(-92,49)],[(-9,13),(-46,40),(-92,49)],.0205,-.003,BR,((-.12,-.25,.10,.55),(.18,.15,.08,.40)),K,T,mage=.004),
     fukuro([(20,14),(110,34),(165,44),(186,62)],[(186,62),(188,84),(152,112),(138,148),(112,172)],[(16,36),(56,106),(112,172)],.0165,-.016,BR*.90,((-.05,.1,.10,.5),(.22,.0,.07,.35)),K,T,mage=.004),
     fukuro([(-12,10),(-52,76),(-92,143)],[(-92,143),(-74,150),(-46,132),(-8,138),(34,172)],[(16,10),(30,92),(34,172)],.0135,.002,RD,((-.02,.05,.10,.55),(.28,.02,.06,.25)),K,T,mage=.008,haji=.12),
     nuno(((4,-22,-6),(8,-22,-14)),((20,-76,-8),(30,-84,-22),(28,-82,-38),(14,-70,-52)),RD*.92,(34,8,14),m,n_,3.)]
    a,b=np.meshgrid(np.linspace(0,np.pi,r[1]),np.arange(r[0])/r[0]*2*np.pi,indexing='ij');P=c+nr*.0035+(np.sin(a)*np.cos(b))[...,None]*rg*.0078+np.cos(a)[...,None]*up*.0092+(np.sin(a)*np.sin(b))[...,None]*nr*.0125;I=np.arange(a.size).reshape(a.shape);J=np.roll(I,-1,1);F=np.concatenate([np.stack([I[:-1],J[:-1],J[1:]],-1).reshape(-1,3),np.stack([I[:-1],J[1:],I[1:]],-1).reshape(-1,3)]);P=P.reshape(-1,3);e=P[F[len(F)//4]];F=F if np.cross(e[1]-e[0],e[2]-e[0])@(e.mean(0)-P.mean(0))>0 else F[:,::-1];A.append((P,np.tile(BR*.66,(len(P),1)),F))
    o=0;PP,CC,FF=[],[],[]
    for P,C,F in A:PP.append(P);CC.append(C);FF.append(F+o);o+=len(P)
    return np.concatenate(PP),np.concatenate(CC),np.concatenate(FF)
def nagai(P,F,tane):
    """tane の点と 面で つながっている点 ぜんぶ"""
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    iv=np.unique(np.round(P*1e5).astype(int),axis=0,return_inverse=True)[1].ravel();e=iv[F];n=iv.max()+1;r=np.r_[e[:,0],e[:,1]];k=np.r_[e[:,1],e[:,2]];l=cc(coo_matrix((np.ones(len(r)),(r,k)),shape=(n,n)),directed=False)[1][iv];return np.isin(l,np.unique(l[tane]))
def hosen(P,F):
    k,iv=np.unique(np.round(P*1e6).astype(int),axis=0,return_inverse=True);iv=iv.ravel();N=np.zeros((len(k),3));f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    for e in range(3):np.add.at(N,iv[F[:,e]],f)
    N=N[iv];return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
def kaku(f,j,bn,new,iset):
    """入れかえた表(new)だけ 新しい所に書く。ほかは そのまま写す"""
    for i in new:j['accessors'][i].pop('bufferView')
    used={a['bufferView'] for a in j['accessors'] if 'bufferView' in a}|{im['bufferView'] for im in j.get('images',[]) if 'bufferView' in im}
    for a in j['accessors']:
        if 'sparse' in a:used|={a['sparse']['indices']['bufferView'],a['sparse']['values']['bufferView']}
    bv=[];mp={};B=b''
    for i in sorted(used):
        v=dict(j['bufferViews'][i]);d=bytes(bn[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]);B+=b'\0'*(-len(B)%4);v['byteOffset']=len(B);v['buffer']=0;B+=d;mp[i]=len(bv);bv.append(v)
    for a in j['accessors']:
        if 'bufferView' in a:a['bufferView']=mp[a['bufferView']]
        if 'sparse' in a:
            for k in('indices','values'):a['sparse'][k]['bufferView']=mp[a['sparse'][k]['bufferView']]
    for im in j.get('images',[]):
        if 'bufferView' in im:im['bufferView']=mp[im['bufferView']]
    for i,x in new.items():
        a=j['accessors'][i];b=x.tobytes();k={}
        if i in iset:k['target']=34963
        else:
            sz=x.dtype.itemsize*x.shape[1];st=sz+(-sz%4);k=dict(target=34962,byteStride=st)
            if st!=sz:z=np.zeros((len(x),st),np.uint8);z[:,:sz]=np.frombuffer(b,np.uint8).reshape(len(x),sz);b=z.tobytes()
        B+=b'\0'*(-len(B)%4);a['bufferView']=len(bv);a.pop('byteOffset',None);a['count']=len(x);bv.append(dict(buffer=0,byteOffset=len(B),byteLength=len(b),**k));B+=b
    B+=b'\0'*(-len(B)%4);j['bufferViews']=bv;j['buffers']=[dict(byteLength=len(B))];js=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*(-len(js)%4);open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(B))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(B),b'BIN\0')+B)
if __name__=='__main__':
  for q,n in enumerate(('astral','astral_mid','astral_lite')):
    f=f'game/models/{n}.glb';j,bn,_=glb(f);NEW={};ISET=set()
    for m in j['meshes']:
        for p in m['primitives']:
            if j['materials'][p['material']]['name']!='body':continue
            at=p['attributes'];assert not p.get('targets');D={i:arr(j,bn,i) for i in [*at.values(),p['indices']]};P=D[at['POSITION']].astype(float);N=D[at['NORMAL']];C=D[at['COLOR_0']];F=D[p['indices']].reshape(-1,3).astype(int);X=(P-c)@rg;Y=P[:,1]-c[1];Z=(P-c)@nr
            S=(P[:,0]>.085)&(P[:,1]>1.20)&(P[:,1]<1.56)&(np.abs(X)<.095)&(Z>-.06)&(Z<.05);red=C[:,0].astype(int)-C[:,1]>45;tail=S&nagai(P,F,S&(Y<-.11)&red);lp=S&(Y>-.090)&~tail
            k=ss(1.378,1.414,P[:,1])*tail;P[:,0]+=k*(.1365+(P[:,0]-.148)*.40-P[:,0]);P[:,2]+=k*(-.008+(P[:,2]+.026)*.40-P[:,2]);P[:,1]+=k*.024
            keep=~lp[F].all(1);w=np.where(lp)[0];P1,C1,F1=tsukuru(q);G=F[keep];us=np.zeros(len(P),bool);us[G]=True;mp=np.cumsum(us)-1;n0=us.sum();F2=np.r_[mp[G],F1+n0];P2=np.r_[P[us],P1];N1=hosen(P1,F1);new={}
            for nm,ai in at.items():
                x=D[ai]
                if nm=='POSITION':y=P2.astype('<f4')
                elif nm=='NORMAL':y=np.zeros((len(P1),x.shape[1]),x.dtype);y[:,:3]=np.round(N1*(32767 if x.dtype==np.dtype('<i2') else 1));y=np.r_[x[us],y]
                elif nm=='COLOR_0':y=np.full((len(P1),x.shape[1]),255,x.dtype);y[:,:3]=np.round(C1);y=np.r_[x[us],y]
                else:y=np.r_[x[us],np.repeat(x[w[len(w)//2]][None],len(P1),0)]
                new[ai]=y
            D.update(new);a=j['accessors'][at['POSITION']];a['min']=[float(v) for v in D[at['POSITION']].min(0)];a['max']=[float(v) for v in D[at['POSITION']].max(0)];ia=j['accessors'][p['indices']];ty='<u4' if len(P2)>65535 else '<u2';ia['componentType']=5125 if ty=='<u4' else 5123;D[p['indices']]=F2.reshape(-1,1).astype(ty);NEW.update(D);ISET.add(p['indices'])
            print(n,'外した面',(~keep).sum(),'新しい面',len(F1),'点',len(P),'→',len(P2))
    kaku(f,j,bn,NEW,ISET)
