import cv2,numpy as np
for fm in (1,2):
    K=cv2.imread(f'/home/claude/film/iq_kurabe{fm}.png'); 
    for k in range(8):
        r=[]
        for y0,t in ((48,14),(530,14)):
            x=K[y0:y0+480,k*360:k*360+360].astype(int); bg=np.median(x[40:70,2:30].reshape(-1,3),0); m=(np.abs(x-bg).max(2)>t); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); y,xx=np.where(m); r.append(round((np.percentile(xx,99.5)-np.percentile(xx,.5))/(np.percentile(y,99.8)-np.percentile(y,.2)),2))
        print(fm,k*45,'原画',r[0],'今',r[1])
