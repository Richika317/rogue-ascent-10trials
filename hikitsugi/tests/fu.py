# 宿命札の効果を1枚ずつ: 出るか・何ダメージか・絵
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
import sys
KA=['rai','kagami','ren','kage','hoshi','tomoshi','gake','fushi','utage','michi','oi','kudaki','raiu','hinoko','yon','toge','honoo']
DO={ # 何をして効果を出すか
'rai':"t.press('dodge');go(3);H(5);go(22)",'kagami':"t.press('guard');go(3);H(5);go(12)",'ren':"for(let i=0;i<16;i++){t.press('atk');go(24)}",'kage':"t.press('guard');go(3);H(5);go(6);t.press('atk');go(70)",
'hoshi':"t.press('jump');go(12);t.press('atk');go(46)",'tomoshi':"t.p.mp=100;t.p.hp=50;t.press('heal');go(38)",'gake':"t.p.hp=20;t.press('atk');go(40)",'fushi':"t.p.hp=1;t.p.inv=0;H(30);go(14)",'utage':"t.b.broken=9;t.press('atk');go(30)",
'michi':"t.p.cdA=t.p.cdB=5;for(let i=0;i<3;i++){t.p.inv=0;t.press('guard');go(3);H(5);go(40)}",'oi':"t.b.A&&0;for(let i=0;i<8;i++){t.press('atk');go(26)};go(130)",'kudaki':"t.b.frz=3;t.b.stun=3;go(20);t.press('skB');go(75)",'raiu':"t.press('skB');go(100)",'hinoko':"t.press('atk');go(240)",
'yon':"t.press('skA');go(120)",'toge':"t.p.sh=30;H(9);go(12)",'honoo':"for(let i=0;i<8;i++){t.press('atk');go(26)};go(20)"}
W=Image.new('RGB',(480*5,270*4)); d=ImageDraw.Draw(W)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); n=0
    for ch in ('astral','elfin'):
        g=b.new_page(viewport=dict(width=960,height=540)); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.add_init_script("if(!localStorage.tounotou1)localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(4);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.go=n=>{for(let k=0;k<n;k++){t.b.gen=null;t.b.wait=99;t.b.mv=null;t.b.axT=99;t.p.inv=Math.max(t.p.inv,.05);t.step(1/60);t.cam(1)}};window.K=t.stk()}''')
        for i,k in enumerate(KA):
            if (ch=='elfin')!=(10<=i<14): continue
            r=[]
            for on in ((1,) if k=='fushi' else (0,1)):
                r.append(g.evaluate('''([k,on,js])=>{const t=__t;t.p.hp=t.p.max;t.p.sh=0;t.p.mp=0;t.p.cdA=t.p.cdB=0;t.p.gauge=0;t.p.ctr=0;t.b.frz=t.b.par=t.b.fim=t.b.pim=t.b.stun=t.b.broken=0;t.b.post=t.b.pmax;t.b.hp=t.b.max;go(60);const s=t.stk();for(const x in s)delete s[x];t.fd.reset();t.p.pos.set(0,0,3.2);t.p.v.set(0,0,0);t.b.pos.set(0,0,0);go(30);t.b.hp=t.b.max;t.b.post=t.b.pmax;if(on)s[k]=1;t.p.inv=0;const g0=[t.p.hp];(new Function('t','go','H',js))(__t,go,d=>{t.p.inv=0;return t.hurt(d)});if(on)t.draw();const o=Math.round(t.b.max-t.b.hp),q=Math.round(t.b.pmax-t.b.post),hp=Math.round(t.p.hp),cd=t.p.cdA;return [o,q,hp,+cd.toFixed(1)]}''',[k,on,DO[k]]))
            print(k,'なし',r[0],'あり',r[-1]); g.screenshot(path='/tmp/w/q.png'); W.paste(Image.open('/tmp/w/q.png').resize((480,270)),(n%5*480,n//5*270)); d.text((n%5*480+200,n//5*270+250),k,fill='white'); n+=1
        g.close()
W.save('/tmp/w/fu.png')
