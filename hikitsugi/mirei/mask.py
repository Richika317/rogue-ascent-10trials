# ミレイの回る動画 → 影絵(mask) と 腕の幅から 角度を出す
import numpy as np,cv2
for v in('low','mid','high'):
    F=[];w=[]
    for i in range(1,241):
        x=cv2.imread(f'refs/mirei/{v}/{i:04d}.png').astype(int);H,W=x.shape[:2]
        # 背景: 列ごとの はしの色から なめらかに
        bg=np.median(np.concatenate([x[:,:12],x[:,-12:]],1) if v!='low' else x[:8].reshape(1,-1,3),axis=1)[:,None]
        d=np.abs(x-bg).max(2) if v!='low' else None
        if v=='low':
            # 青白いグラデーション: はしの列の色
            e=np.median(np.concatenate([x[:,:6],x[:,-6:]],1),axis=1);e=cv2.GaussianBlur(e.astype('f4'),(1,41),0)[:,None];d=np.abs(x-e).max(2)
        m=(d>14).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)));
        if v=='low':m[925:]=0
        n,l,s,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(s[1:,4]);m=(l==k).astype('u1');F.append(m);r=np.where(m.any(0))[0];w.append((r[0],r[-1]))
    F=np.array(F);np.savez_compressed(f'mirei/mask_{v}.npz',F=F);w=np.array(w);print(v,F.shape);print((w[:,1]-w[:,0])[::6])
    ys=[np.where(f.any(1))[0][[0,-1]] for f in F[::20]];print(np.array(ys).T)
