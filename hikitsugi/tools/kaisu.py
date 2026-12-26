# ボスが1分に始める攻撃の数(本体の技 + 同時に出す魔法): kaisu.py PORT ボス 形態
import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for fm in (0,1):
        g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print('形態',fm+1,g.evaluate('''async([i,fm])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(fm)t.form(1);let n=0,m=0,G=null,te=0;const A=t.b.A,f=A.tele.bind(A);A.tele=o=>{te++;return f(o)};const S=new Set();for(let k=0;k<60*60;k++){t.p.hp=t.p.max;t.p.inv=1;t.b.hp=t.b.max*(fm?.45:.8);const a=k/200;t.p.pos.set(t.b.pos.x*.5+Math.sin(a)*7,0,t.b.pos.z*.5+Math.cos(a)*7);t.step(1/60);if(t.b.gen&&t.b.gen!==G)n++;G=t.b.gen;for(const q of t.b.ax||[])if(!S.has(q.g)){S.add(q.g);m++}}return {本体の技:n,同時の魔法:m,合計:n+m,予告の円の数:te}}''',[int(sys.argv[2]),fm])); g.close()
