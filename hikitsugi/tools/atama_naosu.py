# 輪かくの差 → 頭の変形の表(向き72×高さ) に足しこむ: python3 atama_naosu.py 測ったnpz 表.npz [強さ]
import sys,numpy as np;from scipy import ndimage as ND;import os
D=np.load(sys.argv[1]);F=sys.argv[2];K=float(sys.argv[3]) if len(sys.argv)>3 else .9;R,Q,AN,(X0,X1,Y0,Y1),cR,cM=D['ref'],D['mod'],D['an'],D['box'],D['cR'],D['cM'];S=R.shape[1];mm=(X1-X0)/S
YS=np.arange(1.24,1.575,.004);TH=np.arange(0,360,5);A=np.zeros((len(TH),len(YS)));WT=np.zeros_like(A);HM=np.zeros_like(A);WH=np.zeros_like(A)
def ext(m,c,row,sg):      # 端の位置と, その外が 白い背景か
    x=np.where(m[row])[0]
    if len(x)<20:return None
    e=x.max() if sg>0 else x.min();o=np.clip(e+sg*np.arange(5,13),0,S-1);ok=(c[row,o].min(1)>236).mean()>.7;return (e-S/2)*mm*sg,ok
for i,a in enumerate(AN):
    for j,y in enumerate(YS):
        row=int((Y1-y)/mm)
        for sg in(1,-1):
            r=ext(R[i],cR[i],row,sg);q=ext(Q[i],cM[i],row,sg)
            if r is None or q is None:continue
            t=(a+90*sg)%360;w=1. if r[1] and q[1] else 0.
            for dt in(-10,-5,0,5,10):k=int(((t+dt)%360)//5);g=np.exp(-(dt/6)**2);A[k,j]+=w*g*np.clip(r[0]-q[0],-.03,.03);WT[k,j]+=w*g;HM[k,j]+=g*q[0];WH[k,j]+=g
B=ND.gaussian_filter(A,(2.2,2.6),mode=('wrap','nearest'))/(ND.gaussian_filter(WT,(2.2,2.6),mode=('wrap','nearest'))+.05);HM=ND.gaussian_filter(HM/(WH+1e-9),(1,1),mode=('wrap','nearest'))
# てっぺん: 各角度の 上の線の高さの差
old=np.load(F) if os.path.exists(F) else None;B=B*np.interp(YS,[1.255,1.285,1.535,1.555],[0,1,1,0])[None];d=(old['d'] if old is not None else 0)+B*K
np.savez(F,d=d,hm=HM if old is None else old['hm'],ys=YS,th=TH);print('ずれの平均 %.1fmm 最大 %.1fmm (測れた所だけ)'%(np.abs(B[WT>0]).mean()*1000,np.abs(B[WT>0]).max()*1000))
def top(m):t=[];c=S//2;[t.append((x,np.where(m[:,x])[0].min())) for x in range(150,690,20) if m[:,x].any()];return dict(t)
T=[];
for i,a in enumerate(AN):
    r,q=top(R[i]),top(Q[i]);k=[x for x in r if x in q];T+=[(q[x]-r[x])*mm*1000 for x in k if 260<x<580]
print('てっぺんの高さの差 手本-モデル 中央値 %.1fmm'%np.median(T))
