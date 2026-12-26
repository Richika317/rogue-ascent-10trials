# 資料の素体(正面・横・後ろ)から, 高さごとの幅と厚みを測る → /tmp/sotai.json
import numpy as np, cv2, json
a=cv2.imread('/mnt/user-data/uploads/2689bc9b-image.png')[:472]; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(int); bg=int(np.median(g[:,:15])); m=(abs(g-bg)>7).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
def runs(r): d=np.diff(np.r_[0,r.astype(int),0]); return [(int(p),int(q)) for p,q in zip(np.where(d==1)[0],np.where(d==-1)[0]) if q-p>2]
R={}
for nm,x0,x1,cx in (('front',0,455,235),('side',455,558,None),('back',558,1024,774)):
    s=m[:,x0:x1]; ys=np.where(s.any(1))[0]; print(nm,'上下',ys[0],ys[-1]); R[nm]={int(y):[(p+x0,q+x0) for p,q in runs(s[y])] for y in range(ys[0],ys[-1]+1)}
json.dump(R,open('/tmp/sotai.json','w'))
for y in range(15,462,9): print(y,'前',R['front'].get(y),'横',R['side'].get(y))
