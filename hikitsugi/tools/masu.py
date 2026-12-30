# 手本のコマを 方眼つきで 大きく: python3 masu.py コマ x0,y0,x1,y1 倍 出力
import sys;from PIL import Image,ImageDraw
f,b,k,o=int(sys.argv[1]),[int(a) for a in sys.argv[2].split(',')],int(sys.argv[3]),sys.argv[4]
im=Image.open(f'/tmp/kf_elfin/{f:03d}.png').convert('RGB').crop(b).resize(((b[2]-b[0])*k,(b[3]-b[1])*k),3);d=ImageDraw.Draw(im,'RGBA')
for x in range((b[0]+9)//10*10,b[2],10):d.line([((x-b[0])*k,0),((x-b[0])*k,im.height)],fill=(0,160,0,150 if x%50==0 else 60));x%20==0 and d.text(((x-b[0])*k+2,1),str(x),fill=(200,0,0,255))
for y in range((b[1]+9)//10*10,b[3],10):d.line([(0,(y-b[1])*k),(im.width,(y-b[1])*k)],fill=(0,160,0,150 if y%50==0 else 60));y%20==0 and d.text((1,(y-b[1])*k),str(y),fill=(200,0,0,255))
im.save(o)
