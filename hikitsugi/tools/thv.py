# エフェクトを近くで見る: fxv.py OUT [ポート]
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
pt=sys.argv[2] if len(sys.argv)>2 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=720,height=405)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:900]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'elfin',vs:0,vb:0,tut:1}))"); g.goto(f'http://localhost:{pt}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(6);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.S=n=>{for(let i=0;i<n;i++){const b=t.b;b.wait=99;b.gen=null;b.axw=999;b.ax=[];b.pos.set(0,0,-8);t.p.pos.set(0,0,14);t.p.inv=9;t.step(1/60)}};S(60);window.V3=t.p.pos.constructor;window.__cv=c=>{c.position.set(0,4.2,10);c.fov=46;c.updateProjectionMatrix();c.lookAt(0,1.4,0);return true}}''')
    T=[("A.fx.bolt({x:0,z:1},{c:'#ffe96a',h:18})",[2,3,3,4,6]),("A.fx.bolt({x:-3,z:0},{c:'#6fb8ff',h:20,life:.4,w:.07});A.fx.bolt({x:0,z:2},{c:'#6fb8ff',h:20,life:.4,w:.07});A.fx.bolt({x:3,z:-1},{c:'#6fb8ff',h:20,life:.4,w:.07})",[2,3,3,4,6]),("A.fx.zap(new V3(-4,1,1),new V3(4,2.2,1),{c:'#c9b6ff',w:.08,life:.4,br:4})",[1,2,3,4,6]),("for(let i=0;i<6;i++){const a=i*1.047,r=6;A.fx.zap(new V3(0,1.6,0),new V3(Math.sin(a)*r,.1,Math.cos(a)*r),{c:'#ffd84a',w:.06,life:.34,br:4})}",[1,2,3,4,6])]
    C=Image.new('RGB',(576*5,324*5))
    def snap(i,j): C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((576,324)),(j*576,i*324))
    for i,(c,N) in enumerate(T):
        g.evaluate('(c)=>{const A=__t.b.A;eval(c)}',c)
        for j,n in enumerate(N): g.evaluate('n=>{S(n);__t.cam(1);__t.draw()}',n); snap(i,j)
        g.evaluate('S(60)')
    g.evaluate("()=>{window.__cv=null;const t=__t;t.p.pos.set(0,0,1);t.p.cdB=0;t.press('skB');window.S2=n=>{for(let i=0;i<n;i++){const b=t.b;b.wait=99;b.gen=null;b.axw=999;b.ax=[];b.pos.set(0,0,-5);t.p.inv=9;t.step(1/60);t.cam(1/60)}t.draw()}}")
    for j,n in enumerate([22,16,6,6,10]): g.evaluate('n=>S2(n)',n); snap(4,j)
    C.save(sys.argv[1])
