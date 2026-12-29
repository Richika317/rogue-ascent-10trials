# 形のくぼみ・重なりの影を頂点の COLOR_0 の4つ目(a)に焼く: python3 kage_yaku.py 元.glb 出力.glb
import sys,json,struct,numpy as np,time
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
d=bytearray(open(sys.argv[1],'rb').read());n=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+n]);B=20+n+8
CT={5126:('f4',4),5121:('u1',1),5122:('i2',2),5123:('u2',2),5125:('u4',4),5120:('i1',1)};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t,s=CT[a['componentType']];c=NC[a['type']];o=B+v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',s*c)
    r=np.lib.stride_tricks.as_strided(np.frombuffer(d,'<'+t,1,o) if 0 else np.ndarray((a['count'],c),'<'+t,d,o,(st,s)),(a['count'],c));return r
P=[];F=[];V=[];off=0
for m in j['meshes']:
    for p in m['primitives']:
        k=j['materials'][p['material']]['name'].split('.')[0];pos=acc(p['attributes']['POSITION']);nr=acc(p['attributes']['NORMAL'])/32767.;ix=acc(p['indices']).reshape(-1,3).astype(int)
        V.append((k,pos,nr,p));P.append(pos);F.append(ix+off);off+=len(pos)
P=np.concatenate(P).astype(float);F=np.concatenate(F);print(len(P),len(F))
T=BVHTree.FromPolygons(P.tolist(),F.tolist(),all_triangles=True)
N=40;g=np.arange(N)+.5;ph=np.arccos(np.sqrt(1-g/N));th=np.pi*(1+5**.5)*g;S=np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
t0=time.time()
for k,pos,nr,p in V:
    if 'COLOR_0' not in p['attributes'] or k in('line','glow'):continue
    c=acc(p['attributes']['COLOR_0']);mx=.045 if k!='hair' else .032;out=np.ones(len(pos))
    for i in range(len(pos)):
        z=nr[i]/(np.linalg.norm(nr[i])+1e-9);x=np.cross(z,[0,1,0] if abs(z[1])<.9 else [1,0,0]);x/=np.linalg.norm(x);y=np.cross(z,x);D=S@np.stack([x,y,z]);o=Vector(pos[i]+z*.0014);h=0
        for q in D:
            r=T.ray_cast(o,Vector(q),mx)
            if r[3] is not None:h+=1-(r[3]/mx)**2
        out[i]=1-h/N
    c[:,3]=np.clip(out*255,0,255).astype('u1');print(k,len(pos),out.mean().round(2),np.percentile(out,[5,50,95]).round(2),int(time.time()-t0),flush=True)
open(sys.argv[2],'wb').write(d)
