# 後ろ髪の 土台の面を 実測の点から 高さごとに 式にする: z = zc + (ze-zc)*|x/E|^p  → kami_men.npz
import numpy as np
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d as gf
T=np.load('tengun.npz');P=(T['P'].astype(float)-np.array((8,12,10.)))/1000;L=T['L'];V=T['V'];h=np.load('hull_elfin.npz');O,xs,ys=h['O'],h['xs'],h['ys']
q=(L==5)&(V>=75)&(V<=285)&(P[:,2]<-.04);P=P[q];Y=np.arange(.36,1.24,.02);R=[]
for y in Y:
    k=int(np.argmin(np.abs(ys-(y*1000+12))));o=O[max(0,k-3):k+4].any(0);xx=np.where(o[xs<20].any(0))[0];E0=xs[xx.min()]/1000-.008;E1=xs[xx.max()]/1000-.008;zb=xs[np.where(o[:,np.abs(xs)<60].any(1))[0].min()]/1000-.010
    if 1.0<y<1.24:E0,E1=-np.interp(y,[1.0,1.05,1.135,1.22],[.285,.262,.222,.178]),np.interp(y,[1.0,1.05,1.135,1.22],[.285,.262,.222,.178])
    p=P[np.abs(P[:,1]-y)<.018];E=np.where(p[:,0]>0,E1,-E0);u=np.clip(np.abs(p[:,0])/E,0,1.05);f=lambda c:c[0]+(c[1]-c[0])*u**c[2]-p[:,2]
    s=least_squares(lambda c:np.r_[f(c)*20,(c[0]-zb)*30,(c[2]-2.4)*.8],[zb,-.2,2.4],loss='soft_l1',f_scale=.4,bounds=([-.5,-.4,1.3],[-.05,-.02,5])).x;R.append((y,E0,E1,*s,len(p),zb))
R=np.array(R);k5=int(np.argmin(np.abs(R[:,0]-.52)));R[:k5,3:6]=R[k5,3:6];R[:k5,1]=np.minimum(R[:k5,1],-.38);R[:k5,2]=np.maximum(R[:k5,2],.38);print(np.round(R[::3],3));S=R.copy()
for c in range(1,6):S[:,c]=gf(R[:,c],2.2,mode='nearest')
np.savez('kami_men.npz',S=S)
