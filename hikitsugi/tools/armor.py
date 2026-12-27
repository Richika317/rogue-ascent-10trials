# Q・E = スーパーアーマー(ダメージ半分・のけぞらない) / 超必殺 = 無敵 を測る
import json
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','tempesta','elfin','iya'):
        g=b.new_page(viewport=dict(width=500,height=300)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        r=g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const o={};
          const calm=()=>{const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];b.hp=b.max};for(let i=0;i<60;i++){calm();t.step(1/60)}
          const one=(key,setup)=>{t.p.hp=t.p.max;t.p.sh=0;t.p.gp=0;setup&&setup();if(key)t.press(key);for(let i=0;i<14;i++){calm();t.step(1/60)}t.p.gp=0;t.p.inv=key==='form'?0:0;const st0=t.p.st,k=t.p.sp1,h=t.p.hp,ret=t.hurt(20),d=+(h-t.p.hp).toFixed(1),st1=t.p.st;let hits=0,n=0,left=0;while((t.p.st==='sp'||t.p.st==='form')&&n++<600){calm();t.p.inv=0;t.p.gp=0;t.p.hp=t.p.max;const a=t.p.hp;t.hurt(5);if(t.p.hp<a)hits++;t.step(1/60)}t.p.hp=t.p.max;for(let i=0;i<120;i++){calm();t.step(1/60)}return[st0+(k||''),ret,'減ったHP '+d,'後の状態 '+st1,'途中で当たった回数 '+hits+'/'+n]};
          o['ふつう']=one(null);o.Q=one('skA',()=>t.p.cdA=0);o.E=one('skB',()=>t.p.cdB=0);o['超必殺']=one('form',()=>{t.p.gauge=100;t.p.formT=0});return o}''')
        print(ch); [print('  ',k,v) for k,v in r.items()]; g.close()
