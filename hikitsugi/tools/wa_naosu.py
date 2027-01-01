# 右の細い毛の輪を 手本の線(0,15,330,345,150,165,180,195度で読んだ)に 作り直す(49章): python3 wa_naosu.py  (ribon_naosu.py の後)
import numpy as np
from kami_muki import glb
from ribon_naosu import arr,hosen,kaku
from scipy.interpolate import PchipInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
L=np.array([(-58,1516,-8),(-80,1508,-8),(-97,1494,-7),(-111,1480,-7),(-133,1460,-6),(-152,1440,-9),(-163,1420,-10),(-166,1410,-10),(-164,1400,-11),(-156,1390,-9),(-148,1385.5,-8),(-139,1383,-7)],float)*1e-3
H=[(0,2.6),(.18,2.8),(.45,3.9),(.66,4.1),(.82,3.0),(.93,1.5),(1,.15)]      # 幅の半分 mm
def tube(m,r):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];s/=s[-1];t=np.linspace(0,1,m);Q=np.stack([PchipInterpolator(s,L[:,i])(t) for i in range(3)],-1)
    for _ in range(max(1,m//8)):Q[1:-1]=Q[1:-1]*.5+(Q[:-2]+Q[2:])*.25
    T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];o=Q-np.array((0,1.40,-.01));o[:,2]*=.6;o-=T*(o*T).sum(1)[:,None];o/=np.linalg.norm(o,axis=1)[:,None];side=np.cross(T,o);h=np.array(H);w=np.interp(t,h[:,0],h[:,1])*1e-3;a=np.arange(r)/r*2*np.pi
    P=Q[:,None]+side[:,None]*(np.cos(a)[None]*w[:,None])[...,None]+o[:,None]*(np.sin(a)[None]*w[:,None]*.55)[...,None];I=np.arange(m*r).reshape(m,r);J=np.roll(I,-1,1);F=np.concatenate([np.stack([I[:-1],J[:-1],J[1:]],-1).reshape(-1,3),np.stack([I[:-1],J[1:],I[1:]],-1).reshape(-1,3)]);P=P.reshape(-1,3);f=F[r//2];e=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);F=F if e@(P[f].mean(0)-P[:r].mean(0))>0 else F[:,::-1];return P,F,np.repeat(t,r)
if __name__=='__main__':
  for q,n in enumerate(('astral','astral_mid','astral_lite')):
    f=f'game/models/{n}.glb';j,bn,_=glb(f)
    for me in j['meshes']:
        for p in me['primitives']:
            if j['materials'][p['material']]['name']!='hair':continue
            at=p['attributes'];assert not p.get('targets');D={i:arr(j,bn,i) for i in [*at.values(),p['indices']]};P=D[at['POSITION']].astype(float);F=D[p['indices']].reshape(-1,3).astype(int);iv=np.unique(np.round(P*1e5).astype(int),axis=0,return_inverse=True)[1].ravel();e=iv[F];N=iv.max()+1;r=np.r_[e[:,0],e[:,1]];k=np.r_[e[:,1],e[:,2]];l=cc(coo_matrix((np.ones(len(r)),(r,k)),shape=(N,N)),directed=False)[1][iv]
            g=[c for c in np.unique(l) if (lambda x:x[:,0].min()<-.158 and x[:,1].max()<1.520 and x[:,1].min()>1.365 and x[:,0].max()<-.08)(P[l==c])];assert len(g)==1,g;w=np.where(l==g[0])[0];keep=~np.isin(F[:,0],w)
            P1,F1,t=tube(*((26,10),(13,6),(8,4))[q]);to=(P[w,1].max()-P[w,1])/np.ptp(P[w,1]);G=F[keep];us=np.zeros(len(P),bool);us[G]=True;mp=np.cumsum(us)-1;n0=us.sum();F2=np.r_[mp[G],F1+n0];P2=np.r_[P[us],P1];N1=hosen(P1,F1);nb=np.argsort(np.abs(t[:,None]-to[None]),1)[:,:6]
            for nm,ai in at.items():
                x=D[ai]
                if nm=='POSITION':y=P1.astype('<f4')
                elif nm=='NORMAL':y=np.zeros((len(P1),x.shape[1]),x.dtype);y[:,:3]=np.round(N1*32767) if x.dtype==np.dtype('<i2') else N1
                elif nm.startswith(('JOINTS','WEIGHTS')):y=x[w[nb[:,0]]]
                else:v=x[w[nb]].astype(float).mean(1);y=(np.round(v) if x.dtype.kind in 'ui' else v).astype(x.dtype)
                D[ai]=np.r_[x[us],y]
            a=j['accessors'][at['POSITION']];a['min']=[float(v) for v in D[at['POSITION']].min(0)];a['max']=[float(v) for v in D[at['POSITION']].max(0)];ty='<u4' if len(P2)>65535 else '<u2';j['accessors'][p['indices']]['componentType']=5125 if ty=='<u4' else 5123;D[p['indices']]=F2.reshape(-1,1).astype(ty);print(n,'輪の点',len(w),'→',len(P1),list(at));new=D;ii=p['indices']
    kaku(f,j,bn,new,{ii})
