import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
i=Image.open('richika317/rogue-ascent/images/ui/title_logo.png').convert('RGBA'); a=np.array(i)
keep=a.copy(); a[294:368,180:962]=0
for y0,y1 in((294,308),(360,368)): a[y0:y1,556:590]=keep[y0:y1,556:590]
base=Image.fromarray(a)
W,H=i.size; K=3; t='10の試練'; f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc',70*K,index=0)
m=Image.new('L',(W*K,H*K)); d=ImageDraw.Draw(m); gap=16*K
ws=[d.textlength(c,font=f) for c in t]; x=(573*K)-(sum(ws)+gap*(len(t)-1))/2
def put(dr,s):
    q=x
    for c,w in zip(t,ws): dr.text((q,330*K),c,font=f,fill=255,anchor='lm',stroke_width=s); q+=w+gap
put(d,0); o=Image.new('L',m.size); put(ImageDraw.Draw(o),3*K); g=Image.new('L',m.size); put(ImageDraw.Draw(g),6*K)
r=lambda z:np.array(z.resize((W,H),Image.LANCZOS))
m,o,g=r(m),r(o),r(g)
yy=np.clip((np.arange(H)-298)/64,0,1)[:,None,None]
red=(1-yy)*np.array([226,58,62])+yy*np.array([120,14,28]); red=np.broadcast_to(red,(H,W,3))
gold=np.broadcast_to((1-yy)*np.array([255,236,170])+yy*np.array([190,132,52]),(H,W,3))
def lay(col,al): return Image.fromarray(np.dstack([col,al]).astype('uint8'),'RGBA')
L=Image.new('RGBA',(W,H)); 
for z in(lay(np.broadcast_to(np.array([22,8,14]),(H,W,3)),g),lay(gold,o),lay(red,m)): L=Image.alpha_composite(L,z)
out=Image.alpha_composite(L,base)
out.save('logo10.png'); out.resize((960,int(427*.75)),Image.LANCZOS).save('game/img/logo.webp',quality=92)
b=Image.new('RGBA',(W,H),(40,60,92,255)); Image.alpha_composite(b,out).save('c.png')
