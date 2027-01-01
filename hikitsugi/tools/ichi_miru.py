# 1つの技を1コマずつ 3方向(前ななめ・右・上)で並べる。python3 ichi_miru.py 出力 技 コマ,.. [港]
import sys,io
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
O,W,F=sys.argv[1:4];PORT=sys.argv[4] if len(sys.argv)>4 else '8123';F=[int(x) for x in F.split(',')];S=330
EV={'k1':{0:"press('atk')"},'ct':{0:"p.ctr=1.2;press('atk')"},'連続':{0:"press('atk')",14:"press('atk')",40:"press('atk')",62:"press('atk')"},'走りk1':{0:"key('w',1)",20:"press('atk')"}}[W]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',e))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,q:1,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,.hud,#res,#banner,#pop,#hurt,#tips{display:none!important}')
    g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;let SC=p.rig.k.root;while(SC.parent)SC=SC.parent;const KP=new Set(SC.children);for(const o of SC.children)if(o.isPoints||o.geometry?.attributes?.iP||o.geometry?.attributes?.w)o.material.visible=false;
window.key=(k,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:'Key'+k.toUpperCase(),key:k,bubbles:true}));window.G=()=>{t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,60);p.inv=9;t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.yaw=0;for(let i=0;i<40;i++)G();
window.D=(a,h,d)=>{for(const o of SC.children)if(!KP.has(o))o.visible=false;const c=t.cm,o=p.pos;a*=Math.PI/180;c.fov=30;c.updateProjectionMatrix();c.position.set(o.x+Math.sin(p.yaw+a)*d,h,o.z+Math.cos(p.yaw+a)*d);c.lookAt(o.x,1.0,o.z);c.updateMatrixWorld(true);t.rd()}}''')
    C=[]
    for t in range(max(F)+1):
        if t in EV: g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+EV[t]+"}")
        g.evaluate("()=>G()")
        if t in F:
            col=[]
            for a,h,d in ((35,1.4,4.4),(-90,1.2,4.4),(180,2.6,4.2)): g.evaluate("([a,h,d])=>D(a,h,d)",[a,h,d]);col.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
            C.append((t,col))
    b.close()
o=Image.new('RGB',(S*len(C),S*3))
for i,(t,c) in enumerate(C):
    for k,im in enumerate(c): o.paste(im,(i*S,k*S))
    ImageDraw.Draw(o).text((i*S+6,6),f'{t}',fill='yellow',font_size=26)
o.save(O)
