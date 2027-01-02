// ミレイ(3Dモデル)。店で使う。骨の休みの形は Tポーズで, どの骨も 向きは まっすぐ(回りなし) → 「どちらへ向けるか」で 姿勢を書ける
// 動きの考え方: 息は 吸う方が ゆっくり・胸→肩→頭→腕の順に 少し遅れる / 片足に重さ / 目が先, 頭があと / 手は 肩から動いて 手首が遅れる / ふる手は 顔の線の外
import * as THREE from 'three';
import {loadGirl} from './girl.js';import {celSkin} from './cel.js';
const V=THREE.Vector3,Q=THREE.Quaternion,{PI,sin,cos,min,max,abs,exp,atan2}=Math,ss=x=>{x=min(1,max(0,x));return x*x*(3-2*x)},D=PI/180;
const E=(x=0,y=0,z=0)=>new Q().setFromEuler(new THREE.Euler(x*D,y*D,z*D,'YXZ'));
const _m=new THREE.Matrix4(),_a=new V(),_b=new V(),_c=new V(),_d=new V(),_q=new Q(),_r=new Q();
// 腕: 向き d と 手のひら(下がわ)の向き n から 回りを作る。s=+1 左 -1 右。休み= d(±1,0,0) n(0,-1,0)
function aim(d,n,s,o=new Q()){const X=_a.set(...d).normalize().multiplyScalar(s),Y=_b.set(...n).multiplyScalar(-1);Y.addScaledVector(X,-Y.dot(X)).normalize();const Z=_c.crossVectors(X,Y);return o.setFromRotationMatrix(_m.makeBasis(X,Y,Z))}
// 姿勢の表: u=上腕 f=前腕 h=手 (向き, 手のひらの向き)  g=指の曲げ(親指, 人さし〜小指の 3関節)  胸の前から見た向き(x+=本人の左)
const P={
 hon:{u:[[.50,-.84,.22],[.1,.2,1]],f:[[-.16,.20,.97],[-.25,.85,-.3]],h:[[-.20,.62,.76],[-.34,.58,-.74]],g:[16,[6,16,12],7]},        // 左: 開いた本を 手のひらに のせる
 koshi:{u:[[-.66,-.70,-.27],[.5,-.2,1]],f:[[.36,-.68,.64],[.60,.1,-.8]],h:[[.70,-.24,.67],[.56,-.08,-.82]],g:[8,[10,16,10],5]},   // 右: 腰に 手
 douzo:{u:[[-.40,-.80,.45],[.2,.2,1]],f:[[-.24,.12,.96],[.25,.95,.2]],h:[[-.40,.16,.90],[.22,.86,.46]],g:[-10,[3,6,4],-5]},       // 右: どうぞ(手のひらを 上に)
 aisatsu:{u:[[-.50,-.42,.76],[.1,-.6,.8]],f:[[-.16,.30,.94],[.1,.55,.83]],h:[[-.12,.72,.68],[.05,-.35,.94]],g:[-14,[3,4,3],-6]},   // 右: 原作の絵の 手をさし出す形
 te:{u:[[-.66,-.52,.54],[0,-.5,.9]],f:[[-.30,.94,.16],[0,0,1]],h:[[-.14,.98,.08],[.05,.05,1]],g:[-10,[3,4,3],-5]},        // 右: 手をふる
 mune:{u:[[-.44,-.84,.32],[.3,-.1,1]],f:[[.56,.44,.70],[.45,0,-.9]],h:[[.74,.34,.42],[.40,0,-.92]],g:[8,[10,12,8],3]}};       // 右: 胸に 手
