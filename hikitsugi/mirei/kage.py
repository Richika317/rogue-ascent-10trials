# 影(かくれぐあい)を 光線で数えて 頂点へ: 服の重なり・えりの下・髪の奥
import trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
from trimesh.smoothing import filter_laplacian
def kage_bake(K,nr=40,mx=34.):
    L=[p for p in K.L if not p['mat'].startswith('line')];V=np.concatenate([p['P'] for p in L]);o=np.cumsum([0]+[len(p['P']) for p in L]);F=np.concatenate([p['F']+a for p,a in zip(L,o)]);R=RayMeshIntersector(trimesh.Trimesh(V,F,process=False));rg=np.random.default_rng(1);i=np.arange(nr)+.5;ph=i*2.399963;r=np.sqrt(i/nr);D0=np.stack([r*np.cos(ph),r*np.sin(ph),np.sqrt(1-r*r)],1)
    for p in L:
        if p['mat'] in('face','metal') or p['mat'].startswith('line') or p['name']=='tsume' or p['name'].endswith(('_yoko','_kage')):continue
        N=p['N'];P=p['P']+N*.45;n=len(P);h=np.where(np.abs(N[:,1:2])<.9,A_(0,1,0),A_(1,0,0));x=nz(np.cross(h,N));y=np.cross(N,x);s=np.zeros(n)
        for d in D0:
            q=x*d[0]+y*d[1]+N*d[2];_,ir,loc=None,None,None
            t=R._scale if 0 else 1;hit,ray,_lc=R.intersects_id(P,q,multiple_hits=False,return_locations=True);ds=np.linalg.norm(_lc-P[ray],axis=1);w=np.zeros(n);w[ray]=np.clip(1-ds/mx,0,1)**.7;s+=w
        op=1-s/nr
        # 同じ部品の となりと ならす
        E=np.r_[p['F'][:,[0,1]],p['F'][:,[1,2]],p['F'][:,[2,0]]];dg=np.bincount(E.ravel(),minlength=n)+1e-9
        for _ in range(2):a=np.bincount(E[:,0],op[E[:,1]],n)+np.bincount(E[:,1],op[E[:,0]],n);op=.5*op+.5*a/dg
        p['ao']=p['ao']*np.clip((op-.10)/.62,.62 if p['mat']=='hairm' else 0,1)
