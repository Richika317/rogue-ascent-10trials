# 3人で部屋を作り、戦闘・死亡・蘇生・中断・勝利・退出までを確かめる
import sys,json,time
from playwright.sync_api import sync_playwright as P
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
N=int(sys.argv[1]) if len(sys.argv)>1 else 3
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A); c=b.new_context(viewport=dict(width=1280,height=720)); c.add_init_script(path='mock.js'); G=[]
    for i in range(N):
        g=c.new_page(); g.on('pageerror',lambda e,i=i:print('ERR',i,str(e)[:300])); g.on('console',lambda m,i=i:m.type in('error','warning') and 'GL Driver' not in m.text and '404' not in m.text and print('CON',i,m.text[:200])); g.goto('http://localhost:'+(sys.argv[2] if len(sys.argv)>2 else '8123')+'/'); g.wait_for_function('window.__ready',timeout=120000); G.append(g)
    H=G[0]
    for i,g in enumerate(G):
        if i%2: g.evaluate("document.querySelector('#chars [data-c=elfin]').click()")
        g.evaluate("t_mul.click()"); g.wait_for_function("!m_new.disabled",timeout=20000); g.evaluate("n=>{m_name.value=n}",['ホスト','ゆい','たく','れん'][i%4])
    H.evaluate("m_new.click()"); H.wait_for_function("!room.hidden")
    for g in G[1:]: g.wait_for_function("document.querySelector('#m_list button')",timeout=20000); 
    G[1].bring_to_front(); G[1].screenshot(path='m_list.png')
    for g in G[1:]: g.evaluate("document.querySelector('#m_list button').click()"); g.wait_for_function("!room.hidden",timeout=20000)
    time.sleep(1.5); H.bring_to_front(); H.screenshot(path='m_room.png'); print([g.evaluate("rm_l.innerText.replace(/\\n+/g,' ')") for g in G])
    for g in G: g.evaluate("__t.hold(true)")
    H.evaluate("rm_go.click()")
    for g in G: g.wait_for_function("__t.s.mode=='intro'",timeout=120000)
    run="n=>{for(let i=0;i<n;i++)__t.step(1/30)}"
    def go(sec,f=None):
        for k in range(int(sec*10)):
            for g in G: g.evaluate(run,3)
            time.sleep(.07)
            if f and f(): return k/10
    go(5); st=lambda:[g.evaluate("[__t.s.mode,Math.round(__t.p.hp),Math.round(__t.b.hp),__t.b.max,+__t.b.pos.x.toFixed(1),+__t.b.pos.z.toFixed(1),__t.b.rig.name,__t.net.al.size,__t.p.st]") for g in G]
    print('開始',st())
    for g in G: g.evaluate("__t.bot(.95)")
    go(6); print('14秒',st()); 
    for i,g in enumerate(G[:2]): g.bring_to_front(); g.evaluate("__t.cam(60);__t.draw()"); g.screenshot(path=f'm_f{i}.png')
    # 2人目を倒し, 部屋主が蘇生
    for g in G: g.evaluate("__t.bot(0);")
    for g in G: g.evaluate("__t.nobot()")
    G[1].evaluate("__t.p.inv=0;__t.p.hp=0;__t.kill()"); go(.8); print('倒れた',st())
    H.evaluate("()=>{const a=[...__t.net.al.values()].find(a=>a.dead);__t.p.pos.set(a.pos.x+1,0,a.pos.z);__t.p.inv=99}"); go(.3); print('ボタン',H.evaluate("[!rev.hidden,rev.innerText]")); H.evaluate("__t.press('rev')"); go(2); print('蘇生中',H.evaluate("[__t.p.st,__t.p.rig.name,revb.innerText]"),G[1].evaluate("revb.innerText"))
    H.bring_to_front(); H.evaluate("__t.cam(60);__t.draw()"); H.screenshot(path='m_rev.png')
    G[1].bring_to_front(); G[1].evaluate('__t.cam(60);__t.draw()'); G[1].screenshot(path='m_down.png')
