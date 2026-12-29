# 黒い点を さがす: ゲームの画面で 頭を拡大。python3 ten.py 出力 [先に実行するJS]
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);W=[]
    g=b.new_page(viewport=dict(width=600,height=600));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))");g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
    print(g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);for(let i=0;i<40;i++){const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];b.pos.set(0,0,30);t.step(1/60)}window.__cv=c=>{const q=t.p.pos,y=t.p.yaw-1.2;c.position.set(q.x+Math.sin(y)*4.4,1.15,q.z+Math.cos(y)*4.4);c.fov=34;c.updateProjectionMatrix();c.lookAt(q.x,.92,q.z);return true};const L=[];t.p.rig.k.root.traverse(o=>{if(o.isMesh)L.push(o.name+'|'+o.material.name+'|'+o.material.type+'|side'+o.material.side+'|ro'+o.renderOrder+'|'+(o.geometry.index?.count/3))});return L.join('\\n')}'''))
    for js in ['0',"t.traverse(o=>{if(o.isMesh&&o.material.side===1)o.visible=false})","t.traverse(o=>{if(o.isMesh)o.visible=o.material.side!==1&&!/kage|sh/.test(o.name)})"]:
        g.evaluate('()=>{const t=__t.p.rig.k.root;'+js+';__t.cam(1);__t.draw()}');x=Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((210,130,390,310)).resize((720,720),0);W.append(x)
    b.close()
o=Image.new('RGB',(720*len(W),720))
for i,x in enumerate(W):o.paste(x,(720*i,0))
o.save(sys.argv[1])
