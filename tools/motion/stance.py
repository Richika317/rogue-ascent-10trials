import json,re
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8123/ik.html'); g.wait_for_function('window.rdy',timeout=60000)
    r=g.evaluate('''async()=>{const THREE=await import('three');const {makeGirl}=await import('./js/girl.js');const {Rig,SPRINT,RUNH}=await import('./js/rig.js');const {SETS}=await import('./js/motion.js');const k=await makeGirl('astral');const r=new Rig(k,SETS.astral);r.pose('run',99);const o={ground:true,free:true,speed:10.2,look:0,vel:{f:10,s:0,u:0},turn:0};for(let i=0;i<60;i++)r.update(1/60,o);
     const at=t=>{r.ph=t/18*Math.PI*2;for(let i=0;i<3;i++){r.ph=t/18*Math.PI*2;r.gy=RUNH[0]+RUNH[1]*Math.cos(((t/9)%1-.8)*Math.PI*2)-.854;r.update(1e-7,o)}k.root.updateMatrixWorld(true);const f=S=>Math.min(...r.ft.filter(([a])=>a.name==='foot'+S).map(([a,p])=>a.localToWorld(p.clone()).y));return [f('R'),f('L'),k.nodes.hips.getWorldPosition(new THREE.Vector3()).y]};
     for(let it=0;it<14;it++)for(const q of SPRINT){if(q[0]>5)continue;const y0=at(q[0])[0],f0=q[2];q[2]=f0+1.5;const y1=at(q[0])[0];q[2]=f0;const d=(y1-y0)/1.5;let st=Math.abs(d)>1e-5?-y0/d:0;st=Math.max(-8,Math.min(8,st));q[2]=Math.max(3,Math.min(75,f0+st*.8));if(Math.abs(at(q[0])[0])>.008&&(q[2]<=3||q[2]>=75))q[1]+=(at(q[0])[0]>0?-1:1)*Math.sign(q[1])*1.0}
     const R=[];for(let t=0;t<9;t+=.75){const v=at(t);R.push([t,...v.map(z=>(z*100).toFixed(1))].join(' '))}return {S:SPRINT.map(q=>q.map(z=>+z.toFixed(1))),R}}''')
    print(r['S']); print('コマ 右足 左足 腰'); print('\n'.join(r['R']))
f='/home/claude/game/js/rig.js'; s=open(f).read(); s=re.sub(r"SPRINT=\[\[.*?\]\],DAR=",lambda m:"SPRINT="+json.dumps(r['S'],separators=(',',':'))+",DAR=",s,count=1); open(f,'w').write(s)
