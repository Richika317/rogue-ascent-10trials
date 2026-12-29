# 大技C の動画: python3 cfilm.py キャラ → film/cc/0/*.jpg
import os,shutil,sys
CH=sys.argv[1] if len(sys.argv)>1 else 'elfin'
from playwright.sync_api import sync_playwright as P
D='/home/claude/film/cc/0'; shutil.rmtree('/home/claude/film/cc',ignore_errors=True); os.makedirs(D); n=0
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+CH+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.add_style_tag(content='.num{animation-duration:4s!important}#fcut.on,#fcut.on *{animation-duration:6s!important}')
    g.evaluate("""async()=>{const t=__t;t.hold(true);await t.begin(8);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.Q=(n,h)=>{const b=t.b,p=t.p;for(let k=0;k<n;k++){b.axw=99;b.ax=[];p.inv=9;if(p.st!=='sp'){b.gen=null;b.wait=99;if(h!==undefined)b.pos.set(0,h,0)}t.step(1/60);t.cam(1)}}}""")
    if 1:
        g.evaluate("()=>{const t=__t,b=t.b,p=t.p;b.stun=0;b.hp=b.max;b.post=b.pmax=1e6;p.st='move';p.v.set(0,0,0);p.pos.set(1,0,10);Q(50,0);p.gauge=100;p.formT=0;t.press('form');window.D0=t.s.cnt.dmg}"); e=0
        while e<14 and n<900:
            g.evaluate("()=>{Q(2);__t.draw()}"); g.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=88); n+=1
            if g.evaluate("__t.p.st!=='sp'"): e+=1
    print('ダメージ',g.evaluate('__t.s.cnt.dmg-D0'),'高さ',g.evaluate('__t.p.pos.y'),'変身',g.evaluate('__t.p.formT>0'))
print(n)
