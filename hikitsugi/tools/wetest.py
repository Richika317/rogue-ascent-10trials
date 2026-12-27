# ワールドエンド: ガード/回避/無敵/超必殺中でも 必ずHP1になり, 死なないか。体幹崩し・凍結で止まるか
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=300,height=200)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(ch,g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(9);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const O={};
          for(const [n,f] of [['ふつう',()=>{}],['無敵',()=>{t.p.inv=99}],['超必殺中',()=>{t.p.gauge=100;t.press('form')}],['スキル中',()=>{t.p.cdA=0;t.press('skA')}],['空中',()=>{t.press('jump')}],['HP1のとき',()=>{t.p.hp=1}]]){t.p.hp=t.p.max;t.p.sh=50;t.b.gen=null;t.b.wait=99;t.b.ax=[];t.b.axw=999;f();for(let i=0;i<12;i++)t.step(1/60);t.b.A.world();let low=1e9,st='';for(let i=0;i<60*11.5;i++){t.b.wait=99;t.b.axw=999;t.step(1/60);low=Math.min(low,t.p.hp)}O[n]=[+low.toFixed(1),t.p.st,t.s.mode,'MP'+Math.round(t.p.mp)]}
          // 途中で崩された時に 画面が元にもどるか
          t.b.inU=1;t.b.gen=(function*(){yield 99})();t.b.A.world();for(let i=0;i<120;i++)t.step(1/60);t.kill&&0;const h=document.getElementById('hud').className;return JSON.stringify([O,h])}''')); g.close()
