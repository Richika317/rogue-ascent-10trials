# 見くらべ: python3 nu/kura.py 形態 x0,y0,x1,y1 出力 [view列=0123] [倍] [clay]  上=手本 下=今
import sys,subprocess,numpy as np
from PIL import Image
f=int(sys.argv[1]);b=[int(v) for v in sys.argv[2].split(',')];out=sys.argv[3];vs=[int(c) for c in (sys.argv[4] if len(sys.argv)>4 else '0123')];k=float(sys.argv[5]) if len(sys.argv)>5 else 1.;clay='&clay=1' if 'clay' in sys.argv else ''
S,SO,C1,C3,DY={1:(215,1480,400,604,(0,-14,2,-14)),2:(205,1500,430,579,(0,-12,0,-6)),3:(185,1470,470,555,(0,-4,0,-2))}[f]
SH={0:0,1:125,2:0,3:-125} if '-c' not in sys.argv else {0:0,1:0,2:0,3:0};SH={k_:v_*(1 if w_ else 0) for (k_,v_),w_ in zip(SH.items(),[b[2]-b[0]>700]*4)}
w,h=b[2]-b[0],b[3]-b[1];cw,ch=int(w*k),int(h*k);R=[];M=[]
from playwright.sync_api import sync_playwright as PP
with PP() as p:
    br=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);pg=br.new_page(viewport=dict(width=cw*len(vs),height=ch));pg.on('pageerror',lambda e:print('ERR',e))
    # 横の図は z=0 の線を まん中に合わせて切る
    dx={0:0,1:C1-512,2:0,3:C3-512};pg.goto(f'http://localhost:8123/viewnu.html?m=out/nu{f}{'w' if '-w' in sys.argv else ''}&S={S}&sole={SO}&cx={",".join(str((b[0]+b[2])/2+SH[v]) for v in vs)}&cy={(b[1]+b[3])/2}&w={w}&h={h}&a={",".join(str(v*90) for v in vs)}{clay}');pg.wait_for_function("document.title=='ready'",timeout=90000);pg.screenshot(path='/tmp/yy/nu/_r.png');br.close()
O=Image.new('RGB',(cw*len(vs),ch*2),'white');O.paste(Image.open('/tmp/yy/nu/_r.png').convert('RGB'),(0,ch))
for i,v in enumerate(vs): m=Image.open(f'/tmp/yy/nu/f{f}v{v}.png');q=(b[0]+dx[v]+SH[v],b[1]-DY[v],b[2]+dx[v]+SH[v],b[3]-DY[v]);B=Image.new('RGB',(w,h),'white');B.paste(m,(-q[0],-q[1]));O.paste(B.resize((cw,ch),3),(i*cw,0))
O.save(out)
def msk(a):
    import cv2
    a=np.asarray(a.convert('RGB')).astype(int);bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[:,:4].reshape(-1,3)]),0);n=(np.abs(a-bg).max(2)<=9).astype(np.uint8);n=cv2.erode(n,np.ones((2,2),np.uint8));_,L=cv2.connectedComponents(n);ed=set(np.unique(np.concatenate([L[0],L[:,0],L[:,-1]])))-{0};return ~(cv2.dilate(np.isin(L,list(ed)).astype(np.uint8),np.ones((2,2),np.uint8))>0)
for i in range(len(vs)): p=msk(O.crop((i*cw,0,i*cw+cw,ch)));q=msk(O.crop((i*cw,ch,i*cw+cw,ch*2)));print(vs[i],'重なり %.3f'%((p&q).sum()/max(1,(p|q).sum())),end='  ')
print(O.size)
