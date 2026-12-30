# 手本の動画の 点の動き(オプティカルフロー)から 奥行きの地図を計算: python3 okuyuki.py → oku/角度.npz (d=奥行きmm(手前+), w=信用)
import numpy as np,cv2,os,sys
h=np.load('hull_elfin.npz');K=h['K'];dx=h['dx'];y1=h['y1'];F=np.load('mask_elfin.npz')['F'];n=len(K);M=1.746;y1=np.asarray(y1);os.makedirs('oku',exist_ok=True);O=h['O'];xs=h['xs'];ys=h['ys']
im=[cv2.imread('/tmp/kf_elfin/%03d.png'%(i+1)) for i in range(n)];gr=[cv2.createCLAHE(3.,(12,12)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)) for x in im];dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);dis.setFinestScale(0);dis.setUseSpatialPropagation(True);dis.setPatchSize(10);dis.setPatchStride(4)
def hull_d(i):      # ハルの 手前の面の奥行き(px の絵)
    a=np.radians(K[i]);k=np.where(O);u=np.round(360+dx[i]+(xs[k[2]]*np.cos(a)-xs[k[1]]*np.sin(a))/M).astype(int);v=np.round(y1[i]-ys[k[0]]/M).astype(int);d=xs[k[2]]*np.sin(a)+xs[k[1]]*np.cos(a);D=np.full((960,720),-1e4);q=(u>=0)&(u<720)&(v>=0)&(v<960);np.maximum.at(D,(v[q],u[q]),d[q]);return cv2.dilate(D.astype('f4'),np.ones((3,3)))
def oku(i):
    B=7;Y,X=np.mgrid[0:960,0:720].astype('f4');T=[];U=[]
    for k in list(range(-1,-B-1,-1))+list(range(1,B+1)):
        if abs(k)==1:f0=b0=None
        j=(i+k)%n;f=dis.calc(gr[i],gr[j],None if f0 is None else (f0*abs(k)/(abs(k)-1)).astype('f4'));b=dis.calc(gr[j],gr[i],None if b0 is None else (b0*abs(k)/(abs(k)-1)).astype('f4'));f0=f;b0=b;bx=cv2.remap(b,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR);ok=(np.abs(f+bx).sum(2)<1.6);dt=np.radians((K[j]-K[i]+180)%360-180);u=f[...,0]-(dx[j]-dx[i]);T.append(dt);U.append(np.where(ok,u,np.nan))
    T=np.array(T);U=np.array(U)*M       # 画面の横 x(θ+t)=x cos t − d sin t  (x=今の横, d=手前への奥行き)
    x0=(X-360-dx[i])*M;c=np.cos(T)[:,None,None];s=np.sin(T)[:,None,None];R=x0*(c-1)-U;D=R/s;w=np.abs(s)*~np.isnan(D);D0=np.where(np.isnan(D),0,D);m=(D0*w).sum(0)/np.maximum(w.sum(0),1e-6)
    for _ in range(3):e=np.abs(D0-m)*np.abs(s);w2=w*np.exp(-(e/3.)**2);m=(D0*w2).sum(0)/np.maximum(w2.sum(0),1e-6)
    return m,w2.sum(0)
if __name__=='__main__':
    for a in [int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else range(0,360,15):
        i=int(np.argmin(np.abs((K-a+180)%360-180)));d,w=oku(i);H=hull_d(i);np.savez_compressed('oku/%03d.npz'%a,d=d.astype('f4'),w=w.astype('f4'),H=H,i=i);q=(F[i]>0)&(w>.4)&(H>-9e3);print(a,'信用できる所 %.0f%%'%(100*q.sum()/(F[i]>0).sum()),'ハルとの差 中央 %.0f mm  (25%%,75%%) %s'%(np.median((H-d)[q]),np.percentile((H-d)[q],[25,75]).round()),flush=True)
