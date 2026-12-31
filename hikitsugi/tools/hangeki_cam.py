# 反撃の時の カメラの動き(前 | 今): python3 hangeki_cam.py 出力.mp4 [前のmain.js]
import sys,base64,subprocess,os,shutil
from playwright.sync_api import sync_playwright as P
OUT,OLD=sys.argv[1],sys.argv[2]
def run(old,D):
    shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
    with P() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=640,height=400));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        if old:g.route('**/js/main.js*',lambda r:r.fulfill(body=open(old).read(),content_type='text/javascript'))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))");g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.b.gen=null;t.b.pos.set(0,0,-2.2);t.p.pos.set(0,0,2.2);t.p.yaw=Math.PI;for(let k=0;k<50;k++){t.b.gen=null;t.step(1/60);t.cam(1/60)}}''')
        L=[]
        for f in range(70):
            r=g.evaluate('''f=>{const t=__t;t.b.gen=null;t.b.frz=9;if(f===8){t.press('guard',1)}if(f===12){t.p.ctr=1;t.press('atk',1)}if(f===14){t.press('guard',0);t.press('atk',0)}t.step(1/60);t.camdt(1/60);t.step(1/60);t.camdt(1/60);t.rd();const c=t.cm.position,q=t.p.pos;return [t.p.st,Math.atan2(c.x-q.x,c.z-q.z)*57.3,Math.hypot(c.x-q.x,c.z-q.z)]}''',f);L.append(r);g.screenshot(path=D+'/%03d.png'%f)
        a=[x[1] for x in L];d=[x[2] for x in L];import numpy as np;u=np.unwrap(np.radians(a))*57.3;print('前' if old else '今','反撃のコマ',sum(x[0]=='ctr' for x in L),'向きの変わり(度)',round(float(u.max()-u.min()),1),'きょり',round(min(d),2),'〜',round(max(d),2));b.close()
run(OLD,'/tmp/_hc0');run(None,'/tmp/_hc1')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','/tmp/_hc0/%03d.png','-framerate','30','-i','/tmp/_hc1/%03d.png','-filter_complex','[0][1]hstack','-c:v','libx264','-crf','19','-pix_fmt','yuv420p',OUT])
