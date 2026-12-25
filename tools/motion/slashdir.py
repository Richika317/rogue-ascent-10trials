# 剣先の通り道から 斬撃の光の面と向きを測る (体の向き基準: x 左, y 上, z 前)
import json,re
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8123/ik.html'); g.wait_for_function('window.rdy',timeout=30000)
    r=g.evaluate('''async()=>{const THREE=await import('three');const {makeGirl}=await import('./js/girl.js');const {Rig}=await import('./js/rig.js');const {SETS,SWORD}=await import('./js/motion.js');const k=await makeGirl('astral'),R={};const V=(...a)=>new THREE.Vector3(...a);
      for(const n of ['k1','k2','k3','k4']){const a=SWORD.g.find(q=>q.w===n).a,r=new Rig(k,SETS.astral);r.pose('idle',99);const o={ground:true,free:false,speed:0,look:0,vel:{f:0,s:0,u:0},turn:0};for(let i=0;i<60;i++)r.update(1/60,o);r.pose(n,40);const pts=[];let t=0;while(t<a+.09){r.update(1/960,o);t+=1/960;k.root.updateMatrixWorld(true);if(t>a-.075)pts.push([t,k.nodes.weaponR.localToWorld(V(0,0,1.1)),k.nodes.armR.getWorldPosition(V())])}
        let c=V();pts.forEach(q=>c.add(q[2]));c.multiplyScalar(1/pts.length);let L=0;const s=[0];for(let i=1;i<pts.length;i++){L+=pts[i][1].distanceTo(pts[i-1][1]);s.push(L)}
        const at=f=>{const i=s.findIndex(x=>x>=L*f);return pts[i<0?pts.length-1:i]};
        // 面の向き: 通り道の外積の合計
        const N=V();for(let i=1;i<pts.length;i++)N.add(V().subVectors(pts[i-1][1],c).cross(V().subVectors(pts[i][1],c)));N.normalize();const sum=V();for(let i=1;i<pts.length;i++)sum.addScaledVector(V().subVectors(pts[i][1],c).normalize(),s[i]-s[i-1]);const m=sum.addScaledVector(N,-sum.dot(N)).normalize();
        let A=0;for(let i=1;i<pts.length;i++)A+=V().subVectors(pts[i-1][1],c).projectOnPlane(N).angleTo(V().subVectors(pts[i][1],c).projectOnPlane(N));
        R[n]={m:m.toArray().map(x=>+x.toFixed(3)),n:N.toArray().map(x=>+x.toFixed(3)),p:c.toArray().map(x=>+x.toFixed(2)),ang:+Math.min(3.6,A).toFixed(2),at:+at(.5)[0].toFixed(3),hit:a,tip:[.1,.5,.9].map(f=>at(f)[1].toArray().map(x=>+x.toFixed(2)))}}
      return R}''')
    for n in r: print(n,r[n])
json.dump(r,open('slashdir.json','w'))
