# 3Dタイトルの動画: python3 t3_douga.py 場面 出力フォルダ 秒 大きさ [gate秒]  コマを PNG で出す
import sys,os
from playwright.sync_api import sync_playwright as P
n=int(sys.argv[1]);D=sys.argv[2];SEC=float(sys.argv[3]);W,H=(int(v) for v in sys.argv[4].split('x'));G=float(sys.argv[5]) if len(sys.argv)>5 else 0;FPS=20;os.makedirs(D,exist_ok=True)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("globalThis.T3F=1;localStorage.setItem('tounotou1',JSON.stringify({floor:2,top:2,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html'+('?gate' if G else ''));g.wait_for_function('window.__t&&__t.t3&&__t.t3.s.a>0',timeout=120000);g.add_style_tag(content='#soft{display:none!important}#tfd{transition:none!important;opacity:0!important}#start b{animation:none!important}')
    g.evaluate("async(n)=>{const t=__t;t.hold(true);t.t3.hold=true;await new Promise(r=>setTimeout(r,7000));await t.t3.go(n);for(const a of document.getAnimations())a.cancel()}",n)
    T=[13,11,10,11,8,10,12][n];N=int(SEC*FPS);rate=1 if G else max(1,T*.97/SEC*.62)   # 短く見せるため 少し早回しはしない: カメラの進みは 時間どおり
    for i in range(N):
        if G and i==int(G*FPS): g.evaluate("()=>{document.body.classList.remove('gate');window.sE=document.getElementById('start');sE.style.transition='none'}")
        k=max(0,i/FPS-G) if G else 9
        g.evaluate("([k,G])=>{if(G){const e=window.sE;if(e&&e.isConnected){e.style.opacity=Math.max(0,1-k/.6);if(k>.7)e.remove()}const t=document.querySelector('.tin'),q=Math.min(1,Math.max(0,(k-.25)/.8)),z=1-(1-q)**3;t.style.transition='none';if(!document.body.classList.contains('gate')){t.style.opacity=z;t.style.transform=`translateX(${-40*(1-z)}px)`}}__t.t3.tick(1/20);__t.rd()}",[k,1 if G else 0])
        g.screenshot(path=f'{D}/{i:04d}.jpg',type='jpeg',quality=93,timeout=120000)
    b.close()
