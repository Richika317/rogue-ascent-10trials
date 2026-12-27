# 雷獣の見比べ: 上=4面図 下=ゲーム内の作り直したモデル → film/rj_kurabe1/2.png, 顔の大写し /tmp/rjf.png
import io
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont; import glob
FT=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f][0],30)
FC=Image.new('RGB',(1536*2,1024))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for fm in (0,1):
        g=b.new_page(viewport=dict(width=768,height=512),device_scale_factor=1); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,q:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''async(fm)=>{const t=__t;t.hold(true);await t.begin(6);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(fm)t.form(1);for(let k=0;k<150;k++){t.b.wait=99;t.b.axw=99;t.b.gen=null;t.b.ax=[];t.b.yaw=0;t.b.pos.set(0,0,-3);t.p.pos.set(0,0,2.4);t.b.speed=0;t.p.inv=9;t.step(1/60)}
          t.b.g.rotation.y=0;let sc=t.b.g;while(sc.parent)sc=sc.parent;for(const o of sc.children){let q=t.b.g,m=false;while(q){if(q===o)m=true;q=q.parent}if(!m&&!o.isLight&&!o.isCamera)o.visible=false}
          let L=null;sc.traverse(o=>{if(o.isLight)L=o});sc.background=L.color.clone().set('#9a9dab');sc.fog=null;
          window.__cv=c=>{const q=t.b.pos,a=A/57.3,d=26,y=Y;c.position.set(q.x+Math.sin(a)*d,y+(F?0:1.6),q.z+Math.cos(a)*d);c.fov=FV;c.updateProjectionMatrix();c.lookAt(q.x,y,q.z);return true}}''',fm)
        R=Image.open(f'refs/raiju{fm+1}.png').convert('RGB'); W=Image.new('RGB',(4*768,48+1024),(24,24,28)); d=ImageDraw.Draw(W); d.text((14,4),f'雷獣 第{fm+1}形態　上＝いただいた絵　下＝作り直したモデル（ゲームの画面）',font=FT,fill='white'); W.paste(R.resize((3072,512),3),(0,48))
        for k,a in enumerate((0,58,180,-58)):
            g.evaluate('a=>{A=a;F=0;Y=2.62;FV=13.2;__t.cam(1);__t.draw()}',a); W.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(k*768,560))
        W.save(f'film/rj_kurabe{fm+1}.png')
        for k,a in enumerate((0,58)):
            g.evaluate('a=>{A=a;F=1;Y=3.9;FV=6.6;__t.cam(1);__t.draw()}',a); FC.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((768,512)),(k*768+fm*1536,512))
        FC.paste(R.crop((0,0,1536,1024)).resize((768,512)),(fm*1536,0)); FC.paste(R.crop((1536,0,3072,1024)).resize((768,512)),(fm*1536+768,0)); g.close()
FC.save('/tmp/rjf.png')
