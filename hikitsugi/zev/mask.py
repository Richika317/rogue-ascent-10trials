# ゼヴの回る動画 → 影絵(mask) と 横はば
import numpy as np,cv2
for v in('low','mid','high'):
    F=[];w=[]
    for i in range(1,241):
        x=cv2.imread(f'refs/zev/{v}/{i:04d}.png').astype(int);H,W=x.shape[:2];e=np.median(np.concatenate([x[:,:5],x[:,-5:]],1),axis=1)
        # 腕が はしに かかる行は まわりから うめる
        g=e.sum(1);ok=g>g.max()-150;yy=np.arange(H);e=np.stack([np.interp(yy,yy[ok],e[ok,k]) for k in range(3)],1);e=cv2.GaussianBlur(e.astype('f4'),(1,61),0)[:,None];d=np.abs(x-e).max(2);sat=x.max(2)-x.min(2);m=((d>26)|((sat>22)&(d>9))).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2)))
        n,l,s,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(s[1:,4]);m=(l==k).astype('u1');c=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)));cs,h=cv2.findContours(c,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
        for j,cc in enumerate(cs):
            if h[0][j][3]>=0:
                t=np.zeros_like(m);cv2.drawContours(t,[cc],-1,1,-1);q=x[(t>0)&(c==0)]
                if len(q) and (cv2.contourArea(cc)<60 or (H*.24<cc[:,0,1].mean()<H*.47 and abs(cc[:,0,0].mean()-W/2)<W*.14)):m[t>0]=1
        F.append(m);r=np.where(m.any(0))[0];yr=np.where(m.any(1))[0];w.append((r[0],r[-1],yr[0],yr[-1]))
    F=np.array(F);np.savez_compressed(f'zev/mask_{v}.npz',F=F);w=np.array(w);print(v,F.shape);print('はば',(w[:,1]-w[:,0])[::5]);print('上下',w[::20,2],w[::20,3])
    cv2.imwrite(f'/tmp/yy/m_{v}.png',np.hstack([F[i]*255 for i in(0,30,60,90,120,150,180,210)]))
