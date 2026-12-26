# 戦闘の重さ: 1コマの計算時間と部品の数: omosa.py PORT ボス
import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in map(int,sys.argv[2:]):
        g=b.new_page(viewport=dict(width=200,height=120)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(sys.argv[1],i,g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);let S=t.b.g;while(S.parent)S=S.parent;let T=0,m=0,M=0,c=0,w=0;for(let k=0;k<60*30;k++){t.p.hp=t.p.max;t.p.inv=1;t.b.hp=t.b.max*.8;const a=performance.now();t.step(1/60);const d=performance.now()-a;T+=d;w=Math.max(w,d);if(k%30===0){let n=0;S.traverseVisible(o=>{if(o.isMesh||o.isPoints)n++});m+=n;c++;M=Math.max(M,n)}}return {計算ms平均:+(T/1800).toFixed(2),最大ms:+w.toFixed(1),部品平均:Math.round(m/c),部品最大:M}}''',i)); g.close()
