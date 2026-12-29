# ボスの歩きの前(8130)と後(8123)を上下にならべる: python3 bossaruki.py 出力.mp4 番号,…
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
import sys,os,shutil,subprocess
OUT=sys.argv[1];IDS=[int(x) for x in sys.argv[2].split(',')];o='/tmp/bar';shutil.rmtree(o,ignore_errors=True);os.makedirs(o);S={};NM={};N=90
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for port in(8130,8123):
        for lv in IDS:
            g=b.new_page(viewport=dict(width=400,height=400));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
            g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
            g.goto(f'http://localhost:{port}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
            NM[lv]=g.evaluate('''async(lv)=>{const t=__t;t.hold(true);await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const b=t.b,p=t.p;b.pos.set(0,0,-15);
            window.F=()=>{b.gen=null;b.wait=99;b.axw=99;b.ax=[];b.nextUlt=false;b.ultT=0;p.inv=9;p.pos.set(0,0,b.pos.z+b.radius+9.3);p.v.set(0,0,0);b.yaw=0;t.step(1/60)};window.__cv=(cam)=>{const h=b.h;cam.position.set(h*2.1,h*.45,b.pos.z+h*.35);cam.fov=36;cam.updateProjectionMatrix();cam.lookAt(0,h*.42,b.pos.z);return true};for(let i=0;i<60;i++)F();return b.def.name}''',lv)
            L=[]
            for f in range(N): g.evaluate('()=>{F();__t.cam(1);__t.draw()}');g.screenshot(path='/tmp/_ba.png');L.append(Image.open('/tmp/_ba.png').convert('RGB').copy())
            S[port,lv]=L;g.close()
    b.close()
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
for f in range(N):
    im=Image.new('RGB',(400*len(IDS),800));d=ImageDraw.Draw(im)
    for i,lv in enumerate(IDS):
        for j,(port,n) in enumerate(((8130,'前'),(8123,'後'))): im.paste(S[port,lv][f],(400*i,400*j));d.text((400*i+10,400*j+8),NM[lv]+' '+n,font=ft,fill='white',stroke_width=3,stroke_fill='black')
    im.save(f'{o}/{f:04d}.jpg',quality=90)
    if f==30: im.save('/tmp/bar_k.jpg')
subprocess.run(['ffmpeg','-y','-loglevel','error','-stream_loop','1','-framerate','24','-i',f'{o}/%04d.jpg','-pix_fmt','yuv420p','-crf','21',OUT])
