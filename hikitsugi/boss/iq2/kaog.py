# ゲームの中の顔の近く: kaog.py ボス 出力
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image; import io
bi=int(sys.argv[1]); C=Image.new('RGB',(2000,1400))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for fm in (0,1):
        g=b.new_page(viewport=dict(width=500,height=700)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''async([i,fm])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(fm)t.form(1);for(let k=0;k<90;k++){t.b.wait=99;t.b.axw=99;t.b.gen=null;t.b.ax=[];t.b.yaw=0;t.b.pos.set(0,0,-3);t.p.pos.set(0,0,18);t.p.inv=9;t.step(1/60)}
          window.__cv=(cam)=>{const q=t.b.pos,a=window.A/57.3,d=window.D,y=window.Y+4.76+(window.H||0);cam.position.set(q.x+Math.sin(a)*d,y+.15,q.z+Math.cos(a)*d);cam.fov=26;cam.updateProjectionMatrix();cam.lookAt(q.x,y,q.z);return true}}''',[bi,fm])
        for j,(a,d,y) in enumerate(((0,2.6,0),(35,2.6,0),(75,2.6,0),(20,6.4,-1.3))):
            g.evaluate('([a,d,y])=>{A=a;D=d;Y=y;H=(__t.b.rig.set.hov||0)*__t.b.rig.LL;__t.cam(1);__t.draw()}',[a,d,y]); C.paste(Image.open(io.BytesIO(g.screenshot())),(j*500,fm*700))
C.save(sys.argv[2])
