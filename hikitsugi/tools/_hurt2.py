# 起き上がり(など)の 足のぶれを 1コマずつ測る: python3 okiashi.py PORT キャラ [種類 blow|hurt|heal|down] [始めの型の名前]
import sys,numpy as np
from playwright.sync_api import sync_playwright as P
PORT,CH=sys.argv[1:3];KD=sys.argv[3] if len(sys.argv)>3 else 'blow';ST=sys.argv[4] if len(sys.argv)>4 else 'rise'
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%CH)
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    r=g.evaluate('''async([KD,ST])=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,out=[];
    const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.hp=b.max;b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,0);p.v.set(0,0,0);p.yaw=0;p.hp=p.max;p.mp=100;p.inv=0;p.sh=0;for(let i=0;i<20;i++)G();p.inv=0;
    if(KD==='blow'){p.koT=0;t.hurt(60,{x:0,z:4})}else if(KD==='hurt'){p.koT=9;t.hurt(8,{x:0,z:4})}else if(KD==='heal'){p.hp=30;t.press('heal')}else t.kill();
    let on=0,n=0;for(let f=0;f<260&&n<75;f++){G();if(p.rig.name===ST)on=1;if(!on)continue;n++;const g=p.rig.k.root.parent;g.updateMatrixWorld(true);const o=[];for(const k of ['hips','shinL','footL','shinR','footR']){const v=p.rig.n[k].getWorldPosition(new T.Vector3());o.push(v.x*100,v.y*100,v.z*100)}for(const k of ['footL','footR']){const q=new T.Vector3(0,0,1).applyQuaternion(p.rig.n[k].getWorldQuaternion(new T.Quaternion()));o.push(q.x*57,q.y*57,q.z*57)}const Z=p.rig._fu,j=p.rig.j;out.push([p.rig.name,o,[p.rig.gy.toFixed(3),Z?Z.w.toFixed(2):'-',(p.rig._ks.t).toFixed(3),j.footR.f.map(x=>x.toFixed(0)).join(),j.shinR.f.map(x=>x.toFixed(0)).join(),j.legR.f.map(x=>x.toFixed(0)).join(),p.pos.z.toFixed(3),p.sp.toFixed(2),p.rig.k.root.rotation.x.toFixed(3)].join(' ')])}return out}''',[KD,ST]);b.close()
for i,x in enumerate(r[int(sys.argv[5]):int(sys.argv[6])]): print(i+int(sys.argv[5]),x[0],x[2])
