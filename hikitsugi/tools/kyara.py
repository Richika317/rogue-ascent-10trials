# キャラを大きく見る: kyara.py OUT [ポート]  上=主人公2人(前/うしろ) 下=ボス
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
pt=sys.argv[2] if len(sys.argv)>2 else '8123'; W,H=480,600
C=Image.new('RGB',(W*7,H*2))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    n=0
    for ch,fl in (('astral',[2,3,4,5]),('elfin',[0,1,9])):
        g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:900]))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto(f'http://localhost:{pt}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        for k,i in enumerate(fl):
            g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.S=n=>{for(let i=0;i<n;i++){const b=t.b;b.wait=99;b.gen=null;b.axw=999;b.ax=[];b.pos.set(0,0,-6);t.p.pos.set(0,0,6);t.p.inv=9;t.step(1/60)}};S(100)}''',i)
            def shot(js,x,y): g.evaluate("js=>{window.__cv=c=>{const t=__t,b=t.b,p=t.p;eval(js);c.updateProjectionMatrix();return true};S(1);__t.cam(1);__t.draw()}",js); C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(x*W,y*H))
            shot("c.position.set(b.h*.35,b.h*.75,-6+b.h*1.75);c.fov=40;c.lookAt(0,b.h*.5,-6)",n,1)
            if k==0:
                o=0 if ch=='astral' else 3
                shot("c.position.set(.7,1.5,3.6);c.fov=42;c.lookAt(0,.95,6)",o,0); shot("c.position.set(-.8,1.8,8.4);c.fov=42;c.lookAt(0,.95,6)",o+1,0); shot("c.position.set(.35,1.62,4.9);c.fov=34;c.lookAt(0,1.45,6)",o+2,0)
            n+=1
        g.close()
C.save(sys.argv[1])
