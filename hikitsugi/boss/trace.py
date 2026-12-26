# 4面図から色ごとに輪郭を読み取り, 曲がった面の上の立体にする道具(絵は貼らない。形だけ使う)
import numpy as np,cv2
from PIL import Image
_C={}
def view(n,i):
    k=(n,i)
    if k not in _C: im=np.asarray(Image.open(f'/home/claude/refs/{n}.png').convert('RGB')); w=im.shape[1]//4; _C[k]=im[:,i*w:(i+1)*w].copy()
    return _C[k]
def cls(a):
    """色分け: 金 赤 紫 骨 宝石 暗 地"""
    h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); H,S,V=h[...,0]*2,h[...,1],h[...,2]; r,g,b=[a[...,i].astype(int) for i in range(3)]
    return dict(gold=cv2.dilate(((H>=9)&(H<=58)&(S>44)&(V>58)).astype(np.uint8),np.ones((3,3),np.uint8))>0,red=((H>=325)|(H<=8))&(S>95)&(V>55),purple=(H>=240)&(H<=300)&(S>70)&(V>60),bone=(S<=50)&(V>120)&(V<243),dark=(V<=75),gemv=(H>=268)&(H<=300)&(S>90)&(V>200),gemr=((H>=335)|(H<=8))&(S>150)&(V>185),bg=(r>238)&(g>236)&(b>236))
def polys(m,box=None,close=3,open_=0,amin=60,eps=1.1,hole=40):
    """マスク → [(外の輪郭, [穴...])]  px 座標"""
    m=m.astype(np.uint8); x0=y0=0
    if box: x0,y0,x1,y1=box; m=m[y0:y1,x0:x1].copy()
    if close: m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(close*2+1,)*2))
    if open_: m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(open_*2+1,)*2))
    M=cv2.copyMakeBorder(m,2,2,2,2,cv2.BORDER_CONSTANT); C,hi=cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[]
    if hi is None: return o
    f=lambda c:[(float(p[0][0])-2+x0,float(p[0][1])-2+y0) for p in cv2.approxPolyDP(c,eps,True)]
    for i,c in enumerate(C):
        if hi[0][i][3]>=0 or cv2.contourArea(c)<amin: continue
        hs=[];j=hi[0][i][2]
        while j>=0:
            if cv2.contourArea(C[j])>hole: q=f(C[j]); len(q)>=3 and hs.append(q)
            j=hi[0][j][0]
        q=f(c); len(q)>=3 and o.append((q,hs))
    return o
def fill(m,box=None,**k): return [(p,[]) for p,_ in polys(m,box,**k)]
def dbg(n,i,P,out,box=None,z=2):
    a=view(n,i).copy(); a=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
    for p,hs in P:
        for q,c in [(p,(0,200,0))]+[(h,(255,120,0)) for h in hs]: cv2.polylines(a,[np.round(np.array(q)*z).astype(np.int32)],True,c,2)
    if box: a=a[box[1]*z:box[3]*z,box[0]*z:box[2]*z]
    Image.fromarray(a).save(out)
