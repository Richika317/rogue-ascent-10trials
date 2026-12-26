from playwright.sync_api import sync_playwright as P
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
  for port in (8140,8123):
    c=b.new_context(viewport=dict(width=320,height=200)); c.add_init_script(path='/home/claude/mock.js'); G=[]
    for i in range(2):
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.goto(f'http://localhost:{port}/'); g.wait_for_function('window.__ready',timeout=120000); G.append(g); g.evaluate("t_mul.click()"); g.wait_for_function("!m_new.disabled",timeout=20000)
    H,J=G; H.evaluate("m_new.click()"); H.wait_for_function("!room.hidden"); J.wait_for_function("document.querySelector('#m_list button')",timeout=20000); J.evaluate("document.querySelector('#m_list button').click()"); J.wait_for_function("!room.hidden",timeout=20000); H.wait_for_timeout(1500); H.evaluate("rm_go.click()"); H.bring_to_front(); H.wait_for_function("__t.s.mode==='intro'",timeout=90000); H.evaluate("__t.skip()")
    H.evaluate("()=>{const t=__t;t.hold(true);for(let k=0;k<600&&t.s.mode!=='fight';k++)t.step(1/60)}"); H.wait_for_function("__t.net.al.size>0",timeout=20000)
    print({8140:'前',8123:'新'}[port],H.evaluate('''()=>{const t=__t;t.hold(true);const id=[...t.net.al.keys()][0],o=[];let was=0,sum=0;for(let k=0;k<60*60;k++){t.p.hp=t.p.max;t.p.inv=1;t.b.hp=t.b.max;t.b.post=t.b.pmax;if(k%60===0)t.net.G.event(id,false,'freeze',[5]);t.step(1/60);const f=t.b.frz>0?1:0;sum+=f/60;if(f!==was){o.push((f?'凍る':'とける')+(k/60).toFixed(0));was=f}}return['60秒のうち凍っていた秒',+sum.toFixed(1),o.join(' ')]}''')); c.close()
