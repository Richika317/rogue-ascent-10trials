# 氷のエフェクトを近くで見る
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image
C=Image.new('RGB',(2400,2025))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=1200,height=675)); g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda m:m.type in('error','warning') and 'GL Driver' not in m.text and print('CON',m.text[:900]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'elfin',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(5);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.F0=()=>{const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,16);t.p.inv=9};for(let k=0;k<90;k++){F0();t.step(1/60)}window.V3=t.b.pos.clone().constructor;window.S=n=>{for(let i=0;i<n;i++){F0();t.step(1/60)}};window.CC=[0,2.6,11.5,0,1.6,3];window.__cv=c=>{c.position.set(CC[0],CC[1],CC[2]);c.fov=40;c.updateProjectionMatrix();c.lookAt(CC[3],CC[4],CC[5]);return true};window.D=()=>{t.cam(1);t.draw()}}''')
    def shot(i): g.evaluate('D()'); im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((1200,675)); C.paste(im,(i%2*1200,i//2*675))
    g.evaluate('''()=>{const f=__t.b.A.fx;f.spikes(new V3(-3,0,4),{n:9,r:2,h:3,ice:1,life:3});f.spikes(new V3(1.2,0,3),{n:9,r:2.7,h:3,ice:1,life:3});f.icicle({x:4.6,z:5},{T:.2,life:3,s:1.1});S(40)}'''); shot(0)
    g.evaluate('()=>{CC=[-3,1.7,9,-2.6,1.2,3.5];}'); shot(1); g.evaluate('()=>{S(140)}'); shot(2)
    g.evaluate('''()=>{CC=[0,2.6,11.5,0,1.6,3];S(60);const A=__t.b.A;for(const x of [-3,0,3])A.orb({a:0,spd:.01,dmg:0,size:.7,ice:1,y:1.7,x:x,z:5});S(6);for(let k=0;k<2;k++)A.fx.snow(A.v(0,2.2-k*.9,-1.8),.9,{n:22,len:9});S(10)}'''); shot(3)
    g.evaluate('''()=>{S(200);__t.form(1);S(60);CC=[2.4,5.2,7,0,4.3,-3]}'''); shot(4)
    g.evaluate('''()=>{CC=[1,4,17,0,3,-3];const A=__t.b.A;for(let i=0;i<7;i++)A.burst(0,2+i*1.9,1.7);for(let i=0;i<4;i++)A.fx.icicle({x:-4+i*2.6,z:4},{T:.25,life:1.5,d:i*.05});S(26)}'''); shot(5)
C.save(sys.argv[1])
