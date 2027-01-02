# 店を撮る: python3 mise_toru.py 出力.png [大きさ] [港] [窓(順に; 区切り)] [キャラ]  窓: none / c0 / a0 / e / b / h / u / buyc0 / buya0
import sys,io
from playwright.sync_api import sync_playwright as P
a=sys.argv+['']*6;O=a[1];W,H=(int(v) for v in (a[2] or '1280x720').split('x'));PORT=a[3] or '8123';D=(a[4] or 'none').split(';');CH=a[5] or 'astral'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:500]));g.on('console',lambda m:print('C',m.text[:500]) if m.type=='error' and 'accounts' not in m.text and 'Failed to load' not in m.text else 0)
    g.add_init_script("globalThis.SOTO0=1");g.add_init_script("""let q=77;if(!location.search.includes('rnd'))Math.random=()=>(q=(q*16807)%%2147483647)/2147483647;if(!localStorage.tounotou1)localStorage.setItem('tounotou1',JSON.stringify({floor:3,top:3,best:[],cards:[100,107,109],lv:{rai:1},gold:1240,acc:['hp1','ring1'],eq:{n:'hp1',r:null},diff:1,char:'%s',vs:0,vb:0,tut:1}))"""%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#soft{display:none!important}*{animation-duration:.01s!important;animation-delay:0s!important;transition:none!important}#tfd{opacity:0!important}')
    g.evaluate("async()=>{const t=__t;t.hold(true);await t.openShop(t.save.floor);for(let i=0;i<200;i++)t.shopStep(1/60);for(let i=0;i<150;i++)t.shop.tick(1/60);t.rd()}")
    for n,d in enumerate(D):
        if d!='none': g.evaluate("""async(d)=>{const t=__t,$=i=>document.getElementById(i);$('sh_dlg').hidden||document.querySelector('#sh_dlg [data-do=no]').click();const q=d.replace('buy','');document.querySelector(`#sh_body [data-t="${q[0]}"]${q[1]?`[data-i="${q[1]}"]`:''}`).click();if(d.startsWith('buy')){document.querySelector('#sh_dlg [data-do=ok]').click();for(let i=0;i<70;i++){t.shopStep(1/60);await new Promise(r=>setTimeout(r,14))}}else for(let i=0;i<20;i++)t.shopStep(1/60);t.rd()}""",d)
        g.wait_for_timeout(500);g.screenshot(path=O.replace('.png',f'_{n}.png'),timeout=120000)
    b.close()
