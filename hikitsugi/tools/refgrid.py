# 4面図に目盛りをつける: python3 refgrid.py 名前 → /tmp/rg_名前_0..3.png  (座標は1面の元の画素)
import sys; from PIL import Image,ImageDraw,ImageFont; import numpy as np
n=sys.argv[1]; im=Image.open(f'/home/claude/refs/{n}.png').convert('RGB'); w=im.width//4; F=ImageFont.load_default(size=22)
for i in range(4):
    v=im.crop((i*w,0,(i+1)*w,im.height)); a=np.asarray(v).astype(int); bg=np.median(a[:40,:40].reshape(-1,3),0); m=(np.abs(a-bg).max(2)>26); xs=np.where(m.sum(0)>4)[0]; ys=np.where(m.sum(1)>4)[0]; b=(max(0,xs[0]-20),max(0,ys[0]-10),min(w,xs[-1]+20),min(im.height,ys[-1]+10)); k=min(1500/(b[2]-b[0]),1250/(b[3]-b[1])); c=v.crop(b).resize((int((b[2]-b[0])*k),int((b[3]-b[1])*k)),Image.LANCZOS); d=ImageDraw.Draw(c); st=50
    for x in range((b[0]//st+1)*st,b[2],st): d.line([((x-b[0])*k,0),((x-b[0])*k,c.height)],fill=(0,80,255),width=1 if x%100 else 2); d.text(((x-b[0])*k+3,2),str(x),fill=(200,0,0),font=F)
    for y in range((b[1]//st+1)*st,b[3],st): d.line([(0,(y-b[1])*k),(c.width,(y-b[1])*k)],fill=(0,80,255),width=1 if y%100 else 2); d.text((2,(y-b[1])*k+2),str(y),fill=(200,0,0),font=F)
    c.save(f'/tmp/rg_{n}_{i}.png'); print(i,b,(w,im.height))
