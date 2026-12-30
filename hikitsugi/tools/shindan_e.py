# エルフィンの診断(ものさし): python3 shindan_e.py 出力.png モデル名 [角度,..] [枠 mm x0,y0,x1,y1]  → 手本/モデル/影絵(青=足りない 赤=はみ出し)/色のずれ + 数字(影絵の重なり, 線のずれmm, 色のずれ, 部品ごとの重なり)
import sys,os,subprocess,json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1];M=sys.argv[2];A=[int(a) for a in (sys.argv[3] if len(sys.argv)>3 else '0,45,90,135,180,225,270,315').split(',')];B=tuple(map(float,sys.argv[4].split(','))) if len(sys.argv)>4 else (-620,-30,620,1660);T=1620.
r=subprocess.run(['python3','tonari.py','elfin','/tmp/_sd%d.png'%os.getpid(),','.join(map(str,A)),','.join('%.5f'%(v/T) for v in B)],env={**os.environ,'M':M},capture_output=True,text=True);I=cv2.imread('/tmp/_sd%d.png'%os.getpid());os.remove('/tmp/_sd%d.png'%os.getpid());H=I.shape[0];w=I.shape[1]//len(A);p=(w-10)//2;mm=(B[3]-B[1])/H
def mask(x,ref):      # 手本: 背景(ほぼ白, 影)を ぬく
    x=x.astype(int);bg=(x.min(2)>(243 if ref else 252))|((x.max(2)<14) if ref else False);m=(~bg).astype('u1')
    if ref:
        g=(x.max(2)-x.min(2)<12)&(x.min(2)>150);yb=int((B[3]-55)/mm);m[yb:]&=~g[yb:]
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)));c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);o=np.zeros_like(m);c=[q for q in c if cv2.contourArea(q)>.02*H*H*.3 and (cv2.boundingRect(q)[2]<p*.96 or cv2.contourArea(q)>.1*H*p)];cv2.drawContours(o,c,-1,1,-1);return o
def bui(x,m):
    h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(int);b,g,r_=[x[...,i].astype(int) for i in range(3)];s,v=h[...,1],h[...,2];green=(g>r_+8)&(g>b+4)&(s>50);navy=(b>r_+3)&(v<118);brown=(r_>b+14)&(r_>g+14)&(v<175)&~green&~navy&(s>62);light=(v>=118)&~brown&~green&~navy
    k=np.ones((5,5));return {n_:cv2.morphologyEx((q&(m>0)).astype('u1'),cv2.MORPH_OPEN,k) for n_,q in(('茶',brown),('紺',navy),('緑',green),('白髪',light))}
def sh(x,dx,dy,v=255):return cv2.warpAffine(x,np.float32([[1,0,dx],[0,1,dy]]),(x.shape[1],x.shape[0]),borderValue=(v,v,v) if x.ndim==3 else v)
iou=lambda a,b:(a&b).sum()/max(1,(a|b).sum());ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22);S=[];cols=[]
for i,a in enumerate(A):
    R=I[:,i*w:i*w+p].copy();N=I[:,i*w+p:i*w+2*p].copy();a0,b0=mask(R,1),mask(N,0);a8,b8=[cv2.resize(q,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for q in(a0,b0)];best=max((iou(sh(a8,dx,dy,0),b8),dx,dy) for dx in range(-16,17) for dy in range(-4,5));dx0,dy0=best[1]*4,best[2]*4;_,dx,dy=max((iou(sh(a0,x,y,0),b0),x,y) for x in range(dx0-3,dx0+4) for y in range(dy0-3,dy0+4))
    R=sh(R,dx,dy);ma,mb=sh(a0,dx,dy,0),b0;v=iou(ma,mb);ca,cb=[cv2.morphologyEx(q,cv2.MORPH_GRADIENT,np.ones((3,3))) for q in(ma,mb)];er=np.r_[cv2.distanceTransform(1-ca,cv2.DIST_L2,5)[cb>0],cv2.distanceTransform(1-cb,cv2.DIST_L2,5)[ca>0]]*mm;pa,pb=bui(R,ma),bui(N,mb);pv={k:iou(pa[k],pb[k]) for k in pa}
    so=np.full(R.shape,255,'u1');so[(ma&mb)>0]=(205,205,205);so[(ma>0)&(mb==0)]=(235,120,40);so[(mb>0)&(ma==0)]=(60,60,235);la,lb=[cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype('f4'),(0,0),4) for x in(R,N)];de=np.sqrt((((la-lb)*np.array((100/255.,1,1)))**2).sum(2));de[(ma|mb)==0]=0;hm=cv2.applyColorMap(np.clip(de/45*255,0,255).astype('u1'),cv2.COLORMAP_JET);hm[(ma|mb)==0]=(255,255,255)
    S.append(dict(a=a,dx=round(dx*mm,1),dy=round(dy*mm,1),iou=float(v),er=float(er.mean()),e95=float(np.percentile(er,95)),de=float(de[(ma|mb)>0].mean()),**{k:float(x) for k,x in pv.items()}));cols.append((a,R,N,so,hm))
print('角度  横  高  影絵   線mm/95%  色 | 茶 紺 緑 白髪')
for s in S:print('%4d %5.0f %4.0f  %.3f  %4.1f/%5.1f %5.1f | %.2f %.2f %.2f %.2f'%tuple(s[k] for k in('a','dx','dy','iou','er','e95','de','茶','紺','緑','白髪')))
q=lambda k:np.mean([s[k] for s in S]);print('平均             %.3f  %4.1f        %5.1f | %.2f %.2f %.2f %.2f'%tuple(q(k) for k in('iou','er','de','茶','紺','緑','白髪')))
W=int(os.environ.get('W','330'));h=int(W*H/p);G=Image.new('RGB',(W*len(A),h*4+26),'white');d=ImageDraw.Draw(G)
for i,(a,*ims) in enumerate(cols):
    d.text((i*W+8,0),'%d° %.0f%%'%(a,S[i]['iou']*100),font=ft,fill=(20,20,20))
    for r_,x in enumerate(ims):G.paste(Image.fromarray(cv2.cvtColor(cv2.resize(x,(W,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)),(i*W,26+r_*h))
G.save(O)
