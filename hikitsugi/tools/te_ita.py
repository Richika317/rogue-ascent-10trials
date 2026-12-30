# 手の向きをためす: python3 te_ita.py 形態 出力 "x,y,z;x,y,z;.."(右手の角度) [fist] [前腕z]
import sys,io
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
fm=int(sys.argv[1]);V=[[float(a) for a in q.split(',')] for q in sys.argv[3].split(';')];fi=float(sys.argv[4]) if len(sys.argv)>4 else .3;I=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=420,height=420)); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async FM=>{const t=__t;t.hold(true);await t.begin(9);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM)t.form(FM);window.__cv=(cam,p)=>{const h=t.b.rig.n.handR,q=h.getWorldPosition(h.position.clone());cam.position.set(q.x-.6,q.y+.6,q.z+6);cam.fov=30;cam.updateProjectionMatrix();cam.lookAt(q.x+.2,q.y,q.z);return true};window.F0=()=>{const b=t.b;b.axw=99;b.ax=[];b.wait=99;b.gen=null;b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,16);t.p.inv=9}}''',fm)
    for v in V:
        g.evaluate('''([v,f])=>{const t=__t,K=t.b.rig.set.idle;for(const[,o]of K){o.handR=v.slice(0,3);o.handL=[v[0],-v[1],-v[2]];if(v.length>3)o.foreR=v.slice(3);o.fist=f}t.b.rig.pose('idle',20);for(let k=0;k<70;k++){F0();t.step(1/60)}F0();t.b.g.position.copy(t.b.pos);t.cam(1);t.draw()}''',[v,fi]); q=Image.open(io.BytesIO(g.screenshot())).convert('RGB');ImageDraw.Draw(q).text((8,6),str(v),fill='white');I.append(q)
    b.close()
c=min(6,len(I));O=Image.new('RGB',(420*c,420*-(-len(I)//c)))
for i,q in enumerate(I):O.paste(q,(i%c*420,i//c*420))
O.save(sys.argv[2])
