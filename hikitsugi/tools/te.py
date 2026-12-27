# 手と杖の近く: te.py 出力
import sys,io,json
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
S=[["idle",1,"",0],["walk",.7,"",0],["cast",.9,"",0],["both",1,"",0],["raiseW",1,"",0],["w1",.8,"",0],["w1",.5,"s1",.2],["wT",.6,"",0],["w1",.5,"sT",.2],["w3",.8,"",0],["raise",.6,"",0],["roar",.6,"",0]]
C=Image.new('RGB',(2400,1600))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=400,height=400)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='body>*:not(canvas):not(#game){visibility:hidden}canvas{visibility:visible!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(5);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);t.form(1);window.F0=()=>{const b=t.b;b.wait=99;b.axw=99;b.gen=null;b.ax=[];b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,18);t.p.inv=9};for(let k=0;k<120;k++){F0();t.step(1/60)}
     window.N={};t.b.g.traverse(o=>{if(o.isBone)N[o.name]=o});window.W=n=>{const v=t.b.pos.clone();N[n].getWorldPosition(v);return v};
     window.__cv=c=>{const h=W('f2bR'),a=window.A/57.3;c.position.set(h.x+Math.sin(a)*2.2,h.y+.5,h.z+Math.cos(a)*2.2);c.fov=24;c.near=.05;c.updateProjectionMatrix();c.lookAt(h.x,h.y,h.z);return true}}''')
    for i,(w,tw,s,ts) in enumerate(S):
        r=g.evaluate('''([w,tw,s,ts])=>{const t=__t,r=t.b.rig,u=(T,o={})=>{for(let i=0;i<Math.round(T*60);i++)r.update(1/60,o)};r.spin=0;r.pose('idle',99);u(1.2);if(w==='walk')u(tw,{speed:2.4});else{r.pose(w,20);u(tw);if(s){r.spin=s==='spin'&&(r.set.legs||!r.fc)?r.set.spinV||-820:0;r.pose(s,20);u(ts)}}F0();t.b.g.position.copy(t.b.pos);t.b.g.rotation.y=0;t.b.g.updateMatrixWorld(true);
          const wp=N.weapon,inv=wp.matrixWorld.clone().invert(),o={};for(const n of ['handR','f1aR','f2aR','f3aR','f4aR','f1bR','f2bR','f3bR','f4bR','thaR','thbR']){const q=W(n).applyMatrix4(inv);o[n]=[q.x,q.y,q.z].map(v=>+v.toFixed(3))}return o}''',[w,tw,s,ts])
        if i in (0,3,5): print(w,json.dumps(r))
        for k,a in enumerate((-20,)):
            g.evaluate('a=>{A=a;__t.cam(1);__t.draw()}',a); im=Image.open(io.BytesIO(g.screenshot())).convert('RGB'); ImageDraw.Draw(im).text((6,4),f'{w} {s}',fill='red'); C.paste(im,(i%6*400,i//6*400))
        g.evaluate('a=>{A=a;__t.cam(1);__t.draw()}',-110); im=Image.open(io.BytesIO(g.screenshot())).convert('RGB'); C.paste(im,(i%6*400,800+i//6*400))
C.save(sys.argv[1])
