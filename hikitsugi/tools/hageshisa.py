# ボスが1分に何回攻めるか: hageshisa.py PORT 難しさ ボス番号...
import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); o=[]
    for i in map(int,sys.argv[3:]):
        g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:%s,char:'astral',vs:0,vb:0,tut:1}))"%sys.argv[2]); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        o.append(g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);let n=0,G=null;for(let k=0;k<60*45;k++){t.p.hp=t.p.max;t.p.inv=1;const a=k/200;t.p.pos.set(t.b.pos.x*.5+Math.sin(a)*7,0,t.b.pos.z*.5+Math.cos(a)*7);t.step(1/60);if(t.b.gen&&t.b.gen!==G)n++;G=t.b.gen}return +(n/.75).toFixed(1)}''',i)); g.close()
    print(sys.argv[1],'難しさ',sys.argv[2],o)
