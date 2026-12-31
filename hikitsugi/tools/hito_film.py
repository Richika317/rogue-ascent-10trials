# 前(HITO=0,ME=0)と今を 並べた 半分の速さの動画: python3 hito_film.py 出力.mp4 キャラ "技:角度:始,終;…"
import sys,io,re,os,subprocess
BASE=os.environ.get('BASE')
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
O,CH,L=sys.argv[1:4];S=520
src=open('/home/claude/kata_dump.py').read();exec(re.search(r'^N=.*$',src,re.M).group(0));exec(src[src.index("W={'立ち'"):src.index("if len(sys.argv)>4")]);FO=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',22);A={0:[],1:[]}
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for h in (0,1):
        g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.add_init_script("globalThis.HITO=%d;globalThis.ME=%d;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%(h or bool(BASE),h or bool(BASE),CH))
        g.goto('http://localhost:%d/index.html'%(int(os.environ.get('BP',8140)) if BASE and not h else 8123));g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt{display:none!important}')
        g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.CA=0;
        window.__cv=(c,p)=>{const a=p.yaw+CA*Math.PI/180;c.fov=38;c.updateProjectionMatrix();const MA=%s,fx=p.pos.x+Math.sin(p.yaw)*MA,fz=p.pos.z+Math.cos(p.yaw)*MA,DD=2.9+MA*.9;c.position.set(fx+Math.sin(a)*DD,p.pos.y*.8+1.25,fz+Math.cos(a)*DD);c.lookAt(fx,p.pos.y*.8+.8,fz);return true};
        window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));window.HU=(z,n)=>{const p=t.p;p.inv=0;p.koT=n>20?0:9;p.sh=0;window.SAFE=0;t.hurt(n,{x:0,z:p.pos.z+z})};
        window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,window.BZ??60);if(window.SAFE)t.p.inv=9;t.p.hp=Math.max(30,t.p.hp);t.step(1/60)}}'''%os.environ.get('MAE','0'))
        for q in L.split(';'):
            w,a,r=q.split(':');r=[int(x) for x in r.split(',')];s,n,ev=W[w]
            g.evaluate("a=>{const t=__t,p=t.p;CA=a;for(const k of 'wasdk')key(k,0);window.BZ=60;window.SAFE=1;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}",int(a));g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+s+";window.BZ=60}")
            for f in range(r[1]+1):
                if f in ev:g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[f]+"}")
                g.evaluate("()=>{G();__t.draw()}" if f>=r[0] else "()=>G()")
                if f>=r[0]:im=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))).convert('RGB');ImageDraw.Draw(im).text((8,6),('今  ' if h else '前  ')+w,font=FO,fill='#fff',stroke_width=3,stroke_fill='#000');A[h].append(im)
        g.close()
    b.close()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{S*2+4}x{S}','-r','30','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',O],stdin=subprocess.PIPE)
for x,y in zip(A[0],A[1]):
    o=Image.new('RGB',(S*2+4,S),'white');o.paste(x,(0,0));o.paste(y,(S+4,0));ff.stdin.write(o.tobytes())
ff.stdin.close();ff.wait();print(O,len(A[0]))
