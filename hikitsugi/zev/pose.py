# 動きの姿勢を見る: python3 mirei/pose.py 出力 "act,コマ,角度,高さ,距離;.." 幅x高さ
import sys;from PIL import Image
from playwright.sync_api import sync_playwright
o,L=sys.argv[1],[v.split(',') for v in sys.argv[2].split(';')];W,H=map(int,(sys.argv[3] if len(sys.argv)>3 else '480x900').split('x'));R=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':H});er=[];g.on('pageerror',lambda e:er.append(str(e)[:400]));g.on('console',lambda e:e.type=='error' and 'Failed' not in e.text and er.append(e.text[:400]))
    g.add_init_script("let q=77;Math.random=()=>(q=(q*16807)%2147483647)/2147483647")
    g.goto('http://localhost:8123/viewzv.html')
    try:g.wait_for_function("document.title=='ready'",timeout=90000)
    except Exception as e:print(er);raise
    for v in L:
      if len(v)>5:g.evaluate(f"V('{v[0]}',{v[1]},0,1,3)");g.evaluate(f"W('{v[5]}',{v[4]},{v[2]},{v[3]})")
      else:g.evaluate(f"V('{v[0]}',{v[1]},{v[2]},{v[3]},{v[4]})")
      g.screenshot(path='/tmp/yy/_v.png');R.append(Image.open('/tmp/yy/_v.png').convert('RGB'))
    print(er[:4])
w=Image.new('RGB',(W*len(R),H))
for i,a in enumerate(R):w.paste(a,(i*W,0))
w.save(o)
