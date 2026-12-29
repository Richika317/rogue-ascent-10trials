# 走る時の剣のぶれ: python3 ken_bure.py [PORT] → 剣の向き(上下・左右の角度)と 手・剣先のゆれ幅(体から見て)
import sys,json,numpy as np
from playwright.sync_api import sync_playwright as P
PORT=sys.argv[1] if len(sys.argv)>1 else '8123'
src=open('/home/claude/hashiri_view.py').read();JS=src[src.index("g.evaluate('''")+14:src.index("''')")]
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport=dict(width=200,height=120));g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'astral',vs:0,vb:0,tut:1}))")
    g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000);g.evaluate(JS)
    g.keyboard.down('KeyW');g.evaluate('()=>{for(let i=0;i<8;i++)F();__t.p.pos.set(0,0,-20);for(let i=0;i<50;i++)F()}')
    r=g.evaluate('''async()=>{const THREE=await import('three'),p=__t.p,N=p.rig.k.nodes,out=[];const names=Object.keys(N).filter(n=>/weap|sword|tip|blade|hand/i.test(n));
     for(let i=0;i<104;i++){F();p.rig.k.root.parent.updateMatrixWorld(true);const o={};for(const n of names){const v=new THREE.Vector3(),q=new THREE.Quaternion();N[n].getWorldPosition(v);N[n].getWorldQuaternion(q);o[n]=[v.x-p.pos.x,v.y,v.z-p.pos.z,q.x,q.y,q.z,q.w]}out.push(o)}
     const h=N.handR;const kids=[];h.traverse(c=>{if(c.isMesh||c.name)kids.push([c.name,c.type,c.position.toArray().map(x=>+x.toFixed(2))])});return {names,out,kids:kids.slice(0,40),wk:Object.keys(p.rig.k).join()}}''');b.close()
json.dump(r,open('/tmp/ken.json','w'))
print(r['names'],r['kids'][:12],r['wk'])
from scipy.spatial.transform import Rotation as R
for n in r['names']:
    if not n.lower().startswith(('hand','weap','sword','tip')): continue
    a=np.array([o[n] for o in r['out']]);q=R.from_quat(a[:,3:]);m=q.mean();d=np.degrees((m.inv()*q).magnitude());print(n,'位置のゆれ幅cm(横,上下,前後)',(np.ptp(a[:,:3],axis=0)*100).round(1),'向きのぶれ度 最大',d.max().round(1),'各軸の向き幅',[ [round(float(x),1) for x in np.degrees(np.ptp(np.stack([np.arcsin(v[:,1].clip(-1,1)),np.unwrap(np.arctan2(v[:,0],v[:,2]))],1),axis=0))] for v in (q.apply([1,0,0]),q.apply([0,1,0]),q.apply([0,0,1]))])
