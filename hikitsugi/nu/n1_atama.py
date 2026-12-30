# 顔・冠・光輪 (第1形態)
C=Clay(X); C.ell('head',(0,304,-12),(31,40,38),m=0,k=12); C.ell('head',(0,330,0),(23,30,24),m=0,k=14); C.cap('head',(0,340,8),(0,358,12),11,3.5,m=0,k=8); C.ell('head',(0,322,24),(9,16,6),m=0,k=10); v,f,c=C.mesh(2.2,9000); B.put('head',NK,v,f,[(1.,.40+.1*float(q),.5) for q in c],True,rigid(B,'head',len(v)))
BH=BVHTree.FromPolygons([V(p) for p in v],[tuple(q) for q in f]); fc=lambda k:(lambda x,y:(lambda r:V((x,y,(r[0].z if r[0] is not None else 6)+k)))(BH.ray_cast(V((x,y,300)),V((0,0,-1)))))
B.blob('head',NH,(X,284,-34),(36,42,40),-.12,None,20,14); B.WT[len(B.P)-1]=rigid(B,'head',len(B.P[-1][2]))
hd=lambda P:rigid(B,'head',len(P))
for sd in (-1,1):       # 光る目
    E=[(X+sd*a,y) for a,y in ((7,320),(14,314),(23,309),(29,307),(26,314),(18,320),(11,322))][::-sd]; glowline(B,'head',[(E,[])],fc(1.5),lin('#a238f0'),2,0,4,wt=hd); E=[(X+sd*a,y) for a,y in ((12,317),(19,312),(25,310),(21,315),(15,318))][::-sd]; glowline(B,'head',[(E,[])],fc(3.5),lin('#f3c4ff'),2,0,3,wt=hd)
# ひたいの金(まゆ・鼻すじ)
plt8(B,'head',GD,mirh([(512,268),(498,274),(488,284),(486,298),(494,306),(503,312),(508,326),(512,340)]),fc(5),7,7,0,6,wt=hd,ed=.12,step=5,holes=[]); plt8(B,'head',NK,mirh([(512,290),(505,296),(504,304),(512,312)]),fc(11),2,5,0,2,wt=hd,step=4)
for sd in (-1,1):
    for P,w in (([(6,316,40),(16,306,36),(27,300,24),(33,304,8)],4),([(30,306,16),(32,322,10),(28,340,6)],3.6),([(8,300,40),(20,290,34),(32,288,14)],4)): horn(B,fl(P,sd),w,'head',out=(sd*.4,0,1))
    # 冠の とげ: 前から後ろへ
    CR=[([(6,268,38),(11,250,38),(10,232,34)],8),([(18,276,34),(24,250,34),(30,228,26),(33,209,20)],8),([(30,280,24),(40,256,20),(52,238,8),(57,224,2)],8),([(38,282,10),(50,268,2),(60,262,-12),(65,254,-20)],7.5),([(40,286,-2),(54,284,-10),(66,284,-22),(78,286,-34)],7),([(34,282,18),(44,262,14),(46,244,10)],6),([(24,278,30),(30,262,30),(29,248,26)],5.5),([(42,284,-16),(48,262,-26),(50,240,-34)],7),([(40,284,-34),(46,266,-46),(46,250,-56)],6),([(44,290,-22),(58,296,-36),(64,300,-52)],6)]
    for P,w in CR:
        Q=cr(fl(P,sd),9); horn(B,Q,w*1.12,'head',out=(sd*.7,0,.7),th=.8,seg=8)
        for i,g in ((5,-1),): d=unit(Q[i+1]-Q[i-1]); n=np.cross(d,A_(sd*.6,0,.8))*g; horn(B,[tuple(Q[i]),tuple(Q[i]+n*4+d*3),tuple(Q[i]+n*8+d*11)],3.2,'head',out=(sd*.7,0,.7))
    tube(B,GD,fl([(0,274,40),(18,277,36),(34,283,20),(42,288,-4),(42,290,-30),(34,288,-54)],sd),8,'head',.7,out=(sd*.5,0,.7),sharp=True,seg=16,prof=[(0,1),(1,.6)]); tube(B,GD,fl([(0,284,42),(16,286,37),(32,292,18),(40,296,-6)],sd),5,'head',.7,out=(sd*.5,0,.7),sharp=True,seg=12,prof=[(0,1),(1,.3)])
horn(B,[(X,280,42),(X,250,46),(X,222,42),(X,200,38)],9,'head',seg=10); gem(B,'head',GM,X,264,47,7,16,7); B.WT[len(B.P)-1]=hd(B.P[-1][2])
# ==== 光輪 ====
HC=(510,255); HZ_=-104
annulus(B,GD,HC,152,161,HZ_,HZ_+6,'halo',-152,152); annulus(B,GD,HC,120,134,HZ_,HZ_+8,'halo',-158,158); annulus(B,NV,HC,92,122,HZ_,HZ_+3,'halo',-150,150,tone=-.30,jag=lambda a:np.where(np.abs(a)<1.0,-7+9*np.sin(a*9)+5*np.sin(a*23),3*np.sin(a*17)))
annulus(B,'glow',HC,88,95,HZ_,HZ_+4,'halo',-140,140,jag=lambda a:np.where(np.abs(a)<1.0,-8+9*np.sin(a*9)+5*np.sin(a*23),3*np.sin(a*17))); q=B.P[-1]; B.P[-1]=(*q[:4],[lin('#8a30e0')]*len(q[4]),q[5])
def ha(a,r0,r1,w,mat,d=9,mid=.4,tone=0,wt='halo'):      # 光輪から 放射にのびる刃 (a度, 内→外)
    t=radians(a); u=V((sin(t),-cos(t),0)); c=V((*HC,HZ_)); s=V((cos(t),sin(t),0)); A,Bp=c+u*r0,c+u*r1; m=A.lerp(Bp,mid); P=[A,m+s*w,m-s*w,m+V((0,0,d)),m-V((0,0,d)),Bp]; tri_flat(wt,mat,P,tone)
