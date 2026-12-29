# 目・まつ毛・まゆ・鼻・口を 角度ごとに くらべる(ひとみの中心で そろえる): python3 kaome.py "角度,.." 出力 [モデル]。横=ひとみからの mm, 縦=高さ mm
import sys,subprocess,os,json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ND
A=sys.argv[1].split(',');O=sys.argv[2];M=sys.argv[3] if len(sys.argv)>3 else 'astral';T=1575.;X0,X1,Y0,Y1=-150,150,1290,1430
subprocess.run(['python3','tonari.py','astral','/tmp/_k.png',','.join(A),','.join('%.5f'%(v/T) for v in(X0,Y0,X1,Y1))],env={**os.environ,'M':M},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
I=Image.open('/tmp/_k.png').convert('RGB');w=I.width//len(A);pw=(w-10)//2;s=I.height/(Y1-Y0);ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',16);rows=[];HW,YA,YB=44,1318,1424;k=7.2;rep={}
def irises(a):
    x=np.asarray(a).astype(int);y=np.arange(x.shape[0])[:,None];Y=Y1-y/s;p,q_=x[...,0]-x[...,1],x[...,2]-x[...,1];m=(p>42)&(q_>p*.235)&(q_>12)&(Y>1356)&(Y<1396);m=ND.binary_opening(ND.binary_closing(m,iterations=3),iterations=6);l,n=ND.label(m);R=[]
    for q in range(1,n+1):
        yy,xx=np.where(l==q);w_,h_=np.ptp(xx)/s,np.ptp(yy)/s
        if h_>9 and 3<w_<34:R.append(((xx.min()+xx.max())/2,w_,Y1-yy.min()/s,Y1-yy.max()/s))
    return sorted(R)
def edge(im):g=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(2.6))).astype(float);return np.clip(np.hypot(ND.sobel(g,0),ND.sobel(g,1))/150,0,1)
for i,a in enumerate(A):
    R=[I.crop((i*w+q*pw,0,i*w+q*pw+pw,I.height)) for q in(0,1)]
    B=[irises(r) for r in R];print(a,'手本',[tuple(round(float(v),1) for v in((x-pw/2)/s,w_,t,b)) for x,w_,t,b in B[0]],'モデル',[tuple(round(float(v),1) for v in((x-pw/2)/s,w_,t,b)) for x,w_,t,b in B[1]])
    if not B[0] or not B[1]:continue
    side=(lambda z:max(z,key=lambda q:q[1]));m1=side(B[1]);D={'0':10,'30':18,'45':24,'60':0,'90':-36}.get(a,0);m0=min(B[0],key=lambda q:abs(q[0]-m1[0]-D*s)-q[1]*s*.6);c=[m0[0],m1[0]]
    P=[r.crop((int(x-HW*s),int((Y1-YB)*s),int(x+HW*s),int((Y1-YA)*s))).resize((int(2*HW*k),int((YB-YA)*k)),Image.LANCZOS) for r,x in zip(R,c)];e0,e1=edge(P[0]),edge(P[1]);X=np.ones(e0.shape+(3,))*255-e0[...,None]*np.array((235,150,20))-e1[...,None]*np.array((10,170,190));P.append(Image.fromarray(X.clip(0,255).astype('u1')));row=Image.new('RGB',(P[0].width*3+20,P[0].height),'red')
    for q,p in enumerate(P):
        d=ImageDraw.Draw(p,'RGBA')
        for v in range(-40,41,10):x=(v+HW)*k;d.line((x,0,x,p.height),fill=(0,60,255,80 if v else 200));d.text((x+2,0),str(v),font=ft,fill=(0,40,200))
        for v in range(1320,1421,10):y=(YB-v)*k;d.line((0,y,p.width,y),fill=(0,60,255,80));d.text((2,y-18),str(v),font=ft,fill=(0,40,200))
        d.text((p.width-70,p.height-26),a+'度',font=ft,fill=(200,0,0));row.paste(p,(q*(p.width+10),0))
    rows.append(row)
if not rows:sys.exit()
W=Image.new('RGB',(rows[0].width,sum(r.height for r in rows)));y=0
for r in rows:W.paste(r,(0,y));y+=r.height
W.save(O);print(W.size)
