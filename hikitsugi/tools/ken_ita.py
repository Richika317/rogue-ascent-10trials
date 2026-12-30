# 本当の戦いのカメラで ボスを見る: python3 ken_ita.py ボス番号 出力 "形態:ポーズ:秒:距離,..."
import sys,io
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
bi,out=int(sys.argv[1]),sys.argv[2];ps=[q.split(':') for q in sys.argv[3].split(',')];W,H=1280,720
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.F0=D=>{const b=t.b;b.axw=99;b.ax=[];b.wait=99;b.gen=null;b.hp=b.max*(b.form?.5:1);b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,-3+D);t.p.inv=9;t.p.v.set(0,0,0)}}''',bi); I=[]
    for f,n,s,D in ps:
        g.evaluate('''([f,n,s,D])=>{const t=__t;if(+f&&t.b.form!=+f)t.form(+f);t.b.rig.pose('idle',20);for(let k=0;k<100;k++){F0(+D);t.step(1/60);t.cam(1)}t.b.rig.pose(n,20);for(let k=0;k<s*60;k++){F0(+D);t.step(1/60);t.cam(1)}t.draw()}''',[f,n,float(s),float(D)]); I.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).convert('RGB'))
    b.close()
c=min(len(I),2);O=Image.new('RGB',(960*c,540*-(-len(I)//c)))
for i,q in enumerate(I): O.paste(q.resize((960,540),3),(i%c*960,i//c*540))
O.save(out,quality=88);print(O.size)
