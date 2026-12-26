# Q・E の間に当たるか: 毎コマ攻撃を当ててみる
import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(ch,g.evaluate('''async()=>{const t=__t,O={};t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);for(const k of ['skA','skB','form']){t.p.hp=t.p.max;t.p.gauge=100;t.p.mp=100;t.p.cdA=t.p.cdB=0;t.p.inv=0;t.b.wait=99;t.b.axw=99;t.b.gen=null;t.b.hp=t.b.max;for(let i=0;i<40;i++)t.step(1/60);t.p.inv=0;t.press(k);const R={};let n=0;for(let i=0;i<420;i++){t.b.wait=99;t.b.axw=99;t.step(1/60);if(t.p.st!=='sp')break;n++;const iv=t.p.inv;const r=t.hurt(.01);R[r]=(R[r]||0)+1;if(r==='h')t.p.inv=0}O[k]=[(n/60).toFixed(1)+'秒',R];for(let i=0;i<200;i++){t.b.wait=99;t.b.axw=99;t.step(1/60)}}
          // Q の途中で倒れても固まらない
          t.p.hp=t.p.max;t.p.cdA=0;t.p.inv=0;t.press('skA');for(let i=0;i<12;i++)t.step(1/60);t.p.inv=0;t.hurt(9999);for(let i=0;i<120;i++)t.step(1/60);O.途中で倒れる=[t.p.st,t.s.mode];return O}''')); g.close()
