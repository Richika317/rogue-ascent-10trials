# 手本の回る動画 240コマの影絵から 立体の輪かく(ビジュアルハル)を計算する → hull_elfin.npz (occ[y,z,x], 目盛り)。色の部品ごとにも出す(bousi=茶+裏地の帽子, kami=髪)
import numpy as np,cv2,sys
K=np.load('kakudo_elfin.npy');n=len(K);M=1.746;F=[];G=[]
for i in range(n):
    x=cv2.imread('/tmp/kf_elfin/%03d.png'%(i+1)).astype(int);H,W=x.shape[:2];bg=(x.min(2)>241)|(x.max(2)<16);m=(~bg).astype('u1');g=(x.max(2)-x.min(2)<14)&(x.min(2)>140);m[880:]&=~g[880:].astype(bool)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)));c,h=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);o=np.zeros_like(m)
    c=[q for q in c if cv2.contourArea(q)>3000];c=[q for q in c if cv2.contourArea(q)>.5*max(cv2.contourArea(z) for z in c)];cv2.drawContours(o,c,-1,1,-1);F.append(o)
F=np.array(F);y0=np.array([np.where(f.any(1))[0].min() for f in F]);y1=np.array([np.where(f.any(1))[0].max() for f in F]);print('上',np.percentile(y0,[0,5,50,95,100]),'下',np.percentile(y1,[0,5,50,95,100]))
np.savez_compressed('/tmp/yy/mask.npz',F=F.astype('u1'));ar=F.reshape(n,-1).sum(1);print('面積',ar[::20])
a=np.radians(K);dx=np.zeros(n);FT=float(np.median(y1));print('足もと',FT);HH=F.shape[1];WW=F.shape[2]
from concurrent.futures import ThreadPoolExecutor as TP
def vote(S,q,sel):
    xs=np.arange(-640,641,S);ys=np.arange(0,1656,S);zz,xx=np.meshgrid(xs,xs,indexing='ij');row=[np.clip(np.round(y1[i]-ys/M).astype(int),0,HH-1) for i in range(n)]
    def f(L):
        V=np.zeros((len(ys),xx.size),'u1')
        for i in L:col=np.clip(np.round(360+dx[i]+(xx*np.cos(a[i])-zz*np.sin(a[i]))/M).astype(int),0,WW-1).ravel();V+=F[i][row[i]][:,col]
        return V
    with TP(4) as p:V=sum(v.astype('u2') for v in p.map(f,[sel[k::4] for k in range(4)]))
    return (V>=len(sel)*q).reshape(len(ys),len(xs),len(xs)),xs,ys
def naosu(O,xs,ys,S):
    k=np.where(O);er=[]
    for i in range(n):
        u=np.round((xs[k[2]]*np.cos(a[i])-xs[k[1]]*np.sin(a[i])+720)/S).astype(int);P=np.zeros((len(ys),int(1440/S)+1),bool);P[k[0],u]=1;rw=np.clip(np.round(y1[i]-ys/M).astype(int),0,HH-1);c=360+(np.arange(P.shape[1])*S-720)/M;b_=max(((lambda b:(b&P).sum()/max(1,(b|P).sum()))(F[i][rw][:,np.clip(np.round(c+dx[i]+d).astype(int),0,WW-1)]>0),d) for d in range(-9,10,3));dx[i]+=b_[1]*.8;er.append(b_[0])
    return np.mean(er)
al=list(range(n))
for it in range(7):O,xs,ys=vote(8.,(.80,.84,.88,.90,.90,.90,.90)[it],al);print(it,'重なり %.4f'%naosu(O,xs,ys,8.),flush=True)
O,xs,ys=vote(4.,.90,al);print(O.shape,O.sum());np.savez_compressed('hull_elfin.npz',O=O,xs=xs,ys=ys,dx=dx,K=K,y1=y1);print('横ずれ',dx[::12].round(1))
