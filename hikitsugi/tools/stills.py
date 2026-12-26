# 戦闘中の静止画: python3 stills.py ボス番号 出力 ポーズ... (h は主人公が被弾)
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
i=int(sys.argv[1]); out=sys.argv[2]; L=sys.argv[3:]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=900,height=520)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60)}''',i); F=[]
    for n in L:
        g.evaluate('''n=>{const t=__t,b=t.b,p=t.p;b.wait=99;b.gen=null;p.pos.set(0,0,b.radius+2.6);b.pos.set(0,0,0);b.yaw=.35;p.yaw=Math.PI;p.inv=0;if(n==='h'){b.rig.pose('s1',99);for(let k=0;k<20;k++)t.step(1/60);p.inv=0;t.hurt(12);for(let k=0;k<16;k++)t.step(1/60)}else{b.rig.pose(n,20);for(let k=0;k<30;k++){b.yaw=.35;t.step(1/60)}}t.cam(40);t.draw()}''',n); g.screenshot(path='/tmp/_s.png'); F.append(Image.open('/tmp/_s.png').convert('RGB').copy())
c=Image.new('RGB',(900*3,520*((len(F)+2)//3)))
for k,f in enumerate(F): c.paste(f,(900*(k%3),520*(k//3)))
c.resize((c.width*2//3,c.height*2//3)).save(out)
