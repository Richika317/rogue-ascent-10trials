# 横顔の見比べ: 動画の真横のコマ(上) と 3D(下) を 同じ大きさで。赤=動画のりんかくを 3Dに重ねる → /tmp/soku.png
import subprocess,cv2,numpy as np
o=[]
for n,f,x0,ye,yc,flip in ((1,90,None,None,None,0),(3,216,None,None,None,0)):
    S={1:262,3:248}[n]; ey={1:196,3:309}[n]; FL={1:60,3:55}[n]; to={1:1478,3:1448}[n]+6
    a=cv2.imread(f'/tmp/tt/{"a04" if n==1 else "a05"}_{f:03d}.jpg'); k={1:93/60*180/420,3:87/55*180/420}[n]      # 動画px / 絵px
    eyv={1:10+262*180/420,3:110+208*180/420}[n]; m=abs(a.astype(int)-a[5,5]).max(2)>26; r=m[int(eyv-22*k):int(eyv-10*k)].any(0) if n==1 else m[int(eyv-22*k):int(eyv-10*k)].any(0); xs=np.where(r)[0]; xf=xs[0]
    W=700; hh=180; w=hh*k; X0=xf-15*k; Y0=eyv-100*k; M=np.float32([[W/w,0,-X0*W/w],[0,W/w,-Y0*W/w]]); up=cv2.warpAffine(a,M,(W,W),flags=cv2.INTER_CUBIC,borderValue=(250,250,250))
    subprocess.run(['python3','/home/claude/shot.py',f'http://localhost:8123/viewg.html?m=b_angel{n}_n&a=90&o={hh/S}&y={(to-ey+100-90)/S}','/tmp/k7.png',str(W),str(W)],capture_output=True); b=cv2.imread('/tmp/k7.png'); mb=abs(b.astype(int)-b[5,5]).max(2)>20; e=int(100/hh*W); xb=np.where(mb[int(e-22/hh*W):int(e-10/hh*W)].any(0))[0][0]; b=cv2.warpAffine(b,np.float32([[1,0,15/hh*W-xb],[0,1,0]]),(W,W),borderValue=(244,243,243))
    mu=(abs(up.astype(int)-up[5,5]).max(2)>26).astype(np.uint8); mu=cv2.morphologyEx(mu,cv2.MORPH_OPEN,np.ones((5,5))); C,_=cv2.findContours(mu,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); b2=b.copy(); cv2.drawContours(b2,C,-1,(0,0,255),2); o.append(np.hstack([up,b,b2]))
cv2.imwrite('/tmp/soku.png',np.vstack(o))
