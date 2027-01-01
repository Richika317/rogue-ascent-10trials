# 補助骨 なし/あり を 大きく並べる。python3 hojo_miru.py 出力 キャラ "技:コマ:骨:角度;.."
import sys,io,re
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright as P
O,CH,L=sys.argv[1:4];S=420;FO=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',20)
EV={'連続':{0:"press('atk')",14:"press('atk')",40:"press('atk')",62:"press('atk')"},'反撃':{0:"p.ctr=1.2;press('atk')"},'ガード':{0:"key('k',1)"},'走り':{0:"key('w',1)"},'スキルA':{0:"press('skA')"},'スキルB':{0:"press('skB')"},'癒し':{0:"p.hp=30;press('heal')"},'よける':{0:"press('dodge')"},'立ち':{}}
Q=[q.split(':') for q in L.split(';')];C=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for off in (1,0):
        R=[]
        for w in dict.fromkeys(q[0] for q in Q):
            g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',e));g.add_init_script(("globalThis.HOJO0=1;" if off else "")+"localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,q:1,tut:1}))"%CH)
            g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt,#tips{display:none!important}')
            g.evaluate('''async()=>{const T=await import('three');const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);let q=7;Math.random=()=>{q=(q*16807)%2147483647;return q/2147483647};const p=t.p;let SC=p.rig.k.root;while(SC.parent)SC=SC.parent;const KP=new Set(SC.children);for(const o of SC.children)if(o.isPoints||o.geometry?.attributes?.iP||o.geometry?.attributes?.w)o.material.visible=false;
window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));window.G=()=>{t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,60);p.inv=9;t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.yaw=0;for(let i=0;i<60;i++)G();
window.D=(n,a)=>{for(const o of SC.children)if(!KP.has(o))o.visible=false;const c=t.cm,o=p.rig.k.nodes[n].getWorldPosition(new T.Vector3()),d=1.75;a*=Math.PI/180;c.fov=26;c.near=.05;c.updateProjectionMatrix();c.position.set(o.x+Math.sin(p.yaw+a)*d,o.y+.25,o.z+Math.cos(p.yaw+a)*d);c.lookAt(o);c.updateMatrixWorld(true);t.rd()}}''')
            qs=[q for q in Q if q[0]==w];m=max(int(q[1]) for q in qs)
            for t in range(m+1):
                if t in EV[w]: g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+EV[w][t]+"}")
                g.evaluate("()=>G()")
                for q in qs:
                    if int(q[1])==t: g.evaluate("([n,a])=>D(n,a)",[q[2],float(q[3])]);R.append((q,Image.open(io.BytesIO(g.screenshot())).convert('RGB')))
            g.close()
        C.append(R)
    b.close()
n=len(C[0]);o=Image.new('RGB',(S*n,S*2))
for k,R in enumerate(C):
    for i,(q,im) in enumerate(R): o.paste(im,(i*S,k*S));ImageDraw.Draw(o).text((i*S+6,k*S+4),('補助骨 なし ','補助骨 あり ')[k]+q[0]+q[1],font=FO,fill='#fff',stroke_width=3,stroke_fill='#000')
o.save(O)
