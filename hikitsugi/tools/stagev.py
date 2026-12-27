# ステージを見る: stagev.py OUT 層...   (戦いのカメラ / 後ろ向き / 上から)
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
L=list(map(int,sys.argv[2:]))
C=Image.new('RGB',(1000*2,562*len(L)))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for r,i in enumerate(L):
        g=b.new_page(viewport=dict(width=1280,height=720)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:900]))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(i,g.evaluate('''async i=>{const t=__t;t.hold(true);const a=performance.now();await t.begin(i);const T=performance.now()-a;t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.p.inv=99;const b=t.b;for(let k=0;k<50;k++){b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,-4);t.p.pos.set(0,0,6);t.step(1/60);t.cam(1)}t.draw();return [Math.round(T)+'ms',t.stg&&t.stg.tris]}''',i))
        C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1000,562)),(0,r*562))
        g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''()=>{window.__cv=c=>{c.position.set(3,17,31);c.fov=62;c.updateProjectionMatrix();c.lookAt(0,5,-18);return true};__t.cam(1);__t.draw()}'''); C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1000,562)),(1000,r*562)); g.close()
C.save(sys.argv[1])
