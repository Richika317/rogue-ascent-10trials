# 女王の見比べ: ゲームの立ち姿を8方向で写し, 動画と並べる + 数字
import sys,json,io,numpy as np,cv2
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont; import glob
FT=ImageFont.truetype([f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f][0],30)
OUT={}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for fm in (0,1):
        g=b.new_page(viewport=dict(width=720,height=960)); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
        g.evaluate('''async(fm)=>{const t=__t;t.hold(true);await t.begin(5);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(fm)t.form(1);for(let k=0;k<150;k++){t.b.wait=99;t.b.axw=99;t.b.gen=null;t.b.ax=[];t.b.yaw=0;t.b.pos.set(0,0,-3);t.p.pos.set(0,0,18);t.p.inv=9;t.step(1/60)}
          t.b.g.rotation.y=0;let sc=t.b.g;while(sc.parent)sc=sc.parent;window.__sc=sc;for(const o of sc.children){let q=t.b.g,mine=false;while(q){if(q===o)mine=true;q=q.parent}if(!mine&&!o.isLight&&!o.isCamera)o.visible=false}
          const C=t.b.g.children[0];let Lc=null;sc.traverse(o=>{if(o.isLight)Lc=o});sc.background=Lc.color.clone().set('#f3f4f8');sc.fog=null;
          window.__cv=(cam)=>{const q=t.b.pos,a=window.A/57.3,d=26,y=3.05+(t.b.rig.set.hov||0)*t.b.rig.LL;cam.position.set(q.x+Math.sin(a)*d,y,q.z+Math.cos(a)*d);cam.fov=15.2;cam.updateProjectionMatrix();cam.lookAt(q.x,y,q.z);return true}}''',fm)
        for k in range(8):
            g.evaluate('(a)=>{A=a;__t.cam(1);__t.draw()}',k*45); OUT[fm,k]=Image.open(io.BytesIO(g.screenshot())).convert('RGB')
for fm in (0,1):
    W=Image.new('RGB',(8*360,1010),(24,24,28)); d=ImageDraw.Draw(W); d.text((14,4),f'第{fm+1}形態　上＝いただいた動画　下＝今のモデル',font=FT,fill='white')
    for k in range(8): W.paste(Image.open(f'/home/claude/douga/b0{fm+1}_{k}.png').convert('RGB').resize((360,480)),(k*360,48)); W.paste(OUT[fm,k].resize((360,480)),(k*360,530))
    W.save(f'/home/claude/film/iq_kurabe{fm+1}.png'); OUT[fm,0].save(f'/tmp/f{fm}.png')
