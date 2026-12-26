# ボスを作る道具。座標は原画の px(x 右, y 下, z 手前)。関節ごとに部品を分け、そのまま動かせる形で書き出す
import bpy,bmesh,random,sys
import numpy as np
from math import *
from mathutils import Vector as V, noise
from mathutils.bvhtree import BVHTree
def lin(h):
    if isinstance(h,tuple): return h
    h=h.lstrip('#'); return tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
def mix(a,b,t): a,b=lin(a),lin(b); t=min(1,max(0,t)); return tuple(x+(y-x)*t for x,y in zip(a,b))
def sst(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
I=lambda t,xs,ys:float(np.interp(t,xs,ys))
def cat(P,n):
    P=[V(p) for p in P];o=[];m=len(P)-1
    for j in range(n+1):
        u=j/n*m;i=min(m-1,int(u));t=u-i;a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(m,i+2)]
        o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
class Boss:
    def __init__(s,S,cx,sole):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.S,s.cx,s.sole=S,cx,sole; s.zk=1.; s.N={}; s.order=[]; s.P=[]; s.solid=[]
    def bone(s,n,par,p): s.N[n]=(par,V(p)); s.order.append(n)
    def add(s,bone,mat,vs,fs,cs,smooth=True): s.P.append((bone,mat,[V(v) for v in vs],[tuple(f) for f in fs],cs,smooth))
    # ---- 岩: 原画でなぞった輪郭と稜線から凸多面体を起こす ----
    def rock(s,bone,out,rid=(),zc=0,df=None,db=None,bev=1.15,sq=.74,k=.5,tag=None):
        O=[(x*k,y*k) for x,y in out]; xs=[p[0] for p in O]; ys=[p[1] for p in O]; w,h=max(xs)-min(xs),max(ys)-min(ys); m=min(w,h); df=m*.46 if df is None else df; db=m*.5 if db is None else db; cx,cy=sum(xs)/len(xs),sum(ys)/len(ys)
        r=random.Random(int(cx*7+cy*13)); pts=[]
        for x,y in O: pts.append((x,y,zc+(r.random()-.5)*m*.16))
        for q in rid: x,y=q[0]*k,q[1]*k; pts.append((x,y,zc+df*(q[2] if len(q)>2 else 1)))
        if not rid:
            for x,y in O[::2]: pts.append((cx+(x-cx)*.52+(r.random()-.5)*m*.1,cy+(y-cy)*.52,zc+df*(.85+.15*r.random())))
        for i,(x,y) in enumerate(O):
            if i%2==0: pts.append((cx+(x-cx)*(sq+.12*r.random()),cy+(y-cy)*(sq+.12*r.random()),zc-db*(.55+.2*r.random())))
            else: pts.append((cx+(x-cx)*.40,cy+(y-cy)*.40,zc-db*(.92+.08*r.random())))
        s.hull(bone,pts,bev)
    def hull(s,bone,pts,bev=1.7,mat='rock',flat=11):
        bm=bmesh.new(); [bm.verts.new((p[0],p[2]*s.zk,-p[1])) for p in pts]; bm.verts.ensure_lookup_table()   # 右手系(x, z, -y)で作る
        g=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        bmesh.ops.dissolve_limit(bm,angle_limit=radians(flat),verts=bm.verts,edges=bm.edges)
        ori=[f.normal.copy() for f in bm.faces]
        if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,offset_type='OFFSET',segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
        bm.normal_update(); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.normal_update()
        fl=[max((n.dot(f.normal) for n in ori),default=0)>.9995 for f in bm.faces]
        F=[([ (v.co.x,-v.co.z,v.co.y) for v in f.verts],b,(f.normal.x,-f.normal.z,f.normal.y),f.calc_area()) for f,b in zip(bm.faces,fl)]
        s.solid.append((bone,mat,F)); bm.free()
    def finish_rocks(s,L=16):
        """面ごとに細かく割り、すき間の暗さ・筆むらを頂点に持たせる。色は (暗さ, ふち, むら)"""
        vs=[];fs=[]
        for _,_,F in s.solid:
            for P,_,_,_ in F: b=len(vs); vs+=[V(p) for p in P]; fs.append(tuple(range(b,b+len(P))))
        T=BVHTree.FromPolygons(vs,fs); rng=random.Random(3); D=[]
        for i in range(26): z=(i+.5)/26; a=i*2.39996; D.append((sqrt(1-z*z)*cos(a),sqrt(1-z*z)*sin(a),z))
        def ao(p,n):
            n=V(n).normalized(); t=n.cross(V((0,1,.01)) if abs(n.y)<.9 else V((1,0,0))).normalized(); u=n.cross(t); q=0
            for d in D:
                v=t*d[0]+u*d[1]+n*d[2]; h=T.ray_cast(p+n*.6,v,46)
                if h[0] is not None and h[1].dot(v)<0: q+=(1-h[3]/46)**.7
            return 1-q/len(D)
        for bone,mat,F in s.solid:
            V_=[];G=[];C=[]
            for P,flat,n,ar in F:
                P=[V(p) for p in P]; nrm=V(n); c=sum(P,V())/len(P)
                if (P[1]-P[0]).cross(P[2]-P[1]).dot(nrm)<0: P=P[::-1]
                cen=ao(c,n)
                def put(p): 
                    a=max(.12,ao(p,n)*.75+cen*.25); m=noise.noise(p*.045)+.5*noise.noise(p*.13); V_.append(tuple(p)); C.append((a,0. if flat else 1.,.5+.5*max(-1,min(1,m)))); return len(V_)-1
                if ar<60: G.append(tuple(put(p) for p in P)); continue
                k=max(1,min(5,int(sqrt(ar)/L)+1)); ci=put(c); R=[[ci]*len(P)]
                for j in range(1,k+1): R.append([put(c.lerp(p,j/k)) for p in P])
                m=len(P)
                for j in range(k):
                    for i in range(m):
                        a,b,d,e=R[j][i],R[j][(i+1)%m],R[j+1][(i+1)%m],R[j+1][i]; G.append((a,d,e)[::-1] if j==0 else (a,b,d,e)[::-1])
                # 向きをそろえる
            Q=[]
            for g in G:
                Q.append(g)
            s.P.append((bone,mat,V_,Q,C,False))
        s.solid=[]
    def leaf(s,bone,p,d,n,L,w,c1,c2,bend=.15):
        p,d,n=V(p),V(d).normalized(),V(n).normalized(); a=d.cross(n).normalized(); n=a.cross(d); q=lambda t,k,b:p+d*L*t+a*w*k+n*L*b*bend
        vs=[q(0,0,0),q(.16,.72,.3),q(.40,1,.6),q(.70,.62,.4),q(1,0,-.4),q(.70,-.62,.4),q(.40,-1,.6),q(.16,-.72,.3),q(.40,0,1.3)]; m=len(vs); vs+=[v-n*.5 for v in vs]
        f=[(k,(k+1)%8,8) for k in range(8)]; s.add(bone,'leaf',vs,f+[(b+9,a_+9,17) for a_,b,_ in f],[mix(c1,c2,.5),c1,c1,c1,mix(c1,c2,.3),c2,c2,c2,mix(c1,c2,.25)]*2,False)
    def tube(s,bone,P,r,col,n=8,sub=4,mat='body',up=(0,0,1),cap=True):
        m=len(P); r=r if isinstance(r,list) else [r]*m; rr=[a if isinstance(a,tuple) else (a,a) for a in r]; N=(m-1)*sub; Q=cat(P,N); RA=cat([(a,b,0) for a,b in rr],N); vs=[];cs=[]
        for i,p in enumerate(Q):
            T=(Q[min(N,i+1)]-Q[max(0,i-1)]).normalized(); A=V(up).cross(T); A=A.normalized() if A.length>.05 else V((1,0,0)); B=T.cross(A)
            for k in range(n): a=2*pi*k/n; vs.append(p+A*max(.05,RA[i].x)*cos(a)+B*max(.05,RA[i].y)*sin(a)); cs.append(col(i/N) if callable(col) else lin(col))
        fs=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(N) for k in range(n)]
        if cap: fs+=[tuple(range(n))[::-1],tuple(N*n+k for k in range(n))]
        s.add(bone,mat,vs,fs,cs)
    def poly(s,bone,pts,mat,col,th=1.5):
        n=len(pts); vs=[V(p) for p in pts]; nr=(vs[1]-vs[0]).cross(vs[2]-vs[1]).normalized()*th; s.add(bone,mat,vs+[v-nr for v in vs],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],[lin(col)]*(2*n),False)
    def save(s,path):
        S=s.S; W=lambda p:V(((p[0]-s.cx)/S,-p[2]/S,(s.sole-p[1])/S)); O={}
        G={}
        for q in s.P: G.setdefault((q[0],q[1]),[]).append(q)
        mats={}
        for n in s.order:
            par,p=s.N[n]; e=bpy.data.objects.new(n,None); bpy.context.collection.objects.link(e); O[n]=e
            pw=W(p); pp=W(s.N[par][1]) if par else V((0,0,0)); e.location=pw-pp
            if par: e.parent=O[par]
        nt=0
        for (bone,mat),L in G.items():
            me=bpy.data.meshes.new(bone+'_'+mat); vs=[];fs=[];cs=[];sm=[]; o0=W(s.N[bone][1])
            for _,_,a,b,c,smooth in L:
                if mat.startswith('r_'):   # 面を外向きに
                    w=[W(v) for v in a]; o=sum(w,V((0,0,0)))/len(w); vol=0
                    for g in b:
                        for i in range(1,len(g)-1): vol+=(w[g[0]]-o).dot((w[g[i]]-o).cross(w[g[i+1]]-o))
                    if vol>0: b=[g[::-1] for g in b]
                k=len(vs); vs+=[W(v)-o0 for v in a]; fs+=[tuple(k+i for i in f)[::-1] for f in b]; cs+=[lin(x) for x in c]; sm+=[smooth]*len(b)
            me.from_pydata(vs,[],fs); me.update()
            if mat!='rock' and not mat.startswith('r_'): 
                bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=[f for f in bm.faces]); bm.to_mesh(me); bm.free()
            for f,x in zip(me.polygons,sm): f.use_smooth=x
            ca=me.color_attributes.new('Color','FLOAT_COLOR','POINT')
            for i,c in enumerate(cs): ca.data[i].color=(*c,1)
            if mat not in mats: mats[mat]=bpy.data.materials.new(mat); mats[mat].use_backface_culling=True
            me.materials.append(mats[mat]); ob=bpy.data.objects.new(bone+'_'+mat+'_m',me); bpy.context.collection.objects.link(ob); ob.parent=O[bone]; nt+=sum(len(f.vertices)-2 for f in me.polygons)
        bpy.ops.wm.save_as_mainfile(filepath=path.replace('.glb','.blend')); bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False); print('OK tris',nt)

