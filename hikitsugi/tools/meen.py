# 顔を大きく見て まばたき・目線を確かめる: python3 meen.py 出力.png PORT キャラ(astral elfin) [auto]   auto=ゲームの計算のまま 40コマ
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
OUT,PORT,CH=sys.argv[1:4];AU=len(sys.argv)>4;S=330
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S*2,height=S*2));g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('console',lambda m:print('C',m.text[:600]) if m.type=='error' else 0)
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async()=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<90;i++)G();
    window.__cv=(cam,q)=>{const n=p.rig.n.head,h=n.getWorldPosition(new T.Vector3()),f=new T.Vector3(0,0,1).applyQuaternion(n.getWorldQuaternion(new T.Quaternion())),y=q.yaw;f.set(Math.sin(y),0,Math.cos(y));window.HF&&f.copy(HF);cam.position.set(h.x+f.x*.62,h.y+.05,h.z+f.z*.62);cam.fov=24;cam.near=.02;cam.updateProjectionMatrix();cam.lookAt(h.x,h.y+.055,h.z);return true};window.EY=p.rig.k.mood.eye}''')
    print('目の数',g.evaluate("()=>EY?[EY.x,EY.y,EY.z]:null"));im=[]
    def shot(t): im.append((t,Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((S,S),Image.LANCZOS)))
    if AU:
        for i in range(700):
            r=g.evaluate("()=>{G();return EY.x}")
            if r>.02 or im:
                g.evaluate("()=>__t.draw()");shot('%d %.2f'%(len(im),r))
            if len(im)>=24: break
    else:
        for k,x,y in [(0,0,0),(.25,0,0),(.5,0,0),(.7,0,0),(.9,0,0),(1,0,0),(.6,0,-.013),(.3,0,-.010),(0,0,-.013),(0,.012,0),(0,-.012,0),(.05,0,.006)]:
            g.evaluate("([k,x,y])=>{G();EY.set(k,x,y);__t.draw();__t.draw()}",[k,x,y]);shot(f'{k} {x} {y}')
    b.close()
n=6;ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18);W=Image.new('RGB',(S*n,S*(-(-len(im)//n))))
for i,(t,x) in enumerate(im): ImageDraw.Draw(x).text((6,4),t,font=ft,fill='white',stroke_width=2,stroke_fill='black');W.paste(x,(i%n*S,i//n*S))
W.save(OUT)
