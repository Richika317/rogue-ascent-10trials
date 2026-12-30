# 本当のカメラと敵で 技を見る: python3 jissen.py 出力(png か pkl) PORT 層(0〜9) ct コマ…(png の時)  環境 W H N D=敵との距離
import sys,os,io,pickle
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
OUT,PORT,FL,w=sys.argv[1:5];K=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [];W_,H_=int(os.environ.get('W','640')),int(os.environ.get('H','400'));N=int(os.environ.get('N','60'))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=W_,height=H_));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#banner,#pop{display:none!important}')
    g.evaluate('''async([f,d])=>{const t=__t;t.hold(true);await t.begin(f);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,b=t.b;const G=()=>{b.wait=99;b.gen=null;b.axw=99;b.ax=[];t.step(1/60)};window.G=G;b.pos.set(0,0,0);p.pos.set(d*.75,0,-d);p.yaw=Math.atan2(-p.pos.x,-p.pos.z);for(let i=0;i<150;i++){b.pos.x*=.9;b.pos.z*=.9;G();if(i%15==0)t.draw()}p.ctr=0}''',[int(FL),float(os.environ.get('D','7'))])
    if os.environ.get('JSX'): print(g.evaluate(os.environ['JSX']))
    im=[];D=[]
    for f in range(N):
        if w=='ct' and f==4: g.evaluate("()=>{__t.p.ctr=1.2;__t.press('atk')}")
        if w=='re' and f in(4,18,44,68,76,82): g.evaluate("()=>{__t.press('atk')}")
        if w in('sa','im') and f==4: g.evaluate("()=>{const p=__t.p;"+("p.cdA=0;__t.press('skA')" if w=='sa' else "p.gauge=100;p.formT=0;__t.press('form')")+"}")
        D.append(g.evaluate("()=>{G();__t.draw();const b=__t.b,p=__t.p;return [p.st,+b.pos.z.toFixed(2),+b.g.scale.y.toFixed(2),document.getElementById('cv').style.filter,+p.rig.n.weaponR.scale.z.toFixed(2)]}"))
        if not K or f in K: im.append((f,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
    b.close()
for i,d in enumerate(D): print(i,*d)
if OUT.endswith('.pkl'): pickle.dump([(w,[i.tobytes() for _,i in im],(W_,H_))],open(OUT,'wb'))
else:
    c=3;ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22);W=Image.new('RGB',(W_*c,H_*-(-len(im)//c)))
    for i,(f,x) in enumerate(im): ImageDraw.Draw(x).text((8,4),str(f),font=ft,fill='white',stroke_width=2,stroke_fill='black');W.paste(x,(W_*(i%c),H_*(i//c)))
    W.save(OUT)
