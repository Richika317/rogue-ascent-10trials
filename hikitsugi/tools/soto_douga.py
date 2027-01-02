# 店の外 → 扉 の動画(音つき): python3 soto_douga.py 出力.mp4 大きさ キャラ
import sys,os,shutil,subprocess
from playwright.sync_api import sync_playwright as P
O=sys.argv[1];W,H=(int(v) for v in sys.argv[2].split('x'));CH=sys.argv[3];D='/tmp/yy/sdg';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:3,top:3,best:[],cards:[100],gold:1240,diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#soft{display:none!important}#tfd{transition:none!important;opacity:0!important}')
    g.evaluate("()=>{__t.openShop(3)}");g.wait_for_function("!!__t.sO",timeout=60000);g.evaluate("__t.hold(true)");n=0
    for i in range(114):
        g.evaluate("()=>{const x=__t;if(x.sO){x.sotoStep(1/60);x.sotoStep(1/60)}x.rd()}");g.screenshot(path=f'{D}/{i:04d}.jpg',type='jpeg',quality=92,timeout=120000)
    b.close()
A='/home/claude/game/audio/'
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',D+'/%04d.jpg','-i',A+'bgm_shop.mp3','-i',A+'door.mp3','-i',A+'shopin.mp3','-filter_complex','[0:v]fade=t=in:st=0:d=0.4,fade=t=out:st=3.3:d=0.45:color=0xffdf9e[v];[1:a]volume=0.35[a];[2:a]adelay=1750:all=1[b];[3:a]volume=0.8,adelay=2250:all=1[c];[a][b][c]amix=inputs=3:normalize=0:duration=first,atrim=0:3.8[o]','-map','[v]','-map','[o]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-t','3.8',O],check=True);print(O,os.path.getsize(O)//1024,'KB')
