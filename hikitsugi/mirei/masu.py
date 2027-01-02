# 方眼つきで見る: python3 mirei/masu.py 動画 コマ x0,y0,x1,y1 倍 出力 [目盛り]
import sys;from PIL import Image,ImageDraw
v,f,b,k,o=sys.argv[1],sys.argv[2].split(','),[int(a) for a in sys.argv[3].split(',')],float(sys.argv[4]),sys.argv[5];g=int(sys.argv[6]) if len(sys.argv)>6 else 20
L=[]
for q in f:
    im=(Image.open('gensaku/images/chars/shop_owner.png').convert('RGBA') if v=='art' else Image.open(f'refs/mirei/{v}/{int(q)+1:04d}.png'))
    if v=='art':w_=Image.new('RGBA',im.size,(225,228,235,255));w_.alpha_composite(im);im=w_
    im=im.convert('RGB').crop(b);im=im.resize((int(im.width*k),int(im.height*k)),3);d=ImageDraw.Draw(im,'RGBA')
    if g:
        for x in range((b[0]+g-1)//g*g,b[2],g):d.line([((x-b[0])*k,0),((x-b[0])*k,im.height)],fill=(0,150,0,120 if x%(5*g)==0 else 45));x%(2*g)==0 and d.text(((x-b[0])*k+2,1),str(x),fill=(200,0,0,255))
        for y in range((b[1]+g-1)//g*g,b[3],g):d.line([(0,(y-b[1])*k),(im.width,(y-b[1])*k)],fill=(0,150,0,120 if y%(5*g)==0 else 45));y%(2*g)==0 and d.text((1,(y-b[1])*k+1),str(y),fill=(200,0,0,255))
    L.append(im)
w=Image.new('RGB',(sum(i.width for i in L)+6*(len(L)-1),L[0].height),'white');x=0
for i in L:w.paste(i,(x,0));x+=i.width+6
w.save(o)
