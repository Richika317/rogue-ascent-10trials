import sys,json
from playwright.sync_api import sync_playwright
ch=sys.argv[1]; bosses=[int(x) for x in sys.argv[2].split(',')]; sec=int(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':960,'height':540}); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0}))"%ch)
    g.goto('http://localhost:8123/'); g.wait_for_function("window.__t&&__t.s.mode==='title'",timeout=90000)
    for i in bosses:
        r=g.evaluate("""async([i,sec])=>{const t=__t;t.hold(true);await t.begin(i);t.skip();for(let k=0;k<60;k++)t.step(1/60);t.bot(.85);const o=Math.random;let r=t.run(sec);return JSON.stringify([i,r.mode,Math.round(r.hp),Math.round(r.bhp/r.max*100),r.cnt,t.err])}""",[i,sec]); print(r)
