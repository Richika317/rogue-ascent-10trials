from playwright.sync_api import sync_playwright as P
import sys
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']
U=f'http://localhost:{sys.argv[1]}/'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A); c=b.new_context(viewport=dict(width=640,height=360)); c.add_init_script(path='/home/claude/mock.js'); G=[]
    for i in range(2):
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.on('console',lambda m:m.type=='warning' and 'GL Driver' not in m.text and print('W',m.text[:200])); g.goto(U); g.wait_for_function('window.__ready',timeout=120000); G.append(g)
        if i: g.evaluate("document.querySelector('#chars [data-c=elfin]').click()")
        g.evaluate("t_mul.click()"); g.wait_for_function("!m_new.disabled",timeout=20000)
    H,J=G; H.evaluate("m_new.click()"); H.wait_for_function("!room.hidden"); J.wait_for_function("document.querySelector('#m_list button')",timeout=20000); J.evaluate("document.querySelector('#m_list button').click()"); J.wait_for_function("!room.hidden",timeout=20000); H.wait_for_timeout(1500); H.evaluate("rm_go.click()")
    H.bring_to_front(); H.wait_for_function("__t.s.mode==='intro'",timeout=90000)
    for k in range(40):
        for g in G: g.evaluate("()=>{__t.hold(true);for(let i=0;i<10;i++)__t.step(1/60)}")
        if H.evaluate("__t.s.mode")=='fight' and J.evaluate("__t.s.mode")=='fight': break
        H.wait_for_timeout(100)
    st=lambda n:(J.evaluate("n=>{for(let i=0;i<n;i++){__t.p.hp=__t.p.max;__t.p.inv=1;__t.step(1/60)}}",n),H.evaluate("n=>{for(let i=0;i<n;i++){__t.p.hp=__t.p.max;__t.p.inv=1;__t.b.gen=null;__t.b.wait=9;__t.cam(1);__t.step(1/60)}}",n),H.wait_for_timeout(70))
    from PIL import Image; import io
    ims=[]
    for who,A_,B_ in ((J,H,'エルフィン→部屋主の画面'),(H,J,'アストラル→仲間の画面')):
        for k,key in (('A','skA'),('B','skB'),('C','form')):
            h=A_.evaluate("__t.b.hp"); who.evaluate("k=>{__t.p.cdA=__t.p.cdB=0;__t.p.gauge=100;__t.press(k)}",key); m=0
            for f in range(46):
                st(3); a=A_.evaluate("()=>[...__t.net.al.values()].map(a=>a.sg?1:0)[0]"); m+=a
                if f==(dict(A=17,B=8,C=24)[k]): A_.bring_to_front(); A_.evaluate("__t.draw()"); ims.append(Image.open(io.BytesIO(A_.screenshot())).convert('RGB'))
            print(B_,k,'再生コマ',m,flush=True)
            for f in range(12): st(3)
    c=Image.new('RGB',(1920,720)); [c.paste(x,(i%3*640,i//3*360)) for i,x in enumerate(ims)]; c.save('/tmp/mel.png')
