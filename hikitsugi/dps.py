from playwright.sync_api import sync_playwright as P
import json,sys
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=200,height=120)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(ch,g.evaluate('''async()=>{const t=__t,o={};t.hold(true);await t.begin(4);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);
        const rest=()=>{t.b.gen=null;t.b.wait=99;t.b.frz=0;t.b.broken=0;t.b.post=t.b.pmax;t.b.hp=t.b.max;t.p.inv=9;t.p.hp=t.p.max};
        const run=(sec,f)=>{t.s.cnt.dmg=0;const D0=t.s.cnt.dmg;for(let i=0;i<sec*60;i++){rest();if(t.p.st==='move'&&t.p.pos.distanceTo(t.b.pos)>t.b.radius+2.4){t.p.pos.set(t.b.pos.x,0,t.b.pos.z+t.b.radius+2.2);t.p.v.set(0,0,0)}f(i);t.step(1/60)}return Math.round((t.s.cnt.dmg-D0)/sec)};
        const cd=()=>{t.p.gauge=0;t.p.cdA=t.p.cdB=9};
        o['通常/秒']=run(20,i=>{cd();if(i%4===0)t.press('atk')});for(const[k,n]of[['skA','Q1回'],['skB','E1回'],['form','C1回']]){run(3,cd);t.p.formT=0;o[n]=6*run(6,i=>{if(i===0){t.p.cdA=t.p.cdB=0;t.p.gauge=100;t.press(k)}else cd()});t.p.formT=0}
        run(3,cd);o['全部使う/秒']=run(60,i=>{if(t.p.cdA<=0)t.press('skA');else if(t.p.cdB<=0)t.press('skB');else if(t.p.gauge>=100)t.press('form');else if(i%4===0)t.press('atk')});return JSON.stringify(o)}''')); g.close()
