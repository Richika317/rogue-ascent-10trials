cd /home/claude; python3 - <<'P'
import cv2,numpy as np,subprocess,os
subprocess.run(['python3','tonari.py','astral','/tmp/_rb.png','0,45,90,120,135,150,180,210,240,330','-.16,.80,.16,1.0'],env={**os.environ,'M':os.environ.get('M','astral')},capture_output=True)
I=cv2.imread('/tmp/_rb.png');n=10;w=I.shape[1]//n;p=(w-10)//2;R=[]
for a in (0,5):
    for o in (0,p):R.append(np.hstack([cv2.resize(I[:,i*w+o:i*w+o+p],(500,int(500*I.shape[0]/p))) for i in range(a,a+5)]))
cv2.imwrite('/tmp/yy/nu/gg.png',np.vstack(R))
P
