# 手本の生のコマに 画素の目盛りをつけて並べる: python3 gan.py "角度,.." x0,y0,x1,y1 出力 [倍率] [列]
import sys,numpy as np,cv2
A=[int(a) for a in sys.argv[1].split(',')];x0,y0,x1,y1=map(int,sys.argv[2].split(','));Z=float(sys.argv[4]) if len(sys.argv)>4 else 3;C=int(sys.argv[5]) if len(sys.argv)>5 else 3;L=[];G=0
for a in A:
    i=int(np.load('oku/%03d.npz'%a)['i']);I=cv2.imread('/tmp/kf_elfin/%03d.png'%(i+1))[y0:y1,x0:x1];I=cv2.resize(I,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
    for x in range((x0+19)//20*20,x1,20):cv2.line(I,(int((x-x0)*Z),0),(int((x-x0)*Z),5 if x%100 else 9999 if G else 5),(0,0,255),1);cv2.putText(I,str(x),(int((x-x0)*Z)+1,14),0,.36,(0,0,255),1)
    for y in range((y0+19)//20*20,y1,20):cv2.line(I,(0,int((y-y0)*Z)),(5 if y%100 else 9999 if G else 5,int((y-y0)*Z)),(255,0,0),1);cv2.putText(I,str(y),(7,int((y-y0)*Z)+4),0,.36,(255,0,0),1)
    cv2.putText(I,'%d'%a,(I.shape[1]-50,30),0,.7,(0,0,0),2);L.append(I)
while len(L)%C:L.append(L[0]*0)
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(L[k:k+C]) for k in range(0,len(L),C)]))
