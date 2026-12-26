# 色の割合をくらべる: iro.py 参考図 くらべ画像
import sys,numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')); H=a.shape[0]//2; w=a.shape[1]//4
def f(v):
    bg=np.abs(v.astype(int)-v[4,4].astype(int)).max(2)<=22; h=cv2.cvtColor(v,cv2.COLOR_RGB2HSV).astype(int); h_,s,V=h[...,0]*2,h[...,1],h[...,2]; r,b=v[...,0].astype(int),v[...,2].astype(int); n=(~bg).sum()
    red=((h_>=325)|(h_<=8))&(s>105)&(V>60)&~bg; vio=(h_>=245)&(h_<=300)&(s>90)&(V>85)&~bg; gold=(r-b>6)&(V>84)&~red&~bg; return [round(100*x.sum()/n) for x in (gold,red,vio)]+[round(float(V[~bg].mean()))]
for i,n in enumerate(('正面','横','後ろ','横')): print(n,'金%/赤%/紫%/明るさ 原画',f(a[:H,i*w:(i+1)*w]),'モデル',f(a[H:,i*w:(i+1)*w]))
