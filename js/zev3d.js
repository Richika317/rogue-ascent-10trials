// ゼヴ(3Dモデル)。骨の休みの形は Tポーズで, どの骨も 向きは まっすぐ(回りなし) → 「どちらへ向けるか」で 姿勢を書ける
// 動きの考え方: 息は 吸う方が ゆっくり・胸→肩→頭→腕の順に 少し遅れる / 片足に重さ / 目が先, 頭があと / 手は 肩から動いて 手首が遅れる / ふる手は 顔の線の外
import * as THREE from 'three';
import {loadGirl} from './girl.js';import {celSkin} from './cel.js';
const V=THREE.Vector3,Q=THREE.Quaternion,{PI,sin,cos,min,max,abs,exp,atan2}=Math,ss=x=>{x=min(1,max(0,x));return x*x*(3-2*x)},D=PI/180;
const E=(x=0,y=0,z=0)=>new Q().setFromEuler(new THREE.Euler(x*D,y*D,z*D,'YXZ'));
const EZ=.0558;const _v=new V();const _m=new THREE.Matrix4(),_a=new V(),_b=new V(),_c=new V(),_d=new V(),_q=new Q(),_r=new Q();
// 腕: 向き d と 手のひら(下がわ)の向き n から 回りを作る。s=+1 左 -1 右。休み= d(±1,0,0) n(0,-1,0)
function aim(d,n,s,o=new Q()){const X=_a.set(...d).normalize().multiplyScalar(s),Y=_b.set(...n).multiplyScalar(-1);Y.addScaledVector(X,-Y.dot(X)).normalize();const Z=_c.crossVectors(X,Y);return o.setFromRotationMatrix(_m.makeBasis(X,Y,Z))}
// 姿勢の表: u=上腕 f=前腕 h=手 (向き, 手のひらの向き)  g=指の曲げ  胸の前から見た向き(x+=本人の左)
const P={
 kamae:{u:[[-.46,-.86,.10],[.3,-.1,1]],f:[[-.16,.84,.52],[.75,-.1,.6]],h:[[-.02,.90,.42],[.80,-.15,.55]],g:[26,[58,78,46],0]},   // 右: 原作の絵。クナイを 顔の横に
 tare:{u:[[.30,-.94,.02],[-.75,-.2,.55]],f:[[.16,-.96,.22],[-.8,-.1,.5]],h:[[.05,-.97,.22],[-.82,0,.5]],g:[16,[42,52,30],2]},    // 左: 体の横に 下ろす(かるく にぎる)
 tareR:{u:[[-.30,-.94,.02],[.75,-.2,.55]],f:[[-.16,-.96,.22],[.8,-.1,.5]],h:[[-.05,-.97,.22],[.82,0,.5]],g:[26,[58,78,46],0]}};
