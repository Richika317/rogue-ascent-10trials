import bpy, math, random
from math import sin,cos,pi,radians
from mathutils import Vector as V, Euler, Matrix
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global MATS; MATS={}
    for n,(m,r,e) in {'body':(0,.8,0),'metal':(.9,.35,0),'glow':(0,.5,3)}.items():
        x=bpy.data.materials.new(n); x.use_nodes=True
        b=x.node_tree.nodes['Principled BSDF']; b.inputs['Metallic'].default_value=m; b.inputs['Roughness'].default_value=r
        a=x.node_tree.nodes.new('ShaderNodeVertexColor'); a.layer_name='Color'
        x.node_tree.links.new(a.outputs[0],b.inputs['Base Color'])
        if e: x.node_tree.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=e
        MATS[n]=x
def lin(h):
    if isinstance(h,tuple): return h
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def mix(a,b,t): a,b=lin(a),lin(b); return tuple(x+(y-x)*t for x,y in zip(a,b))
def mirror(p): return V((-p[0],p[1],p[2]))
class Model:
    def __init__(s,name): s.name=name; s.nodes={}; s.order=[]; s.p=[]
    def node(s,n,par,pos): s.nodes[n]=(par,V(pos)); s.order.append(n)
    # raw mesh: game coords (x left, y up, z forward)
    def raw(s,node,verts,faces,cols,mat='body',bevel=0,smooth=50):
        s.p.append((node,mat,[V(v) for v in verts],faces,cols,bevel,smooth))
    def tube(s,node,pts,rad,col,col2=None,n=10,up=(0,0,1),mat='body',caps=True,twist=0,smooth=50):
        pts=[V(p) for p in pts]; vs=[];fs=[];cs=[]; m=len(pts)
        if not isinstance(rad,list): rad=[rad]*m
        for i,p in enumerate(pts):
            T=(pts[min(i+1,m-1)]-pts[max(i-1,0)]).normalized()
            u=V(up); A=u.cross(T)
            if A.length<.05: A=V((1,0,0)).cross(T) if abs(T.x)<.9 else V((0,1,0)).cross(T)
            A.normalize(); B=T.cross(A)
            r=rad[i]; ra,rb=(r if isinstance(r,tuple) else (r,r))
            for k in range(n):
                a=2*pi*k/n+twist*i
                vs.append(p+A*(ra*cos(a))+B*(rb*sin(a)))
                cs.append(mix(col,col2 or col,i/max(1,m-1)))
        for i in range(m-1):
            for k in range(n):
                k2=(k+1)%n; fs.append((i*n+k,i*n+k2,(i+1)*n+k2,(i+1)*n+k))
        if caps: fs.append(tuple(range(n-1,-1,-1))); fs.append(tuple((m-1)*n+k for k in range(n)))
        s.raw(node,vs,fs,cs,mat,0,smooth)
    def ell(s,node,c,r,col,col2=None,seg=14,rings=9,rot=(0,0,0),mat='body',lo=0,hi=1):
        c=V(c); R=Euler([radians(a) for a in rot]).to_matrix()
        if not isinstance(r,tuple): r=(r,r,r)
        vs=[];fs=[];cs=[]
        for i in range(rings+1):
            t=lo+(hi-lo)*i/rings; ph=pi*t
            for k in range(seg):
                a=2*pi*k/seg; p=V((r[0]*sin(ph)*cos(a),-r[1]*cos(ph),-r[2]*sin(ph)*sin(a)))
                vs.append(c+R@p); cs.append(mix(col,col2 or col,t))
        for i in range(rings):
            for k in range(seg):
                k2=(k+1)%seg; fs.append((i*seg+k,i*seg+k2,(i+1)*seg+k2,(i+1)*seg+k))
        s.raw(node,vs,fs,cs,mat,0,70)
    def lathe(s,node,prof,col,col2=None,seg=20,c=(0,0,0),rot=(0,0,0),mat='body',scal=(1,1),wave=0,wn=6,smooth=45):
        c=V(c); R=Euler([radians(a) for a in rot]).to_matrix(); vs=[];fs=[];cs=[]; m=len(prof)
        for i,(r,y) in enumerate(prof):
            for k in range(seg):
                a=2*pi*k/seg; q=r*(1+wave*(i/(m-1))*cos(wn*a))
                vs.append(c+R@V((q*cos(a)*scal[0],y,-q*sin(a)*scal[1]))); cs.append(mix(col,col2 or col,i/max(1,m-1)))
        up=prof[-1][1]>=prof[0][1]
        for i in range(m-1):
            for k in range(seg):
                k2=(k+1)%seg; f=(i*seg+k,i*seg+k2,(i+1)*seg+k2,(i+1)*seg+k); fs.append(f if up else f[::-1])
        s.raw(node,vs,fs,cs,mat,0,smooth)
    def box(s,node,c,size,col,col2=None,rot=(0,0,0),bevel=.02,taper=1,mat='body'):
        c=V(c); R=Euler([radians(a) for a in rot]).to_matrix(); a,b,d=[x/2 for x in size]; vs=[];cs=[]
        for y in (-1,1):
            t=taper if y>0 else 1
            for x,z in ((-1,1),(1,1),(1,-1),(-1,-1)):
                vs.append(c+R@V((x*a*t,y*b,z*d*t))); cs.append(mix(col,col2 or col,(y+1)/2))
        fs=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
        s.raw(node,vs,fs,cs,mat,bevel,35)
    def ring(s,node,c,R,r,col,rot=(0,0,0),seg=28,n=6,mat='body',flat=1,arc=1):
        c=V(c); M=Euler([radians(a) for a in rot]).to_matrix(); vs=[];fs=[]
        full=arc>=1; m=seg if full else seg+1
        for i in range(m):
            a=2*pi*arc*i/seg
            for k in range(n):
                b=2*pi*k/n; q=R+r*cos(b); vs.append(c+M@V((q*cos(a),q*sin(a),r*flat*sin(b))))
        for i in range(seg):
            j=(i+1)%m
            for k in range(n): k2=(k+1)%n; fs.append((i*n+k,j*n+k,j*n+k2,i*n+k2))
        s.raw(node,vs,fs,[lin(col)]*len(vs),mat)
    def plate(s,node,pts,O,U,W,th,col,col2=None,mat='body',bevel=0):
        O,U,W=V(O),V(U).normalized(),V(W).normalized(); N=U.cross(W); n=len(pts); vs=[];cs=[]
        ar=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n))
        if ar<0: pts=pts[::-1]
        ys=[p[1] for p in pts]; y0,y1=min(ys),max(ys)
        for z in (-th/2,th/2):
            for u,w in pts: vs.append(O+U*u+W*w+N*z); cs.append(mix(col,col2 or col,(w-y0)/(y1-y0+1e-6)))
        fs=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        s.raw(node,vs,fs,cs,mat,bevel,30)
    def spike(s,node,a,b,r,col,col2=None,n=6,mat='body',bend=(0,0,0),up=(0,0,1),k=5):
        a,b,d=V(a),V(b),V(bend); pts=[a.lerp(b,i/k)+d*(4*(i/k)*(1-i/k)) for i in range(k+1)]
        f=lambda t:(1-t)**.8+.02
        rr=[(r[0]*f(i/k),r[1]*f(i/k)) if isinstance(r,tuple) else r*f(i/k) for i in range(k+1)]
        s.tube(node,pts,rr,col,col2,n=n,up=up,mat=mat)
    def gear(s,node,c,R,th,teeth,col,rot=(0,0,0),mat='metal'):
        M=Euler([radians(a) for a in rot]).to_matrix(); pts=[]
        for i in range(teeth):
            for f,q in ((0,.84),(.22,1),(.5,1),(.72,.84)):
                a=2*pi*(i+f)/teeth; pts.append((R*q*cos(a),R*q*sin(a)))
        s.plate(node,pts,c,M@V((1,0,0)),M@V((0,1,0)),th,col,mat=mat)
        s.ring(node,c,R*.55,R*.09,'#3a2b22',rot,seg=20,flat=th/(R*.12),mat=mat)
    def build(s,path=None,offset=(0,0,0)):
        B=lambda v:V((v[0],-v[2],v[1])); objs={}
        ps={}
        U_=getattr(s,'uvs',None)
        for i_,pr in enumerate(s.p): ps.setdefault(pr[0],[]).append(pr+((U_[i_] if U_ else None),))
        for n in s.order:
            par,pos=s.nodes[n]; parts=[]
            for (_,mat,vs,fs,cs,bev,sm,uv_) in ps.get(n,[]):
                me=bpy.data.meshes.new(n); me.from_pydata([B(v) for v in vs],[],fs); me.update()
                me.materials.append(MATS[mat])
                at=me.color_attributes.new('Color','FLOAT_COLOR','POINT')
                for i,c in enumerate(cs): at.data[i].color=(*lin(c),1)
                if U_:
                    ul=me.uv_layers.new(name='UVMap')
                    for lp in me.loops: ul.data[lp.index].uv=uv_[lp.vertex_index] if uv_ else (.001,.999)
                ob=bpy.data.objects.new(n+'_p',me); bpy.context.collection.objects.link(ob)
                me.shade_smooth(); me.set_sharp_from_angle(angle=radians(sm))
                if bev:
                    bpy.context.view_layer.objects.active=ob; md=ob.modifiers.new('b','BEVEL'); md.width=bev; md.segments=2; md.limit_method='ANGLE'
                    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.ops.object.modifier_apply(modifier='b')
                parts.append(ob)
            if parts:
                bpy.ops.object.select_all(action='DESELECT')
                for o in parts:o.select_set(True)
                bpy.context.view_layer.objects.active=parts[0]
                if len(parts)>1: bpy.ops.object.join()
                ob=parts[0]
            else:
                ob=bpy.data.objects.new(n,None); bpy.context.collection.objects.link(ob)
            ob.name=n; objs[n]=ob
            if par: ob.parent=objs[par]
            ob.location=B(pos+ (V(offset) if not par else V((0,0,0))))
        if path:
            bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',export_yup=True,export_vertex_color='ACTIVE',export_normals=True,export_texcoords=False,export_animations=False,export_apply=False)
        return objs
def biped(name,arm=.27,fore=.25,sh=.2,leg=.4,shin=.38,hipw=.1,chest=.22,neck=.36,hipy=None,legs=True):
    m=Model(name); hy=hipy or leg+shin+.1
    m.node('root',None,(0,0,0)); m.node('hips','root',(0,hy,0)); m.node('chest','hips',(0,chest,0)); m.node('head','chest',(0,neck,0))
    for S,x in (('R',-1),('L',1)):
        m.node('arm'+S,'chest',(x*sh,neck-.08,0)); m.node('fore'+S,'arm'+S,(0,-arm,0)); m.node('hand'+S,'fore'+S,(0,-fore,0)); m.node('weapon'+S,'hand'+S,(0,-.05,.0))
        if legs: m.node('leg'+S,'hips',(x*hipw,-.04,0)); m.node('shin'+S,'leg'+S,(0,-leg,0)); m.node('foot'+S,'shin'+S,(0,-shin,0))
    return m
SIDES=(('R',-1),('L',1))
