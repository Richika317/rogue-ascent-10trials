# 体: 資料の輪郭(正面・横・後ろ)を1段ずつ読み, その寸法のまま立体にする。単位=資料の画素。x=左右(0=まん中) y=下 z=前
import numpy as np, cv2, json
from scipy.ndimage import gaussian_filter1d as G1, map_coordinates
M=cv2.imread('body_mask.png',0)>0; S=4
def runs(r): d=np.diff(np.r_[0,r.astype(int),0]); return [(a/S,b/S) for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0]) if b-a>4]
CXF,CXB=235.55,774.0; ZC=512.
Y=np.arange(15,463,.25); N=len(Y); nan=np.full(N,np.nan)
def row(x0,x1,y): 
    r=M[min(M.shape[0]-1,int(round(y*S))),int(x0*S):int(x1*S)]; return [(a+x0,b+x0) for a,b in runs(r)]
W=nan.copy(); LI=nan.copy(); LO=nan.copy(); ZF=nan.copy(); ZB=nan.copy(); 
for i,y in enumerate(Y):
    f=row(0,455,y); s=row(455,558,y); b=row(560,1020,y)
    if s: q=max(s,key=lambda t:t[1]-t[0]); lo=min(t[0] for t in s) if y>235 else q[0]; ZF[i]=ZC-lo; ZB[i]=ZC-max(t[1] for t in s)
    v=[]
    for R,cx in ((f,CXF),(b,CXB)):
        c=[t for t in R if t[0]<cx<t[1]]
        if c and y<248: v+=[(c[0][1]-c[0][0])/2]
        elif y>=244:
            L=[t for t in R if t[1]<cx+1 and t[1]-t[0]>4 and t[0]>cx-70]; Q=[t for t in R if t[0]>cx-1 and t[0]<cx+40]
            if L: LI[i]=np.nanmean([LI[i],cx-L[-1][1]]) if not np.isnan(LI[i]) else cx-L[-1][1]; LO[i]=np.nanmean([LO[i],cx-L[-1][0]]) if not np.isnan(LO[i]) else cx-L[-1][0]
            if Q: LI[i]=np.nanmean([LI[i],Q[0][0]-cx]); LO[i]=np.nanmean([LO[i],Q[0][1]-cx])
    if v: W[i]=np.mean(v)
LO[(Y>334)&(Y<353.5)]=np.nan
def fill(a,s=3):
    from scipy.ndimage import median_filter
    k=~np.isnan(a); b=np.interp(Y,Y[k],a[k]); c=median_filter(b,13); w=np.clip((Y-436)/8,0,1); return G1(c,s)*(1-w)+G1(b,min(s,3))*w
if __name__=='__main__':
    for y in list(range(76,250,6)): i=int((y-15)*4); print(y,'半幅',np.round(W[i],1),'前',np.round(ZF[i],1),'後',np.round(ZB[i],1))
    for y in list(range(244,463,8))+[452,456,460]: i=int((y-15)*4); print(y,'脚',np.round([LI[i],LO[i]],1),'前',np.round(ZF[i],1),'後',np.round(ZB[i],1))
    # 腕の上下
    for x in range(20,206,8): c=M[int(70*S):int(130*S),int(x*S)]; print('腕x',x-235.5,[(a+70,b+70) for a,b in runs(c)])
