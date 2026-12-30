# 手本を方眼つきで: python3 nu/masu.py 形態 view x0,y0,x1,y1 倍 出力 [目もり]
import sys
from PIL import Image,ImageDraw,ImageFont
f,v,b,s,o=sys.argv[1:6];st=int(sys.argv[6]) if len(sys.argv)>6 else 50;b=[int(x) for x in b.split(',')];s=float(s)
p=f'/tmp/yy/nu/f{f}v{v}.png' if f!='w' else v
m=Image.open(p).convert('RGB').crop(b).resize((int((b[2]-b[0])*s),int((b[3]-b[1])*s)),3);d=ImageDraw.Draw(m,'RGBA');F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
for x in range(b[0]//st*st,b[2],st):
    X=(x-b[0])*s;d.line([X,0,X,m.height],fill=(0,160,0,90 if x%(2*st) else 160));d.text((X+2,0),str(x),font=F,fill=(200,0,0))
for y in range(b[1]//st*st,b[3],st):
    Y=(y-b[1])*s;d.line([0,Y,m.width,Y],fill=(0,160,0,90 if y%(2*st) else 160));d.text((0,Y),str(y),font=F,fill=(200,0,0))
m.save(o);print(m.size)
