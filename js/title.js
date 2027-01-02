// タイトルの3D: 本物のステージに 本物のキャラ(と 今の層のボス)を立たせ, 場面を 次々に切りかえる(59章)
// 顔(まばたき・目線)は faceStep = 店でも使う
// 場面: st=ステージ c=[だれ, x, z, 向き, 型][]  だれ: 0=選んでいるキャラ 1=もう1人  cam(u)=[カメラx,y,z, 見る所x,y,z, 画角]  u=0〜1 (場面の進み)
import * as THREE from 'three';
const {sin,cos,PI,min,max,exp,atan2,hypot}=Math,mix=(a,b,t)=>a+(b-a)*t,wrap=a=>atan2(sin(a),cos(a)),ss=t=>{t=min(1,max(0,t));return t*t*(3-2*t)};
const path=(a,b)=>u=>a.map((v,i)=>mix(v,b[i],u));
const SC=[
 {st:3,T:13,c:[[0,-.52,3.2,.30],[1,.56,2.9,-.34]],win:1.1,cam:path([.9,.62,8.1,.05,1.06,3,30],[-.55,.78,6.9,.05,1.10,3,30])},            // 2人並び: 下から ゆっくり寄る
 {st:4,T:11,c:[[0,0,5,PI]],wind:5,cam:path([1.1,.42,8.5,.1,1.28,4,36],[-.25,1.35,8.9,.0,1.55,2,36])},                                    // 後ろ姿と城: カメラが上がる
 {st:5,T:10,c:[[1,0,4,.25]],wind:2.2,cam:path([1.05,1.25,6.3,.02,1.20,4,26],[-.35,1.32,5.95,0,1.23,4,26])},                              // 顔のアップ
 {st:-1,T:11,boss:1,c:[[0,-1.05,8.3,PI-.14],[1,.98,8.3,PI+.12]],wind:3,cam:path([-.45,.42,13.2,0,2.1,0,42],[.35,.62,12.2,0,2.45,0,42])},     // 今の層のボスと 向き合う
 {st:6,T:8,run:7.2,c:[[0,0,0,0]],cam:0},                                                                                                // 走る: 円の上を 走り続ける
 {st:2,T:10,c:[[0,0,4,-.25]],wind:3.4,pose:'guard',cam:path([-1.15,1.0,6.5,.0,1.12,4,27],[.5,1.15,6.1,.02,1.14,4,27])},                 // 炎の中で 構える
 {st:9,T:12,c:[[0,-.55,6,PI-.1],[1,.6,6.3,PI+.12]],wind:2.4,cam:path([0,2.6,13.2,0,2.6,-6,42],[0,.9,9.9,0,2.3,-6,42])}];               // 最後の門の前: 後ろから 近づく
// 顔: まばたきは 平均3秒(たまに2回)。目は カメラの方を見て, 時々 よそを見る
export function faceStep(a,dt,cam,md,P,Q,H){const m=a.k.mood;if(!m)return;m(md);const E=m.eye;if(!E)return;a.bk-=dt;if(a.b<0){if(a.bk<0)a.b=0}else{a.b+=dt;if(a.b>.28){a.b=-1;a.bk=Math.random()<.12?.14:min(8,.9-2.4*Math.log(1-Math.random()))}}
    let k=0;if(a.b>=0){const o=min(1,max(0,(a.b-.11)/.17));k=a.b<.07?(a.b/.07)**1.4:(1-o)**1.7}
    a.gn-=dt;if(a.gn<0){a.gn=.8+Math.random()*2.6;const c=Math.random()<.6;a.ox=c?0:(Math.random()-.5)*.016;a.oy=c?0:(Math.random()-.5)*.006}
    const hd=a.rig.n.head,hq=a.k.q?.head;let ex=0,ey=0;if(hd&&hq){hd.getWorldQuaternion(Q);P.copy(cam.position).sub(hd.getWorldPosition(H));Q.multiply(hq.q.clone().invert()).invert();P.applyQuaternion(Q);if(P.z>.2){ex=max(-.013,min(.013,atan2(P.x,P.z)*.03));ey=max(-.004,min(.005,atan2(P.y,hypot(P.x,P.z))*.012))}}
    const g=1-exp(-dt*40);a.gx+=((ex+(a.ox||0))-a.gx)*g;a.gy+=((ey+(a.oy||0))-a.gy)*g;E.set(k,max(-.017,min(.017,a.gx)),max(-.007,min(.008,a.gy))-.012*k)};
