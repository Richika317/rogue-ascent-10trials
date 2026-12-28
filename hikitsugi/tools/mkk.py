# 絵とモデルの 同じ場所を 大きく並べる: python3 mkk.py モデル 出力 "面(0正面 1横 2後ろ 3横),x0,y0,x1,y1;…" [高さ]   (魔王 第2形態。x,y=絵の画素)
import sys,json
from PIL import Image
from playwright.sync_api import sync_playwright
m,out,L=sys.argv[1],sys.argv[2],[list(map(int,q.split(','))) for q in sys.argv[3].split(';')]; H=int(sys.argv[4]) if len(sys.argv)>4 else 800
R=Image.open('/home/claude/refs/maou2.png').convert('RGB'); DX=[0,-27,0,27]; I=[]; S=236; SOLE=1503
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for f,x0,y0,x1,y1 in L:
        k=H/(y1-y0); g=b.new_page(viewport={'width':int(1024*k),'height':H}); g.goto(f'http://localhost:8123/viewg.html?m={m}&a={[0,90,180,-90][f]}&o={(y1-y0)/S}&y={(SOLE-(y0+y1)/2)/S}'); g.wait_for_function("document.title=='ready'",timeout=200000); g.screenshot(path='/tmp/_k.png'); g.close()
        a=R.crop((f*1024+x0,y0,f*1024+x1,y1)).resize((int((x1-x0)*k),H),3); d=DX[f]; M=Image.open('/tmp/_k.png').convert('RGB').crop((int((x0-d)*k),0,int((x0-d)*k)+a.width,H)); I+=[a,M]
W=Image.new('RGB',(sum(i.width for i in I)+6*len(I),H),'red'); x=0
for i in I: W.paste(i,(x,0)); x+=i.width+6
W.save(out)
