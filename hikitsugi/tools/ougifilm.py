# 奥義の動画: ougifilm.py ボス番号 [始め秒 終わり秒] -> film/ougi_N.mp4 (15コマ/秒で撮り 30で書き出し なし)
import sys,os,shutil,subprocess,time
from playwright.sync_api import sync_playwright as P
i=int(sys.argv[1]); A=float(sys.argv[2]) if len(sys.argv)>2 else 0; Z=float(sys.argv[3]) if len(sys.argv)>3 else 99
D=f'/tmp/of{i}'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%('elfin' if i%2 else 'astral')); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async([i,A])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let q=0;q<600&&t.s.mode!=="fight";q++)t.step(1/60);t.bot(.95);window.E=0;const an=()=>document.getAnimations().forEach(a=>{a.pause();if(!a._z){a._z=1;a._t=0}a._t+=1000/60;a.currentTime=a._t});window.go=()=>{const b=t.b;t.p.hp=t.p.max;t.p.gauge=0;b.hp=b.max;b.post=b.pmax;b.axw=99;b.ax=[];if(!window.G){G=1;b.pos.set(0,0,-4);t.p.pos.set(0,0,7);b.ultK=2;b.ultL=2;b.inU=1;const g0=b.def.ults[2](b.A);b.gen=(function*(){yield* g0;E=1;yield 99})();b.wait=0}t.step(1/60);t.cam(1);an()};for(let n=0;n<A*60;n++)go()}''',[i,A])
    n=0
    while n<(Z-A)*20:
        e=g.evaluate('()=>{for(let q=0;q<3&&!E;q++)go();__t.draw();return E}')
        if e: break
        g.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=82); n+=1
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','20','-i',D+'/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p',f'/home/claude/film/ougi_{i}.mp4']); print(i,n,'コマ')
