# 回避連打 / ガードしっぱなし / 何もしない で 40秒に受けるダメージ(最大HPに対する%): yokeru.py PORT ボス...
import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in map(int,sys.argv[2:]):
        o={}
        for how in ('回避連打','ガード','立つだけ'):
            g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
            o[how]=g.evaluate('''async([i,how])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);let D=0,n=0;const M=t.p.max;t.p.max=t.p.hp=99999;const key=(c,d)=>window.dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,bubbles:true}));for(let k=0;k<60*40;k++){const h=t.p.hp;t.b.hp=t.b.max*.8;if(how==='回避連打'){if(k%6===0)key('ShiftLeft',1);if(k%6===3)key('ShiftLeft',0)}if(how==='ガード')key('KeyK',1);t.step(1/60);if(t.p.hp<h-.5){n++;D+=h-t.p.hp}}return Math.round(D/M*100)+'% / '+n+'回'}''',[i,how]); g.close()
        print(sys.argv[1],i,o,flush=True)
