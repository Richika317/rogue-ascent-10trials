# 原作の顔アイコンを作る: fc2(つらい顔)はそのまま, fcj(喜び顔)は立ち絵 lg から fc2 と同じ場所を切り出す
import cv2,numpy as np
from PIL import Image
for c in ('astral','elfin'):
    f2=Image.open(f'/tmp/ic_{c}_fc2.png').convert('RGBA'); d=Image.open(f'/tmp/ic_{c}_dmg.png').convert('RGBA'); j=Image.open(f'/tmp/ic_{c}_lg.png').convert('RGBA')
    A=np.array(f2); G=cv2.cvtColor(A[...,:3]*(A[...,3:]>128),cv2.COLOR_RGB2GRAY); D=np.array(d); H=cv2.cvtColor(D[...,:3]*(D[...,3:]>128),cv2.COLOR_RGB2GRAY); P=80; H=cv2.copyMakeBorder(H,P,P,P,P,cv2.BORDER_CONSTANT); B=(-1,)
    for s in np.arange(.4,1.3,.01):
        n=int(256*s); T=cv2.resize(G,(n,n),interpolation=cv2.INTER_AREA)
        if n>H.shape[1]: break
        m=cv2.minMaxLoc(cv2.matchTemplate(H[:500],T,cv2.TM_CCOEFF_NORMED)); B=max(B,(m[1],s,m[3]),key=lambda q:q[0])
    v,s,(x,y)=B; n=int(256*s); print(c,'一致',round(v,3),'倍率',round(s,2),(x-P,y-P))
    J=Image.new('RGBA',(j.width+2*P,j.height+2*P)); J.paste(j,(P,P)); J=J.crop((x,y,x+n,y+n)).resize((192,192),Image.LANCZOS); J.save(f'game/img/fcj_{c}.webp',quality=92); f2.resize((192,192),Image.LANCZOS).save(f'game/img/fc2_{c}.webp',quality=92)
