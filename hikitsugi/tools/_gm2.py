import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image
OUT,CH=sys.argv[1:3];S=1100
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop,#hurt{display:none!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;window.BR=t.b.rig.k?.root;
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-6);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<100;i++)G();
    window.__cv=(cam,q)=>{t.p.rig.k.root.parent.visible=true;const a=q.yaw+CA,F=2.75;cam.position.set(q.pos.x+Math.sin(a)*F,1.15,q.pos.z+Math.cos(a)*F);cam.fov=34;cam.near=.03;cam.updateProjectionMatrix();cam.lookAt(q.pos.x,.80,q.pos.z);if(window.BR)BR.visible=false;return true}}''')
    im=[]
    for a in(0,.7,1.57,3.14,3.9):g.evaluate('a=>{window.CA=a;G();__t.draw()}',a);im.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    g.keyboard.down('KeyW')
    for i in range(80):g.evaluate('()=>G()')
    for a in(1.57,3.14,3.9,.5,-1.57):
        g.evaluate('a=>{window.CA=a;for(let i=0;i<7;i++)G();__t.draw()}',a);im.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    b.close()
Z=Image.new('RGB',(S*5,S*2))
for i,x in enumerate(im):Z.paste(x,(i%5*S,i//5*S))
Z.save(OUT)
