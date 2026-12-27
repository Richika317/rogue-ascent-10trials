# ゲームの中で雷獣を見る: rjg.py OUT  行=形態, 列=ポーズ
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
W,H=640,480; POS=[None,'w1','s1','w3','s3','fireW','fire','spinW','spin','crouch','dash','judge','judgeS','roarW','roar','jump','hurt','broken']
C=Image.new('RGB',(W*6,H*6))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for fm in (0,1):
        g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and 'net::' not in m.text and print('CON',m.text[:500])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''async fm=>{const t=__t;t.hold(true);await t.begin(6);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(fm)t.form(1);window.S=n=>{for(let i=0;i<n;i++){const b=t.b;b.wait=99;b.gen=null;b.axw=999;b.ax=[];b.pos.set(0,0,0);b.yaw=0;t.p.pos.set(0,0,17);t.p.inv=9;t.step(1/60)}};S(120);window.__cv=c=>{c.position.set(9,3.6,9.5);c.fov=36;c.updateProjectionMatrix();c.lookAt(0,2.1,.2);return true}}''',fm)
        for k,q in enumerate(POS):
            g.evaluate('q=>{if(q)__t.b.A.pose(q,12);S(q?26:1);__t.cam(1);__t.draw()}',q); C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(k%6*W,(k//6+fm*3)*H)); 
        g.close()
C.save(sys.argv[1])
