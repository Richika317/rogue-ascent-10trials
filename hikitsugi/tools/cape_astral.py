# アストラルのマントを 動画の形(1枚の四角、ひざ下まで、すそに金のもよう)に 作り直す: python3 cape_astral.py 入力.glb 出力.glb
# 古いマントの面を外し、新しい格子の布(外=黒、内=赤、すそ=金)を足す。骨(cape1〜3)と 布の計算(cape.js)は そのまま使う。
import sys,numpy as np; sys.path.insert(0,'/home/claude')
from glbedit import G
src,dst=sys.argv[1],sys.argv[2]; g=G(src); j=g.j; nm=g.names; B=lambda n:nm.index(n)
YT,YH=1.245,0.37; NR,NC=26,21
# 1) 古いマントの三角を外す
for mn,mat,p in g.prims():
    w=g.wof(p,'^cape')
    if (w>.3).sum()==0: continue
    I,ia=g.arr(p['indices']); T=I[:,0].reshape(-1,3).astype(np.int64); c=(w[T]>.3).sum(1); keep=T[(c<2)&~((w[T]>.05).all(1))]
    p['indices']=g.add(keep.reshape(-1,1).astype(np.uint32),'SCALAR',5123 if keep.max()<65536 else 5125,target=34963); print(mn,mat,'三角',len(T),'→',len(keep))
# 2) 新しい布
Zp=lambda y:np.interp(y,[.37,.6,.8,1.0,1.245],[-.262,-.246,-.188,-.124,-.066]); Wd=lambda y:np.interp(y,[.37,.8,1.1,1.245],[.285,.26,.215,.165])
def wts(y):
    k=[(1.245,{'chest':.45,'cape1':.55}),(1.1,{'cape1':1}),(.85,{'cape2':1}),(.6,{'cape3':1}),(.3,{'cape3':1})]
    for (y1,a),(y0,b) in zip(k[:-1],k[1:]):
        if y>=y0:
            t=(y-y0)/(y1-y0); d={}
            for n,v in a.items(): d[n]=d.get(n,0)+v*t
            for n,v in b.items(): d[n]=d.get(n,0)+v*(1-t)
            return d
    return {'cape3':1}
P=[];N=[];C=[];Jn=[];Wn=[];F=[];PM=[];NM=[];JM=[];WM=[];FM=[]
def vert(L,x,y,z,n,col,Lp,Ln,Lj,Lw,Lc=None):
    d=wts(y); it=sorted(d.items(),key=lambda q:-q[1])[:4]; s=sum(v for _,v in it); jj=[B(n_) for n_,_ in it]+[0]*(4-len(it)); ww=[round(v/s*255) for _,v in it]+[0]*(4-len(it)); ww[0]+=255-sum(ww)
    Lp.append((x,y,z)); Ln.append(n); Lj.append(jj); Lw.append(ww)
    if Lc is not None: Lc.append(col)
    return len(Lp)-1
def surf(u,v,off=0):       # u=-1..1 横, v=0(上)..1(すそ)
    y=YT+(YH-YT)*v; w=Wd(y); x=u*w; z=Zp(y)+.11*(abs(u)**2.2)*(.55+.45*v)+.012*np.cos(u*9.5)*v      # はしは前へ回りこむ + ゆるい ひだ
    return np.array((x,y,z+off))
def nrm(u,v):
    e=1e-3; a=surf(u+e,v)-surf(u-e,v); b=surf(u,v+e)-surf(u,v-e); n=np.cross(b,a); n/=np.linalg.norm(n); return n if n[2]<0 else -n
for layer,(off,col,sg) in enumerate(((0,(18,13,15,255),1),(.004,(93,12,14,255),-1))):
    base=len(P)
    for r in range(NR+1):
        for c in range(NC+1):
            u=-1+2*c/NC; v=r/NR; q=surf(u,v,off); n=nrm(u,v)*sg; shade=1-.10*(1+np.cos(u*9.5+np.pi))/2*v     # ひだの谷を 少し暗く
            vert(None,*q,n,tuple(int(k*shade) for k in col[:3])+(255,),P,N,Jn,Wn,C)
    for r in range(NR):
        for c in range(NC):
            a=base+r*(NC+1)+c; b=a+1; d=a+NC+1; e=d+1; F+= [(a,d,b),(b,d,e)] if sg>0 else [(a,b,d),(b,e,d)]
# 金: すその帯 + その上の細い線 + ひし形のもよう(外がわ)
GC=(159,100,48,255)
def strip(pts,wid,off=-.0025):      # (u,v) の折れ線に そった 細い帯
    for (u0,v0),(u1,v1) in zip(pts[:-1],pts[1:]):
        d=np.array((u1-u0,(v1-v0)*3)); t=np.array((-d[1],d[0])); t=t/np.linalg.norm(t)*wid; q=[]
        for (u,v),s in (((u0,v0),1),((u0,v0),-1),((u1,v1),1),((u1,v1),-1)):
            uu=np.clip(u+t[0]*s,-1,1); vv=np.clip(v+t[1]*s/3,0,1); q.append(vert(None,*surf(uu,vv,off),nrm(uu,vv),None,PM,NM,JM,WM))
        FM.extend([(q[0],q[2],q[1]),(q[1],q[2],q[3])])
us=np.linspace(-1,1,41); strip([(u,.988) for u in us],.035); strip([(u,.925) for u in us],.012); strip([(u,.865) for u in us],.008)
K=14
for i in range(K):
    a=-1+2*i/K; b=-1+2*(i+1)/K; m=(a+b)/2; strip([(a,.895),(m,.925-.028),(b,.895)],.008); strip([(a,.895),(m,.865+.002),(b,.895)],.008)   # ひし形
strip([(-.995,v) for v in np.linspace(.2,1,17)],.012); strip([(.995,v) for v in np.linspace(.2,1,17)],.012)     # 両はしの ふち
def prim(Lp,Ln,Lc,Lj,Lw,Lf,mat):
    n=len(Lp); a={'POSITION':g.add(np.array(Lp,np.float32),'VEC3',5126,target=34962),'NORMAL':g.add(np.round(np.array(Ln)*32767).astype(np.int16),'VEC3',5122,True,34962),'TEXCOORD_0':g.add(np.full((n,2),64,np.uint16),'VEC2',5123,True,34962),
       'COLOR_0':g.add(np.array(Lc,np.uint8),'VEC4',5121,True,34962),'JOINTS_0':g.add(np.array(Lj,np.uint8),'VEC4',5121,False,34962),'WEIGHTS_0':g.add(np.array(Lw,np.uint8),'VEC4',5121,True,34962)}
    return {'attributes':a,'indices':g.add(np.array(Lf,np.uint32).reshape(-1,1),'SCALAR',5123,target=34963),'material':[m['name'] for m in j['materials']].index(mat),'mode':4}
M=[m for m in j['meshes'] if m['name']=='Arm_L'][0]      # 表情の形(targets)が無い mesh に足す
M['primitives'].append(prim(P,N,C,Jn,Wn,F,'body')); M['primitives'].append(prim(PM,NM,[GC]*len(PM),JM,WM,FM,'metal'))
if 'targets' in M['primitives'][0]: print('注意: この mesh には 表情の形がある')
g.save(dst); print('布',len(P),'頂点',len(F),'三角 / 金',len(PM),len(FM),'→',dst)
