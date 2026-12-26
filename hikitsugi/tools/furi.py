# 剣の振りをコマで見る: furi.py ボス 形態 角度 出力
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
bi,fm,ang,out=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
Z=len(sys.argv)>5
S=[('w1',[.35,.7]),('s1',[.06,.1,.14,.2,.3,.5]),('w1m',[.25,.5]),('s1m',[.06,.1,.14,.2,.3,.5]),('spinW',[.35,.6]),('spin',[.06,.1,.14,.2,.3,.5]),('w3',[.35,.8]),('s3',[.06,.1,.14,.2,.3,.5])]
if Z: S=[('w1',[.7]),('s1',[.1,.14,.2,.4]),('w1m',[.5]),('s1m',[.1,.14,.3]),('w3',[.8]),('s3',[.1,.14,.4])]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=960 if Z else 480,height=800 if Z else 400)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async([i,a,FM,DD])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM)t.form(FM);window.__cv=(cam,p)=>{const b=t.b,x=a/57.3;cam.position.set(b.pos.x+Math.sin(x)*DD,4,b.pos.z+Math.cos(x)*DD);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(b.pos.x,b.h*.5,b.pos.z);return true};
     window.F0=()=>{const b=t.b;b.wait=99;b.gen=null;b.hp=b.max;b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,18);t.p.inv=9;t.p.v.set(0,0,0)};for(let k=0;k<90;k++){F0();t.step(1/60)}F0()}''',[bi,ang,fm,11.5 if Z else 19]); C=Image.new('RGB',(480*8//2,400*4//1//1*1//1//1)) ; W=600 if Z else 300; NX=4 if Z else 8; C=Image.new('RGB',(NX*W,(3 if Z else 4)*W)); n=0
    for nm,T in S:
        g.evaluate("n=>{if(/w1$|w3|spinW/.test(n)){__t.b.rig.spin=0;__t.b.rig.pose('idle',99);for(let k=0;k<40;k++)__t.b.rig.update(1/60,{})}const r=__t.b.rig;r.spin=n==='spin'?r.set.spinV||-820:0;r.pose(n,20)}",nm); t=0
        for q in T:
            if n>=NX*(3 if Z else 4): break
            k=round((q-t)*60); t=q; g.evaluate('k=>{for(let i=0;i<k;i++)__t.b.rig.update(1/60,{});F0();__t.b.g.position.copy(__t.b.pos);__t.b.g.rotation.y=0;__t.cam(1);__t.draw()}',k); g.screenshot(path='/tmp/_f.jpg',type='jpeg',quality=88); im=Image.open('/tmp/_f.jpg').convert('RGB').resize((960 if Z else 480,800 if Z else 400)).crop((80,0,880,800) if Z else (40,0,440,400)).resize((W,W)); ImageDraw.Draw(im).text((6,4),f'{nm} {q}',fill='white'); C.paste(im,(n%NX*W,n//NX*W)); n+=1
    C.save(out)
    if Z and len(sys.argv)>6:
        g.evaluate('''()=>{const r=__t.b.rig;r.pose('idle',99);for(let k=0;k<40;k++)r.update(1/60,{});r.pose('w1',20);for(let k=0;k<42;k++)r.update(1/60,{});r.pose('s1',20);for(let k=0;k<6;k++)r.update(1/60,{});window.__cv=(cam)=>{const b=__t.b;cam.position.set(b.pos.x-5,3.2,b.pos.z+6);cam.fov=26;cam.updateProjectionMatrix();cam.lookAt(b.pos.x-.7,2.6,b.pos.z);return true};__t.cam(1);__t.draw()}'''); g.screenshot(path=sys.argv[6])
