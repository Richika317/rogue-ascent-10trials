# 全ボス: 自動で戦って 1分に何回ダウンするか / 普通ののけぞり
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in range(10):
        g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(i,g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.bot(.5);let K=0,H=0,l='',N=0,R=0,mx=0,cur=0;for(let k=0;k<60*90&&t.s.mode==='fight';k++){N++;t.p.hp=t.p.max;t.b.hp=Math.max(t.b.hp,t.b.max*(k<2700?.8:.4));t.step(1/60);const s=t.p.st;if(s!==l){if(s==='blow')K++;if(s==='hurt')H++}if(s==='blow'){cur++;mx=Math.max(mx,cur)}else{cur=0;const r=t.b&&t.p.rig&&t.p.st==='move'?Math.abs(0):0}l=s}return `${t.b.def.name} ${N/60|0}秒 ダウン${K} のけぞり${H} 一番長いダウン${(mx/60).toFixed(2)}秒`}''',i)); g.close()
