# 3Dタイトル ⇔ 店 ⇔ 戦い の行き来(GPUのある機械と同じ道を通す)
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=640,height=360));E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and 'accounts' not in m.text and 'Failed to load' not in m.text else 0)
    g.add_init_script("globalThis.T3F=1;if(!localStorage.tounotou1)localStorage.setItem('tounotou1',JSON.stringify({floor:3,top:3,best:[],cards:[100],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.t3&&__t.t3.s.a>0',timeout=90000);g.add_style_tag(content='#soft{display:none!important}');g.wait_for_timeout(4000)
    def st(n): print(n,g.evaluate("()=>{const t=__t;return{mode:t.s.mode,t3:t.t3.on,子:t.S.children.length,物:(()=>{let n=0;t.S.traverse(()=>n++);return n})(),幕:document.getElementById('tfd').className,体:document.body.className,fov:+t.cm.fov.toFixed(1),p9:+t.cm.projectionMatrix.elements[9].toFixed(3),p8:+t.cm.projectionMatrix.elements[8].toFixed(3),剣:t.p.rig.k.nodes.weaponR.visible}}"),E)
    st('タイトル')
    for i in range(3):
        g.evaluate("document.getElementById('t_shop').click()");g.wait_for_function("__t.s.mode==='shop'",timeout=60000);g.wait_for_timeout(3000);st(f'店{i}');i==0 and g.screenshot(path='/tmp/yy/de1.png',timeout=120000)
        g.evaluate("document.getElementById('sh_out').click()");g.wait_for_function("__t.s.mode==='title'",timeout=60000);g.wait_for_timeout(7000);st(f'タイトルへ{i}');i==0 and g.screenshot(path='/tmp/yy/de2.png',timeout=120000)
    g.evaluate("__t.openShop(3)");g.wait_for_function("__t.s.mode==='shop'",timeout=60000);g.wait_for_timeout(1500);g.evaluate("document.getElementById('sh_out').click()");g.wait_for_function("__t.s.mode==='fight'||__t.s.mode==='intro'",timeout=120000);g.wait_for_timeout(4000);st('店から戦い');g.screenshot(path='/tmp/yy/de3.png',timeout=120000)
    g.set_viewport_size(dict(width=360,height=640));g.wait_for_timeout(1000);g.evaluate("__t.openShop(3)");g.wait_for_function("__t.s.mode==='shop'",timeout=60000);g.wait_for_timeout(1000);g.evaluate("document.getElementById('sh_out').click()");g.wait_for_function("__t.s.mode==='fight'||__t.s.mode==='intro'",timeout=120000);g.wait_for_timeout(4000);st('縦の店から戦い');b.close()
