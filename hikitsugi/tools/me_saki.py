# 目が先, 頭があと を見る: 敵が横へ急に動いた時の顔  python3 me_saki.py 出力 キャラ [ME=0 で前]
import sys,io,os
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
OUT,CH=sys.argv[1:3];S=300;im=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S*2,height=S*2));g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("globalThis.ME=%s;Math.random=()=>.6;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%(os.environ.get('ME','1'),CH))
    g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async()=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;window.BX=0;
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(window.BX,0,9);p.inv=9;t.step(1/60)};p.pos.set(0,0,0);p.yaw=0;for(let i=0;i<120;i++)G();
    window.__cv=(cam)=>{const h=p.rig.n.head.getWorldPosition(new T.Vector3());cam.position.set(h.x,h.y+.02,h.z+.9);cam.fov=22;cam.near=.02;cam.updateProjectionMatrix();cam.lookAt(h.x,h.y+.05,h.z);return true};window.EY=p.rig.k.mood.eye}''')
    def shot(t): g.evaluate("()=>__t.draw()");r=g.evaluate("()=>[EY.x,EY.y,EY.z,__t.p.yaw].map(v=>+v.toFixed(4))");im.append((f'{t} 目{r[1]}',Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((S,S),Image.LANCZOS)))
    shot('正面')
    for bx,n in ((9,'敵が画面右へ'),(-9,'敵が画面左へ')):
        g.evaluate('x=>{BX=x}',bx);k=0
        for i in (2,5,10,18,40):
            while k<i:g.evaluate('()=>G()');k+=1
            shot(f'{n} {i}')
    b.close()
n=6;ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',16);W=Image.new('RGB',(S*n,S*2))
for i,(t,x) in enumerate(im): ImageDraw.Draw(x).text((4,2),t,font=ft,fill='white',stroke_width=2,stroke_fill='black');i=i if i<6 else i;W.paste(x,(i%n*S,i//n*S))
W.save(OUT)
