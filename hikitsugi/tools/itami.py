# 走り回っている人が1分に受ける回数とダメージ: itami.py PORT ボス
import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for fm in (0,1):
        g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(sys.argv[1],'形態',fm+1,g.evaluate('''async([i,fm])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(fm)t.form(1);let n=0,D=0;t.p.max=t.p.hp=99999;for(let k=0;k<60*60;k++){const h=t.p.hp;t.b.hp=t.b.max*(fm?.45:.8);const a=k/60*5.5/11;t.p.pos.set(Math.sin(a)*11,0,Math.cos(a)*11);t.step(1/60);if(t.p.hp<h-1){n++;D+=h-t.p.hp}}return {当たった回数:n,ダメージ:Math.round(D)}}''',[int(sys.argv[2]),fm])); g.close()
