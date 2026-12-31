# 同じコマの 前(HITO=0)と今を 近くで見る: python3 hito_miru.py 出力 キャラ "技:コマ,コマ;技:コマ" "角度,角度" [近さ=1.7]
import sys,io,re,os as _o
BASE=_o.environ.get('BASE')
#
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
O,CH,L,A=sys.argv[1:5];DI=sys.argv[5] if len(sys.argv)>5 else '1.7';A=[int(a) for a in A.split(',')];S=360
src=open('/home/claude/kata_dump.py').read();N=re.search(r'^N=.*$',src,re.M).group(0);exec(N);exec(src[src.index("W={'立ち'"):src.index("if len(sys.argv)>4")]);FO=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',20)
rows=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for h in (0,1):
        g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.add_init_script("globalThis.NOFX=%d;"%(1 if _o.environ.get('NOFX') else 0)+"globalThis.HANDV=%d;"%(1 if _o.environ.get('HAND') else 0)+"globalThis.HITO=%d;localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%(h or bool(BASE),CH))
        g.goto('http://localhost:%d/index.html'%(int(_o.environ.get('BP',8140)) if BASE and not h else 8123));g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt{display:none!important}')
        g.evaluate('''async(DI)=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);window.CA=0;window.LOW=%s;const V'''%__import__('os').environ.get('LOW','0')+'''=t.p.pos.constructor;
        window.__cv=(c,p)=>{if(window.NOFX){let r=p.rig.k.root;while(r.parent&&r.parent.parent)r=r.parent;const sc=r.parent;for(const o of sc.children)if(o!==r&&!o.isLight&&!o.isCamera)o.visible=false;sc.background=new (p.rig.k.root.position.constructor)().set?null:null;}const u=t.p.rig.n[window.HANDV?'handR':'up'].getWorldPosition(new V()),a=p.yaw+CA*Math.PI/180;c.fov=34;c.updateProjectionMatrix();c.position.set(u.x+Math.sin(a)*DI,u.y+.12,u.z+Math.cos(a)*DI);c.lookAt(u.x,u.y-.05-(window.LOW||0),u.z);return true};
        window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));window.HU=(z,n)=>{const p=t.p;p.inv=0;p.koT=n>20?0:9;p.sh=0;window.SAFE=0;t.hurt(n,{x:0,z:p.pos.z+z})};
        window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,window.BZ??60);if(window.SAFE)t.p.inv=9;t.p.hp=Math.max(30,t.p.hp);t.step(1/60)}}''',float(DI))
        k=0
        for q in L.split(';'):
            w,F=q.split(':');F=[int(x) for x in F.split(',')];s,n,ev=W[w]
            g.evaluate("()=>{const t=__t,p=t.p;for(const k of 'wasdk')key(k,0);window.BZ=60;window.SAFE=1;for(let i=0;i<150;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G()}");g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+s+"}")
            for f in range(max(F)+1):
                if f in ev:g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+ev[f]+"}")
                g.evaluate("()=>G()")
                if f in F:
                    I=[]
                    for a in A:
                        g.evaluate('a=>{CA=a;__t.draw()}',a);im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');ImageDraw.Draw(im).text((6,2),f"{'今' if h else '前'} {w} {f} {a}°",font=FO,fill='#fff',stroke_width=3,stroke_fill='#000');I.append(im)
                    if h==0:rows.append([I,None])
                    else:rows[k][1]=I;k+=1
        g.close()
    b.close()
if _o.environ.get('ONE'):
    F_=[z for r in rows for z in r[1]];n_=int(_o.environ['ONE']);W_=Image.new('RGB',(S*n_,S*(-(-len(F_)//n_))))
    for i,z in enumerate(F_):W_.paste(z,(i%n_*S,i//n_*S))
    W_.save(O);print(W_.size);sys.exit()
c=len(A)*2;per=max(1,4//len(A)) if len(A)<3 else 1;R=(len(rows)+per-1)//per;W_=Image.new('RGB',(S*c*per,S*R))
for i,(x,y) in enumerate(rows):
    for j in range(len(A)):W_.paste(x[j],(S*(i%per*c+j*2),i//per*S));W_.paste(y[j],(S*(i%per*c+j*2+1),i//per*S))
W_.save(O);print(W_.size)
