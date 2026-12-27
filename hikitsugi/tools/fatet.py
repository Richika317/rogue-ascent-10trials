# Fのアクション: 数字の確認(引数なし) / 見る: fatet.py ボス OUT
import io,sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']; K=['swing','air','rush','shot','breath','ult']
J='''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);window.calm=()=>{const b=t.b;b.wait=99;b.axw=999;b.ax=[];b.gen=null;b.hp=Math.max(b.hp,1e4)};for(let k=0;k<40;k++){calm();t.b.pos.set(0,0,-2);t.p.pos.set(0,0,6);t.step(1/60)}
 window.go=k=>{const b=t.b;b.stun=0;b.broken=0;b.post=b.pmax;b.hp=b.max;b.out=0;b.pos.set(0,0,-2);t.p.pos.set(0,0,5);t.p.inv=0;b.fateT=1;b.fateK=k;t.press('fate')}}'''
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
    def page(ch,i,w,h):
        g=b.new_page(viewport=dict(width=w,height=h)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:600])); g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.evaluate(J,i); return g
    if len(sys.argv)<2:
        for ch in ('astral','elfin'):
            for i in (0,4,9):
                g=page(ch,i,200,120); print(ch,i,g.evaluate('''K=>{const t=__t,o={};for(const k of K){go(k);let n=0,hit=0,st=0;for(;n<600;n++){const b=t.b;b.wait=99;b.axw=999;b.ax=[];t.step(1/60);if(t.p.sp1==='F'&&t.p.st==='sp')st=1;else if(st)break;const h=t.p.hp;t.p.inv=0;t.hurt(5);if(t.p.hp<h)hit++}o[k]=[st?'':'出ない',(n/60).toFixed(2)+'秒','ダメージ'+Math.round(t.b.max-t.b.hp),hit?'くらった'+hit:'',t.p.st,'y'+t.p.pos.y.toFixed(1)].filter(Boolean).join(' ');for(let q=0;q<90;q++){calm();t.step(1/60)}}return JSON.stringify(o)}''',K)); g.close()
    else:
        i=int(sys.argv[1]); W,H=640,360; C=Image.new('RGB',(400*7,225*12))
        for c,ch in enumerate(('astral','elfin')):
            g=page(ch,i,W,H); g.evaluate("()=>{window.an=()=>document.getAnimations().forEach(a=>{a.pause();if(!a._z){a._z=1;a._t=0}a._t+=1000/60;a.currentTime=a._t})}")
            for r,k in enumerate(K):
                g.evaluate('k=>go(k)',k)
                for j in range(7): g.evaluate('n=>{for(let q=0;q<n;q++){const b=__t.b;b.wait=99;b.axw=999;b.ax=[];__t.step(1/60);__t.cam(1);an()}__t.draw()}',18 if k!='ult' else 26); C.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((400,225)),(j*400,(c*6+r)*225))
                g.evaluate('()=>{for(let q=0;q<130;q++){calm();__t.step(1/60);__t.cam(1);an()}}')
            g.close()
        C.save(sys.argv[2])
