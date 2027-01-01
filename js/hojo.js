// 補助骨(55章): 関節の間に骨を足して, 曲げた時・ひねった時に 皮がつぶれるのを防ぐ。読みこんだ時に 骨を足し, 皮の重みを分け直す(休みの形は 変わらない)
// 曲げ: [親, 1/4, 2/4, 3/4, 子] の となりあう2本で分ける → つぶれ方が cos(θ/2) から cos(θ/8) に。ひねり: 前腕は ひじで0 → 手首で全部 と なめらかに
import * as THREE from 'three';
const Q=THREE.Quaternion,V=THREE.Vector3,_q=new Q(),_r=new Q(),_a=new V(),sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
// となりの骨(元の関節)の回りから k の割合だけ回る骨。行列を作る時に 自分で計算するので, 複製しても 動く
export class Hojo extends THREE.Bone{
  copy(o,r){super.copy(o,r);this._s=null;return this}
  updateMatrix(){const u=this.userData;if(!u.hj){super.updateMatrix();return}
    const s=this._s||(this._s=this.parent&&this.parent.children.find(c=>c.name===u.hj));if(!s){super.updateMatrix();return}
    _r.fromArray(u.q);_q.copy(_r).invert().multiply(s.quaternion);if(_q.w<0)_q.set(-_q.x,-_q.y,-_q.z,-_q.w);   // 休みからの回り
    if(u.ax){_a.fromArray(u.ax);const d=_q.x*_a.x+_q.y*_a.y+_q.z*_a.z;let t=2*Math.atan2(d,_q.w);if(t>Math.PI)t-=2*Math.PI;if(t<-Math.PI)t+=2*Math.PI;   // ひねりだけを取り出す
      if(u.tp!==undefined){t-=Math.round((t-u.tp)/(2*Math.PI))*2*Math.PI;if(Math.abs(t)>Math.PI*1.25)t-=Math.sign(t)*2*Math.PI}u.tp=t;
      const h=t*(1-u.k)/-2,S=Math.sin(h);this._t||(this._t=new Q());this._t.set(_a.x*S,_a.y*S,_a.z*S,Math.cos(h));_q.copy(_r).invert().multiply(s.quaternion).multiply(this._t);   // 元の回り × ひねりを (1-k) だけ もどす
      if(u.b!==undefined){if(_q.w<0)_q.set(-_q.x,-_q.y,-_q.z,-_q.w);const z=_q;this._i||(this._i=new Q());this._i.identity().slerp(z,u.b);_q.copy(this._i)}}
    else{this._i||(this._i=new Q());this._i.identity().slerp(_q,u.k);_q.copy(this._i)}
    this.quaternion.copy(_r).multiply(_q);this.position.copy(s.position);this.scale.copy(s.scale);super.updateMatrix()}}
// もものつけ根には 入れない(スカートの中の赤い飾りが 外へ出た)
// [親, 関節, 先] と 前腕のように ひねりを長さで分けるか
const J=[['up','armR','foreR',0],['up','armL','foreL',0],['armR','foreR','handR',1],['armL','foreL','handL',1],['foreR','handR','palmR',0],['foreL','handL','palmL',0],['legR','shinR','footR',0],['legL','shinL','footL',0]];
export function hojo(sc){if(sc.userData.hojo||globalThis.HOJO0)return;sc.userData.hojo=1;sc.updateMatrixWorld(true);const B={};sc.traverse(o=>{if(o.isBone)B[o.name]=o});if(!B.up||!B.foreR)return;
  const H={};for(const [p,c,e,tw] of J){const P=B[p],C=B[c],E=B[e];if(!P||!C||!E||C.parent!==P)continue;const q=C.quaternion.toArray(),ax=E.position.clone().normalize().toArray(),mk=(n,u)=>{const b=new Hojo();b.name='hj_'+c+'_'+n;b.position.copy(C.position);b.quaternion.copy(C.quaternion);b.userData={hj:c,q,...u};P.add(b);return b};
    // bd: 曲げの3本  tl: ひねりの4本(ひじ側 0, 1/4, 2/4, 3/4)
    H[c]={p,e,tw,bd:[1,2,3].map(i=>tw?mk('b'+i,{k:0,ax,b:i/4}):mk('b'+i,{k:i/4})),tl:tw?[0,1,2,3].map(i=>mk('t'+i,{k:i/4,ax})):[]}}
  sc.updateMatrixWorld(true);const all=Object.values(H).flatMap(h=>[...h.bd,...h.tl]),sk=new Map(),done=new Set();
  sc.traverse(m=>{if(!m.isSkinnedMesh)return;const S=m.skeleton,at=n=>S.bones.findIndex(b=>b.name===n),n0=S.bones.length;if(at('foreR')<0)return;
    if(!sk.has(S))sk.set(S,new THREE.Skeleton([...S.bones,...all],[...S.boneInverses,...all.map(b=>S.boneInverses[at(b.userData.hj)].clone())]));   // 休みの時は 元の関節と同じ場所・向き
    const g=m.geometry;if(!done.has(g)){done.add(g);let JI=g.attributes.skinIndex;const W0=g.attributes.skinWeight,n=JI.count,I=new Uint16Array(n*4),W=new Float32Array(n*4),pos=g.attributes.position,v=new V(),loc={};
      for(const c in H)loc[c]={i:at(c),p:at(H[c].p),b:H[c].bd.map(b=>n0+all.indexOf(b)),t:H[c].tl.map(b=>n0+all.indexOf(b)),M:S.boneInverses[at(c)].clone().multiply(m.bindMatrix),d:B[H[c].e].position.clone()};
      for(let i=0;i<n;i++){const w=new Map();for(let e=0;e<4;e++){const x=W0.getComponent(i,e);if(x>0){const j=JI.getComponent(i,e);w.set(j,(w.get(j)||0)+x)}}
        const add=(j,x)=>{if(x>1e-4)w.set(j,(w.get(j)||0)+x)};
        // 手首から先に見る(先の関節から 元へ)
        for(const c of ['handR','handL','foreR','foreL','armR','armL','shinR','shinL','legR','legL']){const L=loc[c];if(!L||L.i<0||L.p<0)continue;const wc=w.get(L.i)||0,wp=w.get(L.p)||0,T=L.t;if(!wc)continue;
          if(wp>.004&&wc>.004){const s=wc+wp,u=wc/s*4,k=Math.min(3,Math.floor(u)),f=u-k,ch=[L.p,...L.b,T.length?T[0]:L.i];w.delete(L.p);w.delete(L.i);add(ch[k],s*(1-f));add(ch[k+1],s*f);if(T.length){const y=w.get(T[0]);if(y){w.delete(T[0]);tw(L,y)}}}
          else if(T.length){w.delete(L.i);tw(L,wc)}
          function tw(L,x){v.fromBufferAttribute(pos,i).applyMatrix4(L.M);const l=L.d.length(),u=sm((v.dot(L.d)/l/l-.06)/.86)*4,k=Math.min(3,Math.floor(u)),f=u-k,ch=[...T,L.i];add(ch[k],x*(1-f));add(ch[k+1],x*f)}}
        const A=[...w].sort((a,b)=>b[1]-a[1]).slice(0,4),z=A.reduce((a,b)=>a+b[1],0)||1;A.forEach(([j,x],e)=>{I[i*4+e]=j;W[i*4+e]=x/z})}
      g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(I,4));g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(W,4))}
    m.bind(sk.get(S),m.bindMatrix)})}
