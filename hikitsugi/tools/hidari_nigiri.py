# 左手の持ち方: 人さし指がわが 刃の方か(0に近い=順手, 180に近い=逆手)、にぎりと柄のすき間、ひじの向き: python3 hidari_nigiri.py PORT 技 (技は zenshin.py と同じ)
import sys,re,os
from playwright.sync_api import sync_playwright as P
PORT,w=sys.argv[1:3];src=open('zenshin.py').read();JS=eval(re.search(r"^JS=(\{.*\})$",src,re.M).group(1))
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_page(viewport=dict(width=64,height=64));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    r=g.evaluate('''async([js,n])=>{const t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,press=t.press;const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.pos.set(0,0,window.BZ??60);t.step(1/60)};window.PR=[];for(let i=0;i<60;i++)G();p.pos.set(0,0,-16);p.yaw=0;for(let i=0;i<10;i++)G();eval(js);const o=[],R=p.rig,V=p.pos.constructor,q=a=>R.n[a].getWorldPosition(new V());for(let f=0;f<n;f++){if(window.PR.includes(f))press('atk');G();R.k.root.parent.updateMatrixWorld(true);const W=R.n.weaponR,g0=q('weaponR'),d=W.localToWorld(new V(0,0,1)).sub(g0).normalize(),L=q('fgL11').sub(q('fgL41')).normalize(),RR=q('fgR11').sub(q('fgR41')).normalize(),pl=q('palmL').lerp(q('fgL21'),.6).sub(g0),al=pl.dot(d),gap=pl.clone().addScaledVector(d,-al).length();o.push([f,R.name,+(L.angleTo(d)*57.3).toFixed(0),+(RR.angleTo(d)*57.3).toFixed(0),+(gap*100).toFixed(1),+(al*100).toFixed(1)])}return o}''',[JS[w][0],JS[w][1]]);b.close()
print('コマ 型 左(人さし指がわと刃) 右 左のすき間cm 柄の上の場所cm')
for x in r: print(*x)
