# 顔アイコンの試験: python3 kao.py ポート
import sys,time
from playwright.sync_api import sync_playwright as P
from PIL import Image
port=sys.argv[1]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); W=Image.new('RGB',(6*240,2*240))
    for r,ch in enumerate(('astral','elfin')):
        g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto(f'http://localhost:{port}/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate("async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=='fight';k++)t.step(1/60);window.S=n=>{for(let k=0;k<n;k++){t.b.gen=null;t.b.wait=99;t.step(1/60)}t.draw()};S(30)}")
        def st(): return g.evaluate("()=>{const e=document.querySelector('#fc');return[(e.style.backgroundImage.match(/img\\/(\\w+)_/)||[])[1],[...e.classList].join(' ')]}")
        def ck(n,k,ok): v=st(); print('○' if ok(v) else '×',ch,n,v); g.wait_for_timeout(130); g.screenshot(path='/tmp/_k.png',clip=g.evaluate("()=>{const q=document.querySelector('#me').getBoundingClientRect();return{x:q.x,y:q.y,width:q.width,height:q.height}}")); W.paste(Image.open('/tmp/_k.png').convert('RGB').resize((236,236)),(k*240,r*240))
        ck('ふつう',0,lambda v:v==['fc',''])
        g.evaluate("()=>{const p=__t.p;p.inv=0;p.st='move';__t.hurt(20);S(1)}"); ck('ダメージ → つらい顔+ゆれ',1,lambda v:v[0]=='fc2' and 'hit' in v[1] and 'lo' not in v[1])
        g.wait_for_timeout(1000); g.evaluate("S(2)"); ck('0.9秒で ふつうに戻る',2,lambda v:v[0]=='fc')
        g.evaluate("()=>{const p=__t.p;p.hp=p.max*.45;S(1)}"); g.wait_for_timeout(1000); g.evaluate("S(1)"); g.wait_for_timeout(320); ck('半分以下 → つらい顔のまま 赤く点滅',3,lambda v:v[0]=='fc2' and 'lo' in v[1])
        g.evaluate("()=>{const p=__t.p;p.mp=100;p.st='move';p.air=false;p.pos.y=0;__t.press('heal');S(40)}"); ck('回復 → 喜び顔+はねる',4,lambda v:v[0]=='fcj' and 'jy' in v[1] and 'lo' not in v[1])
        g.wait_for_timeout(1800); g.evaluate("S(2)"); ck('1.6秒で ふつうに戻る',5,lambda v:v[0]=='fc' and 'lo' not in v[1])
        g.close()
    W.save('/home/claude/film/kao.png')
