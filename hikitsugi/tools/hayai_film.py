# 走りを実際の速さ(60コマ/秒)で: 左=今の公開版(8130) 右=作業版(8123), 上=横 下=前: python3 hayai_film.py キャラ 出力.mp4
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
import sys,io,os,shutil,subprocess
CH,OUT=sys.argv[1],sys.argv[2];N=104;S={};o='/tmp/hy_'+CH;shutil.rmtree(o,ignore_errors=True);os.makedirs(o)
src=open('/home/claude/hashiri_view.py').read();JS=src[src.index("g.evaluate('''")+14:src.index("''')")]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for port in(8130,8123):
        g=b.new_page(viewport=dict(width=480,height=440));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
        g.goto(f'http://localhost:{port}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}');g.evaluate(JS)
        g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<8;i++)F();__t.p.pos.set(0,0,-20);for(let i=0;i<50;i++)F()}')
        for f in range(N):
            g.evaluate('()=>F()')
            for a in(90,20): g.evaluate('(a)=>{A=a*Math.PI/180;__t.cam(1);__t.draw()}',a);S[port,a,f]=Image.open(io.BytesIO(g.screenshot())).convert('RGB')
        g.close()
    b.close()
ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',24)
for f in range(N):
    im=Image.new('RGB',(960,880));d=ImageDraw.Draw(im)
    for i,(port,n) in enumerate(((8130,'前（今の公開版）'),(8123,'後（作業版）'))):
        for j,a in enumerate((90,20)): im.paste(S[port,a,f],(480*i,440*j))
        d.text((480*i+12,8),n,font=ft,fill='white',stroke_width=3,stroke_fill='black')
    d.text((12,840),'実際の速さ',font=ft,fill='white',stroke_width=3,stroke_fill='black');im.save(f'{o}/{f:04d}.jpg',quality=92)
subprocess.run(['ffmpeg','-y','-loglevel','error','-stream_loop','3','-framerate','60','-i',f'{o}/%04d.jpg','-pix_fmt','yuv420p','-crf','20',OUT])
W=Image.new('RGB',(960*2,880));[W.paste(Image.open(f'{o}/{f:04d}.jpg'),(960*i,0)) for i,f in enumerate((30,38))];W.resize((1440,660)).save(f'/tmp/hy_{CH}.png')
