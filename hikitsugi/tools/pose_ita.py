# ボスの姿勢を 1枚にならべる: python3 pose_ita.py ボス番号 形態 角度 距離 出力 "idle:1,w1:.8,s1:.2,..."  (名前:秒)
import sys,io
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright as P
bi,fm,ang,dist,out,ps=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],[q.split(':') for q in sys.argv[6].split(',')]
W,H=int(sys.argv[7]) if len(sys.argv)>7 else 480,int(sys.argv[8]) if len(sys.argv)>8 else 480
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=W,height=H)); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and print('CON',m.text[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async([i,a,D,FM])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM)t.form(FM);window.AN=a;window.__cv=(cam,p)=>{const b=t.b,x=AN/57.3;cam.position.set(b.pos.x+Math.sin(x)*D,b.h*.55,b.pos.z+Math.cos(x)*D);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(b.pos.x,b.h*.5,b.pos.z);return true};
      window.F0=()=>{const b=t.b;b.axw=99;b.ax=[];b.wait=99;b.gen=null;b.hp=b.max;b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,16);t.p.inv=9;t.p.v.set(0,0,0)};for(let k=0;k<90;k++){F0();t.step(1/60)}}''',[bi,ang,dist,fm]); I=[]
    for n,s,*a in ps:
        g.evaluate('''([n,s,a])=>{const t=__t;if(a!=null)AN=+a;if(n==='spin'){t.b.rig.spin=t.b.rig.set.spinV||-820}else t.b.rig.spin=0;t.b.rig.pose(n,20);for(let k=0;k<s*60;k++){F0();t.step(1/60)}F0();t.b.g.position.copy(t.b.pos);t.cam(1);t.draw()}''',[n,float(s),a[0] if a else None]); q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))).convert('RGB'); ImageDraw.Draw(q).text((8,6),n+' '+s,fill='white'); I.append(q)
    b.close()
c=min(len(I),4);O=Image.new('RGB',(W*c,H*-(-len(I)//c)))
for i,q in enumerate(I): O.paste(q,(i%c*W,i//c*H))
O.save(out,quality=90);print(O.size)
