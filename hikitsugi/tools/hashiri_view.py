# 走りを 右・前・左・後ろ から, 1周期の6つの時点で見る: python3 hashiri_view.py キャラ 出力.png [PORT]
from playwright.sync_api import sync_playwright as P
from PIL import Image
import sys,io
CH,OUT=sys.argv[1],sys.argv[2];PORT=sys.argv[3] if len(sys.argv)>3 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=300,height=300));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
    window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.step(1/60)};window.A=0;window.__cv=(cam,p)=>{cam.position.set(p.pos.x+Math.sin(A)*3.4,1.0,p.pos.z+Math.cos(A)*3.4);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(p.pos.x,.78,p.pos.z);return true};t.p.pos.set(0,0,0);for(let k=0;k<40;k++)F()}''')
    g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<8;i++)F();__t.p.pos.set(0,0,-18);for(let i=0;i<55;i++)F()}')
    W=Image.new('RGB',(300*6,300*4))
    for i in range(6):
        g.evaluate('()=>{for(let i=0;i<4;i++)F()}')
        for j,a in enumerate((90,0,-90,180)):
            g.evaluate('(a)=>{A=a*Math.PI/180;__t.cam(1);__t.draw()}',a);W.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(300*i,300*j))
    W.save(OUT);b.close()
