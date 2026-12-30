# 髪の量: 手本 / 今 / 公開版 の 髪が見える広さ と 輪かくの幅(高さごと): python3 kami_ryou.py モデル.glb
import sys;sys.path.insert(0,'/home/claude');f=sys.argv[1]
from hakari import *
t=Tehon();m=Model(f,(56,56),(8,12,10));m0=Model('/home/claude/kao_mae/elfin.glb',(56,56),(8,12,10))
print('角度 髪の広さ(手本 今 公開版) | 高さごとの 髪の はし(手本−今 mm, 左/右)')
for a in(0,45,90,135,180,225,270,315):
    ma,la,q,ka=t.e(a);mb,lb,_,_=m.e(ka);lc=m0.e(ka)[1];Z=slice(int((Y1-1420)/R_),int((Y1-420)/R_));r=[]
    for y in(1150,1000,850,700,550):
        i=int((Y1-y)/R_);e=lambda l:(lambda c:(c.min()*R_,c.max()*R_) if len(c)>6 else (0,0))(np.where((l[i-5:i+6]==5).sum(0)>3)[0]);p,q_=e(la),e(lb);r.append('%d:%+d/%+d'%(y,p[0]-q_[0],q_[1]-p[1]))
    print('%3d  %4.1f %4.1f %4.1f  '%(a,*[(l[Z]==5).sum()*R_**2/1e4 for l in(la,lb,lc)]),' '.join(r))
