# 目(ひとみ)の場所で 手本を今に そろえてから, 同じ目盛りで 拡大して並べる: python3 soroe.py 出力 "角度,.." x0,y0,x1,y1(mm, 角度ごとに ; で分けてもよい) [キー=mimi]
import sys,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
ZU={0:(8,-3),15:(16,-3),20:(20,-4),30:(22,-5),45:(32,-5),60:(33,-6),75:(1,-3),90:(-37,-4),105:(-30,-4),255:(-44,6),270:(-54,6),285:(-25,4),300:(-5,2),315:(-21,2),330:(-16,1),345:(-2,2)}      # 角度: 手本に足す (横, 高さ) mm。ひとみ(0〜75,285〜345)・鼻とあご(90,270)から
O=sys.argv[1];A=[int(a) for a in sys.argv[2].split(',')];bx=[tuple(map(float,b.split(','))) for b in sys.argv[3].split(';')];bx=bx*len(A) if len(bx)==1 else bx;T=1575.;K=int(os.environ.get('K','520'));ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',14);R=[]
W0=(-230,1230,230,1600);subprocess.run(['python3','tonari.py','astral','/tmp/_so.png',sys.argv[2],','.join('%.5f'%(v/T) for v in W0)],env={**os.environ},capture_output=True);I=Image.open('/tmp/_so.png').convert('RGB');w=I.width//len(A);p=(w-10)//2;mm=(W0[3]-W0[1])/I.height
for i,(a,b) in enumerate(zip(A,bx)):
    dx,dy=ZU.get(a,(0,0));h=int(K*(b[3]-b[1])/(b[2]-b[0]));c=[]
    for o,sx,sy in((0,dx,dy),(p,0,0)):
        q=I.crop((i*w+o,0,i*w+o+p,I.height)).transform((K,h),Image.AFFINE,((b[2]-b[0])/K/mm,0,(b[0]-sx-W0[0])/mm,0,(b[3]-b[1])/h/mm,(W0[3]-(b[3]-sy))/mm),Image.BICUBIC,fillcolor='white');d=ImageDraw.Draw(q,'RGBA');st=10
        for v in range(int(np.ceil(b[0]/st))*st,int(b[2])+1,st):x=(v-b[0])/(b[2]-b[0])*K;d.line((x,0,x,h),fill=(0,60,255,90 if v%50 else 200));d.text((x+2,0),str(v),font=ft,fill=(0,40,200))
        for v in range(int(np.ceil(b[1]/st))*st,int(b[3])+1,st):y=(1-(v-b[1])/(b[3]-b[1]))*h;d.line((0,y,K,y),fill=(0,60,255,90 if v%50 else 200));d.text((2,y-16),str(v),font=ft,fill=(0,40,200))
        d.text((K-60,h-20),'%d°'%a,font=ft,fill=(220,0,0));c.append(np.asarray(q))
    R.append(np.concatenate(c,0))
n=max(1,int(os.environ.get('N',len(R))));H=max(r.shape[0] for r in R);R=[np.pad(r,((0,H-r.shape[0]),(0,6),(0,0)),constant_values=200) for r in R];Image.fromarray(np.concatenate([np.concatenate(R[k:k+n],1) for k in range(0,len(R),n)],0)).save(O)
