# アストラルのマントを 動画の形(1枚の四角、ひざ下まで、すそに金のもよう)に 作り直す: python3 cape_astral.py 入力.glb 出力.glb
# 古いマントの面を外し、新しい格子の布(外=黒、内=赤、すそ=金)を足す。骨(cape1〜3)と 布の計算(cape.js)は そのまま使う。
import sys,numpy as np; sys.path.insert(0,'/home/claude')
from glbedit import G
src,dst=sys.argv[1],sys.argv[2]; g=G(src); j=g.j; nm=g.names; B=lambda n:nm.index(n)
YT,YH=1.245,0.37; NR,NC=34,84
# 1) 前に足した布(Arm_L の最後の2つ)を外す
M=[m for m in j['meshes'] if m['name']=='Arm_L'][0]; assert [g.j['accessors'][p['attributes']['POSITION']]['count'] for p in M['primitives'][-2:]]==[1188,832]; M['primitives']=M['primitives'][:-2]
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
# ひだ: (すそでの位置, 太さ, 深さ, はじまる高さ)。首もとに集まり, すそへ広がる
HD=[(-.88,.075,.55,.22),(-.60,.13,1.,.00),(-.30,.07,.45,.35),(-.06,.15,.85,.05),(.27,.10,.65,.18),(.55,.14,1.,.00),(.86,.075,.5,.28)]
def hida(u,v):        # +1=山 … -1=谷
    s=0
    for p,w,a,v0 in HD:
        k=np.clip((v-v0)/.30,0,1); k=k*k*(3-2*k); w2=w*(.55+.65*v); d=(u-p)/w2; s+=a*k*(np.exp(-d*d)-.55*np.exp(-((d-1.7)/.8)**2)-.25*np.exp(-((d+1.9)/.9)**2))
    return s
def eri(u,v):         # 首もとの たるみ(弓なりの しわ 3本)
    return sum(a*np.exp(-((v-(c-.75*c*u*u))/w)**2) for c,w,a in((.035,.016,1.),(.085,.017,.8),(.150,.020,.55)))*np.exp(-(u*1.15)**4)
def surf(u,v,off=0):       # u=-1..1 横, v=0(上)..1(すそ)
    y=YT+(YH-YT)*v; w=Wd(y); x=u*w; z=Zp(y)+.11*(abs(u)**2.2)*(.55+.45*v)-.013*hida(u,v)*(.35+.65*v)-.010*eri(u,v)      # はしは前へ回りこむ + ゆるい ひだ
    return np.array((x,y,z+off))
def nrm(u,v):
    e=1e-3; a=surf(u+e,v)-surf(u-e,v); b=surf(u,v+e)-surf(u,v-e); n=np.cross(b,a); n/=np.linalg.norm(n); return n if n[2]<0 else -n
for layer,(off,col,sg) in enumerate(((0,(17,15,16,255),1),(.004,(92,7,14,255),-1))):
    base=len(P)
    for r in range(NR+1):
        for c in range(NC+1):
            u=-1+2*c/NC; v=r/NR; q=surf(u,v,off); n=nrm(u,v)*sg; hh=hida(u,v)*sg*(.45+.55*v)+eri(u,v)*.5*sg; shade=float(np.clip(1+.34*hh if hh>0 else 1+.60*hh,.42,1.4))*(1.06-.16*v)     # ひだの谷を 少し暗く
            vert(None,*q,n,tuple(int(min(255,round(k*shade))) for k in col[:3])+(255,),P,N,Jn,Wn,C)
    for r in range(NR):
        for c in range(NC):
            a=base+r*(NC+1)+c; b=a+1; d=a+NC+1; e=d+1; F+= [(a,b,d),(b,e,d)] if sg>0 else [(a,d,b),(b,d,e)]   # 裏表: 見える面の法線と巻きをそろえる(12/29版は逆で 輪郭線の色だけが見えていた)
