from playwright.sync_api import sync_playwright as P
import re
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
CNT='''()=>{let n=0;__t.p.rig.k.root.traverse(o=>{if(o.isSkinnedMesh)n++});return n}'''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
    for port in (8140,8123):
        g=b.new_page(viewport=dict(width=500,height=300)); L=[]; g.route(re.compile('elfin_(shout|hurt|blink|battle).png'),lambda r:L.append(r)); g.goto(f'http://localhost:{port}/'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        C="document.querySelector('#chars [data-c=elfin]').click()"; g.evaluate(C); g.wait_for_timeout(5000); n1=len(L); g.evaluate(C); g.wait_for_timeout(2500)
        for r in L[n1:]+L[:n1]: r.continue_(); g.wait_for_timeout(250)
        g.wait_for_timeout(1500); g.evaluate("__t.begin(0)"); print({8140:'前',8123:'新'}[port],'絵の要求',n1,len(L),'自分の体の部品',g.evaluate(CNT)); g.close()
    # 凍結
    g=b.new_page(viewport=dict(width=500,height=300)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,diff:0,char:'elfin',cards:[],best:[],tut:1}))"); g.goto('http://localhost:8123/'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    print('凍結',g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const o=[];let was=0;for(let k=0;k<60*48;k++){t.p.hp=t.p.max;t.p.inv=1;t.p.mp=100;t.p.cdA=t.p.cdB=0;t.p.pos.set(0,0,8);t.b.post=t.b.pmax;t.b.hp=t.b.max;if(k%20===0&&t.p.st==='move'){t.press('skA')}t.step(1/60);const f=t.b.frz>0?1:0;if(f!==was){o.push((f?'凍る':'とける')+(k/60).toFixed(1));was=f}}return o}'''))
