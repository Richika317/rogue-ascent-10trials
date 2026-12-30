# 必殺(C)・宿命(F)で 倒した後: 光が残るか, カメラが ぶれるか: python3 kachi_nokori.py キャラ 技(C|F|atk) 出力 [ボス] [端=1]
import sys,io,json,random
from playwright.sync_api import sync_playwright as P
from PIL import Image
CH,SK,OUT=sys.argv[1:4];LV=int(sys.argv[4]) if len(sys.argv)>4 else 0;EDGE=int(sys.argv[5]) if len(sys.argv)>5 else 1;PORT=sys.argv[6] if len(sys.argv)>6 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=640,height=360));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+CH+"',vs:0,vb:0,tut:1}))");g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate("""async([lv,ed])=>{const t=__t;t.hold(true);await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const b=t.b,p=t.p;for(let k=0;k<40;k++){b.gen=null;b.wait=99;b.axw=99;b.ax=[];b.nextUlt=false;p.inv=9;if(ed){b.pos.set(0,0,17);p.pos.set(0,0,20.6)}else{b.pos.set(0,0,0);p.pos.set(0,0,4)}t.step(1/60)}t.cam(90);b.hp=1}""",[LV,EDGE])
    g.evaluate({'C':"()=>{__t.p.gauge=100;__t.press('form')}",'F':"()=>{__t.b.fateT=1;__t.b.fateK='swing';__t.press('fate')}",'atk':"()=>{__t.press('atk')}"}[SK]);I=[];C=[];w=-1;random.seed(3)
    for k in range(700):
        dt=random.choice([1/60,1/60,1/55,1/45,1/30,1/70]);r=g.evaluate("dt=>{const t=__t;if(t.s.mode==='fight'){t.b.wait=99;t.b.axw=99;t.b.ax=[];t.b.nextUlt=false}t.step(dt);window.CC=window.CC||0;t.camdt?t.camdt(dt):t.cam(1);const c=t.cm;return[t.s.mode,c.position.x,c.position.y,c.position.z,c.rotation.x,c.rotation.y,t.fxn?t.fxn():-1]}",dt)
        if r[0]=='win':
            if w<0:w=0
            w+=dt;C.append((w,*r[1:]))
            if len(I)<8 and w>=.45*(len(I)+.3):g.evaluate('()=>__t.draw()');I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
        if w>3.7:break
    b.close()
O=Image.new('RGB',(640*4,360*2));[O.paste(im,(i%4*640,i//4*360)) for i,im in enumerate(I)];O.save(OUT);json.dump(C,open(OUT+'.json','w'))
import numpy as np;c=np.array([x[1:4] for x in C]);t=np.array([x[0] for x in C]);m=t>2.4;d=np.diff(c[m],axis=0);z=d[1:]*d[:-1];print(CH,SK,'カメラが 行ったり来たりした コマの割合',(z<-1e-9).any(1).mean().round(3),'その大きさ(mm)',(np.abs(d[1:]*(z<-1e-9)).max(0)*1000).round(1),'残っている光',C[-1][-1] if C else None)
