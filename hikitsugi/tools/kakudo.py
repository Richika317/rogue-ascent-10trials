# 手本の動画の 各コマの本当の角度: 広げた両手の左右の位置から cos を出し, なめらかな曲線にする: python3 kakudo.py キャラ → kakudo_キャラ.npy (240こ, 度, モデルの向き)
import sys,subprocess,numpy as np;from PIL import Image
from scipy import ndimage as ND
CH=sys.argv[1];subprocess.run(f'rm -rf /tmp/kf_{CH};mkdir /tmp/kf_{CH};ffmpeg -v error -i refs/tt/{CH}.mp4 /tmp/kf_{CH}/%03d.png',shell=True);R=[]
for n in range(240):
    x=np.asarray(Image.open(f'/tmp/kf_{CH}/{n+1:03d}.png').convert('RGB')).astype(int);a=(np.abs(x-x[4,4]).max(2)>40);a=ND.binary_fill_holes(ND.binary_closing(a,iterations=2));l,k=ND.label(a);z=ND.sum(a,l,range(1,k+1));a=l==int(np.argmax(z))+1
    g=(x.max(2)-x.min(2)<26)&(x.min(2)>118);ys=np.where(a.any(1))[0];y0,y1=ys.min(),ys.max();yb=int(y1-(y1-y0)*.13);a[yb:]&=~g[yb:];a[yb:]=ND.binary_opening(a[yb:],structure=np.ones((5,1)));r=np.where(a.sum(1)>2)[0];y0,y1=r.min(),r.max();h=y1-y0;f=np.where(a[int(y1-h*.18):y1+1].any(0))[0];cx=(f.min()+f.max())/2
    b=a[int(y0+h*.19):int(y0+h*.33)];c=np.where(b.any(0))[0];R.append(((c.min()-cx)/h,(c.max()-cx)/h,h,cx,y1))
R=np.array(R);np.save(f'/tmp/kr_{CH}.npy',R);w=R[:,1]-R[:,0]
for i in range(0,240,8):print(i,R[i].round(3),round(float(w[i]),3))
from scipy.interpolate import UnivariateSpline
from scipy.ndimage import gaussian_filter1d as gf
w=gf(R[:,1]-R[:,0],2,mode='wrap');W0=np.r_[w,w,w];n=np.arange(720);pk=[i for i in range(230,500) if W0[i]==W0[max(0,i-25):i+26].max()];f0=[i for i in pk if 230<=i<=262][-1] if any(230<=i<=262 for i in pk) else 240;bk=[i for i in pk if 300<=i<=380][0];f1=f0+240
print('正面のコマ',f0-240,'真後ろ',bk-240);A={}
def seg(a,b,base):       # a(幅が最大)→b(最大): 0→180度
    L0,L1=W0[a],W0[b]
    for i in range(a,b+1):
        L=L0+(L1-L0)*(i-a)/(b-a);c=W0[i]/L;m=a+int(np.argmin(W0[a:b+1]))
        if c>.45 and c<.985:A[i]=base+(np.degrees(np.arccos(min(1,c))) if i<m else 180-np.degrees(np.arccos(min(1,c))))
    A[a]=base;A[b]=base+180
seg(f0,bk,0);seg(bk,f1,180);k=np.array(sorted(A));v=np.array([A[i] for i in k]);k=np.r_[k-240,k,k+240];v=np.r_[v-360,v,v+360];o=np.argsort(k);k,i=np.unique(k[o],return_index=True);v=v[o][i];sp=UnivariateSpline(k,v,s=len(k)*1.2);ph=sp(np.arange(240,480));ph=np.where(ph>=360,ph-360,ph);np.save(f'kakudo_{CH}.npy',(-ph)%360);np.save(f'kakudo_{CH}_waku.npy',R);print('10コマごとのモデルの角度',((-ph)%360)[::10].round())
