cd /home/claude; timeout 100 python3 memori.py 270 -10,1255,170,1420 /tmp/y270.png >/dev/null; timeout 100 python3 memori.py 300 -70,1255,130,1420 /tmp/y300.png>/dev/null; timeout 100 python3 memori.py 0 -100,1240,100,1420 /tmp/y0.png>/dev/null
python3 -c "
import cv2,numpy as np
o=[]
for k in('270','300','0'):
    a=cv2.imread('/tmp/y%s.png'%k);w=(a.shape[1]-20)//3;a=a[:,:2*w+10];o.append(cv2.resize(a,(1600,int(a.shape[0]*1600/a.shape[1]))))
cv2.imwrite('/tmp/yy.png',np.concatenate(o))"
