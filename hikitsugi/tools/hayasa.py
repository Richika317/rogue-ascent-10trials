# 1コマ描く時間をくらべる(GPUなし・大きさは同じ): hayasa.py PORT boss
from playwright.sync_api import sync_playwright as P
import sys
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=960,height=540)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,diff:1,char:'astral',cards:[],best:[],q:1,tut:1}))")
    import time;t=time.time(); g.goto('http://localhost:%s/index.html'%sys.argv[1]); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    print(sys.argv[1],g.evaluate('''async(i)=>{await new Promise(r=>setTimeout(r,6000));const mb=performance.getEntriesByType('resource').reduce((s,e)=>s+(e.encodedBodySize||0),0)/1e6;const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const gl=document.getElementById('cv').getContext('webgl2'),px=new Uint8Array(4);const f=()=>{t.draw();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};for(let k=0;k<4;k++)f();let a=performance.now();for(let k=0;k<12;k++){t.step(1/60);f()}return{'1コマms':Math.round((performance.now()-a)/12),'最初の6秒の読みこみMB':+mb.toFixed(1)}}''',int(sys.argv[2])))
