# ダウン / スキル中のアーマー / 超必殺の無敵 を1本に
import os,shutil,subprocess
from playwright.sync_api import sync_playwright as P
D='/tmp/demo'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); n=0
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=1280,height=720)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(2);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.calm=()=>{const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];b.pos.set(0,0,-5);b.yaw=0;b.hp=b.max};for(let i=0;i<60;i++){calm();t.p.pos.set(0,0,2);t.step(1/60)}
     const e=document.createElement('div');e.id='zz';e.style.cssText='position:fixed;left:0;right:0;top:120px;text-align:center;font:700 34px sans-serif;color:#fff;text-shadow:0 0 8px #000,0 0 3px #000;z-index:99999';document.body.append(e);
     window.hit=()=>{t.p.koT=t.p.st==='sp'?9:0;t.p.inv=0;t.p.gp=0;t.p.sh=0;t.hurt(40)};window.F=()=>{for(let i=0;i<2;i++){calm();t.step(1/60);t.cam(1)}t.draw()}}''')
    def seg(txt,sec,ev):
        global n
        g.evaluate('x=>{zz.textContent=x;__t.p.hp=__t.p.max;__t.p.pos.set(0,0,2);__t.p.gauge=100;__t.p.cdA=__t.p.cdB=0}',txt)
        for f in range(int(sec*30)):
            if f in ev: g.evaluate(ev[f])
            g.evaluate('F()'); g.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=88); n+=1
    seg('強い攻撃 → 吹き飛んでダウン → ボタンですぐ起きる',2.8,{10:'hit()',38:"__t.press('jump')"})
    seg('スキル中：のけぞらない・ダメージ半分',2.4,{6:"__t.press('skA')",16:'hit()',34:'hit()'})
    seg('超必殺中：無敵（何度当たっても0）',6,{6:"__t.press('form')",**{k:"__t.p.sp1==='C'&&__t.p.st==='sp'&&hit()" for k in range(20,130,15)}})
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',D+'/%04d.jpg','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','film/down_armor.mp4']); print(n)
from PIL import Image
C=Image.new('RGB',(1920,1080))
for i,k in enumerate((14,26,34,102,118,150,200,240,290)): C.paste(Image.open(f'{D}/{min(k,n-1):04d}.jpg').resize((640,360)),(i%3*640,i//3*360))
C.save('/tmp/demo.png')
