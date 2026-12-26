# エルフィンの大技を、ふだんのゲームのカメラで撮る: flfilm.py 出力
from playwright.sync_api import sync_playwright as P
import os,shutil,subprocess,sys
o='/tmp/asf';shutil.rmtree(o,ignore_errors=True);os.makedirs(o)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=1120,height=630)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,diff:1,char:'astral',cards:[],best:[],q:1,tut:1}))")
    g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.P0=()=>{t.b.gen=null;t.b.wait=99;t.b.pos.set(0,0,-5);t.p.inv=1};for(let k=0;k<60;k++){P0();t.p.pos.set(0,0,6);t.step(1/60);t.cam(1)}t.p.gauge=100;t.b.hp=t.b.max}''')
    for f in range(130):
        g.evaluate('''f=>{const t=__t;for(let k=0;k<2;k++){P0();if(f===6)t.press('form');t.step(1/60);t.cam(1)}t.draw()}''',f); g.screenshot(path=f'{o}/{f:04d}.jpg',type='jpeg',quality=90)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',o+'/%04d.jpg','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],check=True)
