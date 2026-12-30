import sys,json
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for ch in ('astral','elfin','iya'):
        g=b.new_page();g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'%s',vs:0,vb:0,tut:1}))"%ch)
        g.goto('http://localhost:8123/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
        r=g.evaluate('''async()=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;
        const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.v.set(0,0,0);p.yaw=0;for(let i=0;i<60;i++)G();
        const R=p.rig,n=R.n,g=R.k.root.parent;g.updateMatrixWorld(true);const o={};for(const k of ['hips','chest','up','head','armR','foreR','handR','armL','foreL','handL','legL','shinL','footL','legR','shinR','footR','weaponR']){const v=g.worldToLocal(n[k].getWorldPosition(new T.Vector3()));o[k]=[v.x,v.y,v.z].map(x=>+x.toFixed(3))}
        const w=n.weaponR,q=v=>{const a=w.localToWorld(new T.Vector3(...v));g.worldToLocal(a);return [a.x,a.y,a.z].map(x=>+x.toFixed(3))};o.saki=q([0,0,1.1]);o.shiri=q([0,0,-.8]);const bb=new T.Box3().setFromObject(w);
        const m=new T.Matrix4().copy(w.matrixWorld).invert();const B=new T.Box3();w.traverse(c=>{if(c.isMesh&&c.geometry){c.geometry.computeBoundingBox();B.union(c.geometry.boundingBox.clone().applyMatrix4(c.matrixWorld).applyMatrix4(m))}});o.box=[B.min.toArray(),B.max.toArray()].map(a=>a.map(x=>+x.toFixed(2)));o.par=n.hips.parent===R.k.root;o.rest=R.rest.hips.toArray();o.qp=R.k.q.hips.p.toArray();
        o.fq=['footL','footR'].map(k=>n[k].getWorldQuaternion(new T.Quaternion()).toArray());return o}''')
        print(ch);[print('  ',k,v) for k,v in r.items()]
        g.close()
    b.close()
