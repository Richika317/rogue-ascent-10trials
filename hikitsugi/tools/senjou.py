# 戦いのようすを ならべて見る: python3 senjou.py OUT キャラ:ボス,... [こま数] [間(秒)]
import sys,io,time
from playwright.sync_api import sync_playwright as P
from PIL import Image
W,H=640,360; o=sys.argv[1]; L=[x.split(':') for x in sys.argv[2].split(',')]; n=int(sys.argv[3]) if len(sys.argv)>3 else 6; gap=float(sys.argv[4]) if len(sys.argv)>4 else 1.1; hp=float(sys.argv[5]) if len(sys.argv)>5 else 1
C=Image.new('RGB',(W*4,H*len(L)*((n+3)//4)))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for r,(ch,bi) in enumerate(L):
        g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pause{display:none!important}')
        g.evaluate('async([i,hp])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.b.hp=t.b.max*hp;t.bot(.8);for(let k=0;k<60;k++)t.step(1/60)}',[int(bi),hp]); T=0
        for i in range(n):
            g.evaluate('n=>{for(let k=0;k<n;k++){__t.p.hp=Math.max(__t.p.hp,60);__t.step(1/60)}}',int(gap*60)); a=time.time(); g.evaluate('()=>__t.draw()'); im=Image.open(io.BytesIO(g.screenshot())).convert('RGB'); T+=time.time()-a; C.paste(im,(i%4*W,(r*((n+3)//4)+i//4)*H))
        print(ch,bi,'draw %.2fs'%(T/n)); g.close()
C.save(o)
