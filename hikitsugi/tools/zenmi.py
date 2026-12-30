# 全身を4方向から大きく: python3 zenmi.py 出力.png PORT 技 コマ,コマ,… (技= re ct sa im / 環境 CAS=角度,… H=足 か 上 か 全 NOFX=1)
import sys,os,io,re,numpy as np
from playwright.sync_api import sync_playwright as P
from PIL import Image,ImageDraw,ImageFont
OUT,PORT,w=sys.argv[1:4];K=[int(x) for x in sys.argv[4].split(',')];CAS=[float(x) for x in os.environ.get('CAS','0,70,180,-70').split(',')];H=os.environ.get('H','全');S=int(os.environ.get('S','400'))
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zenshin.py')).read();JS=eval(re.search(r"^JS=(\{.*\})$",src,re.M).group(1))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=S,height=S));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async(H)=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;
    window.G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,window.BZ??60);t.step(1/60)};window.BR=t.b.rig.k?.root||t.b.root;
    window.__cv=(cam,q)=>{const h=p.rig.n[H==='足'?'hips':H==='上'?'up':'hips'].getWorldPosition(new T.Vector3()),a=q.yaw+(window.CA||0),d=H==='全'?3.0:1.9,y=H==='足'?-.42:H==='上'?.05:.06;cam.position.set(h.x+Math.sin(a)*d,h.y+y+(H==='足'?.35:.45),h.z+Math.cos(a)*d);cam.fov=H==='全'?34:36;cam.near=.03;cam.updateProjectionMatrix();cam.lookAt(h.x,h.y+y,h.z);if(window.BR)window.BR.visible=false;const r=p.rig.k.root;let top=r;while(top.parent)top=top.parent;top.traverse(o=>{if(o.material&&(o.material.transparent||o.isInstancedMesh)&&!o.userData._h){let u=o,me=0;while(u){if(u===r)me=1;u=u.parent}if(!me){o.userData._h=1;Object.defineProperty(o,'visible',{get:()=>false,set(){},configurable:true})}}});return true}
    for(let i=0;i<60;i++)G();p.pos.set(0,0,-16);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<10;i++)G();window.PR=[]}''',H)
    g.evaluate("()=>{const t=__t,p=t.p,press=t.press;"+JS[w][0]+"}");W=Image.new('RGB',(S*len(CAS),S*len(K)));ft=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',18)
    VID=os.environ.get('VID');VL=[]
    for f in range(max(K)+1):
        n=g.evaluate("i=>{if(window.PR&&window.PR.includes(i))__t.press('atk');G();return __t.p.rig.name}",f)
        if VID:
            g.evaluate('a=>{window.CA=a*Math.PI/180;__t.draw()}',CAS[0]);VL.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB').tobytes());continue
        if f in K:
            for c,a in enumerate(CAS):
                g.evaluate('a=>{window.CA=a*Math.PI/180;__t.draw();__t.draw()}',a);im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');ImageDraw.Draw(im).text((6,4),f'{f} {n} {a:.0f}',font=ft,fill='white',stroke_width=2,stroke_fill='black');W.paste(im,(S*c,S*K.index(f)))
    b.close()
    if VID:
        import pickle;pickle.dump([(w,VL)],open(OUT,'wb'))
    else: W.save(OUT)