# 金: すその帯 + その上の細い線 + ひし形のもよう(外がわ)
GC=(159,100,48,255)
def strip(pts,wid,off=-.0025):      # (u,v) の折れ線に そった 細い帯
    for (u0,v0),(u1,v1) in zip(pts[:-1],pts[1:]):
        d=np.array((u1-u0,(v1-v0)*3)); t=np.array((-d[1],d[0])); t=t/np.linalg.norm(t)*wid; q=[]
        for (u,v),s in (((u0,v0),1),((u0,v0),-1),((u1,v1),1),((u1,v1),-1)):
            uu=np.clip(u+t[0]*s,-1,1); vv=np.clip(v+t[1]*s/3,0,1); q.append(vert(None,*surf(uu,vv,off),nrm(uu,vv),None,PM,NM,JM,WM))
        FM.extend([(q[0],q[2],q[1]),(q[1],q[2],q[3])])
us=np.linspace(-1,1,121); strip([(u,.990) for u in us],.022); strip([(u,.962) for u in us],.006)
def line(p,q,w=.0085,n=7): strip([(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t) for t in np.linspace(0,1,n)],w)
for s_ in(-1,1):      # 両はしの角: 山形の わく + 組ひも格子
    X=lambda t:s_*(.985-t); L=.52; top=lambda t:.962-.125*max(0,1-abs(t-.17)/.17)*1. if t<.34 else .962-.055*max(0,1-abs(t-.43)/.09)
    pk=[(0,.880),(.08,.838),(.17,.905),(.26,.838),(.36,.912),(.43,.905),(.50,.962)]
    for p,q in zip(pk[:-1],pk[1:]): line((X(p[0]),p[1]),(X(q[0]),q[1]),.0095)
    for p,q in(((0,.93),(.08,.838)),((.08,.838),(.21,.962)),((0,.90),(.07,.962)),((.05,.962),(.17,.875)),((.13,.962),(.26,.838)),((.17,.905),(.25,.962)),((.26,.838),(.40,.962)),((.29,.962),(.36,.912)),((.36,.912),(.43,.962)),((0,.93),(.035,.962))): line((X(p[0]),p[1]),(X(q[0]),q[1]),.0065,5)
    strip([(s_*.992,v) for v in np.linspace(.05,1,40)],.016); strip([(s_*.945,v) for v in np.linspace(.10,.985,40)],.005)     # 両はしの ふち
def muki(Lp,Ln,Lf):
    Lp,Ln,Lf=np.array(Lp),np.array(Ln),np.array(Lf);f=np.cross(Lp[Lf[:,1]]-Lp[Lf[:,0]],Lp[Lf[:,2]]-Lp[Lf[:,0]]);bad=(f*Ln[Lf[:,0]]).sum(1)<0;print('逆の面',bad.sum(),'/',len(bad));Lf[bad]=Lf[bad][:,[0,2,1]];return Lf.tolist()
F=muki(P,N,F);FM=muki(PM,NM,FM)
def prim(Lp,Ln,Lc,Lj,Lw,Lf,mat):
    n=len(Lp); a={'POSITION':g.add(np.array(Lp,np.float32),'VEC3',5126,target=34962),'NORMAL':g.add(np.round(np.array(Ln)*32767).astype(np.int16),'VEC3',5122,True,34962),'TEXCOORD_0':g.add(np.full((n,2),64,np.uint16),'VEC2',5123,True,34962),
       'COLOR_0':g.add(np.array(Lc,np.uint8),'VEC4',5121,True,34962),'JOINTS_0':g.add(np.array(Lj,np.uint8),'VEC4',5121,False,34962),'WEIGHTS_0':g.add(np.array(Lw,np.uint8),'VEC4',5121,True,34962)}
    return {'attributes':a,'indices':g.add(np.array(Lf,np.uint32).reshape(-1,1),'SCALAR',5123,target=34963),'material':[m['name'] for m in j['materials']].index(mat),'mode':4}
M=[m for m in j['meshes'] if m['name']=='Arm_L'][0]      # 表情の形(targets)が無い mesh に足す
M['primitives'].append(prim(P,N,C,Jn,Wn,F,'body')); M['primitives'].append(prim(PM,NM,[GC]*len(PM),JM,WM,FM,'metal'))
if 'targets' in M['primitives'][0]: print('注意: この mesh には 表情の形がある')
g.save(dst); print('布',len(P),'頂点',len(F),'三角 / 金',len(PM),len(FM),'→',dst)
