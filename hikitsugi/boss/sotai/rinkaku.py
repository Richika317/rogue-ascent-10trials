# 頭の資料の輪郭(3方向)
import cv2, numpy as np
O={}
for i,n in enumerate('SFQ'):
    a=cv2.imread(f'atama{i}.png'); g=a.max(2).astype(int); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m=((g>112)&~((hsv[...,1]>90)&(hsv[...,0]>35))).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); _,L,st,_=cv2.connectedComponentsWithStats(m); m=(L==1+st[1:,4].argmax()).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=len); f=np.zeros_like(m); cv2.drawContours(f,[c],-1,1,-1); c,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); O[n]=c[0][:,0]; np.save(f'rin_{n}.npy',O[n]); cv2.imwrite(f'mask_{n}.png',f*255); b=a.copy(); cv2.drawContours(b,c,-1,(0,255,0),3); cv2.imwrite(f'/tmp/rin_{n}.png',cv2.resize(b,None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/rin.png',cv2.hconcat([cv2.imread(f'/tmp/rin_{n}.png') for n in 'FSQ']))