const BONES='hips chest up head armL foreL handL armR foreR handR legL shinL footL legR shinR footR'.split(' ');
// ゆれる物: [名前の頭, 本数, もどる力, 空気, 重さ, 上を向いたままの割合]
const YURE=[['tlL',5,[80,40,26,20,16],3.0,.8,.25],['tlR',5,[80,40,26,20,16],3.0,.8,.25],['ob',4,[60,32,22,16],3.0,.8,.5],['kbL',2,[70,46],4.6,.6,.45],['kbR',2,[70,46],4.6,.6,.45],['kusari',1,[60],2.2,.9,.9],['ahoge',1,[120],5,0,0]];
const KAO={toji:null,ko:'ko',ake:'ake',niko:'niko',blink:'blink'};
// クナイ(原作の絵: 長いひし形の刃・まん中の線・にぎり・輪)。+x が 刃先
export function kunai(L=.170){const g=new THREE.Group(),W=.0235,D=.0085,x0=.052,xm=x0+L*.24,x1=x0+L,A=[[x0,0,0],[xm,W,0],[xm,0,D],[xm,-W,0],[xm,0,-D],[x1,0,0]],F=[[0,1,2,'#6d7684'],[0,2,3,'#3a3e49'],[0,3,4,'#6d7684'],[0,4,1,'#3a3e49'],[5,2,1,'#a9b2bf'],[5,3,2,'#4a505d'],[5,4,3,'#a9b2bf'],[5,1,4,'#4a505d']],p=[],c=[],C=new THREE.Color();
  for(const [a,b,d,k] of F){C.set(k);const P0=new V(...A[a]),n_=new V(...A[b]).sub(P0).cross(new V(...A[d]).sub(P0)),m_=new V(...A[a]).add(new V(...A[b])).add(new V(...A[d])).multiplyScalar(1/3).sub(new V(xm,0,0));for(const i of n_.dot(m_)<0?[a,d,b]:[a,b,d]){p.push(...A[i]);const s=i===5?.72:1;c.push(C.r*s,C.g*s,C.b*s)}}const bg=new THREE.BufferGeometry();bg.setAttribute('position',new THREE.Float32BufferAttribute(p,3));bg.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.add(new THREE.Mesh(bg,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide})));
  const M=k=>new THREE.MeshBasicMaterial({color:k}),h=new THREE.Mesh(new THREE.CylinderGeometry(.0078,.0070,.125,12).rotateZ(PI/2),M('#26252c'));h.position.x=.002;g.add(h);for(let i=0;i<7;i++){const t=new THREE.Mesh(new THREE.TorusGeometry(.0078,.0012,6,14).rotateY(PI/2),M('#3a3843'));t.position.x=-.048+i*.0155;g.add(t)}
  const wa=new THREE.Mesh(new THREE.TorusGeometry(.0185,.0046,10,26),M('#2d2f38'));wa.position.x=-.080;g.add(wa);
  const ou=new THREE.MeshBasicMaterial({color:'#15151b',side:THREE.BackSide});for(const o of[...g.children]){const q=new THREE.Mesh(o.geometry.clone(),ou),a=q.geometry.attributes.position;q.geometry.computeVertexNormals();if(o===g.children[0]){const s=[1.035,1.09,1.22],cx=(x0+x1)/2;for(let i=0;i<a.count;i++)a.setXYZ(i,cx+(a.getX(i)-cx)*s[0],a.getY(i)*s[1],a.getZ(i)*s[2])}else{const n=q.geometry.attributes.normal;for(let i=0;i<a.count;i++)a.setXYZ(i,a.getX(i)+n.getX(i)*.0011,a.getY(i)+n.getY(i)*.0011,a.getZ(i)+n.getZ(i)*.0011)}q.position.copy(o.position);if(o===g.children[0])q.material=ou;g.add(q)}return g}
// 布の ついてくる骨: 腕を 下ろした分だけ マントの つけ根(tm)を 内へ よせて 外がわを 下げ, そで口の たるみ(sdR)を 腕へ よせる
export function nuno(B,yu=0){for(const [s,k] of[['L',1],['R',-1]]){const a=B['arm'+s],c=B.chest;if(!a||!B['tm'+s])continue;a.getWorldQuaternion(_q);c.getWorldQuaternion(_r).invert();_v.set(k,0,0).applyQuaternion(_q).applyQuaternion(_r);const d=ss(-_v.y/.92),t=B['tm'+s];t.scale.set(1-.14*d,1,1);t.rotation.set(0,0,-k*.40*d);if(!yu)B['tl'+s+1].rotation.set(0,0,k*.50*d);if(s==='R'&&B.sdR){const P0=o=>{o.userData.p=o.userData.p||o.position.clone();return o.position.copy(o.userData.p)};P0(B.sdR);B.sdR.position.y+=.034*d;B.sdR.position.x-=.012*d;
  // ひじを 曲げたら そで口は 前腕に そって 回り, ひじの方へ すべる
  const q=B.foreR.quaternion,bd=ss((2*Math.acos(Math.min(1,Math.abs(q.w)))-.35)/1.7),F=B.sdF;P0(F);F.quaternion.identity().slerp(q,.35+.57*bd);_v.set(1,0,0).applyQuaternion(F.quaternion);F.position.addScaledVector(_v,.056*bd);
  P0(B.sdG);F.updateWorldMatrix(true,false);F.getWorldQuaternion(_q);_v.set(-1,0,0).applyQuaternion(_q);const u=Math.abs(_v.y),w=ss(u/.9);B.sdG.position.y+=.034*w;B.sdG.position.x+=(_v.y>0?.016:-.010)*w}}}
