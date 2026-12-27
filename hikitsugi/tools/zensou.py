# 公開版の10層を実際に戦わせて写す: zensou.py ポート OUT 技の種類(任意)
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
W,H=1280,720; C=Image.new('RGB',(960*2,540*5))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in range(10):
        g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',i,str(e)[:300])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and 'net::' not in m.text and print('CON',i,m.text[:400]))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,q:1,char:'%s',vs:0,vb:0,tut:1}))"%('astral' if i%2==0 else 'elfin')); g.goto(f'http://localhost:{sys.argv[1]}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);for(let k=0;k<330;k++){t.p.hp=t.p.max;const d=Math.hypot(t.b.pos.x-t.p.pos.x,t.b.pos.z-t.p.pos.z);if(k%26===0&&d<6)t.press('atk');if(k===300)t.press('skA');t.step(1/60);t.cam(1/60)}t.draw()}''',i)
        C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((960,540),3),(i%2*960,i//2*540)); g.close()
C.save(sys.argv[2],quality=90)
