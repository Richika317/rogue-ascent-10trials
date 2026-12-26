# 顔: 輪切りを重ねて作る。比率は普通の3Dキャラの頭を測って決め, あごの線と横顔は原画に合わせる
C=Clay(CX); C.ell('head',(0,343,-34),(52,50,56),m=0,k=8); v,f,c=C.mesh(2.4,6000); B.put('head',SK,v,f,[(1.,.55,.5) for _ in v],True,rigid(B,'head',len(v)))
KY=[300,308,318,330,344,356,366,374,382,389,395,400,405,410,414,417.5,420,421.4]
KW=[34,40.5,44,45.4,45,43.6,42,40.4,38,35,31.6,28,23.6,18.6,14.2,10,6,2.4]                       # 半分の幅
KZ=[20,29,35,39,40.5,39.4,37.6,37,37.6,38.6,38.8,38.4,36.6,35.2,34.8,33.8,31.6,28.6]             # まん中の前
KS=[-24,-24,-24,-23,-22,-21,-20,-19,-18,-16,-13,-8.5,-2,5,11,16,20,23]                       # 横のいちばん出た所
KB=[-40,-42,-44,-44,-44,-43,-42,-41,-39,-35,-29,-22,-13.5,-3.5,5,11.5,17,21.5]                    # 後ろ
KN=[2.1,2.2,2.3,2.35,2.35,2.35,2.3,2.3,2.25,2.15,2.05,1.95,1.9,1.85,1.85,1.9,2.,2.]           # 丸みの角ばり
from scipy.interpolate import PchipInterpolator as PC
fW,fZ,fS,fB,fN=[PC(KY,k) for k in (KW,KZ,KS,KB,KN)]; g_=lambda t:2.718281828**(-t*t)
def fsurf(x,y):
    """顔の前がわの z"""
    w,z,s_,n=float(fW(y)),float(fZ(y)),float(fS(y)),float(fN(y)); q=min(1,abs(x)/w); d=s_+(z-s_)*(1-q**n)**(1/n)
    d+=7.6*g_(x/(2.2+2.2*sst(372,389,y)))*(sst(368,388.4,y)**1.5 if y<388.4 else 1-sst(388.4,392.6,y))
    d-=1.9*g_((abs(x)-21)/11)*g_((y-374.5)/8); d+=1.0*g_((abs(x)-24)/11)*g_((y-389)/9)
    d+=1.3*g_(x/6.5)*(g_((y-400.4)/2.)+.8*g_((y-405.2)/2.2))-1.0*g_(x/7.5)*g_((y-402.8)/1.1)-.9*g_(x/9)*g_((y-408.5)/2.4)+1.3*g_(x/8)*g_((y-415)/4)
    return d
YS=[300+(421.4-300)*(1-(1-i/62)**1.25) for i in range(63)]; NA=64; vs=[];fs=[];cs=[]
for y in YS:
    w,s_,b_,n=float(fW(y)),float(fS(y)),float(fB(y)),float(fN(y))
    for k in range(NA):
        a=2*pi*k/NA; x=w*sin(a)
        if cos(a)>=0: ca=abs(cos(a))**(2/2.0); x=w*(1 if sin(a)>0 else -1)*abs(sin(a))**(2/n) if n>2 else x; z=fsurf(x,y)
        else: z=s_+(b_-s_)*abs(cos(a))
        vs.append(V((X-1+x,y,z))); cs.append((1.,.575,.5))
for i in range(len(YS)-1):
    for k in range(NA): fs.append((i*NA+k,i*NA+(k+1)%NA,(i+1)*NA+(k+1)%NA,(i+1)*NA+k))
m_=len(vs); vs.append(V((X-1,421.9,25))); cs.append((1.,.55,.5)); fs+=[((len(YS)-1)*NA+k,(len(YS)-1)*NA+(k+1)%NA,m_) for k in range(NA)]
_n=sum(((vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]]).z for t in fs[NA*30:NA*30+3]),0)
if _n<0: fs=[t[::-1] for t in fs]
B.put('head',SK,vs,fs,cs,True,rigid(B,'head',len(vs))); HD=BVHTree.FromPolygons(vs,fs)
iqc.EH=.86; face(B,HD,X-1,.98,374,21.6,*((('#3a3f9e','#6f86e2','#c0d2fb'),'#2a1c40') if F2 else ())); mouth(B,HD,X-1,402.6,4.6)
for sd in (-1,1): B.blob('head',SK,(X+sd*43,379,-20),(5,11,8),.0,None,10,8)
