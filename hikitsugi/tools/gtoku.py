# ガードの姿勢を計算: 武器を体の前で縦に / 素手は腕を交差。python3 gtoku.py キャラ 0|1(素手)  → 関節の角度
import sys,json
from playwright.sync_api import sync_playwright as P
ch,x=sys.argv[1],int(sys.argv[2])
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport=dict(width=200,height=200)); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
    g.add_init_script("localStorage.setItem('tounotou1',JSON.stringify({floor:9,best:[],cards:[],diff:1,char:'"+ch+"',vs:0,vb:0,tut:1}))"); g.goto('http://localhost:8123/index.html'); g.wait_for_function('window.__t&&__t.s.mode==="title"',timeout=90000)
    print(json.dumps(g.evaluate('''async([ch,X])=>{const t=__t;t.hold(true);await t.begin(1);t.hold(true);t.skip();for(let k=0;k<600&&t.s.mode!=="fight";k++)t.step(1/60);const p=t.p,r=p.rig,k=r.k,n=k.nodes,V=n.handR.position.constructor;p.pos.set(0,0,6);p.yaw=0;for(let i=0;i<3;i++){p.st='x';t.step(1/60);p.pos.set(0,0,6);p.yaw=0}
      const base=X?{hips:[4,-10,0],chest:[4,4,0],up:[4,4,0],head:[2,4,0]}:{hips:[5,-24,0],chest:[5,0,0],up:[4,0,0],head:[-2,22,0]},st=ch!=='astral',N=['armR','foreR','handR','armL','foreL','handL'];
      let q=X?[-70,0,20,-90,0,0,0,0,0,-70,0,-20,-90,0,0,0,0,0]:st?[-76,0,18,-22,0,0,6,0,48,-84,0,-14,-18,0,0,0,0,0]:[-72,0,34,-58,0,0,-18,0,62,-78,0,-10,-46,0,0,0,0,0];const lo=[-150,-70,-60,-140,-60,-50,-70,-50,-80,-150,-70,-60,-140,-60,-50,-75,-60,-80],hi=[20,70,60,0,60,50,95,50,95,20,70,60,0,60,50,75,60,80],q0=q.slice();
      const W=(o,a=[0,0,0])=>{const v=o.localToWorld(new V(...a));return[v.x,v.y,v.z-6]},D=(a,b)=>(a[0]-b[0])**2+(a[1]-b[1])**2+(a[2]-b[2])**2;let info;
      const f=q=>{const P={...base};N.forEach((m,i)=>P[m]=q.slice(i*3,i*3+3));r.set.__g=P;r.pose('__g',99);r.update(1e-5,{});k.root.updateMatrixWorld(true);const hR=W(n.handR),hL=W(n.handL),eR=W(n.foreR),eL=W(n.foreL);let e=0;
        if(X)e=D(hR,[.10,1.24,.33])*60+D(hL,[-.10,1.24,.28])*60+D(eR,[-.17,.98,.24])*12+D(eL,[.17,.98,.24])*12;
        else{const a=W(n.weaponR,[0,0,.1]),c=W(n.weaponR,[0,0,1.1]),d=c.map((v,i)=>v-a[i]);
          // 斜め: 柄(石づき)は左下, 先は右上。右手の「にぎる点」と「にぎる向き」を 左右ひっくり返して 左手にも作る
          const g=n.handR.worldToLocal(n.weaponR.localToWorld(new V(0,0,0))),g2=n.handR.worldToLocal(n.weaponR.localToWorld(new V(0,0,1))).sub(g);const gL=W(n.handL,[-g.x,g.y,g.z]),gR=W(n.weaponR),o=W(n.handL,[0,0,0]),o2=W(n.handL,[-g2.x,g2.y,g2.z]),dl=o2.map((v,i)=>v-o[i]);
          const s=st?-.30:-.085,tL=gR.map((v,i)=>v+d[i]*s),tilt=st?[-.62,.78,.10]:[-.62,.78,.12],L=Math.hypot(...tilt);
          e=D(d,tilt.map(v=>v/L))*10+D(gR,st?[-.10,1.14,.34]:[.03,1.02,.35])*60+D(gL,tL)*160+(1-(dl[0]*d[0]+dl[1]*d[1]+dl[2]*d[2])/Math.hypot(...dl))*3+D(eR,[-.25,.93,.12])*4+D(eL,[.25,.90,.12])*4;info={d,gR,gL,dl,g:g.toArray(),miss:Math.sqrt(D(gL,tL))}}
        for(let i=0;i<18;i++)e+=((q[i]-q0[i])/180)**2*.05;info={...info,hR,hL,eR,eL};return e};
      let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647-.5;let e=f(q),sg=40;for(let i=0;i<26000;i++){const c=q.slice(),m=1+Math.floor((R()+.5)*3);for(let j=0;j<m;j++){const h=Math.floor((R()+.5)*17.999);c[h]=Math.min(hi[h],Math.max(lo[h],c[h]+R()*2*sg))}const z=f(c);if(z<e){e=z;q=c}sg=Math.max(1.2,sg*.9998)}f(q);const o={};N.forEach((m,i)=>o[m]=q.slice(i*3,i*3+3).map(v=>+v.toFixed(1)));return{e,o,info}}''',[ch,x]),ensure_ascii=False))
