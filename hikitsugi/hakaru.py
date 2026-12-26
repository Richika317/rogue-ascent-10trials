# アストラルの剣の振り k1〜k4 を測る → /tmp/ast.json
import json
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=400,height=225)); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    r=g.evaluate('''async()=>{const t=__t;t.hold(true);await t.begin(3);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);
    const THREE=await import('three'),R=t.p.rig,k=R.k,rt=k.root,out={};const inv=new THREE.Matrix4(),V=()=>new THREE.Vector3(),Q=()=>new THREE.Quaternion();const nm=Object.keys(k.nodes);
    const wp=n=>{const v=V();k.nodes[n].getWorldPosition(v);return v.applyMatrix4(inv)},r5=a=>a.map(x=>+x.toFixed(5));
    const snap=()=>{rt.parent.updateMatrixWorld(true);inv.copy(rt.matrixWorld).invert();const o={P:{},E:{}};for(const n of ['hips','armR','foreR','handR','armL','foreL','handL','legR','legL','shinR','shinL','footR','footL','head'])if(k.nodes[n])o.P[n]=r5(wp(n).toArray());for(const n in R.j)if(R.j[n].f)o.E[n]=r5(R.j[n].f);
      const w=k.nodes.weaponR,m=new THREE.Matrix4().multiplyMatrices(inv,w.matrixWorld),q=Q();m.decompose(V(),q,V());o.W=r5([V().set(1,0,0).applyQuaternion(q),V().set(0,1,0).applyQuaternion(q),V().set(0,0,1).applyQuaternion(q)].flatMap(v=>v.toArray()));o.WP=r5(wp('weaponR').toArray());return o};
    let bx=null;k.nodes.weaponR.traverse(o=>{if(o.isMesh){o.geometry.computeBoundingBox();const b=o.geometry.boundingBox;(bx=bx||[]).push([o.name,b.min.toArray(),b.max.toArray(),o.quaternion.toArray(),o.scale.toArray()])}});
    R.pose('idle',99);for(let i=0;i<120;i++)R.update(1/120,{look:0,ground:true});out.rest=snap();
    for(const n of ['k1','k2','k3','k4']){R.pose('idle',99);for(let i=0;i<60;i++)R.update(1/120,{look:0,ground:true});R.pose(n,20);const L=[];const E=R.clip.end;for(let i=0;i<=E*240;i++){R.update(1/240,{look:0,ground:true});L.push([+((i+1)/240).toFixed(4),snap()])}out[n]=L}
    // 骨の休みの形
    for(const n in R.j)R.j[n].c=[0,0,0];return{out,nm,bx}}''')
    json.dump(r['out'],open('/tmp/ast.json','w')); print(r['nm']); print(json.dumps(r['bx'])[:900]); print({k:len(v) for k,v in r['out'].items()}); print(r['out']['rest'])
