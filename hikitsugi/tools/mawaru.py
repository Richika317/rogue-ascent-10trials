# 手本の動画と 今のモデルを 並べて1回転: python3 mawaru.py 出力.mp4 [モデル] [コマ数]
import sys,numpy as np,subprocess,shutil,os
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
O=sys.argv[1];M=sys.argv[2] if len(sys.argv)>2 else '_v3';N=int(sys.argv[3]) if len(sys.argv)>3 else 120
HZ=np.load('hull_elfin.npz');K,DX,YY=np.load('kakudo_elfin.npy'),HZ['dx'],HZ['y1'];MM=.001746;D='/tmp/_mw';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=720,height=960));g.goto('http://localhost:8123/viewc.html?m=models/%s&hy=1.329&w='%M+'%7B%22armL%22%3A56%2C%22armR%22%3A-56%7D');g.wait_for_function("document.title=='ready'",timeout=90000)
    F=ImageFont.truetype([f for f in ('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','/usr/share/fonts/truetype/fonts-japanese-gothic.ttf') if os.path.exists(f)][0],30)
    for f in range(N):
        a=f*360/N;i=int(np.argmin(np.abs((K-a+180)%360-180)));I=Image.open('/tmp/kf_elfin/%03d.png'%(i+1)).convert('RGB');r=np.radians(K[i]);ox=.008*np.cos(r)-.010*np.sin(r)
        x0=(0-360-DX[i])*MM-ox;x1=(720-360-DX[i])*MM-ox;y1=YY[i]*MM-.012;y0=(YY[i]-960)*MM-.012;g.evaluate('v=>Z(...v)',[float(K[i]),float(x0),float(y0),float(x1),float(y1)]);g.screenshot(path='/tmp/_mw.png');J=Image.open('/tmp/_mw.png').convert('RGB')
        o=Image.new('RGB',(1440,960));o.paste(I,(0,0));o.paste(J,(720,0));d=ImageDraw.Draw(o);d.text((20,910),'手本',(180,40,40),font=F);d.text((740,910),'今回のモデル',(180,40,40),font=F);o.save(D+'/%03d.png'%f)
    b.close()
subprocess.run(['ffmpeg','-v','error','-y','-framerate','20','-i',D+'/%03d.png','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',O])
