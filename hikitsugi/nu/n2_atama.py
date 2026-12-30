# 顔・冠・角・光輪 (第2形態)
C=Clay(X); C.ell('head',(0,294,22),(34,46,46),m=0,k=12); C.ell('head',(0,316,40),(23,24,24),m=0,k=12); C.cap('head',(0,326,52),(0,336,52),9,4,m=0,k=8); C.ell('head',(0,312,62),(6,9,7),m=0,k=8); v,f,c=C.mesh(2.2,8000); B.put('head','r_nuS',v,f,[(1.,.50+.06*float(q),.5) for q in c],True,rigid(B,'head',len(v)))
BH=BVHTree.FromPolygons([V(p) for p in v],[tuple(q) for q in f]); fc=lambda k:(lambda x,y:(lambda r:V((x,y,(r[0].z if r[0] is not None else 20)+k)))(BH.ray_cast(V((x,y,300)),V((0,0,-1))))); hd=lambda P:rigid(B,'head',len(P))
for sd in (-1,1):
    E=[(X+sd*a,y) for a,y in ((9,309),(14,303),(22,300),(30,300),(27,306),(20,310),(13,311))][::-sd]; glowline(B,'head',[(E,[])],fc(1.5),lin('#7a22d8'),2,0,3,wt=hd); E=[(X+sd*a,y) for a,y in ((14,307),(19,303),(25,302),(21,307))][::-sd]; glowline(B,'head',[(E,[])],fc(3),lin('#f0b8ff'),2,0,2.5,wt=hd)
    horn(B,fl([(6,304,72),(16,298,68),(30,295,56),(38,292,40)],sd),4,'head',mat=NK,out=(0,0,1),tone=.0)
tube(B,'r_nuS',[(X-7,325,64),(X,326.5,66),(X+7,325,64)],1.1,'head',.6,tone=-.35,n=4,seg=6)
# かぶと: うろこ(金と 白紫)が 重なる
plt8(B,'head',GD,mirh([(512,232),(504,250),(496,270),(480,280),(470,290),(486,294),(500,306),(512,322)]),fc(6),10,9,0,8,wt=hd,ed=.12,step=6)
plt8(B,'head',NP,mirh([(512,214),(488,230),(466,258),(462,284),(482,284),(500,296),(512,306)]),lambda x,y:V((x,y,66-((x-X)/40)**2*26-max(0,262-y)*.45)),6,14,0,6,wt=hd,ed=.10,step=7,tone=-.06)
gem(B,'head',GM,X,258,84,8,20,8); B.WT[len(B.P)-1]=hd(B.P[-1][2])
for r_,(yb,n,rad,h,w) in enumerate(((282,9,41,46,10),(262,9,38,52,10),(246,8,33,56,9.5),(236,7,26,58,9))):
    for i in range(n):
        a=radians(-105+210*(i+.5*(r_%2))/(n-1)); 
        if abs(a)>2: continue
        p=A_(X+sin(a)*rad,yb,22+cos(a)*(rad+4)); l=h*(1-.12*abs(a)); d=A_(sin(a)*.32,-1,cos(a)*.05-.28); horn(B,[tuple(p),tuple(p+d*l*.5+A_(sin(a)*5,0,cos(a)*5)),tuple(p+d*l)],w,'head',mat=GD if (i+r_)%2 else NP,out=(sin(a),0,cos(a)),th=.55,tone=0 if (i+r_)%2 else -.04)
horn(B,[(X,238,70),(X,206,62),(X,184,48),(X,164,36)],12,'head',seg=12)
for sd in (-1,1):
    for P,w,m in (([(42,276,0),(70,270,-10),(94,248,-14),(92,220,-10),(76,196,-2),(63,178,8)],19,NK),([(40,272,8),(62,262,2),(80,244,-2),(82,222,0),(70,200,6)],9,NH),([(70,310,-20),(104,306,-30),(128,290,-34),(134,270,-30),(126,252,-24)],12,NK),([(60,316,-10),(90,310,-20),(112,296,-26),(124,276,-24)],8,NH),([(30,290,50),(52,274,34),(74,268,14),(96,276,-4),(104,292,-10),(92,304,-8)],13,NH),([(26,284,56),(44,268,42),(64,262,22),(84,266,4)],10,NH)): tube(B,m,fl(P,sd),w,'head',.8,out=(sd*.5,-.3,.7),n=9,seg=20,suj=.14 if m==NH else .06,tone=.04 if m==NK else -.03,prof=[(0,.8),(.25,1),(.6,.72),(.85,.35),(1,.02)])
# ==== 光輪 ====
HC=(511,268); Z0=-90; EL=lambda a,rx,ry:A_(HC[0]+rx*sin(radians(a)),HC[1]-ry*cos(radians(a)),Z0)
for rx,ry,w in ((210,184,10),(160,134,8)):
    A=np.linspace(-122,122,80); Q=np.array([EL(a,rx,ry) for a in A]); tube(B,GD,Q,w,'halo',.75,out=(0,0,1),raw=True,n=6,prof=[(0,.5),(.05,1),(.95,1),(1,.5)])
def hari(a,r0,r1,w,mid=.42):
    u=unit(A_(sin(radians(a)),-cos(radians(a)),0)); sv=A_(cos(radians(a)),sin(radians(a)),0); c=A_(*HC,Z0); A,Bp=c+u*r0,c+u*r1; m=A+(Bp-A)*mid; tri_flat('halo',GD,[tuple(q) for q in (A,m+sv*w,m-sv*w,m+A_(0,0,w*1.0),m-A_(0,0,w*1.0),Bp)]); return m
for a,ro,ri in ((0,255,104),(23.4,244,114),(-23.4,244,114),(47,260,128),(-47,260,128),(73,274,120),(-73,274,120),(90.5,254,150),(-90.5,254,150)):
    hari(a,ri,ro,14 if a else 18); m=EL(a,210,184)
    if abs(a)<80: gem(B,'halo',GM,m[0],m[1],Z0+12,12 if a==0 else 7,24 if a==0 else 15,9); gem(B,'halo',GM,m[0],m[1],Z0-12,12 if a==0 else 7,24 if a==0 else 15,9,(0,0,-1))
    u=unit(A_(sin(radians(a)),-cos(radians(a)),0)); sv=A_(cos(radians(a)),sin(radians(a)),0)
    for g in (-1,1): tube(B,GD,[m+u*8,m-u*4+sv*g*14,m-u*6+sv*g*30],9,'halo',.7,sharp=True,seg=7,prof=[(0,1),(1,.7)]); q_=EL(a,160,134); tube(B,GD,[q_+u*16,q_+u*3+sv*g*9,q_+sv*g*20],7,'halo',.7,sharp=True,seg=7,prof=[(0,1),(1,.7)])
