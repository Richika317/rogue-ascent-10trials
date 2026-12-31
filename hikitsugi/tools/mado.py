# 技の途中を いろいろな向きで見る: python3 mado.py キャラ 技 "コマ,.." "角度,.." 出力 [ポート]
import sys,io
from PIL import Image
from playwright.sync_api import sync_playwright as P
ch,a,F,A,O=sys.argv[1:6];PT=sys.argv[6] if len(sys.argv)>6 else '8123';F=[int(x) for x in F.split(',')];A=[int(x) for x in A.split(',')];I=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=460,height=460));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:2,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch);g.goto(f'http://localhost:{PT}/index.html'+(sys.argv[7] if len(sys.argv)>7 else ''));g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud{display:none!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.AN=0;window.__cv=(c,p,b)=>{const a=p.yaw+AN*Math.PI/180;c.position.set(p.pos.x+Math.sin(a)*2.3,p.pos.y+1.2,p.pos.z+Math.cos(a)*2.3);c.lookAt(p.pos.x,p.pos.y+.85,p.pos.z);return true};window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.pos.set(0,0,-60);t.step(1/60)};t.p.pos.set(0,0,0);for(let k=0;k<90;k++)F()}''')
    if a=='run':g.keyboard.down('KeyW')
    elif a!='idle':g.evaluate('a=>__t.press(a)',a)
    for f in range(max(F)+1):
        g.evaluate('()=>F()')
        if f in F:
            for q in A:g.evaluate('a=>{AN=a;__t.draw()}',q);I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    b.close()
n=len(A);o=Image.new('RGB',(460*len(F),460*n))
for i,q in enumerate(I):o.paste(q,(i//n*460,i%n*460))
o.save(O)
