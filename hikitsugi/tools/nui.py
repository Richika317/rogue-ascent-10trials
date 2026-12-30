# 服を縫う道具: GLB の部品を外し, 布(sheet)・平たい金ひも(rt)・くさり・星 を足して まとめる
import json,struct,numpy as np,bpy
from glbedit import G
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as CC
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline,PchipInterpolator
from mathutils.bvhtree import BVHTree
from mathutils import Vector
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def ss(a,b,x):t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
class Nui:
    def __init__(s,src):
        s.g=G(src);s.nm=s.g.names;s.T=[]     # T: 各 prim の配列
        for mi,m in enumerate(s.g.j['meshes']):
            for p in m['primitives']:
                a={k:np.array(s.g.arr(v)[0]) for k,v in p['attributes'].items()};I=np.array(s.g.arr(p['indices'])[0])[:,0].reshape(-1,3).astype(int);tg=[{k:s._sp(v) for k,v in t.items()} for t in p.get('targets',[])]
                mt=s.g.j['materials'][p['material']]['name'];P=a['POSITION'].astype(float);_,inv=np.unique(np.round(P*8000),axis=0,return_inverse=True);inv=inv.ravel();n=inv.max()+1
                _,l=CC(coo_matrix((np.ones(len(I)*2),(np.r_[inv[I[:,0]],inv[I[:,1]]],np.r_[inv[I[:,1]],inv[I[:,2]]])),(n,n)))
                s.T.append(dict(mesh=mi,mn=m['name'],mat=mt,mid=p['material'],a=a,I=I,tg=tg,L=l[inv],keep=np.ones(len(P),bool)))
        s.base=np.concatenate([t['a']['POSITION'] for t in s.T]).astype(float);s.bw=np.zeros((len(s.base),len(s.nm)),'f4');o=0;s.bm=[]
        for t in s.T:
            J=t['a']['JOINTS_0'];W=t['a']['WEIGHTS_0'].astype(float);W/=np.maximum(W.sum(1,keepdims=True),1e-9);n=len(J)
            for e in range(4):np.add.at(s.bw,(np.arange(o,o+n),J[:,e]),W[:,e])
            s.bm+=[t['mat']]*n;o+=n
        s.bm=np.array(s.bm);s.new={};s.newm=[]
    def _sp(s,ai):
        a=s.g.j['accessors'][ai];r=np.array(s.g.arr(ai)[0]) if 'bufferView' in a else np.zeros((a['count'],3),'f4')
        if 'sparse' in a:
            q=a['sparse'];n=q['count'];B=s.g.j['bufferViews'];ct={5123:'<u2',5125:'<u4',5121:'u1'}[q['indices']['componentType']];o=B[q['indices']['bufferView']].get('byteOffset',0)+q['indices'].get('byteOffset',0);ix=np.frombuffer(bytes(s.g.bin),ct,n,o)
            vt={5126:'<f4',5122:'<i2',5120:'i1'}[a['componentType']];o=B[q['values']['bufferView']].get('byteOffset',0)+q['values'].get('byteOffset',0);r[ix]=np.frombuffer(bytes(s.g.bin),vt,n*3,o).reshape(n,3)
        return r
    def prim(s,mn,mat,k=0):return [t for t in s.T if t['mn']==mn and t['mat']==mat][k]
    def drop(s,mn,mat,ids=None,box=None,col=None):      # 部品を外す: 番号, または 箱にすっぽり入る物
        n=0
        for t in s.T:
            if t['mn']!=mn or t['mat']!=mat:continue
            P=t['a']['POSITION']
            for c in np.unique(t['L']) if ids is None else ids:
                q=t['L']==c
                if box is not None:
                    a,b=P[q].min(0),P[q].max(0)
                    if not((a>=np.array(box[:3])).all() and (b<=np.array(box[3:])).all()):continue
                    if col is not None and not col(t['a']['COLOR_0'][q][:,:3].mean(0)):continue
                t['keep'][q]=0;n+=1
        return n
    def bvh(s,new=False,ids=None):
        P=[];F=[];o=0
        if new:
            for L in s.new.values():
                for p in L:P.append(p[0]);F.append(p[4]+o);o+=len(p[0])
        for t in s.T:
            if t['mat'] in('hair','line','face'):continue
            if ids is not None and (t['mn'],t['mat'])!=ids[:2]:continue
            k=t['keep'][t['I']].all(1)
            if ids is not None:k&=np.isin(t['L'][t['I'][:,0]],ids[2])
            if ids is not None and len(P):continue
            P.append(t['a']['POSITION']);F.append(t['I'][k]+o);o+=len(P[-1])
        s.tree=BVHTree.FromPolygons(np.concatenate(P).astype(float).tolist(),np.concatenate(F).tolist(),all_triangles=True)
    def far(s,o,d,mx=.2):      # o から d の向きで いちばん遠い面までの長さ
        o=Vector(o);d=Vector(d);b=0;t=0
        for _ in range(12):
            r=s.tree.ray_cast(o+d*(t+1e-5),d,mx-t)
            if r[3] is None:break
            t+=r[3]+1e-5;b=t
        return b
    def wrap(s,P,ax,gap,mx=.2,smooth=2):     # P[r,c,3] を 軸 ax(y)->(x,z) から見て 下の服より gap だけ外へ
        A=np.array([[ax(y) for y in q] for q in P[...,1]]);d=P[...,[0,2]]-A;r=np.linalg.norm(d,axis=-1);u=d/(r[...,None]+1e-9);need=np.zeros_like(r)
        for i in np.ndindex(r.shape):need[i]=s.far((A[i][0],P[i][1],A[i][1]),(u[i][0],0,u[i][1]),mx)
        ad=np.maximum(0,need+gap-r)
        for _ in range(smooth):
            q=np.pad(ad,1,mode='edge');ad=np.maximum(ad,(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/4)
        r2=r+ad;Q=P.copy();Q[...,0]=A[...,0]+u[...,0]*r2;Q[...,2]=A[...,1]+u[...,1]*r2;return Q
    def wts(s,P,bones=None,mats=('body','skin','metal'),k=10,only=None):       # 近くの頂点の重みをうつす
        m=np.isin(s.bm,mats)
        if bones:
            ok=np.array([any(n.startswith(b) for b in bones) for n in s.nm]);m&=s.bw[:,ok].sum(1)>.6
        ix=np.where(m)[0];d,i=cKDTree(s.base[ix]).query(P,k=k);w=1/(d+.006)**2;W=(s.bw[ix[i]]*w[...,None]).sum(1)
        if bones:W[:,~ok]=0
        return W/W.sum(1,keepdims=True)
    def W(s,d,n):r=np.zeros((n,len(s.nm)));[r.__setitem__((slice(None),s.nm.index(k)),v) for k,v in d.items()];return r/r.sum(1,keepdims=True)
    def add(s,mat,P,N,C,W,F,flip=True):
        P=np.asarray(P,float).reshape(-1,3);N=nz(np.asarray(N,float).reshape(-1,3));C=np.asarray(C,float);C=np.tile(C,(len(P),1)) if C.ndim==1 else C.reshape(-1,3);F=np.asarray(F,int).reshape(-1,3)
        f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=(f*(N[F[:,0]]+N[F[:,1]]+N[F[:,2]])).sum(1)<0;F=F.copy();F[bad]=F[bad][:,[0,2,1]]
        s.new.setdefault(mat,[]).append((P,N,C,W,F))
    def addm(s,t,P,N,C,src,F,uv=None):       # t=足す先の prim, src=重みと形の変化を写す もとの頂点の番号
        P=np.asarray(P,float).reshape(-1,3);N=nz(np.asarray(N,float).reshape(-1,3));C=np.asarray(C,float);C=np.tile(C,(len(P),1)) if C.ndim==1 else C;F=np.asarray(F,int).reshape(-1,3).copy();f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=(f*(N[F[:,0]]+N[F[:,1]]+N[F[:,2]])).sum(1)<0;F[bad]=F[bad][:,[0,2,1]]
        a=t['a'];o=len(a['POSITION']);k=len(P);new={'POSITION':P.astype('f4'),'NORMAL':np.round(N*32767).astype('i2'),'TEXCOORD_0':(np.full((k,2),64) if uv is None else np.asarray(uv)).astype('u2'),'COLOR_0':np.c_[np.round(C.clip(0,255)),np.full(k,255)].astype('u1'),'JOINTS_0':a['JOINTS_0'][src],'WEIGHTS_0':a['WEIGHTS_0'][src]}
        for q in a:a[q]=np.concatenate([a[q],new[q]])
        for g in t['tg']:
            for q in g:g[q]=np.concatenate([g[q],g[q][src]])
        t['I']=np.concatenate([t['I'],F+o]);t['keep']=np.r_[t['keep'],np.ones(k,bool)];t['L']=np.r_[t['L'],np.full(k,t['L'].max()+1)]
    def kiru(s,t,f,q):      # f=0 の線で 面を きれいに切る(q=対象の頂点)。f<=0 側の面の番号を返す
        f=f.astype(float).copy();f[np.abs(f)<2e-4]=0;a=t['a'];I=t['I'];hit=q[I].all(1)&((f[I]>0).any(1)&(f[I]<0).any(1));add={};src=[];lam=[];o=len(f);F=[]
        def m(i,j):
            k=(min(i,j),max(i,j))
            if k not in add:add[k]=o+len(src);src.append(k);lam.append(f[k[0]]/(f[k[0]]-f[k[1]]))
            return add[k]
        for tri in I[hit]:
            i=[k for k in range(3) if f[tri[k]]!=0];sg=np.sign(f[tri])
            if (sg==0).any():
                z=int(np.where(sg==0)[0][0]);x,y,w=tri[z],tri[(z+1)%3],tri[(z+2)%3];p=m(y,w);F+=[(x,y,p),(x,p,w)]
            else:
                z=int(np.where(sg==-np.sign(sg.sum()))[0][0]);x,y,w=tri[z],tri[(z+1)%3],tri[(z+2)%3];p,r=m(x,y),m(x,w);F+=[(x,p,r),(p,y,w),(p,w,r)]
        if src:
            S=np.array(src);l=np.array(lam)[:,None];nr=np.where(l[:,0]<.5,S[:,0],S[:,1])
            for k in a:
                if k in('JOINTS_0','WEIGHTS_0'):v=a[k][nr]
                else:v=a[k][S[:,0]]*(1-l)+a[k][S[:,1]]*l;v=(v if a[k].dtype.kind=='f' else np.round(v)).astype(a[k].dtype)
                a[k]=np.concatenate([a[k],v])
            for g in t['tg']:
                for k in g:g[k]=np.concatenate([g[k],(g[k][S[:,0]]*(1-l)+g[k][S[:,1]]*l).astype(g[k].dtype)])
            t['keep']=np.r_[t['keep'],t['keep'][S[:,0]]];t['L']=np.r_[t['L'],t['L'][S[:,0]]];f=np.r_[f,np.zeros(len(S))];q=np.r_[q,np.ones(len(S),bool)]
        t['I']=np.concatenate([I[~hit],np.array(F,int).reshape(-1,3)]);return np.where(q[t['I']].all(1)&(f[t['I']]<=0).all(1))[0]
    def wakeru(s,t,fi):      # 面 fi の頂点を 別に分ける → 新しい番号
        a=t['a'];v,inv=np.unique(t['I'][fi],return_inverse=True);o=len(a['POSITION'])
        for k in a:a[k]=np.concatenate([a[k],a[k][v]])
        for g in t['tg']:
            for k in g:g[k]=np.concatenate([g[k],g[k][v]])
        t['keep']=np.r_[t['keep'],t['keep'][v]];t['L']=np.r_[t['L'],t['L'][v]];t['I'][fi]=inv.reshape(-1,3)+o;return np.arange(o,o+len(v))
    def grid(s,R,C_,cl=False):
        a=np.arange(R*C_).reshape(R,C_);a=np.c_[a,a[:,:1]] if cl else a;A=a[:-1,:-1].ravel();B=a[:-1,1:].ravel();D=a[1:,:-1].ravel();E=a[1:,1:].ravel();return np.r_[np.c_[A,D,B],np.c_[B,D,E]]
    def gn(s,P,cl=False):      # 格子の法線
        if cl:dc=np.roll(P,-1,1)-np.roll(P,1,1)
        else:dc=np.gradient(P,axis=1)
        return nz(np.cross(dc,np.gradient(P,axis=0)))
    def sheet(s,P,col,back,W,out,t=.003,mat='body',cl=False,sh=None):       # 表と裏の2枚。out=表の向きの目安(点ごとか1つ)
        N=s.gn(P,cl);o=np.broadcast_to(np.asarray(out,float),P.shape);N=np.where((N*o).sum(-1,keepdims=True).mean()<0,-N,N);R,K=P.shape[:2];F=s.grid(R,K,cl);sh=np.ones((R,K)) if sh is None else sh
        W=W.reshape(-1,W.shape[-1]);s.add(mat,P+N*t/2,N,(np.asarray(col)*sh[...,None]).clip(0,255),W,F)
        if back is not None:s.add(mat,P-N*t/2,-N,(np.asarray(back)*(2-sh)[...,None]).clip(0,255),W,F)
        return N
    def rt(s,Q,N,w,h,col,W,mat='metal',sides=8,cl=False,taper=None,caps=True):     # 平たいひも: 道 Q, 上の向き N, 半分の幅 w, 半分の高さ h
        Q=np.asarray(Q,float);n=len(Q);T=nz(np.roll(Q,-1,0)-np.roll(Q,1,0)) if cl else nz(np.gradient(Q,axis=0));N=np.broadcast_to(np.asarray(N,float),Q.shape);N=nz(N-(N*T).sum(1,keepdims=True)*T);B=np.cross(T,N);k=np.ones(n) if taper is None else np.asarray(taper)
        a=(np.arange(sides)+.5)/sides*2*np.pi;ca,sa=np.cos(a),np.sin(a);w=np.broadcast_to(w,n)*k;h=np.broadcast_to(h,n)*k
        P=Q[:,None]+B[:,None]*(ca*w[:,None])[...,None]+N[:,None]*(sa*h[:,None])[...,None];M=B[:,None]*(ca/np.maximum(w,1e-6)[:,None])[...,None]+N[:,None]*(sa/np.maximum(h,1e-6)[:,None])[...,None]
        i=np.arange(n*sides).reshape(n,sides);i=np.c_[i,i[:,:1]];i=np.r_[i,i[:1]] if cl else i;A,Bq,D,E=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();s.add(mat,P,M,col,np.repeat(W,sides,0),np.r_[np.c_[A,D,Bq],np.c_[Bq,D,E]])
        if caps and not cl:
            for e,sg in((0,-1),(n-1,1)):s.add(mat,np.r_[Q[e:e+1],P[e]],np.tile(T[e]*sg,(sides+1,1)),col,np.repeat(W[e:e+1],sides+1,0),[(0,1+q,1+(q+1)%sides) for q in range(sides)])
    def kusari(s,Q,W,col,r=.0052,th=.0014,up=(0,0,1)):       # くさり: だ円の輪を 交互に
        Q=np.asarray(Q,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];n=max(3,int(L[-1]/(r*1.45)));t=np.linspace(0,L[-1],n);C=np.stack([np.interp(t,L,Q[:,e]) for e in range(3)],1);T=nz(np.gradient(C,axis=0));ix=np.clip(np.searchsorted(L,t),0,len(Q)-1)
        for i in range(n):
            u=nz(np.array(up)-np.dot(up,T[i])*T[i]);v=np.cross(T[i],u);x=(u if i%2 else v)*.62+(v if i%2 else -u)*.62*.6;x=nz(x);a=np.arange(8)/8*2*np.pi;P=C[i]+np.outer(np.cos(a),T[i]*r)+np.outer(np.sin(a),x*r*.62);s.rt(P,np.cross(T[i],x),th,th,col,np.repeat(W[ix[i]][None],8,0),sides=5,cl=True)
    def hoshi(s,c,n,up,size,col,W,lens=(1,.62,.8,.8,.62),inner=.30,h=.30,th=.12):       # 面取りの星: 上から時計回りの とげの長さ
        n=nz(n);up=nz(np.array(up)-np.dot(up,n)*n);rt_=np.cross(up,n);k=len(lens);V=[]
        for i in range(k):
            for q,r in((0,lens[i]),(.5,inner)):a=(i+q)/k*2*np.pi;V.append(np.array(c)+(up*np.cos(a)+rt_*np.sin(a))*r*size)
        A=np.array(c)+n*h*size;B=np.array(c)-n*th*size
        for i in range(2*k):
            a,b=V[i],V[(i+1)%(2*k)]
            for X in(A,B):f=np.array([X,a,b]);m=nz(np.cross(f[1]-f[0],f[2]-f[0]));m=m if np.dot(m,f.mean(0)-(A+B)/2)>0 else -m;s.add('metal',f,np.tile(m,(3,1)),col,np.repeat(W[None],3,0),[(0,1,2)])
    def tama(s,c,r,col,W,mat='metal',n=8,sq=(1,1,1)):
        a=np.linspace(0,np.pi,n//2+2);b=np.arange(n)/n*2*np.pi;D=np.stack([np.outer(np.sin(a),np.cos(b)),np.outer(np.cos(a),np.ones(n)),np.outer(np.sin(a),np.sin(b))],-1);P=np.array(c)+D*r*np.array(sq);s.add(mat,P,D/np.array(sq),col,np.repeat(W[None],P.shape[0]*n,0),s.grid(P.shape[0],n,True))
    def save(s,dst,mesh='Arm_L'):
        j=s.g.j;out=bytearray();bv=[];ac=[]
        def put(a,ty,ct,norm=False,tg=None):
            while len(out)%4:out.append(0)
            dt={5126:'<f4',5123:'<u2',5121:'u1',5125:'<u4',5122:'<i2',5120:'i1'}[ct];a=np.ascontiguousarray(a,dtype=dt);st=a.shape[1]*a.itemsize if a.ndim==2 else 0
            if tg==34962 and st%4:a=np.pad(a,((0,0),(0,(4-st%4)//a.itemsize)));ps=a.shape[1]*a.itemsize
            else:ps=0
            v={'buffer':0,'byteOffset':len(out),'byteLength':a.nbytes};out.extend(a.tobytes())
            if tg:v['target']=tg
            if ps:v['byteStride']=ps
            bv.append(v);q={'bufferView':len(bv)-1,'componentType':ct,'count':len(a),'type':ty}
            if norm:q['normalized']=True
            if ty=='VEC3' and ct==5126:q['min']=[float(x) for x in a.min(0)[:3]];q['max']=[float(x) for x in a.max(0)[:3]]
            ac.append(q);return len(ac)-1
        SP={'POSITION':('VEC3',5126,False),'NORMAL':('VEC3',5122,True),'TEXCOORD_0':('VEC2',5123,True),'COLOR_0':('VEC4',5121,True),'JOINTS_0':('VEC4',5121,False),'WEIGHTS_0':('VEC4',5121,True)}
        ims={i['bufferView']:np.frombuffer(bytes(s.g.bin),'u1',j['bufferViews'][i['bufferView']]['byteLength'],j['bufferViews'][i['bufferView']].get('byteOffset',0)) for i in j.get('images',[])}
        [ims.__setitem__(k,np.frombuffer(v,'u1')) for k,v in getattr(s,'imo',{}).items()];ibm=np.array(s.g.arr(j['skins'][0]['inverseBindMatrices'])[0]);nmesh=[dict(m,primitives=[]) for m in j['meshes']];used=set()
        for t in s.T:
            k=t['keep'];mp=np.cumsum(k)-1;I=mp[t['I'][k[t['I']].all(1)]];a={n:v[k] for n,v in t['a'].items()};tg=[{n:v[k] for n,v in q.items()} for q in t['tg']]
            if t['mn']==mesh and t['mat'] in s.new and t['mat'] not in used:
                used.add(t['mat']);o=len(a['POSITION']);X=[a];II=[I]
                for P,N,C,W,F,*uv_ in s.new[t['mat']]:
                    assert np.isfinite(W).all() and np.isfinite(P).all() and (W.sum(1)>.5).all(),'NaN か 重み0 の点がある'
                    q=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,q,1);w/=w.sum(1,keepdims=True);w8=np.round(w*255).astype(int);w8[:,0]+=255-w8.sum(1)
                    X.append({'POSITION':P.astype('f4'),'NORMAL':np.round(N*32767).astype('i2'),'TEXCOORD_0':(np.round(uv_[0]*65535).astype('u2') if uv_ else np.full((len(P),2),64,'u2')),'COLOR_0':np.c_[np.round(C.clip(0,255)),np.full(len(P),255)].astype('u1'),'JOINTS_0':q.astype('u1'),'WEIGHTS_0':w8.astype('u1')});II.append(F+o);o+=len(P)
                a={n:np.concatenate([x[n] for x in X]) for n in a};I=np.concatenate(II)
            if not len(I):continue
            n=len(a['POSITION']);pr={'attributes':{q:put(v,SP[q][0],SP[q][1],SP[q][2],34962) for q,v in a.items()},'indices':put(I.reshape(-1,1),'SCALAR',5123 if n<65536 else 5125,False,34963),'material':t['mid'],'mode':4}
            if tg:
                def sp(v):
                    v=v.astype('f4');ix=np.where(np.abs(v).max(1)>1e-7)[0]
                    if len(ix)==0:ix=np.array([0])
                    if len(ix)>.7*len(v):return put(v,'VEC3',5126,False,34962)
                    def raw(a):
                        while len(out)%4:out.append(0)
                        bv.append({'buffer':0,'byteOffset':len(out),'byteLength':a.nbytes});out.extend(a.tobytes());return len(bv)-1
                    i_=raw(ix.astype('<u4'));v_=raw(np.ascontiguousarray(v[ix],dtype='<f4'));ac.append({'componentType':5126,'count':len(v),'type':'VEC3','min':[float(x) for x in v.min(0)],'max':[float(x) for x in v.max(0)],'sparse':{'count':len(ix),'indices':{'bufferView':i_,'componentType':5125},'values':{'bufferView':v_}}});return len(ac)-1
                pr['targets']=[{q:sp(v) for q,v in g_.items()} for g_ in tg]
            nmesh[t['mesh']]['primitives'].append(pr)
        j['skins'][0]['inverseBindMatrices']=put(ibm,'MAT4',5126)
        for i in j.get('images',[]):
            while len(out)%4:out.append(0)
            b=ims[i['bufferView']];bv.append({'buffer':0,'byteOffset':len(out),'byteLength':len(b)});out.extend(b.tobytes());i['bufferView']=len(bv)-1
        j['meshes']=nmesh;j['accessors']=ac;j['bufferViews']=bv
        while len(out)%4:out.append(0)
        j['buffers']=[{'byteLength':len(out)}];js=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*(-len(js)%4);open(dst,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(out))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(out),b'BIN\0')+bytes(out))
        print(dst,'頂点',sum(ac[p['attributes']['POSITION']]['count'] for m in nmesh for p in m['primitives']),'三角',sum(ac[p['indices']]['count']//3 for m in nmesh for p in m['primitives']),'大きさ',round(len(out)/1e6,2),'MB')