# ==== 輪郭から丸みのある立体を起こす道具(オーク以降) ====
from mathutils.geometry import delaunay_2d_cdt
def smooth_poly(P,n=4,closed=True):
    P=[V((x,y)) for x,y in P]; m=len(P); o=[]
    for i in range(m):
        a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for j in range(n): t=j/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def nz(x,y,z=0,k=.05): return .5+.5*max(-1,min(1,noise.noise(V((x*k,y*k,z*k)))+.4*noise.noise(V((x*k*3,y*k*3,z*k*3)))))
class Boss2(Boss):
    def pillow(s,bone,mat,out,z=0,df=10,db=None,tone=0,sm=3,step=5,on=None,prof='round',bev=3,back=0,e=.5):
        """out: 原画の輪郭 / z: ふちの奥行き / df,db: 前後のふくらみ / tone: 明るさの塗り(数か関数) / on: 土台の曲がり"""
        db=df if db is None else db; sm=(1 if prof!='round' and sm==3 else sm); P=smooth_poly(out,sm) if sm>1 else [V(p) for p in out]; Q=[]
        for i,p in enumerate(P):
            q=P[(i+1)%len(P)]; k=max(1,int((q-p).length/step)); Q+=[p.lerp(q,j/k) for j in range(k)]
        m=len(Q); A=np.array([(p.x,p.y) for p in Q]); B_=np.roll(A,-1,0); D_=B_-A; LL=(D_**2).sum(1)+1e-9
        def dist(p): t=np.clip(((p-A)*D_).sum(1)/LL,0,1); return float(np.sqrt((((A+D_*t[:,None])-p)**2).sum(1).min()))
        def inside(p):
            x,y=p; c=(A[:,1]>y)!=(B_[:,1]>y); xi=A[:,0]+(y-A[:,1])/(np.where(D_[:,1]==0,1e-9,D_[:,1]))*D_[:,0]; return (np.sum(c&(x<xi))%2)==1
        x0,y0=A.min(0);x1,y1=A.max(0); G=[]; r=0; y=y0+step*.5
        while y<y1:
            x=x0+step*(.25 if r%2 else .75)
            while x<x1:
                p=np.array((x,y)); 
                if inside(p) and dist(p)>step*.5: G.append((x,y))
                x+=step
            y+=step*.87; r+=1
        if prof!='round':
            for i in range(m):   # 面取りの内側の線
                a,b=Q[i-1],Q[(i+1)%m]; n=V((-(b-a).y,(b-a).x)); 
                if n.length<1e-6: continue
                n.normalize()
                for sg in (1,-1):
                    p=Q[i]+n*sg*bev; pp=np.array((p.x,p.y))
                    if inside(pp) and abs(dist(pp)-bev)<bev*.25: G.append((p.x,p.y))
        r_=delaunay_2d_cdt([V(p) for p in A]+[V(g) for g in G],[(i,(i+1)%m) for i in range(m)],[],1,1e-4); vs2=[tuple(v) for v in r_[0]]; fs=[tuple(f) for f in r_[2]]
        dd=[0. if min(((A-np.array(v))**2).sum(1))<1e-4 else dist(np.array(v)) for v in vs2]; mx=max(dd) or 1; f=lambda d:((1-(1-d/mx)**2)**e if prof=='round' else min(1,d/bev))
        T=tone if callable(tone) else (lambda x,y:tone); O=on or (lambda x,y:0); n=len(vs2); bd={i for i,d in enumerate(dd) if d==0}
        F=[(x,y,z+O(x,y)+df*f(d)) for (x,y),d in zip(vs2,dd)]; Bk=[(x,y,z+O(x,y)-db*f(d)) for (x,y),d in zip(vs2,dd)]; cs=[(1.,.5+T(x,y)+(0 if prof=='round' else .30 if d<bev*.9 else .10*exp(-(d-bev)/6)),nz(x,y,z)) for (x,y),d in zip(vs2,dd)]
        ed=lambda a,b:a in bd and b in bd
        o=lambda f:f if (V(vs2[f[1]])-V(vs2[f[0]])).cross(V(vs2[f[2]])-V(vs2[f[1]]))>0 else f[::-1]
        fs=[o(f_) for f_ in fs]
        if 1:   # 前後でふちの点を共有
            mp={i:(i if i in bd else n+i) for i in range(n)}; s.add(bone,mat,F+Bk,fs+[tuple(mp[i] for i in f_)[::-1] for f_ in fs],cs+[(1.,.5+back+(c[1]-.5)*.4,c[2]) for c in cs],prof=='round')
        if 0: s.add(bone,mat,F+Bk,fs+[tuple(n+i for i in f_)[::-1] for f_ in fs],cs+[(1.,.5+back,c[2]) for c in cs],False)
    def blob(s,bone,mat,c,r,tone=0,ax=None,seg=16,rg=10):
        X,Y,Z=[V(a).normalized() for a in ax] if ax else (V((1,0,0)),V((0,1,0)),V((0,0,1))); c=V(c); vs=[];cs=[]
        for i in range(rg+1):
            p=pi*(.002+.996*i/rg)
            for k in range(seg): q=c+X*(r[0]*sin(p)*cos(2*pi*k/seg))-Y*(r[1]*cos(p))+Z*(r[2]*sin(p)*sin(2*pi*k/seg)); vs.append(q); cs.append((1.,.5+(tone(q.x,q.y) if callable(tone) else tone),nz(q.x,q.y,q.z)))
        fs=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(rg) for k in range(seg)]+[tuple(range(seg))[::-1],tuple(rg*seg+k for k in range(seg))]; s.add(bone,mat,vs,fs,cs,True)
    def rod(s,bone,mat,P,r,tone=0,n=10,sub=4,flat=False):
        s.tube(bone,P,r,lambda t:(1.,.5+(tone(t) if callable(tone) else tone),.5+.3*noise.noise(V((t*9,len(P),0)))),n,sub,mat); s.P[-1]=s.P[-1][:5]+(not flat,)
    def cone(s,bone,mat,P,r0,tone=0,n=9,e=.75,fl=1): s.rod(bone,mat,P,[(r0*(1-i/(len(P)-1))**e+.25,(r0*(1-i/(len(P)-1))**e+.25)*fl) for i in range(len(P))],tone,n)
    def spike(s,bone,mat,base,tip,r,n=4,tone=0):
        b,t=V(base),V(tip); d=(t-b).normalized(); a=d.cross(V((0,.2,1))).normalized(); c=d.cross(a); vs=[b+a*r*cos(2*pi*k/n+.4)+c*r*sin(2*pi*k/n+.4) for k in range(n)]; V_=[];F=[];C=[]
        for k in range(n): V_+=[vs[k],vs[(k+1)%n],t]; F.append((3*k,3*k+1,3*k+2)); C+=[(1.,.5+tone,.5)]*3
        s.add(bone,mat,V_+vs,F+[tuple(range(3*n,4*n))[::-1]],C+[(1.,.3,.5)]*n,False)
    def fur(s,bone,P,L,w=5,n=40,rows=2,ang=0,spread=24,tone=(.18,-.12),lift=.25,seed=1,mat='r_fur'):
        """P: (x,y,z,向き度) の列。向きに毛束を生やす"""
        rg=random.Random(seed); m=len(P)-1
        for j in range(rows):
            for i in range(n):
                t=(i+rg.random()*.8)/n*m; k=min(m-1,int(t)); u=t-k; a,b=P[k],P[k+1]; x,y,z=[a[q]+(b[q]-a[q])*u for q in range(3)]; h=a[3]+(b[3]-a[3])*u+ang+rg.uniform(-spread,spread); l=L*rg.uniform(.75,1.2)*(1-.12*j); q=radians(h); d=V((cos(q),sin(q),lift*rg.uniform(.2,1)-.18*j)).normalized(); p=V((x+rg.uniform(-2,2),y+rg.uniform(-2,2),z+(rows-j)*2.2))-d*l*.25
                N=V((0,0,1)); A=d.cross(N).normalized(); N=A.cross(d); W=w*rg.uniform(.8,1.25); g=.5+tone[0]+(tone[1]-tone[0])*((j+rg.random()*.9)/rows)
                vs=[p+d*l*c_+A*W*k_+N*b_ for c_,k_,b_ in ((0,-.6,0),(0,.6,0),(.45,-1,1.5),(.45,1,1.5),(1,0,-1),(.4,0,4))]; s.add(bone,mat,vs+[v-N*1.2 for v in vs],[(0,1,5),(1,3,5),(3,4,5),(4,2,5),(2,0,5),(7,6,11),(9,7,11),(10,9,11),(8,10,11),(6,8,11)],[(1.,g-.10,.5),(1.,g-.10,.5),(1.,g,.5),(1.,g-.12,.5),(1.,g+.10,.5),(1.,g+.05,.5)]*2,False)
    def finish_ao(s,R=46,lo=.15):
        vs=[];fs=[]
        for q in s.P:
            if q[1] in('glow',): continue
            k=len(vs); vs+=q[2]; fs+=[tuple(k+i for i in f) for f in q[3]]
        vs=[];fs=[]
        for qi,(bone,mat,a,f,c,sm) in enumerate(s.P):   # 面の向きを外へそろえる
            o=sum(a,V((0,0,0)))/len(a); vol=0
            for g in f:
                p0=a[g[0]]-o
                for i in range(1,len(g)-1): vol+=p0.dot((a[g[i]]-o).cross(a[g[i+1]]-o))
            if vol<0 and qi not in getattr(s,'keep',()): f=[g[::-1] for g in f]; s.P[qi]=(bone,mat,a,f,c,sm)
            if mat=='glow': continue
            k=len(vs); vs+=a; fs+=[tuple(k+i for i in g) for g in f]
        T=BVHTree.FromPolygons(vs,fs); D=[]
        for i in range(20): z=(i+.5)/20; a=i*2.39996; D.append((sqrt(1-z*z)*cos(a),sqrt(1-z*z)*sin(a),z))
        for qi,(bone,mat,a,f,c,sm) in enumerate(s.P):
            if not mat.startswith('r_'): continue
            N=[V((0,0,0)) for _ in a]
            for g in f:
                n=(a[g[1]]-a[g[0]]).cross(a[g[2]]-a[g[1]])
                for i in g: N[i]+=n
            C=[]
            for p,n,k in zip(a,N,c):
                if n.length<1e-9: C.append(k); continue
                n=n.normalized(); t=n.cross(V((0,1,.01)) if abs(n.y)<.9 else V((1,0,0))).normalized(); u=n.cross(t); h=0
                for d in D:
                    v=t*d[0]+u*d[1]+n*d[2]; r=T.ray_cast(p+n*.8,v,R)
                    if r[0] is not None and r[1].dot(v)<0: h+=(1-r[3]/R)**.8
                C.append((max(lo,1-h/len(D)),max(0,min(1,k[1])),k[2]))
            s.P[qi]=(bone,mat,a,f,C,sm)

    def pyr(s,bone,mat,out,z,ap,tone=0,db=None):
        """輪郭から頂点へ集まる多面のとげ。ap=(x,y,高さ)"""
        P=[V((x,y,z)) for x,y in out]; n=len(P); t=V((ap[0],ap[1],z+ap[2])); b=V((ap[0],ap[1],z-(db or ap[2]))); vs=[];fs=[];cs=[]
        for i in range(n):
            for q in (t,b): k=len(vs); vs+=[P[i],P[(i+1)%n],q]; fs.append((k,k+1,k+2) if q is t else (k+1,k,k+2)); cs+=[(1.,.62+tone,.5),(1.,.62+tone,.5),(1.,.46+tone,.5)]
        s.add(bone,mat,vs,fs,cs,False)

