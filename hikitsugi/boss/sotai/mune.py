import tate as K, numpy as np, json
from scipy.optimize import least_squares
y0,xs,ys,zs=K.YS,K.XS,K.YS,K.ZS
full=(K.t.W,K.t.cf,K.t.zf,K.t.zb,K.t.li,K.t.lo)
K.H_=1
XS=np.arange(-1.6,44,1.6); ZS=np.arange(-30,54,1.); yi=np.arange(np.searchsorted(ys,92),np.searchsorted(ys,152),2); Yk=ys[yi]
K.XS,K.ZS,K.YS=XS,ZS,Yk
K.t.W,K.t.cf,K.t.zf,K.t.zb,K.t.li,K.t.lo=[a[yi] for a in full]; K.t.dl=K.t.dl[yi]
tg=np.interp(Yk,K.Y,K.fill(K.ZF,.8)); 
def zfront(B):
    f=K.field(B,arm=False); m=f.min(0); r=[]
    for j in range(len(Yk)):
        k=np.where(m[j]<0)[0]; i=k.max(); r.append(ZS[i]+(m[j,i]/(m[j,i]-m[j,min(i+1,len(ZS)-1)]))*1.)
    return np.array(r)
B0=np.array([16.4,129.5,26,15.2,14.6,20.,10.,103,3,121,20,10.]); sc=np.array([.25,2,2,.3,2,2,.3,3,3,3,3,2.])
def res(v): return np.r_[zfront(B0+v*sc)-tg,v*.12]
s=least_squares(res,np.zeros(12),diff_step=.05,max_nfev=25); B=B0+s.x*sc; print(B.round(1)); print([(int(a),round(b,1)) for a,b in zip(Yk,zfront(B)-tg)]); json.dump(B.tolist(),open('mune.json','w'))
