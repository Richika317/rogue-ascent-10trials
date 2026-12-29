# 走りを真横から撮って 前(左)と後(右)をならべる(3分の1の速さ): python3 runfilm.py キャラ 出力.mp4 [前のPORT 後のPORT]
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
import os,shutil,subprocess,sys
CH,OUT=sys.argv[1],sys.argv[2]; PORTS=['0','1','2']; o='/tmp/runf_'+CH;shutil.rmtree(o,ignore_errors=True);os.makedirs(o); S={}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for port in PORTS:
        g=b.new_page(viewport=dict(width=480,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.add_init_script('globalThis.ASHI='+port)
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
        g.goto(f'http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);
        window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.step(1/60)};window.__cv=(cam,p)=>{cam.position.set(p.pos.x+3.6,.75,p.pos.z);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(p.pos.x,.72,p.pos.z);return true};t.p.pos.set(0,0,0);for(let k=0;k<40;k++)F();document.querySelectorAll('#hud,.hud').forEach(e=>e.style.display='none')}''')
        g.keyboard.down('KeyW'); g.evaluate('()=>{const p=__t.p;for(let i=0;i<12;i++)F();const l=Math.hypot(p.v.x,p.v.z);p.pos.set(-p.v.x/l*20,0,-p.v.z/l*20);for(let i=0;i<50;i++)F()}')
        L=[]
        for f in range(78):
            g.evaluate('()=>{F();__t.cam(1);__t.draw()}'); g.screenshot(path='/tmp/_r_'+CH+'.png'); L.append(Image.open('/tmp/_r_'+CH+'.png').convert('RGB'))
        g.keyboard.up('KeyW'); S[port]=L; g.close()
    b.close()
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',26) if os.path.exists('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc') else ImageFont.load_default()
for f in range(78):
    im=Image.new('RGB',(1440,540)); d=ImageDraw.Draw(im)
    for i,(k,n) in enumerate(zip(PORTS,['ウ: 今のまま','ア: 足を床に止める','イ: 接地を短く'])): im.paste(S[k][f],(480*i,0)); d.text((480*i+14,12),n,font=ft,fill='white',stroke_width=3,stroke_fill='black')
    d.text((14,490),'3分の1の速さ',font=ft,fill='white',stroke_width=3,stroke_fill='black'); im.save(f'{o}/{f:04d}.jpg',quality=92)
subprocess.run(['ffmpeg','-y','-loglevel','error','-stream_loop','2','-framerate','20','-i',f'{o}/%04d.jpg','-pix_fmt','yuv420p','-crf','20',OUT])
K=Image.new('RGB',(1440,540*4))
for i,f in enumerate((4,10,16,22)): K.paste(Image.open(f'{o}/{f:04d}.jpg'),(0,540*i))
K.resize((960,1440)).save(f'/tmp/aiu_{CH}.jpg')