const BONES='hips chest up head armL foreL handL armR foreR handR legL shinL footL legR shinR footR'.split(' ');
// ゆれる物: [名前の頭, 本数, もどる力, 空気, 重さ, 上を向いたままの割合]
const YURE=[['kt',6,[60,34,24,18,14,12],3.2,.9,.62],['tlL',4,[70,26,18,14],3.0,.8,.3],['tlR',4,[70,26,18,14],3.0,.8,.3],['kbL',2,[46,30],4.0,.7,.55],['kbR',2,[46,30],4.0,.7,.55],['ahoge',1,[120],5,0,0]];
const KAO={ake:null,ko:'ko',toji:'toji',niko:'niko',blink:'blink'};
// 開いた本(原作の絵の 茶色の表紙・金のかど・クリーム色の紙)
function hon(){const g=new THREE.Group(),mk=(geo,c)=>{const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide}));g.add(m);return m},col=(geo,f)=>{const p=geo.attributes.position,a=new Float32Array(p.count*3),c=new THREE.Color();for(let i=0;i<p.count;i++){c.set(f(p.getX(i),p.getY(i),p.getZ(i),i));a.set([c.r,c.g,c.b],i*3)}geo.setAttribute('color',new THREE.BufferAttribute(a,3));return geo};
  const W=.108,L=.152,AN=.34;for(const s of[1,-1]){const h=new THREE.Group();h.rotation.z=s*AN;g.add(h);
    const cv=mk(col(new THREE.BoxGeometry(W+.006,.0045,L+.010),(x,y)=>y>0?'#6b3a2b':'#7a4632'));cv.position.set(s*(W+.006)/2,0,0);h.add(cv);const au=(w,l,x,z,c='#c79f5c')=>{const m=mk(col(new THREE.PlaneGeometry(w,l).rotateX(PI/2),()=>c));m.position.set(x,-.0030,z);h.add(m);return m},x0=s*.016,x1=s*(W-.010),zz=L/2-.010;au(abs(x1-x0),.0014,(x0+x1)/2,zz);au(abs(x1-x0),.0014,(x0+x1)/2,-zz);au(.0014,zz*2,x0,0);au(.0014,zz*2,x1,0);au(.005,L+.008,s*.006,0,'#4f2a20');if(s<0){const sg=[];for(let i=0;i<10;i++){const r=i%2?.0075:.021,a=i*PI/5+PI/2;sg.push(new THREE.Vector2(cos(a)*r,sin(a)*r))}const st=mk(col(new THREE.ShapeGeometry(new THREE.Shape(sg)).rotateX(PI/2),()=>'#d8b36c'));st.position.set((x0+x1)/2,-.0032,0);h.add(st);const ri=mk(col(new THREE.RingGeometry(.0245,.0262,32).rotateX(PI/2),()=>'#c79f5c'));ri.position.copy(st.position);h.add(ri)}
    const pg=new THREE.PlaneGeometry(W,L,14,10).rotateX(-PI/2),p=pg.attributes.position;for(let i=0;i<p.count;i++){const u=max(0,(p.getX(i)*s+W/2)/W);p.setY(i,.006+.0135*sin(PI*min(1,u*1.15)**.55)*(1-u*.55))}const pm=mk(col(pg,(x,y,z)=>{const u=(x*s+W/2)/W;return u<.10?'#cdb993':u>.93?'#dccba8':'#f3e7cc'}));pm.position.x=s*W/2;h.add(pm);
    for(let k=0;k<9;k++){const ln=new THREE.PlaneGeometry(W*(k%4===3?.44:.66),.0016).rotateX(-PI/2),m=mk(col(ln,()=>'#a8937a'));m.position.set(s*W*.50-(k%4===3?W*.1:0),.0188-abs(k-4)*.0001,-L*.34+k*L*.083);h.add(m)}
    const sd=mk(col(new THREE.BoxGeometry(W*.985,.012,L*.985),()=>'#e0d0ae'));sd.position.set(s*W/2,.0062,0);sd.scale.y=.8;h.add(sd);
    for(const z of[1,-1]){const a=.030,sh=new THREE.Shape([[0,0],[a,0],[a*.62,a*.5],[a*.5,a*.62],[0,a]].map(v=>new THREE.Vector2(...v))),q=col(new THREE.ExtrudeGeometry(sh,{depth:.0085,bevelEnabled:false}),(x,y)=>(x+y)>a*.8?'#e2c27e':'#b98f4e'),m=mk(q);m.rotation.x=PI/2;m.scale.set(-s,z*-1,1);m.position.set(s*(W+.008),.0042,z*(L/2+.007));h.add(m)}}
  const sp=mk(col(new THREE.CylinderGeometry(.0075,.0075,L+.010,10,1,false,0,PI).rotateX(PI/2).rotateZ(PI/2),()=>'#5c3024'));sp.position.y=-.001;
  const rb=mk(col(new THREE.PlaneGeometry(.007,.085,1,6),()=>'#a92f45'));rb.position.set(.002,-.030,L/2+.008);rb.rotation.x=.12;return g}
