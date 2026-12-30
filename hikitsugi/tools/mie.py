# 見やすさの前後くらべ: python3 mie.py 出力 F キャラ ボス 種類 | python3 mie.py 出力 T ボス  (8140=前, 8123=今)
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image
OUT,MD=sys.argv[1:3];CH=sys.argv[3] if MD=='F' else 'astral';LV=int(sys.argv[4] if MD=='F' else sys.argv[3]);KD=sys.argv[5] if MD=='F' else '';R=[]
with P() as p:
    for port in(8140,8123):
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=800,height=450));g.on('pageerror',lambda e:print('ERR',str(e)[:300]));I=[]
        g.add_init_script("let __s=7;Math.random=()=>(__s=(__s*16807)%2147483647)/2147483647;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+CH+"',vs:0,vb:0,tut:1}))");g.goto(f'http://localhost:{port}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        g.evaluate("""async(lv)=>{const t=__t;t.hold(true);await t.begin(lv);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const b=t.b,p=t.p;window.Z=()=>{b.gen=null;b.wait=99;b.axw=99;b.ax=[];b.nextUlt=false};for(let k=0;k<60;k++){Z();p.inv=9;b.pos.set(0,0,0);p.pos.set(0,0,7);t.step(1/60)}t.cam(90)}""",LV)
        if MD=='F':
            g.evaluate("k=>{__t.b.fateT=1;__t.b.fateK=k;__t.press('fate')}",KD);seq=[8]*20
        else:
            g.evaluate("""()=>{const A=__t.b.A,p=__t.p;for(const [x,z,T] of [[0,7,1.5],[2.5,9,1.9],[-3,6,2.2],[4,4,1.7],[-1,11,2.4]])A.tele({shape:'circle',x,z,r:3,T,dmg:0,raw:1});A.tele({shape:'circle',x:0,z:0,r:A.R,T:2.0,dmg:0,wide:1});setTimeout(()=>0,0)}""");seq=[12]*20
        for i,n in enumerate(seq):
            if MD=='T' and i==11:g.evaluate("()=>{const A=__t.b.A;A.ring({x:0,z:0,spd:9,dmg:0});setTimeout(()=>0)}")
            if MD=='T' and i==14:g.evaluate("()=>{const A=__t.b.A;A.ring({x:0,z:0,spd:9,dmg:0})}")
            g.evaluate("n=>{for(let i=0;i<n;i++){Z();__t.p.inv=9;__t.step(1/60);__t.cam(1)}__t.draw()}",n);I.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((400,225)))
        R.append(I);b.close()
N=10;O=Image.new('RGB',(400*5,225*8+20),'red')
for k,I in enumerate(R):
    J=[I[i] for i in range(0,20)]
    J=[J[i] for i in ((0,1,2,3,4,5,6,8,10,12,14,15,16,17,18,19,7,9,11,13)[:20])];J=[I[i] for i in range(20)]
    for i,m in enumerate(J):O.paste(m,(i%5*400,(k*4+i//5)*225+k*20))
O.save(OUT)
