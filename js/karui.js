// 軽くするための道具: 影は粗い形で描く / 同じ骨の組は1つにまとめる / 使い終わったボスの置き場所を空ける
import * as THREE from 'three';
const O=THREE.Object3D.prototype;
O.onBeforeShadow=function(r,o,c,s,g){const l=g.userData.lo;if(l)g.index=l};
O.onAfterShadow=function(r,o,c,s,g){const l=g.userData.hi;if(l)g.index=l};
// 読みこんだ形の並びを「ふつう用」と「影用」に分ける(tools/karuku.mjs が n0 を書く)
export function split(sc){const S=new Set();sc.traverse(o=>{if(!o.isMesh||S.has(o.geometry))return;const g=o.geometry,n=g.userData.n0,I=g.index;S.add(g);if(n===undefined||!I||g.userData.hi||n>=I.count)return;
  const a=I.array;g.index=g.userData.hi=new THREE.BufferAttribute(a.slice(0,n),1);g.userData.lo=new THREE.BufferAttribute(a.slice(n),1)});return sc}
// 同じ骨を使う部品どうしで骨の表を共有する(毎コマの計算と転送が減る)
export function share(sc){const L=[];sc.traverse(o=>{if(!o.isSkinnedMesh)return;const k=o.skeleton;for(const s of L){if(s===k)return;if(s.bones.length===k.bones.length&&s.bones.every((b,i)=>b===k.bones[i])&&s.boneInverses.every((m,i)=>{const p=m.elements,q=k.boneInverses[i].elements;for(let e=0;e<16;e++)if(Math.abs(p[e]-q[e])>1e-6)return false;return true})){o.skeleton=s;return}}L.push(k)});return sc}
export function free(root){const S=new Set();root.traverse(o=>{if(!o.isMesh)return;S.add(o.geometry);if(o.skeleton)S.add(o.skeleton);for(const m of [].concat(o.material))S.add(m)});for(const x of S)x.dispose()}
