// 見くらべ専用(ゲームには入れない): Quaternius(CC0) の動きを 人形で見せる / アストラルに 仮で当てはめる
import * as THREE from 'three';import {GLTFLoader} from './lib/GLTFLoader.js';
const Q=()=>new THREE.Quaternion(),V=()=>new THREE.Vector3(),L=new GLTFLoader();
export async function ref(f){const g=await L.loadAsync('out/'+f+'.glb'),s=g.scene,n={};s.updateMatrixWorld(true);s.traverse(o=>{n[o.name]=o;if(o.isMesh)o.frustumCulled=false});
  const mx=new THREE.AnimationMixer(s),A={};for(const a of g.animations)A[a.name]=a;const R={s,n,A,mx,rest:null};
  R.at=(name,t)=>{mx.stopAllAction();const c=mx.clipAction(A[name]);c.reset();c.setLoop(THREE.LoopOnce);c.clampWhenFinished=true;c.play();mx.setTime(Math.min(t,A[name].duration-.001));s.updateMatrixWorld(true)};
  return R}
const MAP=[['hips','pelvis'],['chest','spine_02'],['up','spine_03'],['head','Head'],['armR','upperarm_r','lowerarm_r','foreR'],['foreR','lowerarm_r','hand_r','handR'],['handR','hand_r','H'],['armL','upperarm_l','lowerarm_l','foreL'],['foreL','lowerarm_l','hand_l','handL'],['handL','hand_l','H'],['legR','thigh_r','calf_r','shinR'],['shinR','calf_r','foot_r','footR'],['footR','foot_r'],['legL','thigh_l','calf_l','shinL'],['shinL','calf_l','foot_l','footL'],['footL','foot_l']];
const wp=o=>o.getWorldPosition(V()),wq=o=>o.getWorldQuaternion(Q());
const basis=(f,s)=>{const y=f.clone().normalize(),z=V().crossVectors(s,y).normalize(),x=V().crossVectors(y,z);return Q().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z))};
export async function setup(R){const g=await L.loadAsync('models/astral.glb'),m={};g.scene.updateMatrixWorld(true);g.scene.traverse(o=>m[o.name]=o);const C={};
  for(const [t,s,a,b] of MAP){if(t==='up')m.up=m.chest;if(!m[t])continue;const q0=wq(R.n[s]),r0=wq(m[t]);let c=Q();
    if(a==='H'){const S=s.slice(-1),T=t.slice(-1),sf=wp(R.n['middle_01_'+S]).sub(wp(R.n[s])),ss=wp(R.n['index_01_'+S]).sub(wp(R.n['pinky_01_'+S])),tf=wp(m['fg'+T+'21']).sub(wp(m[t])),ts=wp(m['fg'+T+'11']).sub(wp(m['fg'+T+'41']));c=basis(sf,ss).multiply(basis(tf,ts).invert())}
    else if(a){c.setFromUnitVectors(wp(m[b]).sub(wp(m[t])).normalize(),wp(R.n[a]).sub(wp(R.n[s])).normalize())}
    C[t]={s,i:q0.invert(),k:c.multiply(r0)}}
  const ph=wp(R.n.pelvis).y,th=wp(m.hips).y;return{C,sc:th/ph,th,ph,rx:wp(R.n.root)}}
// 今の R の姿を アストラルへ
export function put(R,S,p){const n=p.rig.k.nodes,root=p.rig.k.root;root.updateMatrixWorld(true);const rq=wq(root),rp=wp(R.n.root),h=wp(R.n.pelvis);
  const H=n.hips,lp=V().set((h.x-rp.x)*S.sc,h.y*S.sc,(h.z-rp.z)*S.sc);H.position.copy(H.parent.worldToLocal(root.localToWorld(lp)));
  for(const [t] of MAP){const c=S.C[t],o=n[t];if(!o)continue;const e=c||null;let w;if(e)w=wq(R.n[e.s]).multiply(e.i).multiply(e.k);else continue;w.premultiply(rq);o.parent.updateWorldMatrix(true,false);o.quaternion.copy(wq(o.parent).invert().multiply(w));o.updateMatrixWorld(true)}
  {const w=n.weaponR,X='r',d=wp(R.n.index_01_r).sub(wp(R.n.pinky_01_r)).normalize().applyQuaternion(rq),q=wq(w),c=V().set(0,0,1).applyQuaternion(q);w.quaternion.copy(wq(w.parent).invert().multiply(Q().setFromUnitVectors(c,d).multiply(q)));w.updateMatrixWorld(true)}   // 剣は 人形のにぎりと同じ向き(人さし指のつけ根の方)
  let mn=9;for(const [o,a,d] of p.rig.ft){const v=V();if(a){v.copy(a);o.localToWorld(v)}else{o.getWorldPosition(v);v.y-=d}mn=Math.min(mn,v.y-(root.parent?.position.y||0))}
  if(mn<0){H.position.add(H.parent.worldToLocal(root.localToWorld(V().set(0,-mn,0))).sub(H.parent.worldToLocal(root.localToWorld(V()))));H.updateMatrixWorld(true)}return rp.multiplyScalar(S.sc)}
