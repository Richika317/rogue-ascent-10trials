# 髪の土台: 手本の24方向の輪かく → 高さごとの なめらかな断面(向き→半径)。各コマの左右のずれも いっしょに解く: python3 kami_dodai.py aa.npz 出力.npz
import sys,numpy as np
D=np.load(sys.argv[1]);R,AN,(X0,X1,Y0,Y1),cR=D['ref'],D['an'],D['box'],D['cR'];S=R.shape[1];mm=(X1-X0)/S
YS=np.arange(1.285,1.556,.005);NF=4;obs=[]
for i,a in enumerate(AN):
    for j,y in enumerate(YS):
        r=int((Y1-y)/mm);x=np.where(R[i][r])[0]
        if len(x)<30:continue
        for sg,e in((-1,x.min()),(1,x.max())):
            k=np.clip(e+sg*np.arange(5,13),0,S-1)
            if (cR[i][r,k].min(1)>236).mean()<.7:continue
            obs.append((i,j,np.radians(a+90*sg),sg,(e-S/2)*mm*sg))
obs=np.array(obs);I=obs[:,0].astype(int);J=obs[:,1].astype(int);t=obs[:,2];sg=obs[:,3];v=obs[:,4];nb=1+2*NF
yk=np.linspace(YS[0],YS[-1],13)       # 高さは 13こ の節の線形
def bas(t):return np.stack([np.ones_like(t)]+[f(k*t) for k in range(1,NF+1) for f in(np.cos,np.sin)],-1)
B=bas(t);ky=np.clip((YS[J]-yk[0])/(yk[1]-yk[0]),0,len(yk)-1.0001);k0=ky.astype(int);f=ky-k0;n=len(v);A=np.zeros((n,nb*len(yk)+len(AN)))
for q in range(n):A[q,k0[q]*nb:(k0[q]+1)*nb]+=B[q]*(1-f[q]);A[q,(k0[q]+1)*nb:(k0[q]+2)*nb]+=B[q]*f[q]
A[np.arange(n),nb*len(yk)+I]=sg
rg=[];rv=[]
for k in range(1,len(yk)-1):       # 高さ方向の なめらかさ
    for b in range(nb):z=np.zeros(A.shape[1]);z[(k-1)*nb+b]=1;z[k*nb+b]=-2;z[(k+1)*nb+b]=1;rg.append(z*6);rv.append(0)
for k in range(len(yk)):
    for b in range(1,nb):z=np.zeros(A.shape[1]);z[k*nb+b]=.25*((b+1)//2)**2;rg.append(z);rv.append(0)
for i in range(len(AN)):z=np.zeros(A.shape[1]);z[nb*len(yk)+i]=.05;rg.append(z);rv.append(0)
rg,rv=np.array(rg),np.array(rv,float);w=np.ones(n)
for _ in range(25):
    x=np.linalg.lstsq(np.r_[A*w[:,None],rg],np.r_[v*w,rv],rcond=None)[0];e=v-A@x;w=1/(1+(np.abs(e)/.003)**1.5)*np.where(e>.004,.5,1)      # 外へ飛び出た 流れ毛は 弱く見る
print('当てはめの残り 中央値 %.1fmm  90%% %.1fmm'%(np.median(np.abs(e))*1000,np.percentile(np.abs(e),90)*1000),'コマの左右のずれmm',(x[nb*len(yk):]*1000).round().astype(int).tolist())
TH=np.radians(np.arange(0,360,5));H=np.zeros((len(yk),len(TH)));C=x[:nb*len(yk)].reshape(len(yk),nb)
for k in range(len(yk)):
    tt=np.linspace(0,2*np.pi,720,endpoint=False);h=bas(tt)@C[k];hd=np.gradient(h,tt);px=h*np.sin(tt)+hd*np.cos(tt);pz=h*np.cos(tt)-hd*np.sin(tt);a=np.arctan2(px,pz)%(2*np.pi);r=np.hypot(px,pz);o=np.argsort(a);H[k]=np.interp(TH,a[o],r[o],period=2*np.pi)
np.savez(sys.argv[2],R=H,ys=yk,th=TH);print('半径mm (高さ,正面,左,後ろ,右)');[print(yk[k].round(3),(H[k][[0,18,36,54]]*1000).round()) for k in range(len(yk))]
