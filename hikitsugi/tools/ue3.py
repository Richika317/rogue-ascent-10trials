# 少し上から・帽子なしで 髪を見る: python3 ue3.py モデル 出力 "角度,.." 高さ度 枠y0,y1 [帽子を消す=1]
import sys,json
from playwright.sync_api import sync_playwright as P
M,O,A=sys.argv[1],sys.argv[2],[float(a) for a in sys.argv[3].split(',')];EL=float(sys.argv[4]);Y0,Y1=map(float,sys.argv[5].split(','));HT=len(sys.argv)>6
from PIL import Image
L=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=800,height=800));g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
    g.goto('http://localhost:8123/viewc.html?m=models/%s&hy=1.329&w='%M+'%7B%22armL%22%3A56%2C%22armR%22%3A-56%7D');g.wait_for_function("document.title=='ready'",timeout=90000)
    for a in A:
        g.evaluate('v=>ZU?ZU(...v):0',[a,EL,Y0,Y1]) if g.evaluate('typeof ZU!=="undefined"') else print('ZU なし');g.screenshot(path='/tmp/_u.png');L.append(Image.open('/tmp/_u.png').convert('RGB'))
o=Image.new('RGB',(800*len(L),800));[o.paste(i,(k*800,0)) for k,i in enumerate(L)];o.save(O)
