# 100層の はじめの会話を見る: python3 intro_miru.py 出力
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image
T=[1.0,2.6,4.4,6.1];R=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=900,height=506));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:10,top:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch)
        g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.evaluate('async()=>{__t.hold(true);await __t.begin(9);__t.hold(true)}');t=0
        for q in T:
            n=round((q-t)*60);t=q;g.evaluate('n=>{for(let i=0;i<n;i++)__t.step(1/60);__t.draw()}',n);g.wait_for_timeout(600);R.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'));print(ch,q,g.evaluate('__t.s.mode'),g.inner_text('#in_t'),g.inner_text('#in_n'),g.inner_text('#in_l'))
        print('戦い開始まで',g.evaluate('()=>{let n=0;while(__t.s.mode==="intro"&&n<900){__t.step(1/60);n++}return n/60}')+t);g.close()
O=Image.new('RGB',(1800,2024//2))
for i,r in enumerate(R):O.paste(r.resize((450,253)) if 0 else r.resize((450,253)),((i%4)*450,(i//4)*253))
O=O.crop((0,0,1800,506));O.save(sys.argv[1])
