import cv2,sys,numpy as np
for g in ('b','a'):
    rows=[]
    import glob
    for f in sorted(glob.glob(f'v/{g}*.mp4')):
        c=cv2.VideoCapture(f); n=int(c.get(7)); r=[]
        for k in range(8):
            c.set(1,int(k*n/8)); ok,a=c.read()
            if not ok: a=np.zeros((960,720,3),np.uint8)
            h=300; a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA); w=225; 
            if a.shape[1]>w: a=cv2.resize(a,(w,int(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA); p=np.zeros((h,w,3),np.uint8); y=(h-a.shape[0])//2; p[y:y+a.shape[0]]=a; a=p
            r.append(a)
        R=cv2.hconcat(r); cv2.putText(R,f[2:5],(4,20),0,.6,(0,0,255),2); rows.append(R)
    for i in range(0,len(rows),5): cv2.imwrite(f'/tmp/s_{g}{i//5}.png',cv2.vconcat(rows[i:i+5]))
