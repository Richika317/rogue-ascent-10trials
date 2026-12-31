# 髪と布の動きの 前(8130=公開版) | 今(8123): python3 nuno_film.py 出力.mp4 [キャラ,..]
import sys,subprocess,shutil,os
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
OUT=sys.argv[1];CH=(sys.argv[2] if len(sys.argv)>2 else 'elfin,astral').split(',')
# (名前, コマ数, {コマ:操作}, カメラの向き)
SC=[('立ち(そよ風)',70,{},150),('走る → 止まる',110,{4:'+KeyW',72:'-KeyW'},115),('ジャンプ → 着地',84,{6:'jump'},125),('回転(連続攻撃)',110,{4:'atk',20:'atk',40:'atk',60:'atk'},140),('スペシャル',72,{4:'skB'},150)]
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22)
def run(ch,port,D):
    shutil.rmtree(D,ignore_errors=True);os.makedirs(D);n=0
    with P() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=560,height=560));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:2,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch);g.goto(f'http://localhost:{port}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud{display:none!important}')
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.AN=150;window.__cv=(c,p,b)=>{const a=AN*Math.PI/180;c.position.set(p.pos.x+Math.sin(a)*2.5,p.pos.y*.75+1.15,p.pos.z+Math.cos(a)*2.5);c.lookAt(p.pos.x,p.pos.y*.75+.9,p.pos.z);return true};window.F=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.p.inv=9;t.p.hp=100;t.step(1/60)}}''')
        for nm,N,ev,an in SC:
            g.evaluate('a=>{AN=a;const p=__t.p;for(let k=0;k<110;k++)F();p.pos.set(0,0,-14);p.v.set(0,0,0);p.yaw=0;for(let k=0;k<70;k++)F()}',an)
            for f in range(N):
                e=ev.get(f)
                if e:
                    if e[0]=='+':g.keyboard.down(e[1:])
                    elif e[0]=='-':g.keyboard.up(e[1:])
                    else:g.evaluate('a=>__t.press(a)',e)
                g.evaluate('()=>{F();__t.draw()}')
                if f%2==0:g.screenshot(path=D+'/%04d.png'%n);n+=1
        b.close()
    return n
X='/tmp/_nf_'+CH[0];shutil.rmtree(X,ignore_errors=True);os.makedirs(X);k=0
for ch in CH:
    a=run(ch,8130,'/tmp/_n0'+ch);b_=run(ch,8123,'/tmp/_n1'+ch);i=0
    for nm,N,_,_ in SC:
        for f in range((N+1)//2):
            o=Image.new('RGB',(1124,560),'white');o.paste(Image.open('/tmp/_n0'+ch+'/%04d.png'%i),(0,0));o.paste(Image.open('/tmp/_n1'+ch+'/%04d.png'%i),(564,0));d=ImageDraw.Draw(o)
            for x,t in((12,'前  '+nm),(576,'今  '+nm)):d.text((x,10),t,'white',font=F,stroke_width=3,stroke_fill='black')
            o.save(X+'/%05d.png'%k);k+=1;i+=1
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',X+'/%05d.png','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',OUT]);print(k)
