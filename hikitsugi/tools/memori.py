# 手本とモデルを 同じ mm の目盛りで見る + 線を2色で重ねる(青=手本, 赤=モデル): python3 memori.py 角度 x0,y0,x1,y1(mm。x=画面の右が+, y=高さ) 出力 [モデル名] [キャラ]
import sys,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as ND
a=sys.argv[1];B=[float(v) for v in sys.argv[2].split(',')];O=sys.argv[3];M=sys.argv[4] if len(sys.argv)>4 else 'astral';C=sys.argv[5] if len(sys.argv)>5 else 'astral';T={'astral':1575.,'elfin':1620.}[C]
subprocess.run(['python3','tonari.py',C,'/tmp/_m.png',a,','.join('%.5f'%(v/T) for v in B)],env={**os.environ,'M':M},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
I=Image.open('/tmp/_m.png').convert('RGB');w=(I.width-10)//2;h=I.height;s=min(1000/w,1100/h);W,H=int(w*s),int(h*s);R=[I.crop((i*w,0,i*w+w,h)).resize((W,H),Image.LANCZOS) for i in(0,1)]
def edge(im):
    g=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(2.2))).astype(float);e=np.hypot(ND.sobel(g,0),ND.sobel(g,1));return np.clip(e/170,0,1)
e0,e1=edge(R[0]),edge(R[1]);X=np.ones((H,W,3))*255;X-=e0[...,None]*np.array((235,150,20));X-=e1[...,None]*np.array((10,170,190));P=R+[Image.fromarray(X.clip(0,255).astype('u1'))]
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',15);st=10 if B[2]-B[0]<260 else 20
for q in P:
    d=ImageDraw.Draw(q,'RGBA')
    for v in range(int(np.ceil(B[0]/st))*st,int(B[2])+1,st):x=(v-B[0])/(B[2]-B[0])*W;d.line((x,0,x,H),fill=(0,60,255,110 if v%50 else 230));d.text((x+2,0),str(v),font=ft,fill=(0,40,200))
    for v in range(int(np.ceil(B[1]/st))*st,int(B[3])+1,st):y=(1-(v-B[1])/(B[3]-B[1]))*H;d.line((0,y,W,y),fill=(0,60,255,110 if v%50 else 230));d.text((2,y-17),str(v),font=ft,fill=(0,40,200))
Z=Image.new('RGB',(W*3+20,H),'red')
for i,q in enumerate(P):Z.paste(q,(i*(W+10),0))
Z.save(O);print(Z.size)
