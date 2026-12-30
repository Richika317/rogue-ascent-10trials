# 手本の動画と モデルを 同じ角度・同じ大きさで となりに並べる: python3 tonari.py キャラ 出力 "角度,角度.." x0,y0,x1,y1(体の高さを1、足もと中央を0とした枠) [ポート] [骨JSON]
import sys,subprocess,urllib.parse,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as ND
from playwright.sync_api import sync_playwright
CH,OUT,AN,BX=sys.argv[1:5];PT=sys.argv[5] if len(sys.argv)>5 else '8123';J=sys.argv[6] if len(sys.argv)>6 else {'elfin':'{"armL":56,"armR":-56}'}.get(sys.argv[1],'{"armL":68,"armR":-68}')
SG={'astral':-1,'elfin':-1}[CH];X0,Y0,X1,Y1=map(float,BX.split(','));A=[int(a) for a in AN.split(',')];H=int(1500/len(A)) if 0 else 900
def mask(im,dark):
    x=np.asarray(im).astype(int);a=(np.abs(x-x[4,4]).max(2)>40);a=ND.binary_fill_holes(ND.binary_closing(a,iterations=2));l,k=ND.label(a);z=ND.sum(a,l,range(1,k+1));return l==int(np.argmax(z))+1
def crop(im,ref):
    x=np.asarray(im).astype(int);a=mask(im,0);
    if ref: g=(x.max(2)-x.min(2)<26)&(x.min(2)>118);ys=np.where(a.any(1))[0];yb=int(ys.max()-(ys.max()-ys.min())*.13);a[yb:]&=~g[yb:];a[yb:]=ND.binary_opening(a[yb:],structure=np.ones((5,1)))
    rows=np.where(a.sum(1)>2)[0];y0,y1=rows.min(),rows.max();h=y1-y0;ft=np.where(a[int(y1-h*.18):y1+1].any(0))[0];cx=(ft.min()+ft.max())/2
    return im.crop((int(cx+X0*h),int(y1-Y1*h),int(cx+X1*h),int(y1-Y0*h)))
S=[];import os;HY={'astral':1.39,'elfin':1.329}[CH];TALL=float(os.environ.get('T',{'astral':1.575,'elfin':1.62}[CH]));EX=os.environ.get('EX','')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1600,'height':1600});g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    for a in A:
        n=int(np.argmin(np.abs((np.load(f'kakudo_{CH}.npy')-a+180)%360-180)));subprocess.run(['ffmpeg','-v','error','-y','-i',f'refs/tt/{CH}.mp4','-vf',f"select='eq(n,{n})'",'-frames:v','1','/tmp/_t.png']);r=crop(Image.open('/tmp/_t.png').convert('RGB'),1)
        
        if a==A[0]:g.set_viewport_size({'width':int(H*(X1-X0)/(Y1-Y0)),'height':H});g.goto(f'http://localhost:{PT}/viewc.html?m=models/{os.environ.get('M',CH)}&hy={HY}{EX}&w='+urllib.parse.quote(J));g.wait_for_function("document.title=='ready'",timeout=90000)
        T=TALL;g.evaluate('v=>Z(...v)',[a,X0*T,Y0*T,X1*T,Y1*T]);g.screenshot(path='/tmp/_t2.png');m=Image.open('/tmp/_t2.png').convert('RGB');S.append((r,m))
w=int(H*(X1-X0)/(Y1-Y0));O=Image.new('RGB',(w*2*len(A)+10*len(A),H),'red')
for i,(r,m) in enumerate(S):O.paste(r.resize((w,H),Image.LANCZOS),(i*(2*w+10),0));O.paste(m.resize((w,H),Image.LANCZOS),(i*(2*w+10)+w,0))
O.save(OUT);print(O.size)
