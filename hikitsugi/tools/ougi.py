# 奥義を実際のカメラで見る: ougi.py ボス番号 大技番号(0-2) OUT [コマ数]   主人公は場の中を走り続ける
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
i,k,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; N=int(sys.argv[4]) if len(sys.argv)>4 else 20; A0,A1=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (0,0) # SKIP: 見る秒の範囲
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:600]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    J='''async([i,k,DRY])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let q=0;q<600&&t.s.mode!=="fight";q++)t.step(1/60);t.bot(.9);window.E=0;window.go=()=>{const b=t.b;t.p.hp=t.p.max;b.hp=b.max;b.post=b.pmax;b.axw=99;b.ax=[];if(!window.G){G=1;b.pos.set(0,0,-4);t.p.pos.set(0,0,7);b.ultK=k;b.inU=1;const g0=b.def.ults[k](b.A);b.gen=(function*(){yield* g0;E=1;yield 99})();b.wait=0}t.step(1/60);t.cam(1)};let n=0;if(DRY){while(!E&&n<6000){go();n++}return n}return 0}'''
    n=g.evaluate(J,[i,k,1]); g.reload(); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.evaluate(J,[i,k,0]); step=max(1,(int((A1-A0)*60) if A1 else n)//N); print(i,k,'長さ',round(n/60,1),'秒')
    if A0: g.evaluate('n=>{for(let q=0;q<n&&!E;q++)go()}',int(A0*60))
    C=Image.new('RGB',(480*5,270*((N+4)//5)))
    for j in range(N):
        g.evaluate('n=>{for(let q=0;q<n&&!E;q++)go();__t.draw()}',step); C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((480,270)),(j%5*480,j//5*270))
    C.save(out)
