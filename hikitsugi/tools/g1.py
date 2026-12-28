# ゲームの中の 1コマを近くで撮る: python3 g1.py ボス番号 形態 出力 "角度,距離,高さ,ポーズ,コマ数;…" [JS]
import sys
from playwright.sync_api import sync_playwright as P
from PIL import Image
bi,fm,out,L=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],[q.split(',') for q in sys.argv[4].split(';')]; J=sys.argv[5] if len(sys.argv)>5 else ''; I=[]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=760,height=760)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000); g.add_style_tag(content='#hud,#res,#banner,#pop{display:none!important}')
    g.evaluate('''async([i,FM])=>{const t=__t;t.hold(true);await t.begin(i);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);if(FM)t.form(FM);window.CV=[0,9,3];window.__cv=(cam,p)=>{const b=t.b,x=CV[0]/57.3;cam.position.set(b.pos.x+Math.sin(x)*CV[1],CV[2]+.6,b.pos.z+Math.cos(x)*CV[1]);cam.fov=34;cam.updateProjectionMatrix();cam.lookAt(b.pos.x,CV[2],b.pos.z);return true};window.F0=()=>{const b=t.b;b.axw=99;b.ax=[];b.wait=99;b.gen=null;b.hp=b.max;b.yaw=0;b.pos.set(0,0,-3);t.p.pos.set(0,0,16);t.p.inv=9};for(let k=0;k<60;k++){F0();t.step(1/60)}}''',[bi,fm])
    for a,d,h,n,k in L:
        print(g.evaluate('''([a,d,h,n,k])=>{const t=__t;CV=[a,d,h];for(let i=0;i<40;i++){F0();t.b.rig.pose('idle',20);t.step(1/60)}for(const q of n.split('>')){t.b.rig.pose(q,20);for(let i=0;i<k;i++){F0();t.step(1/60)}}F0();t.b.g.position.copy(t.b.pos);t.cam(1);'''+J+'''t.draw();const S={};t.b.k.root.traverse(o=>{if(o.isMesh)S[o.material.name||o.material.type+(o.userData.line?'線':'')]=1});return Object.keys(S).join()}''',[float(a),float(d),float(h),n,int(k)])[:300]); g.screenshot(path='/tmp/_g.png'); I.append(Image.open('/tmp/_g.png').convert('RGB').copy())
W=Image.new('RGB',(760*len(I),760)); [W.paste(q,(760*i,0)) for i,q in enumerate(I)]; W.save(out)
