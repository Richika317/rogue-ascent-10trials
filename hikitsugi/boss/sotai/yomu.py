# 資料の輪郭を読み取って mask にする
import cv2, numpy as np
a=cv2.imread('/mnt/user-data/uploads/2689bc9b-image.png')[:472]
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(float)
S=4; A=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); G=cv2.cvtColor(A,cv2.COLOR_BGR2GRAY).astype(float)
bg=np.median(G[:,:60]); print('bg',bg)
m=(abs(G-bg)>9).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); ff=m.copy(); h,w=m.shape
fl=cv2.copyMakeBorder(ff,1,1,1,1,cv2.BORDER_CONSTANT,value=0); mk=np.zeros((h+4,w+4),np.uint8); cv2.floodFill(fl,mk,(0,0),2); body=(fl[1:-1,1:-1]!=2).astype(np.uint8)
n,L,st,_=cv2.connectedComponentsWithStats(body); print([tuple(s) for s in st if s[4]>3000]); body=np.isin(L,[i for i in range(1,n) if st[i][4]>3000]).astype(np.uint8); cv2.imwrite('body_mask.png',body*255)
b=cv2.imread('/mnt/user-data/uploads/d51477d3-image.png'); print(b.shape); B=cv2.resize(b,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); H=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY); 
for i,(x0,x1) in enumerate(((0,468),(473,917),(922,1315))): cv2.imwrite(f'atama{i}.png',B[:,x0*3:x1*3])
cv2.imwrite('karada_f.png',A[60:2000,640:1240]); 
