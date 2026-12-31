# 手本に方眼をのせて大きく切り出す: python3 nu/hogan.py 形態 view x0,y0,x1,y1 出力 [倍] (数字は 絵の px)
import sys
from PIL import Image,ImageDraw,ImageFont
f,v=sys.argv[1],sys.argv[2]; b=[int(q) for q in sys.argv[3].split(',')]; k=float(sys.argv[5]) if len(sys.argv)>5 else 2.
a=Image.open(f'/tmp/yy/nu/f{f}v{v}.png').convert('RGB').crop(b); a=a.resize((int(a.width*k),int(a.height*k)),3); d=ImageDraw.Draw(a,'RGBA'); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
for x in range(b[0]//20*20+20,b[2],20):
    X=(x-b[0])*k; d.line([(X,0),(X,a.height)],fill=(0,140,0,170 if x%100==0 else 60),width=1)
    if x%40==0:
        for Y in range(0,a.height,int(400)): d.text((X+2,Y+2),str(x),font=F,fill=(210,0,0,255))
for y in range(b[1]//20*20+20,b[3],20):
    Y=(y-b[1])*k; d.line([(0,Y),(a.width,Y)],fill=(0,140,0,170 if y%100==0 else 60),width=1)
    if y%40==0:
        for X in range(0,a.width,600): d.text((X+2,Y+1),str(y),font=F,fill=(0,0,220,255))
a.save(sys.argv[4]); print(a.size)
