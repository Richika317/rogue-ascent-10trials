# マルチ: 1人だけ読みこみが遅いとき全員が待つか / 読みこみ中にキャラを変えてすぐ始めても自分が映るか : matsu.py PORT
import sys,time
from playwright.sync_api import sync_playwright as P
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
U='http://localhost:%s/'%sys.argv[1]
CNT='''()=>{const f=r=>{let n=0;r.traverse(o=>{if(o.isSkinnedMesh)n++});return n};const t=__t;let S=t.p.rig.k.root,top=S;while(top.parent)top=top.parent;return{mode:t.s.mode,'自分の部品':f(S),'画面にいる':top.type==='Scene','仲間':t.net?[...t.net.al.values()].map(a=>a.k?f(a.k.root):0):[]}}'''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
    import re
    for wait in (300,1500,3000,5000):   # 顔の絵だけ遅い → その間に始める
        g=b.new_page(viewport=dict(width=500,height=300)); L=[]; g.route(re.compile('elfin_(shout|hurt|blink|battle).png'),lambda r:L.append(r)); g.goto(U); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate("document.querySelector('#chars [data-c=elfin]').click()"); g.wait_for_timeout(wait); g.evaluate("__t.save.char='elfin';window.B=__t.begin(0);0"); g.wait_for_timeout(2500)
        for r in list(L): r.continue_()
        g.unroute(re.compile('elfin_(shout|hurt|blink|battle).png')); g.evaluate("B"); print('読みこみ中',wait,'ms後に開始',g.evaluate(CNT)); g.close()
    c=b.new_context(viewport=dict(width=640,height=360)); c.add_init_script(path='mock.js'); G=[]
    for i in range(3):
        g=c.new_page(); g.on('pageerror',lambda e,i=i:print('ERR',i,str(e)[:300]))
        if i==2:
            def slow(r): 
                if T.get('t0') is None: r.continue_(); return
                H_.append(r)
            H_=[];T={}
            g.route('**/models/golem.glb',lambda r:H_.append(r))
        g.goto(U); g.wait_for_function('window.__ready',timeout=120000); G.append(g)
    for i,g in enumerate(G): 
        g.evaluate("t_mul.click()"); g.wait_for_function("!m_new.disabled",timeout=20000); g.evaluate("n=>{m_name.value=n}",['ホスト','ゆい','たく'][i])
    H=G[0]; H.evaluate("m_new.click()"); H.wait_for_function("!room.hidden")
    for g in G[1:]: g.wait_for_function("document.querySelector('#m_list button')",timeout=20000); g.evaluate("document.querySelector('#m_list button').click()"); g.wait_for_function("!room.hidden",timeout=20000)
    H.wait_for_timeout(1500); H.evaluate("rm_go.click()"); t=time.time()
    for k in range(5):
        G[2].wait_for_timeout(9000); print(round(time.time()-t),'秒',[g.evaluate("[__t.s.mode,loadt.textContent,ld_go.hidden]") for g in G])
    print('たくの読みこみを再開',len(H_)); [r.continue_() for r in H_]; G[2].wait_for_timeout(6000)
    for g in G: g.wait_for_function("__t.s.mode!=='load'",timeout=60000)
    G[0].wait_for_timeout(3000)
    for g in G: print(g.evaluate(CNT))