export function mirei3d(){const g=new THREE.Group(),me=new THREE.Group();g.add(me);const sh=new THREE.Mesh(new THREE.PlaneGeometry(.9,.42).rotateX(-PI/2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){gl_FragColor=vec4(.06,.03,.07,.55*smoothstep(1.,.1,length(u)));}'}));sh.position.y=.012;g.add(sh);
  const SC=.95;me.scale.setScalar(SC);let B={},R={},T={},fm=null,Y=null,F={},sp=[],book=null,cam=null;const shared={flash:{value:0},flashC:{value:new THREE.Color('#fff')}};
  const tex=async u=>{const t=await new THREE.TextureLoader().loadAsync(u);t.flipY=false;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
  const ready=(async()=>{const a=await loadGirl('models/mirei'+(matchMedia('(pointer:coarse)').matches||/[?&]mid\b/.test(location.search)?'_mid':'')+'.glb');const sc=a.scene;celSkin(sc,shared,.0015,1.56);me.add(sc);sc.updateMatrixWorld(true);sc.traverse(o=>{if(o.isBone&&!/^hj_/.test(o.name)){B[o.name]=o;R[o.name]=o.position.clone()}if(o.isMesh&&o.material.userData?.kind==='face')fm=o.material});
    for(const n of BONES)T[n]=new Q();
    Y=fm.userData.eye;F.ake=fm.map;await Promise.all(Object.entries(KAO).map(async([k,f])=>{if(f)try{F[k]=await tex('models/mirei_'+f+'.webp')}catch(e){}}));
    try{const t=await tex('models/mirei_me.webp');t.premultiplyAlpha=false;Y.uEy.value=t;Y.uEc.value[0].set(-.042,1.558,.0640);Y.uEc.value[1].set(.042,1.558,.0640);Y.uEs.value.set(5.682*.6,-5.682);Y.uEq.value.set(1,.0006,.5);Y.on=1}catch(e){}
    if(F.blink){Y.uBt.value=F.blink;Y.uE0.value.set(.3716,5.7,.239);Y.uE1.value.set(.522,2.9,.22);Y.uE2.value.set(.215,.085)}
    // ゆれる骨
    for(const [n,c,k,dr,gr,up] of YURE)for(let i=0;i<c;i++){const b=B[c>1?n+(i+1):n];if(!b)continue;const ch=c>1&&i<c-1?R[n+(i+2)].clone():(n==='ahoge'?new V(0,.055,0):R[b.name].clone().multiplyScalar(i?.9:1));sp.push({b,ax:ch.clone().normalize(),l:ch.length()*SC,k:k[i],dr,gr,up,p:null,v:new V(),n,i})}
    book=hon();B.palmL.add(book);book.position.set(.060,-.0175,-.004);book.rotation.set(PI,PI/2,0,'YXZ');S0()})();
  // ---- 動き
  let t=Math.random()*20,bk=1.2,bb=-1,gn=0,ox=0,oy=0,gx=0,gy=0,talk=0,hp=-1,wv=0,ni=0,wt=0,wT=0,side=1,ph=0,hl=0,hy=0,hx=0,kao='ake',sy=0,mouth=0,act='aisatsu',at=0;
  const arm={u:new Q(),f:new Q(),h:new Q(),g:[0,0,0,0,0]},armL={u:new Q(),f:new Q(),h:new Q(),g:[0,0,0,0,0]},fg=p=>[p.g[0],...p.g[1],p.g[2]];
  const setK=k=>{if(k!==kao&&F[k]){kao=k;fm.map=F[k]}if(Y&&Y.on)Y.uEq.value.x=k==='niko'?0:1};
  function S0(){const p=P.aisatsu,l=P.hon;for(const [o,q,s] of[[arm,p,-1],[armL,l,1]]){aim(...q.u,s,o.u);aim(...q.f,s,o.f);aim(...q.h,s,o.h);o.g=fg(q)}}
  const W={},rot=(n,par,q)=>{W[n]=(W[n]||new Q()).copy(q);B[n].quaternion.copy(_r.copy(W[par]||_q.identity()).invert().multiply(q))};
  const step=dt=>{if(!B.hips)return;dt=min(.05,dt);t+=dt;at+=dt;
    // --- 何をしているか
    talk=max(0,talk-dt);wv=max(0,wv-dt);ni=max(0,ni-dt);let pose=wv>0?'te':hp>=0?'mune':act;
    if(wv<=0&&hp<0&&at>(act==='aisatsu'?2.6:act==='douzo'?3.4:7.5)){act=act==='koshi'?(talk>0||Math.random()<.5?'douzo':'koshi'):'koshi';at=0}
    if(talk>0&&act==='koshi'&&at>1.2&&wv<=0){act='douzo';at=0}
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
    go(arm,P[pose],-1);go(armL,P.hon,1);const top=B.up?W.up:W.chest,wave=pose==='te'?ss((1.0-min(1,abs(T._w||0)))):0;
    const wk=(T.wk=(T.wk||0)+((wv>0?1:0)-(T.wk||0))*(1-exp(-dt*5))),ws=sin(t*10.4),ws2=sin(t*10.4-.75);
    const pu=(n,par,q,ex)=>{_q.copy(top).multiply(q);if(ex)_q.multiply(ex);rot(n,par,_q.clone())},u='up' in B?'up':'chest';
    pu('armR',u,arm.u,E(0,b3*.8,b2*-.9+wk*ws*-1.5));pu('foreR','armR',arm.f,E(0,-wk*ws*13+tk*(pose==='douzo'?sin(t*2.6)*4:0),b3*-.8));pu('handR','foreR',arm.h,E(0,-wk*ws2*12,pose==='douzo'?sin(t*1.1)*2:0));
    pu('armL',u,armL.u,E(0,-b3*.6,b2*.8));pu('foreL','armL',armL.f,E(0,0,b3*.9));pu('handL','foreL',armL.h,E(0,0,sin(t*.8)*.8));
    for(const [s,o,k] of[['R',arm,1],['L',armL,-1]]){const [th,a,b,c,sp2]=o.g;for(let i=1;i<5;i++){const w=1+(i-1)*.16,f=sin(t*.9+i*.5)*1.0;B['fg'+s+i+'1']?.quaternion.copy(E(0,k*(i-2.3)*sp2*-.9,k*(a*w+f)));B['fg'+s+i+'2']?.quaternion.copy(E(0,0,k*b*w));B['fg'+s+i+'3']?.quaternion.copy(E(0,0,k*c*w))}B['fg'+s+'01']?.quaternion.copy(E(th*.5,k*th*-.6,0));B['fg'+s+'02']?.quaternion.copy(E(0,k*th*-.5,0))}
    // --- 足: 足は その場。腰が動いても すべらない
    for(const [s,k] of[['L',1],['R',-1]]){const hipW=_a.copy(R['leg'+s]).applyQuaternion(W.hips).add(B.hips.position),foot=_b.set(R['leg'+s].x+R['shin'+s].x+R['foot'+s].x+k*.012,R.hips.y+R['leg'+s].y+R['shin'+s].y+R['foot'+s].y+y,R.hips.z+R['leg'+s].z+R['shin'+s].z+R['foot'+s].z+(k<0?.030:-.004)),l1=R['shin'+s].length(),l2=R['foot'+s].length(),d=foot.clone().sub(hipW),L=min(l1+l2-.0005,d.length()),a=Math.acos(min(1,max(-1,(l1*l1+L*L-l2*l2)/(2*l1*L)))),dir=d.normalize(),fw=new V(k*.20,0,1);fw.addScaledVector(dir,-fw.dot(dir)).normalize();
      const k1=dir.clone().multiplyScalar(cos(a)).addScaledVector(fw,sin(a)),kn=hipW.clone().addScaledVector(k1,l1),k2=foot.clone().sub(kn).normalize();
      const or=(dd,r0)=>{const Yx=dd.clone().multiplyScalar(-1),Zx=fw.clone().addScaledVector(Yx,-fw.dot(Yx)).normalize(),Xx=new V().crossVectors(Yx,Zx),q=new Q().setFromRotationMatrix(_m.makeBasis(Xx,Yx,Zx)),c=new Q().setFromUnitVectors(r0.clone().normalize(),new V(0,-1,0));return q.multiply(c)};
      rot('leg'+s,'hips',or(k1,R['shin'+s]));rot('shin'+s,'leg'+s,or(k2,R['foot'+s]));rot('foot'+s,'shin'+s,E(y>0?24*min(1,y/.04):0,k*11,0))}
    // --- ゆれる物
    me.updateWorldMatrix(true,true);yure(dt);
    // --- 顔
    bk-=dt;if(bb<0){if(bk<0)bb=0}else{bb+=dt;if(bb>.28){bb=-1;bk=Math.random()<.12?.14:min(7,.9-2.2*Math.log(1-Math.random()))}}let k=0;if(bb>=0){const o=min(1,max(0,(bb-.11)/.17));k=bb<.07?(bb/.07)**1.4:(1-o)**1.7}
    let ex=0,ey=0;if(cam){ex=max(-.013,min(.013,(yaw-hy)*D*.055));ey=max(-.004,min(.005,(pit+hx)*D*.02))}const e2=1-exp(-dt*40);gx+=(ex+ox-gx)*e2;gy+=(ey+oy-gy)*e2;if(Y)Y.uBk.value.set(kao==='niko'?0:k,max(-.016,min(.016,gx)),max(-.007,min(.008,gy))-.010*k);
    if(ni>0)setK('niko');else if(talk>.12){sy-=dt;if(sy<0){sy=.075+Math.random()*.075;const r=Math.random();mouth=mouth===2?(r<.5?0:1):(r<.34?2:r<.68?1:0);setK(['ake','ko','toji'][mouth])}}else setK((t%23)<15?'ake':'toji')};
  const q0=new Q(),q1=new Q(),v0=new V(),v1=new V(),v2=new V(),dn=new V(0,-1,0);
  function yure(dt){const n=max(1,Math.ceil(dt/.0167)),h=dt/n,wd=sin(t*.9)*.5+sin(t*1.7+1)*.3;for(const s of sp){const pa=s.b.parent;pa.updateWorldMatrix(false,false);pa.getWorldQuaternion(q0);s.b.getWorldPosition(v0);g.getWorldQuaternion(q1);
      const rw=v1.copy(s.ax).applyQuaternion(q0);if(s.up)rw.lerp(v2.copy(s.ax).applyQuaternion(q1),s.i?s.up*.75:s.up).normalize();const rest=rw.clone();
      if(!s.p||s.p.distanceTo(v0)>s.l*3){s.p=v0.clone().addScaledVector(rest,s.l);s.v.set(0,0,0)}
      for(let i=0;i<n;i++){v2.copy(rest).multiplyScalar(s.l).add(v0).sub(s.p).multiplyScalar(s.k);v2.y-=s.gr*.25;v2.x+=wd*.10*s.l*6*(s.n==='ahoge'?3:1);v2.z+=sin(t*1.1+s.i)*.05*s.l*6;s.v.addScaledVector(v2,h).multiplyScalar(exp(-s.dr*h));s.p.addScaledVector(s.v,h);v2.copy(s.p).sub(v0).normalize();s.p.copy(v0).addScaledVector(v2,s.l)}
      v2.copy(s.p).sub(v0).normalize().applyQuaternion(q0.invert());s.b.quaternion.setFromUnitVectors(s.ax,v2);s.b.updateMatrix();s.b.updateWorldMatrix(false,false)}}
  const A={g,me,ready,U:{},set cam(c){cam=c},get B(){return B},get act(){return act},set act(v){act=v;at=-99},get kao(){return kao},say:s=>{talk=min(2.8,.5+s.length*.085)},hop:()=>{hp=0;ni=1.5},wave:s=>{wv=max(s,1.4)},niko:s=>{ni=s},step,hello(){act='aisatsu';at=0;S0()}};return A}
