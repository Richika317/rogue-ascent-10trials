# 技のあと 構えにもどる所を コマ送りで: python3 modori.py 形態 技 出力 [角度] [距離]
import sys,io
from PIL import Image
from playwright.sync_api import sync_playwright as P
fm,n,out=int(sys.argv[1]),sys.argv[2],sys.argv[3];a=float(sys.argv[4]) if len(sys.argv)>4 else 0;D=float(sys.argv[5]) if len(sys.argv)>5 else 17;I=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=400,height=460)); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async([FM,n,a,D])=>{const t=__t;t.hold(true);await t.begin(9);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM)t.form(FM);window.__cv=(cam,p)=>{const b=t.b,x=a/57.3;cam.position.set(b.pos.x+Math.sin(x)*D,b.h*.6,b.pos.z+Math.cos(x)*D);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(b.pos.x,b.h*.55,b.pos.z);return true};window.F0=()=>{const b=t.b;b.axw=99;b.ax=[];b.wait=99;b.gen=null;b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,16);t.p.inv=9};for(let k=0;k<80;k++){F0();t.step(1/60)}t.b.rig.pose(n,20);for(let k=0;k<18;k++){F0();t.step(1/60)}t.b.rig.pose('idle',7)}''',[fm,n,a,D])
    for k in range(12):
        g.evaluate('()=>{const t=__t;for(let k=0;k<5;k++){F0();t.step(1/60)}F0();t.b.g.position.copy(t.b.pos);t.cam(1);t.draw()}');I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    b.close()
O=Image.new('RGB',(400*6,460*2))
for i,q in enumerate(I):O.paste(q,(i%6*400,i//6*460))
O.save(out)