export function zev3d(){const g=new THREE.Group(),me=new THREE.Group();g.add(me);const sh=new THREE.Mesh(new THREE.PlaneGeometry(.9,.42).rotateX(-PI/2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){gl_FragColor=vec4(.06,.03,.07,.55*smoothstep(1.,.1,length(u)));}'}));sh.position.y=.012;g.add(sh);
  const SC=1.04;me.scale.setScalar(SC);let B={},R={},T={},fm=null,Y=null,F={},sp=[],book=null,cam=null;const shared={flash:{value:0},flashC:{value:new THREE.Color('#fff')}};
  const tex=async u=>{const t=await new THREE.TextureLoader().loadAsync(u);t.flipY=false;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
  const ready=(async()=>{const a=await loadGirl('models/zev'+(matchMedia('(pointer:coarse)').matches||/[?&]mid\b/.test(location.search)?'_mid':'')+'.glb');const sc=a.scene;celSkin(sc,shared,.0015,1.277);me.add(sc);sc.updateMatrixWorld(true);sc.traverse(o=>{if(o.isBone&&!/^hj_/.test(o.name)){B[o.name]=o;R[o.name]=o.position.clone()}if(o.isMesh&&o.material.userData?.kind==='face')fm=o.material});
    for(const n of BONES)T[n]=new Q();
    Y=fm.userData.eye;F.toji=fm.map;await Promise.all(Object.entries(KAO).map(async([k,f])=>{if(f)try{F[k]=await tex('models/zev_'+f+'.webp')}catch(e){}}));
    try{const t=await tex('models/zev_me.webp');t.premultiplyAlpha=false;Y.uEy.value=t;Y.uEc.value[0].set(-.0372,1.2772,EZ);Y.uEc.value[1].set(.0372,1.2772,EZ);Y.uEs.value.set(6.944*.6,-6.944);Y.uEv.value.set(.26,.54);Y.uEq.value.set(1,.0006,.5);Y.on=1}catch(e){}
    if(F.blink){Y.uBt.value=F.blink;Y.uE0.value.set(.3236,4.2,.228);Y.uE1.value.set(.475,2.4,.20);Y.uE2.value.set(.217,.080)}
    // ゆれる骨
    for(const [n,c,k,dr,gr,up] of YURE)for(let i=0;i<c;i++){const b=B[c>1?n+(i+1):n];if(!b)continue;const ch=c>1&&i<c-1?R[n+(i+2)].clone():(n==='ahoge'?new V(0,.055,0):R[b.name].clone().multiplyScalar(i?.9:1));sp.push({b,ax:ch.clone().normalize(),l:ch.length()*SC,k:k[i],dr,gr,up,p:null,v:new V(),n,i})}
    book=kunai();B.palmR.add(book);book.position.set(-.048,-.0215,.006);{const a=new V(-.88,.36,.06).normalize(),y=new V(0,1,0);y.addScaledVector(a,-y.dot(a)).normalize();book.quaternion.setFromRotationMatrix(_m.makeBasis(a,y,new V().crossVectors(a,y)))}S0()})();
  // ---- 動き
  let t=Math.random()*20,bk=1.2,bb=-1,gn=0,ox=0,oy=0,gx=0,gy=0,talk=0,hp=-1,wv=0,ni=0,wt=0,wT=0,side=1,ph=0,hl=0,hy=0,hx=0,kao='toji',sy=0,mouth=0,act='kamae',at=0;
  const arm={u:new Q(),f:new Q(),h:new Q(),g:[0,0,0,0,0]},armL={u:new Q(),f:new Q(),h:new Q(),g:[0,0,0,0,0]},fg=p=>[p.g[0],...p.g[1],p.g[2]];
  const setK=k=>{if(k!==kao&&F[k]){kao=k;fm.map=F[k]}if(Y&&Y.on)Y.uEq.value.x=k==='niko'?0:1};
  function S0(){const p=P.kamae,l=P.tare;for(const [o,q,s] of[[arm,p,-1],[armL,l,1]]){aim(...q.u,s,o.u);aim(...q.f,s,o.f);aim(...q.h,s,o.h);o.g=fg(q)}}
  const W={},rot=(n,par,q)=>{W[n]=(W[n]||new Q()).copy(q);B[n].quaternion.copy(_r.copy(W[par]||_q.identity()).invert().multiply(q))};
  const step=dt=>{if(!B.hips)return;dt=min(.05,dt);t+=dt;at+=dt;
    // --- 何をしているか
    talk=max(0,talk-dt);ni=max(0,ni-dt);const pose=act;
    // --- 息(吸う 1.7秒, はく 1.5秒 + 少し休む)
    ph=(ph+dt/3.7)%1;const br=d=>{const u=(ph-d+1)%1;return u<.50?ss(u/.50):1-ss((u-.50)/.40)},b0=br(0),b1=br(.045),b2=br(.085),b3=br(.13);
    // --- 重さを 左右の足へ(8秒くらいで ゆっくり)
    wT-=dt;if(wT<0){wT=6+Math.random()*6;side=-side}wt+=(side*(.8+.2*sin(t*.37))-wt)*(1-exp(-dt*1.15));
    // --- はずむ(うれしい)
    let y=0,cr=0;if(hp>=0){hp+=dt;const u=hp/.66;cr=u<.20?ss(u/.20):u<.34?1-ss((u-.20)/.14):u>.80&&u<1.25?ss((u-.80)/.10)*(1-ss((u-.95)/.30))*.7:0;y=u>.28&&u<.84?sin((u-.28)/.56*PI)*.060:0;if(u>1.3&&hp>1.25)hp=-1}
    const wx=wt*.017+sin(t*.53)*.003,tk=talk>0?1:0;
    const H=W.hips=(W.hips||new Q()).copy(E(1.2+cr*5,-6+sin(t*.31)*1.5,-wt*2.6));B.hips.position.set(R.hips.x+wx,R.hips.y-.010-cr*.045+y+b0*.0012,R.hips.z+cr*-.012);B.hips.quaternion.copy(H);
    const bow=0,C=E(-1.0-b0*1.0+cr*6+bow,-3+sin(t*.31-.4)*1.2+(pose==='te'?-4:pose==='douzo'?5:0)*.0,wt*3.0);T.chest.slerp(C,1-exp(-dt*9));rot('chest','hips',T.chest);
    const U=E(1.6-b1*2.0+cr*4+tk*sin(t*3.1)*.5,1+sin(t*.31-.8)*1.4,wt*1.6+(pose==='te'?-1.5:pose==='aisatsu'?2.5:0));T.up.slerp(U,1-exp(-dt*7));if(B.up)rot('up','chest',T.up);
    // --- 目線: 見る人(カメラ)へ。目が先, 頭があと
    gn-=dt;if(gn<0){gn=.9+Math.random()*2.6;const c=Math.random()<.62;ox=c?0:(Math.random()-.5)*.020;oy=c?0:(Math.random()-.5)*.008;hl=c?0:ox*260}
    let yaw=0,pit=0;if(cam){B.head.getWorldPosition(_d);g.getWorldQuaternion(_q).invert();_a.copy(cam.position).sub(_d).applyQuaternion(_q);yaw=atan2(_a.x,_a.z)/D;pit=atan2(_a.y,Math.hypot(_a.x,_a.z))/D}
    const e1=1-exp(-dt*4.2);hy+=(max(-32,min(32,yaw*.72+hl))-hy)*e1;hx+=(max(-12,min(12,-pit*.5))-hx)*e1;
    const Hd=E(hx+1.0-b2*1.1+tk*(sin(t*4.1)*1.5+sin(t*2.3)*1.2)+(hp>=0?-5:0)+cr*3,hy,-3.0+sin(t*.47)*1.6-wt*1.2+(pose==='te'||pose==='aisatsu'?-5:pose==='douzo'?-2:0)+(ni>0?-3:0)+tk*sin(t*1.9)*1.3);T.head.slerp(Hd,1-exp(-dt*7.5));rot('head',B.up?'up':'chest',T.head);
    // --- 腕: 肩 → ひじ → 手首 の順に 遅れて 動く
    const go=(o,p,s,w=0)=>{const k=[6.2,7.2,8.6];o.u.slerp(aim(...p.u,s),1-exp(-dt*k[0]));o.f.slerp(aim(...p.f,s),1-exp(-dt*k[1]));o.h.slerp(aim(...p.h,s),1-exp(-dt*k[2]));const G=fg(p);o.g=o.g.map((v,i)=>v+(G[i]-v)*(1-exp(-dt*8)))};
    go(arm,P[pose],-1);go(armL,P.tare,1);const top=B.up?W.up:W.chest,wave=pose==='te'?ss((1.0-min(1,abs(T._w||0)))):0;
    const wk=(T.wk=(T.wk||0)+((wv>0?1:0)-(T.wk||0))*(1-exp(-dt*5))),ws=sin(t*10.4),ws2=sin(t*10.4-.75);
    const pu=(n,par,q,ex)=>{_q.copy(top).multiply(q);if(ex)_q.multiply(ex);rot(n,par,_q.clone())},u='up' in B?'up':'chest';
    pu('armR',u,arm.u,E(0,b3*.8,b2*-.9+wk*ws*-1.5));pu('foreR','armR',arm.f,E(0,-wk*ws*13+tk*(pose==='douzo'?sin(t*2.6)*4:0),b3*-.8));pu('handR','foreR',arm.h,E(0,-wk*ws2*12,pose==='douzo'?sin(t*1.1)*2:0));
    pu('armL',u,armL.u,E(0,-b3*.6,b2*.8));pu('foreL','armL',armL.f,E(0,0,b3*.9));pu('handL','foreL',armL.h,E(0,0,sin(t*.8)*.8));
    for(const [s,o,k] of[['R',arm,1],['L',armL,-1]]){const [th,a,b,c,sp2]=o.g;for(let i=1;i<5;i++){const w=1+(i-1)*.16,f=sin(t*.9+i*.5)*1.0;B['fg'+s+i+'1']?.quaternion.copy(E(0,k*(i-2.3)*sp2*-.9,k*(a*w+f)));B['fg'+s+i+'2']?.quaternion.copy(E(0,0,k*b*w));B['fg'+s+i+'3']?.quaternion.copy(E(0,0,k*c*w))}B['fg'+s+'01']?.quaternion.copy(E(th*.5,k*th*-.6,0));B['fg'+s+'02']?.quaternion.copy(E(0,k*th*-.5,0))}
    // --- 足: 足は その場。腰が動いても すべらない
    for(const [s,k] of[['L',1],['R',-1]]){const hipW=_a.copy(R['leg'+s]).applyQuaternion(W.hips).add(B.hips.position),foot=_b.set(R['leg'+s].x+R['shin'+s].x+R['foot'+s].x+k*.002,R.hips.y+R['leg'+s].y+R['shin'+s].y+R['foot'+s].y+y,R.hips.z+R['leg'+s].z+R['shin'+s].z+R['foot'+s].z+(k<0?.030:-.004)),l1=R['shin'+s].length(),l2=R['foot'+s].length(),d=foot.clone().sub(hipW),L=min(l1+l2-.0005,d.length()),a=Math.acos(min(1,max(-1,(l1*l1+L*L-l2*l2)/(2*l1*L)))),dir=d.normalize(),fw=new V(k*.20,0,1);fw.addScaledVector(dir,-fw.dot(dir)).normalize();
      const k1=dir.clone().multiplyScalar(cos(a)).addScaledVector(fw,sin(a)),kn=hipW.clone().addScaledVector(k1,l1),k2=foot.clone().sub(kn).normalize();
      const or=(dd,r0)=>{const Yx=dd.clone().multiplyScalar(-1),Zx=fw.clone().addScaledVector(Yx,-fw.dot(Yx)).normalize(),Xx=new V().crossVectors(Yx,Zx),q=new Q().setFromRotationMatrix(_m.makeBasis(Xx,Yx,Zx)),c=new Q().setFromUnitVectors(r0.clone().normalize(),new V(0,-1,0));return q.multiply(c)};
      rot('leg'+s,'hips',or(k1,R['shin'+s]));rot('shin'+s,'leg'+s,or(k2,R['foot'+s]));rot('foot'+s,'shin'+s,E(y>0?24*min(1,y/.04):0,k*11,0))}
    // --- ゆれる物
    me.updateWorldMatrix(true,true);nuno(B,1);me.updateWorldMatrix(true,true);yure(dt);
    // --- 顔
    bk-=dt;if(bb<0){if(bk<0)bb=0}else{bb+=dt;if(bb>.28){bb=-1;bk=Math.random()<.12?.14:min(7,.9-2.2*Math.log(1-Math.random()))}}let k=0;if(bb>=0){const o=min(1,max(0,(bb-.11)/.17));k=bb<.07?(bb/.07)**1.4:(1-o)**1.7}
    let ex=0,ey=0;if(cam){ex=max(-.013,min(.013,(yaw-hy)*D*.055));ey=max(-.004,min(.005,(pit+hx)*D*.02))}const e2=1-exp(-dt*40);gx+=(ex+ox-gx)*e2;gy+=(ey+oy-gy)*e2;if(Y)Y.uBk.value.set(kao==='niko'?0:k,max(-.016,min(.016,gx)),max(-.007,min(.008,gy))-.010*k);
    if(ni>0)setK('niko');else if(talk>.12){sy-=dt;if(sy<0){sy=.075+Math.random()*.075;const r=Math.random();mouth=mouth===2?(r<.5?0:1):(r<.34?2:r<.68?1:0);setK(['ake','ko','toji'][mouth])}}else setK('toji')};
  const q0=new Q(),q1=new Q(),v0=new V(),v1=new V(),v2=new V(),dn=new V(0,-1,0);
  function yure(dt){const n=max(1,Math.ceil(dt/.0167)),h=dt/n,wd=sin(t*.9)*.5+sin(t*1.7+1)*.3;for(const s of sp){const pa=s.b.parent;pa.updateWorldMatrix(false,false);pa.getWorldQuaternion(q0);const pq=q0.clone();if(/^tl.1$/.test(s.b.name)){B.chest.getWorldQuaternion(pq);pq.multiply(_r.setFromAxisAngle(_v.set(0,0,1),(s.b.name[2]==='L'?1:-1)*.10*(s.b.parent.rotation.z?1:0)))}s.b.getWorldPosition(v0);g.getWorldQuaternion(q1);
      const rw=v1.copy(s.ax).applyQuaternion(pq);if(s.up)rw.lerp(v2.copy(s.ax).applyQuaternion(q1),s.i?s.up*.75:s.up).normalize();const rest=rw.clone();
      if(!s.p||s.p.distanceTo(v0)>s.l*3){s.p=v0.clone().addScaledVector(rest,s.l);s.v.set(0,0,0)}
      for(let i=0;i<n;i++){v2.copy(rest).multiplyScalar(s.l).add(v0).sub(s.p).multiplyScalar(s.k);v2.y-=s.gr*.25;v2.x+=wd*.10*s.l*6*(s.n==='ahoge'?3:1);v2.z+=sin(t*1.1+s.i)*.05*s.l*6;s.v.addScaledVector(v2,h).multiplyScalar(exp(-s.dr*h));s.p.addScaledVector(s.v,h);v2.copy(s.p).sub(v0).normalize();s.p.copy(v0).addScaledVector(v2,s.l)}
      v2.copy(s.p).sub(v0).normalize().applyQuaternion(q0.invert());s.b.quaternion.setFromUnitVectors(s.ax,v2);s.b.updateMatrix();s.b.updateWorldMatrix(false,false)}}
  const A={g,me,ready,U:{},set cam(c){cam=c},get B(){return B},get act(){return act},set act(v){act=v;at=-99},get kao(){return kao},say:s=>{talk=min(2.8,.5+s.length*.085)},hop:()=>{hp=0;ni=1.5},wave:s=>{wv=max(s,1.4)},niko:s=>{ni=s},step,hello(){act='kamae';at=0;S0()}};return A}
