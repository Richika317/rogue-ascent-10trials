# 手本の動画の 本当の角度を 手のひら(はだ色)の場所から出す(髪が広くて kakudo.py が使えないキャラ用): python3 kakudo_te.py elfin → kakudo_elfin.npy
import sys,subprocess,numpy as np;from PIL import Image
from scipy import ndimage as ND
from scipy.optimize import least_squares
from scipy.interpolate import UnivariateSpline
CH=sys.argv[1];subprocess.run(f'mkdir -p /tmp/kf_{CH};ffmpeg -y -v error -i refs/tt/{CH}.mp4 /tmp/kf_{CH}/%03d.png',shell=True);R=[]
for n in range(240):
    x=np.asarray(Image.open(f'/tmp/kf_{CH}/{n+1:03d}.png').convert('RGB')).astype(int);r,g,b=x[...,0],x[...,1],x[...,2]
    s=(r>225)&(r-b>18)&(r-b<70)&(r-g>8)&(g>175);s[:325]=0;s[360:]=0;s=ND.binary_opening(s,iterations=2);l,k=ND.label(s);R.append([(xs.mean(),len(xs)) for i in range(1,k+1) for ys,xs in [np.where(l==i)] if len(ys)>150])
# 角 a: 0=右手が左はし(正面), 90=右手が手前(右むき)。 右手 x=cx-A cos a/(1-k sin a), 左手 x=cx+A cos a/(1+k sin a)
near=[];prev=None
def f(a,A,k,cx,s):return cx-s*A*np.cos(a)+k*100*np.sin(a)   # k: 手が 回る軸より 前後にずれている分
th0=np.radians(np.arange(240)*1.5-15)      # 目安
def match(th,A,k,cx):
    M=[]
    for n in range(240):
        for s in(1,-1):
            e=f(th[n],A,k,cx,s);c=[(abs(x-e),x,w) for x,w in R[n]]
            if c and min(c)[0]<60:d,x,w=min(c);M.append((n,s,x,w))
    return M
A,k,cx=276,0,361;th=th0.copy()
for it in range(12):
    M=match(th,A,k,cx);n_=np.array([m[0] for m in M]);s_=np.array([m[1] for m in M]);x_=np.array([m[2] for m in M]);w_=np.sqrt(np.array([m[3] for m in M])/600)
    kn=np.linspace(0,240,17)[:-1]
    from scipy.interpolate import CubicSpline
    def TH(p):
        v=p-kn*2*np.pi/240;return CubicSpline(np.r_[kn,240],np.r_[v,v[0]],bc_type='periodic')
    p0=np.interp(kn,np.arange(240),th)
    def res(q):
        t=TH(q[3:])(n_)+n_*2*np.pi/240;return np.r_[(f(t,q[0],q[1],q[2],s_)-x_)*w_,q[1]*2,np.diff(np.r_[q[3:],q[3]+2*np.pi,q[4]+2*np.pi],2)*30,np.minimum(0,np.diff(np.r_[q[3:],q[3]+2*np.pi])-np.radians(14))*300]
    o=least_squares(res,np.r_[A,k,cx,p0],loss='soft_l1',f_scale=4);A,k,cx=o.x[:3];th=TH(o.x[3:])(np.arange(240))+np.arange(240)*2*np.pi/240
r=o.fun[:len(M)];print('A %.0f k %.3f cx %.0f ずれ(px)の中央値 %.1f 最大 %.0f 点 %d'%(A,k,cx,np.median(abs(r)),abs(r).max(),len(M)))
d=np.degrees(th);print('10コマごと',d[::10].round().astype(int).tolist());print('1コマの回り 最小%.2f 最大%.2f'%(np.diff(d).min(),np.diff(d).max()));np.save(f'kakudo_{CH}.npy',(-d)%360)
