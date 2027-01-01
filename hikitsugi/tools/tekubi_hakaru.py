# 手首で剣を扱っていないか: 技の間の [前腕と剣の角度, 手首が1コマに動いた角度, 剣先の速さ]。python3 tekubi_hakaru.py [港]
import sys
from playwright.sync_api import sync_playwright as P
PORT=sys.argv[1] if len(sys.argv)>1 else '8123'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=64,height=64));g.on('pageerror',lambda e:print('ERR',e))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,q:1,tut:1}))");g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    R=g.evaluate('''async()=>{const t=__t,T=await import('three');t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,N=p.rig.k.nodes,G=()=>{t.b.wait=99;t.b.gen=null;t.b.pos.set(0,0,60);p.inv=9;p.mp=100;t.step(1/60)},out={};
for(const [w,n,ev] of [['連続攻撃',110,{0:'atk',14:'atk',40:'atk',62:'atk'}],['反撃',45,{0:'ct'}]]){for(let i=0;i<90;i++)G();p.pos.set(0,0,-10);p.yaw=0;out[w]=[];let q0=null,t0=null;for(let i=0;i<n;i++){if(ev[i]){if(ev[i]==='ct')p.ctr=1.2;t.press('atk')}G();p.rig.k.root.updateWorldMatrix(true,true);const V=(n,z=0)=>N[n].localToWorld(new T.Vector3(0,0,z)),fo=V('handR').sub(V('foreR')).normalize(),tip=V('weaponR',1.1),bl=tip.clone().sub(V('weaponR',.1)).normalize(),q=N.foreR.getWorldQuaternion(new T.Quaternion()).invert().multiply(N.weaponR.getWorldQuaternion(new T.Quaternion()));
out[w].push([i,p.rig.name,Math.round(fo.angleTo(bl)*57.3),q0?Math.round(q0.angleTo(q)*57.3):0,t0?Math.round(tip.distanceTo(t0)*60):0]);q0=q;t0=tip}}return out}''');b.close()
for w,L in R.items():
    print('==',w)
    for n in dict.fromkeys(r[1] for r in L):
        M=[r for r in L if r[1]==n];F=[r for r in M if r[4]>35]
        if len(F)<2: continue
        print(f" {n:5s} 斬る間{len(F)}コマ  前腕と剣 {[r[2] for r in F]}  手首の動き/コマ {[r[3] for r in F]}")
