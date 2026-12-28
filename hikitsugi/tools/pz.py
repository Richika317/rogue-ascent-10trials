# 主人公のポーズを見る: python3 pz.py キャラ 出力 "ポーズ名,角度,高さ;…" [ポーズを足すJS]
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
ch,out,L=sys.argv[1],sys.argv[2],[q.split(',') for q in sys.argv[3].split(';')]; J=sys.argv[4] if len(sys.argv)>4 else ''; I=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=480,height=560)); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.CV=0;window.__cv=(cam)=>{const p=t.p,x=CV/57.3;cam.position.set(p.pos.x+Math.sin(x)*(window.DD||3.6),p.pos.y+1.15,p.pos.z+Math.cos(x)*(window.DD||3.6));cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(p.pos.x,p.pos.y+(window.DD?1.12:.85),p.pos.z);return true};window.PZ=(n,y)=>{const p=t.p;p.pos.set(0,y,6);p.v.set(0,0,0);p.yaw=0;p.inv=9;p.st='x';t.b.pos.set(0,0,-12);t.b.wait=99;t.b.gen=null;t.b.axw=99;t.b.ax=[];p.air=y>0;if(p.rig.name!==n)p.rig.pose(n,20);t.step(1/60);p.pos.set(0,y,6);p.v.set(0,0,0)}}''')
    r=g.evaluate('async()=>{'+J+'}'); 
    if r: print(r)
    for n,a,h in L:
        g.evaluate('([n,a,h])=>{for(let k=0;k<50;k++)PZ(n,h);CV=a;__t.cam(1);__t.draw()}',[n,float(a),float(h)]); g.screenshot(path='/tmp/_p.png'); I.append(Image.open('/tmp/_p.png').convert('RGB').copy())
W=Image.new('RGB',(480*len(I),560)); [W.paste(q,(480*i,0)) for i,q in enumerate(I)]; W.save(out)