export function makeTitle(x){ // x: {S,cam,fx,arena,stg,render,girl(id),need(id),hero(),char(),other(),boss(i),free,floor(),sky,SETS,Rig,still}
  let on=false,n=-1,s=null,t=0,tok=0,A=[],B=null,sh=0,cool=0,wait=null,going=false,hold=false;const fd=document.getElementById('tfd'),P=new THREE.Vector3(),Q=new THREE.Quaternion(),H=new THREE.Vector3(),X={};
  const act=id=>{const h=x.hero();if(h&&h.id===id)return{id,g:h.g,rig:h.rig,k:h.k};if(X[id])return X[id];const k=x.girl(id);if(!k)return null;const g=new THREE.Group();g.add(k.root);return X[id]={id,g,rig:new x.Rig(k,x.SETS[id]),k}};
  const clear=()=>{for(const a of A){a.k.root.rotation.set(0,0,0);if(a!==x.hero()&&a.g!==x.hero()?.g)x.S.remove(a.g)}A=[];if(B){x.S.remove(B.g);x.free(B.g);B=null}};
  async function go(i){const my=++tok;n=i%SC.length;const q=SC[n],ids=q.c.map(c=>c[0]?x.other():x.char());
    await Promise.all(ids.map(d=>x.girl(d)||!s?0:x.need(d)));if(my!==tok||!on)return;
    let bo=null;const lv=q.st<0?x.floor():q.st;if(q.boss){bo=await x.boss(lv).catch(()=>null);if(my!==tok||!on){if(bo)x.free(bo.g);return}}
    fd.classList.add('on');if(s)await new Promise(r=>setTimeout(r,620));if(my!==tok||!on){if(bo)x.free(bo.g);return}
    clear();x.arena(lv);const h=x.hero();h.g.visible=false;if(bo){B=bo;x.S.add(B.g);B.g.position.set(0,0,-6)}
    q.c.forEach((c,j)=>{const a=act(ids[j]);if(!a)return;a.x=c[1]*(q.boss&&x.cam.aspect<1?.72:1);a.z=c[2];a.y=c[3];a.g.visible=true;x.S.add(a.g);if(a.g.children[0]!==a.k.root)a.g.add(a.k.root);a.k.root.position.y=0;a.k.root.rotation.set(0,0,0);a.rig.cs=1;a.rig.pose(q.run?'run':q.pose||'idle',99);a.bk=1+Math.random()*2;a.b=-1;a.gx=a.gy=0;a.gn=1;a.w=0;a.ph=Math.random()*9;A.push(a)});
    if(A.length===1&&q.c.length===2){A[0].x=0;A[0].y*=.5}   // もう1人が まだ読みこみ中の時は まん中に1人
    s=q;going=false;t=0;for(let k=0;k<40;k++)body(1/60);t=0;x.tick();cool=3;wait=()=>fd.classList.remove('on')}
  const body=dt=>{for(const a of A){const w=(s.wind??1.6)*(1+.35*sin(t*1.3+a.ph)+.2*sin(t*3.1)),o={speed:0,free:true,ground:!s.run,vel:{f:s.run||w,s:s.run?0:sin(t*.7+a.ph)*.8,u:0},turn:0};
      if(s.run){const r=12.5,g=-.9+t*s.run/r;a.x=sin(g)*r;a.z=cos(g)*r;a.y=g+PI/2;o.speed=s.run;o.turn=s.run/r*.4}
      a.g.position.set(a.x,0,a.z);a.g.rotation.y=a.y;const h=a.rig.n.head;h.getWorldPosition(H);const c=wrap(atan2(x.cam.position.x-H.x,x.cam.position.z-H.z)-a.y);if(!s.run&&Math.abs(c)<1.2&&a.rig.name==='idle')o.look=max(-.7,min(.7,c*.75));
      if(s.win&&!a.w&&t>s.win+(a.id===x.char()?0:.35)&&A.length){a.w=1;a.rig.pose('win',7)}
      a.rig.update(dt,o);face(a,dt)}
    if(B)B.rig.update(dt,{speed:0})};
  const face=(a,dt)=>faceStep(a,dt,x.cam,s.boss||s.pose==='guard'||s.run?'battle':'calm',P,Q,H);
  function shot(dt){const c=x.cam,u=x.still?.5:ss(min(1,t/s.T)*.86+.07),po=c.aspect<1;let v;
    if(s.cam)v=s.cam(u);else{const a=A[0],q=a?a.y:0,d=mix(5.6,4.1,u),w=mix(.55,1.15,u);v=[a.x+sin(q+w)*d,.75,a.z+cos(q+w)*d,a.x+sin(q)*.2,1.02,a.z+cos(q)*.2,34]}
    const z=po?(A.length>1&&!s.boss?2.15:s.boss?1.45:1.28):1;c.position.set(v[3]+(v[0]-v[3])*z,v[1],v[5]+(v[2]-v[5])*z);if(c.fov!==v[6]){c.fov=v[6]}c.updateProjectionMatrix();c.lookAt(v[3],v[4],v[5]);
    sh+=((document.body.classList.contains('gate')?0:1)-sh)*(1-exp(-dt*4.2));c.projectionMatrix.elements[8]=po?0:-.36*sh;c.projectionMatrix.elements[9]=po?-.34:-mix(.16,0,sh);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();c.updateMatrixWorld()}
  const vis=()=>on&&!document.hidden&&(!document.getElementById('title').hidden||!!document.querySelector('#start:not([hidden])'));
  return{get on(){return on},get s(){return{n,t,st:s&&s.st>=0?s.st:x.floor(),a:A.length,b:!!B}},vis,
    start(){if(on)return;on=true;document.body.classList.add('t3');s=null;go(0);setTimeout(()=>{if(on)x.need(x.other()).then(()=>{if(on&&n===0&&!going&&A.length<2&&x.girl(x.other()))go(0)})},1200)},
    stop(){if(!on)return;on=false;tok++;document.body.classList.remove('t3');fd.classList.remove('on');clear();const h=x.hero();if(h){h.g.visible=true}x.cam.fov=x.cam.aspect<1?72:56;x.cam.updateProjectionMatrix();s=null},
    go,set hold(v){hold=v},seek(v){t=v},tick(dt){if(!on||!s)return false;if(!vis())return false;dt=min(dt,.05);if(cool>0&&--cool===0&&wait){wait();wait=null}t+=dt;body(dt);shot(dt);if(B&&!B.rig.breath){const o=B.k.nodes.chest||B.k.nodes.body;if(o){const q=sin(t*1.6);o.scale.set(1+.016*q,1+.008*q,1+.034*q)}}x.mote(dt);if(t>s.T-.6&&!going&&!hold){going=true;go(n+1)}return true}}}
