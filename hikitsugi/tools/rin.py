# 顔の下半分の 輪かく: 手本の絵の上に 今のモデルの輪かく(赤)を重ねる。 python3 rin.py 出力 [面の npz]
import sys,re,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
src=open('/home/claude/soroe.py').read();ZU=eval(re.search(r'ZU=(\{.*?\})',src).group(1))
VW=[(0,1,90),(0,-1,90),(345,1,75),(15,-1,75),(330,1,60),(30,-1,60),(315,1,45),(45,-1,45),(300,1,30),(60,-1,30),(285,1,15),(270,1,0),(90,-1,0)];A=sorted({v[0] for v in VW});T=1575.;W0=(-230,1230,230,1600)
def sasae(P,ys):      # 高さごと・向きごとの 一番外 (m)
    return {th:np.array([np.max(q[:,0]*np.sin(np.radians(th))+q[:,2]*np.cos(np.radians(th))) if len(q:=P[(np.abs(P[:,1]-y)<.0013)&(P[:,2]>-.02)]) else np.nan for y in ys]) for th in(0,15,30,45,60,75,90)}
if __name__=='__main__':
    sys.path.insert(0,'/home/claude');from ago import glb
    P,F,_=glb('/home/claude/game/models/astral.glb',lambda m,n:n=='face');E=np.unique(np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[0,2]]]),1),axis=0);t=np.linspace(0,1,4)[:,None,None];Q=(P[E[:,0]]*(1-t)+P[E[:,1]]*t).reshape(-1,3)
    ys=np.arange(1.285,1.372,.0015);S=sasae(Q,ys)
    subprocess.run(['python3','tonari.py','astral','/tmp/_ri.png',','.join(map(str,A)),','.join('%.5f'%(v/T) for v in W0)],capture_output=True);I=Image.open('/tmp/_ri.png').convert('RGB');w=I.width//len(A);p=(w-10)//2;mm=370/I.height;ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',15);K=460;R=[]
    for a,sd,th in VW:
        dx,dy=ZU.get(a,(0,0));h=S[th]*1000;x1=np.nanmax(h)+14;b=(x1-75,1285,x1,1370) if sd>0 else (-x1,1285,-x1+75,1370);H=int(K*85/75);i=A.index(a)
        q=I.crop((i*w,0,i*w+p,I.height)).transform((K,H),Image.AFFINE,(75/K/mm,0,(b[0]-dx-W0[0])/mm,0,85/H/mm,(W0[3]-(b[3]-dy))/mm),Image.BICUBIC,fillcolor='white');d=ImageDraw.Draw(q,'RGBA')
        for v in range(int(np.ceil(b[0]/10))*10,int(b[2])+1,10):x=(v-b[0])/75*K;d.line((x,0,x,H),fill=(0,60,255,80));d.text((x+2,0),str(v),font=ft,fill=(0,40,200))
        for v in range(1290,1371,10):y=(1370-v)/85*H;d.line((0,y,K,y),fill=(0,60,255,80));d.text((2,y-17),str(v),font=ft,fill=(0,40,200))
        L=[((sd*x-b[0])/75*K,(1370-y*1000)/85*H) for x,y in zip(h,ys) if np.isfinite(x)];d.line(L,fill=(255,0,0,255),width=3);d.text((K//2-60,H-22),'%d° (向き%d)'%(a,th),font=ft,fill=(220,0,0));R.append(np.asarray(q))
    while len(R)%5:R.append(np.full_like(R[0],255))
    Image.fromarray(np.concatenate([np.concatenate(R[k:k+5],1) for k in range(0,len(R),5)],0)).save(sys.argv[1])
