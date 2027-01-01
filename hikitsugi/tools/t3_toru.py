# 3Dタイトルを撮る: python3 t3_toru.py 出力.png [港] [大きさ] [場面,..] [進み,..] [gate]
import sys,io
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw
a=sys.argv+['']*6;O=a[1];PORT=a[2] or '8123';W,H=(int(v) for v in (a[3] or '960x540').split('x'));SC=[int(v) for v in (a[4] or '0,1,2,3,4,5,6').split(',')];U=[float(v) for v in (a[5] or '.1,.5,.9').split(',')];G=a[6]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' and 'accounts' not in m.text and 'Failed to load' not in m.text else 0)
    g.add_init_script("globalThis.T3F=1;localStorage.setItem('tounotou1',JSON.stringify({floor:2,top:2,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html'+('?gate' if G else ''));g.wait_for_function('window.__t&&__t.s.mode==="title"&&__t.t3',timeout=90000);g.add_style_tag(content='#soft{display:none!important}*{transition:none!important}#tfd{opacity:0!important}')
    g.evaluate("async()=>{const t=__t;t.hold(true);t.t3.hold=true;window.need=1;await new Promise(r=>setTimeout(r,2500));for(let i=0;i<200&&!(t.t3.s.a);i++)await new Promise(r=>setTimeout(r,100))}")
    L=[]
    for n in SC:
        g.evaluate("async(n)=>{const t=__t,x=t.t3;const p=x.go(n);await p;}",n)
        t=0
        for u in U:
            s=g.evaluate("(u)=>{const t=__t,x=t.t3,T=[13,11,10,11,8,10,12][x.s.n];while(x.s.t<u*T){x.tick(1/30)}t.rd();return x.s}",u)
            im=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB');ImageDraw.Draw(im).text((W-130,4),f'{n} u{u}',fill='yellow',font_size=18);L.append(im);print(s)
    c=len(U);o=Image.new('RGB',(W*c,H*len(SC)));[o.paste(im,(i%c*W,i//c*H)) for i,im in enumerate(L)];o.save(O);b.close()
