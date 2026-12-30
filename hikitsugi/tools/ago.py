# あご・首の見くらべ: 髪を外した 灰色の顔を 下からも見る。 python3 ago.py 出力.png [モデル.glb]   手本=/tmp/tehon_cc0/*.vrm (VRoid の CC0 見本。見て測るだけ, ゲームには入れない)
import sys,json,struct,numpy as np,cv2,pickle,os
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def glb(f,ok):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:]
    def acc(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride') or np.dtype(t).itemsize*c;q=np.ndarray((a['count'],c),t,B,o,(st,np.dtype(t).itemsize));return q.copy()
    P=[];F=[];M=[];k=0
    for m in j['meshes']:
        for p in m['primitives']:
            nm=j['materials'][p['material']]['name']
            if not ok(m.get('name',''),nm):continue
            v=acc(p['attributes']['POSITION']).astype(float);f=acc(p['indices']).reshape(-1,3).astype(int);u=np.unique(f);r=np.zeros(len(v),int);r[u]=np.arange(len(u));P.append(v[u]);F.append(r[f]+k);k+=len(u);M+=[nm]*len(f)
    return np.concatenate(P),np.concatenate(F),M
def tehon(f):P,F,M=glb(f,lambda m,n:'_SKIN' in n or 'FaceMouth' in n);P=P*np.array((-1,1,-1)) if P[M.index([x for x in M if 'FaceMouth' in x][0])][2]<0 else P;return P,F
def ours(f):
    P,F,M=glb(f,lambda m,n:n.startswith('skin') or n.startswith('face') or '_skin' in n or '_face' in n);return P,F
def ago(P,F):      # あご先の点: まん中の線で 一番下の 前の点
    m=(np.abs(P[:,0])<.004)&(P[:,2]>P[:,2].max()-.075);q=P[m];return q
def toru(P,F,c,yaw,pit,S=.11,N=300):      # c を中心に 灰色で撮る。pit=下から見上げる角度
    T=BVHTree.FromPolygons(P.tolist(),F.tolist(),all_triangles=True);a,p=np.radians(yaw),np.radians(pit);d=-np.array((np.sin(a)*np.cos(p),-np.sin(p),np.cos(a)*np.cos(p)));r=np.array((np.cos(a),0,-np.sin(a)));u=np.cross(r,d);u=u if u[1]>=-1e-6 else -u;I=np.full((N,N,3),255,'u1');L=np.array((.25,.75,.6))
    for i in range(N):
        for k in range(N):
            o=c+r*(k/N-.5)*2*S+u*(.5-i/N)*2*S-d*.5;h=T.ray_cast(Vector(o),Vector(d),1.)
            if h[0] is not None:
                n=np.array(h[1]);n=n if n@d<0 else -n;w=.5+.5*(n@(-d*.75+u*.45+r*.35))/.95;I[i,k]=np.clip(np.array((190,200,212))*(.35+.75*np.clip(w,0,1)),0,255)
    return I,T
if __name__=='__main__':
    H=[('お手本A',)+tehon('/tmp/tehon_cc0/Sendagaya_Shino.vrm'),('お手本B',)+tehon('/tmp/tehon_cc0/HairSample_Female.vrm'),('アストラル',)+ours(sys.argv[2] if len(sys.argv)>2 else 'game/models/astral.glb')]
    V=[(0,0),(45,0),(90,0),(0,35),(45,35),(90,-0.01),(0,80)];V=[(0,0),(45,0),(90,0),(0,30),(45,30),(0,60),(180,20)];R=[]
    for n,P,F in H:
        m=(np.abs(P[:,0])<.006);zf=P[m][:,2].max();q=P[m&(P[:,2]>zf-.06)&(P[:,1]>1.2)];print(n,'頂点',len(P),'高さ',P[:,1].max().round(3),'前',zf.round(3))
        # あご先: 前の面を 下へたどって, 奥へ折れる所
        T=BVHTree.FromPolygons(P.tolist(),F.tolist(),all_triangles=True);pr=[]
        for y in np.arange(P[:,1].max()-.12,P[:,1].max()-.34,-.002):
            h=T.ray_cast(Vector((0,y,1.)),Vector((0,0,-1)),2.);pr.append((y,h[0][2] if h[0] is not None else np.nan))
        pr=np.array(pr);dz=np.diff(pr[:,1]);i=np.nanargmin(dz[20:])+20;cy,cz=pr[i];print('  あご先 高さ %.4f 前 %.4f'%(cy,cz));c=np.array((0,cy+.02,cz-.055));R.append(np.concatenate([toru(P,F,c,a,b)[0] for a,b in V],1));pickle.dump((P,F,cy,cz),open('/tmp/ago_%d.pkl'%(len(R)-1),'wb'))
    O=np.concatenate(R,0);cv2.imwrite(sys.argv[1],O);print(O.shape)
