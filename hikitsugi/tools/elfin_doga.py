# エルフィンの見くらべ動画(左=公開中 右=今回): python3 elfin_doga.py 出力.mp4
import sys,io,subprocess
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
S=640;V={}
def toru(PORT):
    R=[]
    with P() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'elfin',vs:0,vb:0,tut:1}))")
        g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop,#hurt{display:none!important}')
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;window.BR=t.b.rig.k?.root;window.FA=2.75;window.CA=0;
        window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<100;i++)G();
        window.__cv=(cam,q)=>{t.p.rig.k.root.parent.visible=true;const a=(window.FX?0:q.yaw)+CA,F=FA;cam.position.set(q.pos.x+Math.sin(a)*F,1.15,q.pos.z+Math.cos(a)*F);cam.fov=34;cam.near=.03;cam.updateProjectionMatrix();cam.lookAt(q.pos.x,.80,q.pos.z);if(window.BR)BR.visible=false;return true}}''')
        def ko(n,ca,fa=2.75,key=None):
            for i in range(n):
                if key and i in key:g.evaluate("k=>__t.press(k)",key[i])
                g.evaluate('([a,f])=>{CA=a;FA=f;G();G();__t.draw()}',[ca(i/n),fa]);R.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=93))).convert('RGB'))
        ko(150,lambda t:t*6.2832);g.keyboard.down('KeyW');ko(75,lambda t:1.9+t*2.4,3.1);g.keyboard.up('KeyW');ko(12,lambda t:4.3-t*3.6,3.1);ko(80,lambda t:.75,3.4,{2:'atk',9:'atk',20:'atk',31:'atk'});g.evaluate('()=>{__t.p.hp=30;__t.p.mp=100}');ko(45,lambda t:-.5,3.2,{2:'heal'});b.close()
    return R
A,B=toru(8130),toru(8123);ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*2}x{S}','-r','30','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
for i,(a,c) in enumerate(zip(A,B)):
    F=Image.new('RGB',(S*2,S))
    for k,(x,t) in enumerate(((a,'今の公開版'),(c,'今回'))):ImageDraw.Draw(x).text((14,8),t,font=ft,fill='white',stroke_width=3,stroke_fill='black');F.paste(x,(k*S,0))
    p.stdin.write(F.tobytes())
    if i in(20,60,100,180,215,250,262,275,290,330):F.resize((960,480)).save(f'/tmp/yy/ed_{i:03d}.png')
p.stdin.close();p.wait();print(len(A),len(B))
