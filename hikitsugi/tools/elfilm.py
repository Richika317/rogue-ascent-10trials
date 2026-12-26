# エルフィンの通常攻撃を撮る: elfilm.py 出力 (前後の移動キーも押したまま)
from playwright.sync_api import sync_playwright as P
import os,shutil,subprocess,sys
o='/tmp/elf';shutil.rmtree(o,ignore_errors=True);os.makedirs(o)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=1120,height=630)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,diff:1,char:'elfin',cards:[],best:[],q:1,tut:1}))")
    g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.P0=()=>{t.b.gen=null;t.b.wait=99;t.b.pos.set(0,0,-5);t.p.inv=1};for(let k=0;k<60;k++){P0();t.p.pos.set(0,0,5);t.step(1/60)}document.querySelectorAll('#intro,#hud').forEach(e=>e.style.display='none')}''')
    N=230;m=[]
    for f in range(N):
        if f==20: g.keyboard.down('KeyD')
        if f==100: g.keyboard.up('KeyD')
        r=g.evaluate('''f=>{const t=__t,x0=t.p.pos.x,z0=t.p.pos.z,at=t.p.st==='atk';for(let k=0;k<2;k++){P0();if(f>8&&f<86||f>140&&f<200){if(f===141&&!k)t.press('jump');if(f<86||f>147)t.press('atk')}t.step(1/60)}
          const mv=at&&t.p.st==='atk'?Math.hypot(t.p.pos.x-x0,t.p.pos.z-z0):0;const c=t.cm,P=t.p.pos;c.position.set(P.x+6.2,2.6,P.z+5.2);c.fov=46;c.lookAt(P.x*.6,1.7,-1.2);c.updateProjectionMatrix();c.updateMatrixWorld();t.rd();return mv}''',f); m.append(r); g.screenshot(path=f'{o}/{f:04d}.jpg',type='jpeg',quality=90)
    print('攻撃中に動いた一番大きい量',round(max(m),4))
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',o+'/%04d.jpg','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],check=True)
