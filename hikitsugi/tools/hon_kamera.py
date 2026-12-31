# 本当の戦いのカメラで 技を 何コマかごとに見る: python3 hon_kamera.py 出力 キャラ 技 "コマ,コマ,…" [ボス番号] [PORT]
import sys,io,re
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
O,CH,w,fs=sys.argv[1:5];bi=int(sys.argv[5]) if len(sys.argv)>5 else 9;PT=sys.argv[6] if len(sys.argv)>6 else '8123';fs=[int(x) for x in fs.split(',')]
src=open('/home/claude/kata_dump.py').read();exec(re.search(r'^N=.*$',src,re.M).group(0));exec(src[src.index("W={'立ち'"):src.index("if len(sys.argv)>4")]);s,n,ev=W[w]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=960,height=540));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH);g.goto(f'http://localhost:{PT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.evaluate('''async i=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));window.HU=()=>{};
      window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,-4);t.p.inv=9;t.p.hp=Math.max(30,t.p.hp);t.step(1/60);t.cam(1/60)};t.p.pos.set(0,0,8);t.p.yaw=Math.PI;for(let i=0;i<120;i++)G()}''',bi)
    g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+s+"}");I=[]
    for f in range(max(fs)+1):
        if f in ev:g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[f]+"}")
        g.evaluate("()=>{G();__t.draw()}" if f in fs else "()=>G()")
        if f in fs:im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).convert('RGB');ImageDraw.Draw(im).text((8,520),f'{w} {f}',fill='#fff');I.append(im)
    b.close()
c=3;o=Image.new('RGB',(960*c,540*-(-len(I)//c)))
for i,q in enumerate(I):o.paste(q,(i%c*960,i//c*540))
o.save(O);print(o.size)