def yaiba(a,r0,r1,w,mid,z0=0):      # 黒い刃: まん中の稜線と 金のふち
    t=radians(a); u=A_(sin(t),-cos(t),0); sv=A_(cos(t),sin(t),0); c=A_(*HC,HZ_+z0); ha(a,r0,r1,w,NK,11,mid,tone=-.04)
    for g in (-1,1): tube(B,GD,[c+u*r0,c+u*(r0+(r1-r0)*mid)+sv*g*w,c+u*(r0+(r1-r0)*(mid+.25))+sv*g*w*.66],2.2,'halo',.9,sharp=True,seg=8,prof=[(0,.5),(.6,1),(1,.1)])
    tube(B,GD,[c+u*(r0+6)+A_(0,0,6),c+u*(r0+(r1-r0)*mid)+A_(0,0,12),c+u*(r0+(r1-r0)*(mid+.4))+A_(0,0,7)],2.4,'halo',.9,sharp=True,seg=8,prof=[(0,.4),(.6,1),(1,.1)])
for a,r1 in ((0,238),(35.5,212),(-35.5,212),(57.5,233),(-57.5,233)):
    t=radians(a); u=np.array((sin(t),-cos(t),0)); sv=np.array((cos(t),sin(t),0)); c=A_(*HC,HZ_)
    yaiba(a,r1-(86 if a else 96),r1,13,.30); yaiba(a,92 if a else 60,r1-72,8,.62)
    if a: ha(a,66 if abs(a)<50 else 62,134,5.5,GM,13,.5)
    for g in (-1,1):
        horn(B,[tuple(c+u*(r1-84)+sv*g*6+A_(0,0,7)),tuple(c+u*(r1-68)+sv*g*13+A_(0,0,7)),tuple(c+u*(r1-60)+sv*g*22+A_(0,0,3))],4,'halo'); tube(B,GD,[c+u*(r1-78)+sv*g*3+A_(0,0,9),c+u*(r1-92)+sv*g*11+A_(0,0,8),c+u*(r1-104)+sv*g*(20 if a else 26)+A_(0,0,6)],4,'halo',.8,sharp=True,seg=7,prof=[(0,.6),(.5,1),(1,.3)])
star('halo',(HC[0]+1,170,HZ_+8),(66,46,82,46),(0,0,1),d=10,mat=GM,w=.2); star('halo',(HC[0]+1,170,HZ_-8),(66,46,82,46),(0,0,-1),d=10,mat=GM,w=.2); horn(B,[(X-1,100,HZ_+14),(X-1,170,HZ_+18),(X-1,240,HZ_+12)],4,'halo',mat='glow'); q=B.P[-1]; B.P[-1]=(*q[:4],[lin('#e9b0ff')]*len(q[4]),q[5])
for g in (-1,1):        # 横の 紫の結晶
    PH=[(63,255),(100,250),(130,241),(150,239),(160,232),(170,227),(181,238),(202,243),(206,237),(211,246),(224,249),(228,244),(232,250),(268,255)]; vs=[];fs=[];cs=[]
    for up in (-1,1):
        for fr in (-1,1):
            hz=lambda x:15*(1-min(1,abs(x-170)/104)**1.3)+1.2
            for (x0,y0),(x1,y1) in zip(PH,PH[1:]):
                a=[(x0,255+up*(255-y0),0),(x1,255+up*(255-y1),0),(x1,255,hz(x1)),(x0,255,hz(x0))]; q=[(HC[0]+g*p[0],p[1],HZ_+fr*p[2]) for p in a]; q=q if up*fr*g<0 else q[::-1]; k=len(vs); vs+=q; fs.append((k,k+1,k+2,k+3)); m=.0 if up<0 else -.16; cs+=[(1.,.40+m+(.16 if abs(p[1]-255)<1 else 0),.5) for p in q]
    B.put('halo',GM,vs,fs,cs,False,rigid(B,'halo',len(vs))); B.keep.add(len(B.P)-1)
    yaiba(90*g,64,126,8,.7); ha(90*g,120,262,2.6,GD,16.5,.35); star('halo',(HC[0]+g*164,255,HZ_+15),(8,12,8,12),(0,0,1),d=4,w=.3)
    # 光輪の下: 肩へ のびる金
    for P_,w in (([(130,340,-104),(120,352,-100),(104,366,-92)],8),([(136,316,-104),(134,330,-104),(126,344,-102)],6)): horn(B,fl(P_,g),w,'halo')
