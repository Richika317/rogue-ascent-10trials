# 角度・横ずれを 240コマ全部 ハルと重ねて 直す → hull_elfin.npz を作り直す
import numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as TP
from scipy.ndimage import gaussian_filter1d as gf
h=np.load('hull_elfin.npz');K=h['K'].copy();dx=h['dx'].copy();y1=gf(h['y1'].astype(float),3,mode='wrap');F=np.load('mask_elfin.npz')['F'];n=len(K);M=1.746;H,W=F.shape[1:]
def vote(S,q,sel,ylo=0):
    xs=np.arange(-640,641,S);ys=np.arange(ylo,1656,S);zz,xx=np.meshgrid(xs,xs,indexing='ij');a=np.radians(K)
    def f(L):
        V=np.zeros((len(ys),xx.size),'u1')
        for i in L:rw=np.clip(np.round(y1[i]-ys/M).astype(int),0,H-1);c=np.clip(np.round(360+dx[i]+(xx*np.cos(a[i])-zz*np.sin(a[i]))/M).astype(int),0,W-1).ravel();V+=F[i][rw][:,c]
        return V
    with TP(2) as p:V=sum(v.astype('u2') for v in p.map(f,[sel[k::2] for k in range(2)]))
    return (V>=len(sel)*q).reshape(len(ys),len(xs),len(xs)),xs,ys
def hyo(O,xs,ys,S,it):
    # 表面の点だけで投影
    er=O.copy();er[1:-1,1:-1,1:-1]=O[1:-1,1:-1,1:-1]&~(O[1:-1,1:-1,2:]&O[1:-1,1:-1,:-2]&O[1:-1,2:,1:-1]&O[1:-1,:-2,1:-1]);k=np.where(er);X=xs[k[2]].astype('f4');Z=xs[k[1]].astype('f4');nu=int(1440/S)+1;R=[]
    st=[4,2,1.2][min(it,2)];da=np.arange(-3,4)*st*.5
    def f(i):
        rw=np.clip(np.round(y1[i]-ys/M).astype(int),0,H-1);best=(-1,0,0)
        for d in da:
            a=np.radians(K[i]+d);u=np.round((X*np.cos(a)-Z*np.sin(a)+720)/S).astype(int);P=np.zeros((len(ys),nu),'u1');P[k[0],u]=1;P=cv2.morphologyEx(P,cv2.MORPH_CLOSE,np.ones((3,3)))>0
            for e in(-3,-1.5,0,1.5,3):
                c=360+dx[i]+e+(np.arange(nu)*S-720)/M;b=F[i][rw][:,np.clip(np.round(c).astype(int),0,W-1)]>0;v=(b&P).sum()/max(1,(b|P).sum())
                if v>best[0]:best=(v,d,e)
        return best
    with TP(2) as p:return np.array(list(p.map(f,range(n))))
for it in range(7):
    O,xs,ys=vote(8.,.90,list(range(n)));r=hyo(O,xs,ys,8.,it);U=np.unwrap(np.radians(K+r[:,1]*.8));lin=-np.arange(n)*2*np.pi/n;v=U-lin-U[0];U=lin+U[0]+gf(v,2.0,mode='wrap');U-=(np.mean(U)-np.mean(np.unwrap(np.radians(K))));K=np.degrees(U)%360;dx=gf(dx+r[:,2]*.7,1.2,mode='wrap');dx-=0;print(it,'重なり %.4f'%r[:,0].mean(),'角度の直し',np.abs(r[:,1]).mean().round(2),flush=True)
d=(np.diff(K)+180)%360-180;print('1コマの角度',d[::8].round(2))
O,xs,ys=vote(4.,.90,list(range(n)));np.savez_compressed('hull_elfin.npz',O=O,xs=xs,ys=ys,dx=dx,K=K,y1=y1)
