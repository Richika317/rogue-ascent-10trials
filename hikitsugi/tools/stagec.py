# 原画と同じ向きから見て比べる: stagec.py OUT 層...  (左 原画 / 中 同じ向き / 右 戦いのカメラ)
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
L=list(map(int,sys.argv[2:])); N=['golem','orc','boss_dragon','boss_skel2','boss_dk2','boss_ice2','boss_thunder2','boss_fallen2','boss_shadow2','boss_lord2']
W,H=1120,630; C=Image.new('RGB',(W*2,H*2*len(L)))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for r,i in enumerate(L):
        g=b.new_page(viewport=dict(width=1120,height=630)); g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:1500]))
        g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1,q:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        print(i,g.evaluate('''async i=>{const t=__t;t.hold(true);const a=performance.now();await t.begin(i);const T=performance.now()-a;t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.p.inv=99;const b=t.b;for(let k=0;k<50;k++){b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,-4);t.p.pos.set(0,0,6);t.step(1/60);t.cam(1)}t.draw();return [Math.round(T)+'ms',t.stg.tris,t.stg.spr]}''',i),flush=True)
        y=r*H*2; C.paste(Image.open(f'/home/claude/richika317/rogue-ascent/images/bg/{N[i]}.jpg').convert('RGB').resize((W,H)),(0,y)); shot=lambda:Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((W,H))
        C.paste(shot(),(0,y+H)); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''()=>{__t.p.pos.set(0,-50,0);__t.b.pos.set(0,-60,0);__t.p.rig.k.root.visible=false;__t.b.g.visible=false;window.__cv=c=>{c.position.set(0,5.2,26);c.fov=58;c.updateProjectionMatrix();c.lookAt(0,8,-30);return true};__t.cam(1);__t.draw()}'''); C.paste(shot(),(W,y))
        g.evaluate('''()=>{window.__cv=c=>{c.position.set(14,9,14);c.fov=62;c.updateProjectionMatrix();c.lookAt(-24,5,-14);return true};__t.cam(1);__t.draw()}'''); C.paste(shot(),(W,y+H)); g.close()
C.save(sys.argv[1])