# ==== 皮ふをつなげて書き出す: 1つの骨格に全部の点を重みづけ。骨の向きは全部まっすぐ(回転なし) ====
import json as _js,struct as _st
RIGID={'r_metal','r_iron','r_gold','r_bone','r_gem','r_claw','rock','dark','leaf','glow','fire'}
def _ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def q8(w):
    q=(w*255).round().astype(int); q[:,0]+=255-q.sum(1); return q.astype('u1')
def save_skin(s,path,R={},Rd={},soft=(),rigid=()):
    """R: 関節ごとのなじませる幅(px) / Rd: 関節ごとの手足の太さ(px) / soft,rigid: 素材の扱いを変える"""
    S=s.S; W=lambda A:np.stack([(A[:,0]-s.cx)/S,(s.sole-A[:,1])/S,A[:,2]/S],1); ix={n:i for i,n in enumerate(s.order)}; Hd={n:np.array(s.N[n][1],float) for n in s.order}; kid={n:[c for c in s.order if s.N[c][0]==n] for n in s.order}
    own={}
    for q in s.P: own.setdefault(q[0],[]).append(np.array([tuple(v) for v in q[2]]).mean(0))
    ax={}
    for n in s.order:
        T=[Hd[c] for c in kid[n]] or [np.mean(own[n],0)] if (kid[n] or n in own) else [Hd[n]+np.array([0,10,0])]; d=np.mean(T,0)-Hd[n]; L=np.linalg.norm(d); ax[n]=(d/L if L>1e-3 else np.array([0,1.,0]),max(L,6))
    def part(n,v):
        a,L=ax[n]; r=R.get(n,min(L*.45,26)); return _ss(.5+.5*((v-Hd[n])@a)/r),r
    def weights(b,mat,v):
        w=np.zeros((len(v),len(s.order))); w[:,ix[b]]=1
        if (mat in RIGID and mat not in soft) or mat in rigid: return w
        p=s.N[b][0]
        if p: u,_=part(b,v); w[:,ix[p]]+=1-u; w[:,ix[b]]*=u
        for c in kid[b]:
            u,r=part(c,v); a,_=ax[c]; q=v-Hd[c]; lat=np.linalg.norm(q-np.outer(q@a,a),axis=1); rr=Rd.get(c,r*1.8); u=u*(1-_ss((lat-rr)/(rr*.6+1e-6))); t=w[:,ix[b]]*u; w[:,ix[c]]+=t; w[:,ix[b]]-=t
        return w
    G={}
    for qi,(b,mat,vs,fs,cs,sm) in enumerate(s.P):
        v=np.array([tuple(p) for p in vs],float); g=W(v); c=np.array([lin(x)[:3] for x in cs],float); tri=np.array([(f[0],f[i],f[i+1]) for f in fs for i in range(1,len(f)-1)],int)
        if not len(tri): continue
        o=g.mean(0); A,B_,C=[g[tri[:,i]]-o for i in range(3)]
        if (qi in s.keep) if getattr(s,'keep',None) and qi in s.keep else (A*np.cross(B_,C)).sum()<0: tri=tri[:,::-1]
        fn=np.cross(g[tri[:,1]]-g[tri[:,0]],g[tri[:,2]]-g[tri[:,0]]); w=s._wt[qi] if qi in getattr(s,'_wt',{}) else weights(b,mat,v)
        if sm:
            n=np.zeros_like(g); [np.add.at(n,tri[:,i],fn) for i in range(3)]
        else:   # 平らな面: 同じ多角形の三角形どうしで向きをそろえる
            k=tri.reshape(-1); l=np.linalg.norm(fn,axis=1,keepdims=True); f2=fn/np.maximum(l,1e-12); n=np.repeat(f2,3,0); g,c,w=g[k],c[k],w[k]; tri=np.arange(len(k)).reshape(-1,3)
        n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); G.setdefault(mat,[]).append((g,n,c,w,tri))
    bin_=b''; views=[];acc=[]
    def put(a,ct,ty,mm=False,norm=False,tgt=34962):
        nonlocal bin_
        while len(bin_)%4: bin_+=b'\0'
        views.append(dict(buffer=0,byteOffset=len(bin_),byteLength=a.nbytes,**({'target':tgt} if tgt else {}),**({'byteStride':4} if a.dtype==np.int8 else {}))); bin_+=a.tobytes(); d=dict(bufferView=len(views)-1,componentType=ct,count=len(a),type=ty)
        if norm: d['normalized']=True
        if mm: d['min']=[float(x) for x in a.min(0)]; d['max']=[float(x) for x in a.max(0)]
        acc.append(d); return len(acc)-1
    nodes=[]; wp=lambda n:W(Hd[n][None])[0]
    for n in s.order: pp=s.N[n][0]; nodes.append(dict(name=n,translation=[float(x) for x in (wp(n)-(wp(pp) if pp else 0))],**({'children':[ix[c] for c in kid[n]]} if kid[n] else {})))
    M=[];Ms=[];nt=0
    for m,L in G.items():
        of=np.cumsum([0]+[len(x[0]) for x in L]); g,n,c,w=[np.concatenate([x[i] for x in L]) for i in range(4)]; tri=np.concatenate([x[4]+o for x,o in zip(L,of)])
        j=np.argsort(-w,1)[:,:4]; ww=np.take_along_axis(w,j,1); ww[ww<.004]=0; ww/=ww.sum(1,keepdims=True); j=np.where(ww>0,j,0)
        key=np.round(np.concatenate([g*1e5,n*1e3,c*1e4,w*1e3],1)).astype(np.int64); _,f,iv=np.unique(key,axis=0,return_index=True,return_inverse=True); iv=iv.reshape(-1); tri=iv[tri]; g,n,c,ww,j=g[f],n[f],c[f],ww[f],j[f]; nt+=len(tri)
        at=dict(POSITION=put(g.astype('<f4'),5126,'VEC3',True),NORMAL=put(np.concatenate([(n*127).round(),np.zeros((len(n),1))],1).astype('i1'),5120,'VEC3',norm=True),COLOR_0=put((np.clip(np.concatenate([c,np.ones((len(c),1))],1),0,1)*65535).round().astype('<u2'),5123,'VEC4',norm=True),JOINTS_0=put(j.astype('u1'),5121,'VEC4'),WEIGHTS_0=put(q8(ww),5121,'VEC4',norm=True))
        idx=put(tri.reshape(-1).astype('<u4'),5125,'SCALAR',tgt=34963); Ms.append(dict(name=m,pbrMetallicRoughness=dict(baseColorFactor=[1,1,1,1],metallicFactor=0,roughnessFactor=1))); M.append(dict(name=m,primitives=[dict(attributes=at,indices=idx,material=len(Ms)-1)]))
    ibm=np.stack([np.array([1,0,0,0,0,1,0,0,0,0,1,0,*(-wp(n)),1]) for n in s.order]).astype('<f4'); ib=put(ibm,5126,'MAT4',tgt=None); nb=len(nodes); 
    for i,m in enumerate(M): nodes.append(dict(name='m_'+m['name'],mesh=i,skin=0))
    j=dict(asset=dict(version='2.0',generator='bk.py'),scene=0,scenes=[dict(nodes=[ix[n] for n in s.order if not s.N[n][0]]+list(range(nb,len(nodes))))],nodes=nodes,meshes=M,materials=Ms,skins=[dict(joints=list(range(nb)),inverseBindMatrices=ib)],accessors=acc,bufferViews=views,buffers=[dict(byteLength=len(bin_))])
    J=_js.dumps(j,separators=(',',':')).encode(); J+=b' '*(-len(J)%4); bin_+=b'\0'*(-len(bin_)%4)
    open(path,'wb').write(_st.pack('<4sII',b'glTF',2,12+8+len(J)+8+len(bin_))+_st.pack('<I4s',len(J),b'JSON')+J+_st.pack('<I4s',len(bin_),b'BIN\0')+bin_); print('SKIN bones',nb,'tris',nt,'KB',(len(J)+len(bin_))//1024)
Boss.save_skin=save_skin
