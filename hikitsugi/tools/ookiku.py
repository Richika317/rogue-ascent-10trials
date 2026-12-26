# 原画の拡大と目盛り: ookiku.crop(名前, 図0-3, (x0,y0,x1,y1), 倍率, 目盛り)
from PIL import Image,ImageDraw
def crop(n,i,b,z,st=50):
    a=Image.open(f'/home/claude/refs/{n}.png').convert('RGB'); im=a.crop((i*1024+b[0],b[1],i*1024+b[2],b[3])).resize((int((b[2]-b[0])*z),int((b[3]-b[1])*z)),3); d=ImageDraw.Draw(im); x0,y0=b[:2]
    for x in range((x0//st+1)*st,b[2],st): d.line([((x-x0)*z,0),((x-x0)*z,im.height)],fill=(255,170,170)); d.text(((x-x0)*z+2,2),str(x),fill=(200,0,0))
    for y in range((y0//st+1)*st,b[3],st): d.line([(0,(y-y0)*z),(im.width,(y-y0)*z)],fill=(170,170,255)); d.text((2,(y-y0)*z+2),str(y),fill=(0,0,200))
    return im
