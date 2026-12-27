# 姿勢をならべて見る: shisei.py ボス 形態 角度 距離 出力 '[["構え",秒,"姿勢",秒], ...]'
import sys,json
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
bi,fm,ang,dist,out,S=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],json.loads(sys.argv[6]); W=int(__import__("os").environ.get("W","420")); NX=6; C=Image.new('RGB',(NX*W,((len(S)+NX-1)//NX)*W))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=1000,height=1000)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and print('CON',m.text[:200]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async([i,a,FM,DD])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM)t.form(FM);window.__cv=(cam,p)=>{const b=t.b,x=a/57.3;cam.position.set(b.pos.x+Math.sin(x)*DD,3.4,b.pos.z+Math.cos(x)*DD);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(b.pos.x,b.h*.52,b.pos.z);return true};
     window.F0=()=>{const b=t.b;b.wait=99;b.gen=null;b.hp=b.max;b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,18);t.p.inv=9;t.p.v.set(0,0,0)};for(let k=0;k<120;k++){F0();t.step(1/60)}F0()}''',[bi,ang,fm,dist])
    for n,(w,tw,s,ts) in enumerate(S):
        g.evaluate('''([w,tw,s,ts])=>{const r=__t.b.rig,u=(t,o={})=>{for(let i=0;i<Math.round(t*60);i++)r.update(1/60,o)};r.spin=0;r.pose('idle',99);u(1.2);if(w==='walk'){u(tw,{speed:2.4})}else{r.pose(w,20);u(tw);if(s){r.spin=s==='spin'&&(r.set.legs||!r.fc)?r.set.spinV||-820:0;r.pose(s,20);u(ts)}}F0();__t.b.g.position.copy(__t.b.pos);__t.b.g.rotation.y=0;__t.cam(1);__t.draw()}''',[w,tw,s,ts]); g.screenshot(path='/tmp/_f.jpg',type='jpeg',quality=90); im=Image.open('/tmp/_f.jpg').convert('RGB').resize((W,W)); ImageDraw.Draw(im).text((6,4),f'{w} {tw} {s} {ts}',fill='white'); C.paste(im,(n%NX*W,n//NX*W))
C.save(out)
