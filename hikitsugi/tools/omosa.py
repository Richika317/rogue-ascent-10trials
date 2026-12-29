# 技の重さ: 1コマに描く物の数(最大・平均)と三角の数: python3 omosa.py ポート
import sys
from playwright.sync_api import sync_playwright as P
port=sys.argv[1]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=320,height=180)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}));const G=WebGL2RenderingContext.prototype;window.DC=0;window.TR=0;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=G[k];G[k]=function(...a){DC++;TR+=(k.includes('Elements')?a[1]:a[2])/3*(k.includes('Inst')?a[a.length-1]:1);return f.apply(this,a)}}"); g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        for k in ('form','F:swing','F:air','F:rush','F:ult'):
            r=g.evaluate("""async k=>{const t=__t;if(!window.BG){t.hold(true);await t.begin(8);t.hold(true);t.skip();for(let i=0;i<600&&t.s.mode!=="fight";i++)t.step(1/60);window.BG=1}const b=t.b,p=t.p;const Q=n=>{for(let i=0;i<n;i++){b.axw=99;b.ax=[];p.inv=9;if(p.st!=='sp'){b.gen=null;b.wait=99;b.pos.set(0,0,0)}t.step(1/60);t.cam(1)}};b.stun=0;b.hp=b.max;b.post=b.pmax=1e6;p.st='move';p.pos.set(1,0,10);p.formT=0;Q(80);DC=TR=0;t.draw();const d0=DC,t0=TR;if(k==='form'){p.gauge=100;t.press('form')}else{b.fateT=1;b.fateK=k.slice(2);t.press('fate')}Q(1);let M=0,S=0,n=0,X=0;while(p.st==='sp'&&n<140){Q(3);DC=TR=0;t.draw();M=Math.max(M,DC);S+=DC;X=Math.max(X,TR);n++}return [k,'ふだん',d0,'最大',M,'平均',Math.round(S/n),'三角 最大(万)',+(X/1e4).toFixed(0),'ふだん',+(t0/1e4).toFixed(0)].join(' ')}""",k); print(ch,r)
        g.close()
