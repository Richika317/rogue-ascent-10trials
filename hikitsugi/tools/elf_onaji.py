# 2つのポートの キャラを 同じ角度でくらべる: python3 elf_onaji.py キャラ 出力 port1 port2
import sys,io
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright as P
ch,out=sys.argv[1:3];I=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for port in sys.argv[3:]:
        g=b.new_page(viewport=dict(width=420,height=620)); g.on('pageerror',lambda e:print(port,'ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:2,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.AN=0;window.__cv=(c,p,b)=>{const a=p.yaw+AN*Math.PI/180;c.position.set(p.pos.x+Math.sin(a)*2.1,1.15,p.pos.z+Math.cos(a)*2.1);c.lookAt(p.pos.x,.95,p.pos.z);return true};for(let k=0;k<60;k++){t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,-14);t.p.pos.set(0,0,8);t.p.inv=9;t.step(1/60)}}''')
        for a in(0,45,90,180): g.evaluate('a=>{AN=a;__t.draw()}',a); I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
        g.close()
    b.close()
n=len(sys.argv)-3;O=Image.new('RGB',(420*4,620*n))
for i,q in enumerate(I): O.paste(q,(i%4*420,i//4*620))
O.save(out); print(O.size)
