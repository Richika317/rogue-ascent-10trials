# 吹き飛びダウン: 1ばめん連続で見る + 起き上がりの時間 + ボスごとのダウンする技の割合
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); C=Image.new('RGB',(2400,1200)); 
    for r,ch in enumerate(('astral','elfin')):
        g=b.new_page(viewport=dict(width=600,height=600)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(2);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.calm=()=>{const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];b.pos.set(0,0,-14)};for(let i=0;i<60;i++){calm();t.p.pos.set(0,0,0);t.step(1/60)}window.__cv=c=>{const q=t.p.pos;c.position.set(q.x+5,1.7,q.z+1);c.fov=36;c.updateProjectionMatrix();c.lookAt(q.x,.9,q.z);return true};window.S=n=>{for(let i=0;i<n;i++){calm();t.step(1/60)}t.cam(1);t.draw();return t.p.st+t.p.bl+' y'+t.p.pos.y.toFixed(2)};t.p.koT=0;t.p.inv=0;t.p.gp=0;t.p.sh=0;console.log(t.hurt(200*.3,{x:0,z:-14}))}''')
        for i,n in enumerate((14,10,12,8,10,40,8,8)):
            print(ch,g.evaluate('n=>S(n)',n),end=' / '); im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((300,300) if 0 else (600,600)); C.paste(im.resize((300,600) if 0 else (300,300)),(i*300,r*300*2)) if 0 else C.paste(im.crop((150,150,450,600)).resize((300,450)),(i*300,r*600))
        print(); print(ch,'ボタンを押した時の 当たってから動けるまで(秒)',g.evaluate('''()=>{S(200);t=__t;t.p.koT=0;t.p.inv=0;t.p.hp=t.p.max;t.p.sh=0;t.hurt(60,{x:0,z:-14});let k=0;while(t.p.st==='blow'&&k<400){t.press('atk');calm();t.step(1/60);k++}return[(k/60).toFixed(2),t.p.st]}''')); g.close()
    C.save(sys.argv[1])
