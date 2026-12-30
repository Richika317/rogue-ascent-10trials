import sys
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto('http://localhost:8123/index.html?tk='+sys.argv[1]);g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    print(g.evaluate('''async()=>{const T=await import('three'),t=__t;t.hold(true);await t.begin(0);t.hold(true);t.skip();for(let k=0;k<900&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p;
    const G=()=>{const b=t.b;b.wait=99;b.gen=null;b.axw=99;b.ax=[];b.bst=0;b.pos.set(0,0,60);t.step(1/60)};for(let i=0;i<60;i++)G();p.pos.set(0,0,-10);p.yaw=0;globalThis.TEKUBI=+(new URLSearchParams(location.search).get('tk')??1);p.inv=0;p.koT=0;p.sh=0;t.hurt(60,{x:0,z:-6});const L=[];const W=k=>k+' '+p.rig.n[k].getWorldPosition(new T.Vector3()).sub(p.pos).toArray().map(x=>x.toFixed(3)).join(',');
    for(let f=0;f<120;f++){G();const n=p.rig.n,bad=[];for(const k in n){n[k].updateWorldMatrix(true,false);if(!n[k].matrixWorld.elements.every(Number.isFinite))bad.push(k)}const w=n.weaponR.matrixWorld.elements;const q=n.weaponR.localToWorld(new T.Vector3(0,0,1.0)),h=n.handR.getWorldPosition(new T.Vector3());p.rig.k.root.parent.updateMatrixWorld(true);if(bad.length||f%6===0)if([60,102].includes(f)){L.push(['hips','chest','up','armR','foreR','handR','armL','handL','shinL','footL','footR'].map(W).join(' | '))}L.push([f,p.rig.name,'saki',q.y.toFixed(2),'te',h.y.toFixed(2),'gawa',(q.x-h.x).toFixed(2),(q.z-h.z).toFixed(2),bad.slice(0,6).join(),n.weaponR.visible,[w[12],w[13],w[14]].map(x=>+x.toFixed(2)).join(),n.weaponR.scale.x.toFixed(2),[p.pos.x,p.pos.y,p.pos.z].map(x=>+x.toFixed(2)).join()].join(' '))}
    const vis=[];p.rig.k.root.parent.traverse(o=>{if(o.isMesh)vis.push(o.name+':'+o.visible+':'+(o.material.name||'')+':'+o.frustumCulled)});return L.join('\\n')+'\\n'+vis.join(' ')}'''))
    b.close()
